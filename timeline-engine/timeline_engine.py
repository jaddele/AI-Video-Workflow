"""Generate deterministic timeline artifacts from a JSON configuration."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from fractions import Fraction
from math import ceil
from pathlib import Path

from artifacts import (LEGACY_FILES, digest, is_link_or_reparse, publish_candidate,
                       publish_legacy, safe_output, strict_json_equal,
                       verify_artifacts, write_manifest)


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{name} must be an integer >= {minimum}')
    return value


def timestamp(value):
    match = re.fullmatch(r'(\d{2,}):(\d{2}):(\d{2}),(\d{3})', value)
    if not match:
        raise ValueError(f'Invalid SRT timestamp: {value}')
    h, m, s, ms = map(int, match.groups())
    if m >= 60 or s >= 60:
        raise ValueError(f'Invalid SRT timestamp: {value}')
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def format_time(ms):
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


def source_cues(path, *, allow_overlap=False):
    return parse_source_cues(path.read_bytes(), allow_overlap=allow_overlap)


def parse_source_cues(raw, *, allow_overlap=False):
    content = raw.decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n').strip()
    if not content:
        return []
    cues, ids = [], set()
    previous_start = 0
    previous_end = 0
    for block in re.split(r'\n[ \t]*\n', content):
        lines = block.split('\n')
        if len(lines) < 3 or not re.fullmatch(r'[0-9]+', lines[0].strip()) or not '\n'.join(lines[2:]).strip():
            raise ValueError('Invalid SRT cue')
        number = int(lines[0])
        if number < 1 or number in ids:
            raise ValueError(f'Invalid or duplicate SRT cue number: {number}')
        ids.add(number)
        parts = re.fullmatch(r'([^ ]+)[ \t]+-->[ \t]+([^ ]+)', lines[1].strip())
        if not parts:
            raise ValueError(f'Invalid SRT interval for cue {number}')
        start, end = map(timestamp, parts.groups())
        if start >= end or start < previous_start:
            raise ValueError(f'Invalid or unordered SRT interval for cue {number}')
        if not allow_overlap and start < previous_end:
            raise ValueError(f'Unsupported overlapping SRT cue {number}: starts at {start} ms before '
                             f'previous cue {cues[-1]["sourceId"]} ends at {previous_end} ms')
        previous_start = start
        previous_end = end
        cues.append({'sourceId': number, 'sourceStartMs': start, 'sourceEndMs': end,
                     'text': '\n'.join(lines[2:])})
    return cues


def select_cues(source, clip_start, clip_end, *, version=1, policy='strict'):
    if version == 1 and not source:
        raise ValueError('SRT is empty')
    selected = []
    for cue in source:
        start, end = cue['sourceStartMs'], cue['sourceEndMs']
        if start >= clip_end or end <= clip_start:
            continue
        start_local = max(start, clip_start) - clip_start
        end_local = min(end, clip_end) - clip_start
        clipped = start < clip_start or end > clip_end
        if clipped and policy == 'strict':
            raise ValueError(f'SRT cue {cue["sourceId"]} crosses clip boundary [{clip_start}, {clip_end}) ms')
        item = {'sourceId': cue['sourceId'], 'cueId': f'C{len(selected)+1:04d}',
                'startMs': ceil(start_local), 'endMs': ceil(end_local), 'text': cue['text']}
        if version == 2:
            item.update(sourceCueId=f'C{cue["sourceId"]:04d}', sourceStartMs=start, sourceEndMs=end,
                        localIndex=len(selected)+1, clipped=clipped)
        selected.append(item)
    if version == 1 and not selected:
        raise ValueError('No subtitles fully contained in clip')
    return selected


def clip_bounds(clip, rate, version):
    if version == 1:
        start = integer(clip['startMs'], 'clip.startMs')
        end = integer(clip['endMs'], 'clip.endMs', 1)
        if end <= start or start * rate % 1000 or end * rate % 1000:
            raise ValueError('Clip must be nonempty and both boundaries must land on whole samples')
        return start * rate // 1000, end * rate // 1000, {}
    in_samples = 'startSample' in clip or 'endSample' in clip
    if in_samples and ('startMs' in clip or 'endMs' in clip):
        raise ValueError('Choose sample or millisecond bounds; do not mix them')
    start_key, end_key = ('startSample', 'endSample') if in_samples else ('startMs', 'endMs')
    start = integer(clip.get(start_key, 0), f'clip.{start_key}')
    end = integer(clip[end_key], f'clip.{end_key}', 1) if end_key in clip else None
    requested = {start_key: start}
    if end is not None:
        requested[end_key] = end
    if not in_samples:
        start = ceil(Fraction(start * rate, 1000))
        end = ceil(Fraction(end * rate, 1000)) if end is not None else None
    if end is not None and end <= start:
        raise ValueError('Clip must contain at least one sample')
    return start, end, requested


def reject_unknown_keys(mapping, allowed, section):
    unknown = sorted(mapping.keys() - allowed)
    if unknown:
        names = ", ".join(f"{section}.{key}" for key in unknown)
        raise ValueError(f"Unknown configuration key(s): {names}")


def run_media(command, timeout_seconds):
    tool = command[0]
    try:
        return subprocess.run(command, capture_output=True, text=True, encoding='utf-8',
                              errors='replace', timeout=timeout_seconds, check=True)
    except subprocess.TimeoutExpired as exc:
        details = exc.stderr.decode('utf-8', errors='replace') if isinstance(exc.stderr, bytes) else exc.stderr
        hint = f': {details.strip()[-2000:]}' if details and details.strip() else ''
        raise ValueError(f'{tool} timed out after {timeout_seconds}s{hint}') from exc
    except subprocess.CalledProcessError as exc:
        details = exc.stderr.strip()[-2000:] if exc.stderr else 'no diagnostic output'
        raise ValueError(f'{tool} failed (exit {exc.returncode}): {details}') from exc


def render_derived(scene, input_hashes, start, end, first, last, rate, audio_hash):
    """Canonical UTF-8 outputs shared by generation and approval verification."""
    cues = scene['cues']
    visible = [cue for cue in cues if cue['startMs'] < cue['endMs']]
    srt = '\n\n'.join(f"{i}\n{format_time(c['startMs'])} --> {format_time(c['endMs'])}\n{c['text']}"
                       for i, c in enumerate(visible, 1))
    srt = srt + '\n' if srt else ''
    javascript = '// Generated by Timeline Engine.\nwindow.sampleTimeline = ' + json.dumps(scene, ensure_ascii=False, indent=2) + ';\n'
    report = (f'# Timeline lock: {scene["lockId"]}\n\n'
              f'- Source audio SHA-256: ' + chr(96) + input_hashes['audioSha256'] + chr(96) +
              '\n- Source SRT SHA-256: ' + chr(96) + input_hashes['srtSha256'] + chr(96) + '\n'
              f'- Source interval: ' + chr(96) + f'[{start}, {end})' + chr(96) +
              f' ms; samples ' + chr(96) + f'[{first}, {last})' + chr(96) + f' at {rate} Hz.\n'
              f'- WAV SHA-256: ' + chr(96) + audio_hash + chr(96) +
              '\n- SRT SHA-256: ' + chr(96) + hashlib.sha256(srt.encode()).hexdigest() + chr(96) +
              '\n- JavaScript SHA-256: ' + chr(96) + hashlib.sha256(javascript.encode()).hexdigest() + chr(96) +
              '\n\n| Source ID | Output ID | Local interval (ms) |\n|---|---|---|\n' +
              ''.join(f"| {c['sourceId']} | {c['cueId']} | [{c['startMs']}, {c['endMs']}) |\n" for c in cues))
    return {'captions.srt': srt.encode(), 'captions.js': javascript.encode(), 'report.md': report.encode()}


def build(config_path, check=False, force=False):
    if check and force:
        raise ValueError('--check and --force cannot be combined')
    config_path = config_path.resolve()
    cfg = json.loads(config_path.read_text(encoding='utf-8-sig'))
    if not isinstance(cfg, dict):
        raise ValueError('Configuration must be an object')
    reject_unknown_keys(cfg, {'schemaVersion', 'lockId', 'source', 'clip', 'output', 'markersMs'}, 'config')
    version = integer(cfg.get('schemaVersion', 1), 'schemaVersion', 1)
    if version not in (1, 2):
        raise ValueError(f'Unsupported schemaVersion: {version}')
    if version == 2 and force:
        raise ValueError('Version 2 candidates are immutable; choose a new candidateDir instead of --force')
    required = {'lockId', 'source', 'clip', 'output'}
    if missing := required.difference(cfg):
        raise ValueError('Missing required config fields: ' + ', '.join(sorted(missing)))
    base = config_path.parent
    def path(value, name, *, preserve_leaf=False):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f'{name} must be a nonempty path')
        location = base / value
        return location.parent.resolve() / location.name if preserve_leaf else location.resolve()
    source, clip, output = cfg['source'], cfg['clip'], cfg['output']
    if not all(isinstance(part, dict) for part in (source, clip, output)):
        raise ValueError('source, clip and output must be objects')
    reject_unknown_keys(source, {'audio', 'srt', 'audioSha256', 'srtSha256'}, 'source')
    clip_keys = {'sampleRate', 'startMs', 'endMs'}
    if version == 2:
        clip_keys.update({'startSample', 'endSample', 'subtitleBoundary'})
    reject_unknown_keys(clip, clip_keys, 'clip')
    output_keys = {'candidateDir'} if version == 2 else {'wav', 'srt', 'javascript', 'report'}
    reject_unknown_keys(output, output_keys, 'output')
    audio, srt = path(source['audio'], 'source.audio'), path(source['srt'], 'source.srt')
    if not audio.is_file() or not srt.is_file():
        raise ValueError('Source audio and SRT must be existing files')
    input_hashes = {}
    for file, key in ((audio, 'audioSha256'), (srt, 'srtSha256')):
        expected = source[key]
        if not isinstance(expected, str) or not re.fullmatch(r'[0-9a-fA-F]{64}', expected):
            raise ValueError(f'{key} must be a SHA-256 hexadecimal digest')
        if digest(file) != expected.lower():
            raise ValueError(f'SHA-256 mismatch: {file}')
        input_hashes[key] = expected.lower()
    rate = integer(clip['sampleRate'], 'clip.sampleRate', 1)
    first, limit, requested = clip_bounds(clip, rate, version)
    policy = clip.get('subtitleBoundary', 'strict') if version == 2 else 'strict'
    if policy not in ('strict', 'clip'):
        raise ValueError('clip.subtitleBoundary must be strict or clip')
    source_items = source_cues(srt)
    start = Fraction(first * 1000, rate)
    if version == 1:
        cues = select_cues(source_items, start, Fraction(limit * 1000, rate))
    markers = cfg.get('markersMs', [])
    if not isinstance(markers, list):
        raise ValueError('markersMs must be an array of {name, timeMs}')
    names, prev = set(), -1
    for marker in markers:
        if not isinstance(marker, dict) or set(marker) != {'name', 'timeMs'} or not isinstance(marker['name'], str) or not marker['name'].strip():
            raise ValueError('Each marker needs a nonempty name and timeMs')
        ms = integer(marker['timeMs'], 'marker.timeMs')
        if marker['name'] in names or ms <= prev:
            raise ValueError('Marker names must be unique and times strictly increasing within the clip')
        names.add(marker['name'])
        prev = ms
    lock_id = cfg['lockId']
    if not isinstance(lock_id, str) or not lock_id.strip() or '\n' in lock_id or '\r' in lock_id:
        raise ValueError('lockId must be a nonempty single-line string')
    if len({audio, srt, config_path}) != 3:
        raise ValueError('Input and config paths must all be distinct')
    candidate = stage_parent = existing_manifest = None
    if version == 2:
        if set(output) != {'candidateDir'}:
            raise ValueError('Version 2 output requires only candidateDir')
        candidate = path(output['candidateDir'], 'output.candidateDir', preserve_leaf=True)
        if is_link_or_reparse(candidate):
            raise ValueError(f'candidateDir must not be a symbolic link or reparse point: {candidate}')
        if check:
            existing_manifest = verify_artifacts(candidate / 'artifacts')
        else:
            if candidate.exists():
                raise ValueError(f'Candidate path exists (committed or incomplete): {candidate}; choose a new version')
            candidate.parent.mkdir(parents=True, exist_ok=True)
            stage_parent = candidate.parent
    else:
        targets = [safe_output(path(output[k], 'output.' + k, preserve_leaf=True))
                   for k in ('wav', 'srt', 'javascript', 'report')]
        if len(set(targets + [audio, srt, config_path])) != 7:
            raise ValueError('Input, config and output paths must all be distinct')
        if any(target in other.parents for target in targets for other in targets):
            raise ValueError('An output file cannot be the parent directory of another output')
        if not check and not force:
            for target in targets:
                if target.exists():
                    raise ValueError(f'Output already exists: {target}; use --force to overwrite')
    for command in ('ffmpeg', 'ffprobe'):
        if not shutil.which(command):
            raise ValueError(f'{command} is required and must be on PATH')
    probe = run_media(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
                       'stream=sample_rate', '-of', 'json', str(audio)], timeout_seconds=60)
    streams = json.loads(probe.stdout)['streams']
    if not streams or int(streams[0]['sample_rate']) != rate:
        raise ValueError('Audio sample rate does not match clip.sampleRate')
    prefix = f'.{candidate.name}.staging-' if stage_parent is not None else 'timeline-engine-'
    with tempfile.TemporaryDirectory(prefix=prefix, dir=stage_parent) as tmp:
        stage = Path(tmp)
        files = [stage / name for name in LEGACY_FILES]
        trim = f'atrim=start_sample={first}'
        if limit is not None:
            trim += f':end_sample={limit}'
        run_media(['ffmpeg', '-nostdin', '-v', 'error', '-n', '-i', str(audio), '-map', '0:a:0',
                   '-af', f'{trim},asetpts=PTS-STARTPTS',
                   '-c:a', 'pcm_s16le', str(files[0])], timeout_seconds=1800)
        with wave.open(str(files[0]), 'rb') as wav:
            sample_count = wav.getnframes()
            if wav.getframerate() != rate or not sample_count or (limit is not None and sample_count != limit-first):
                raise ValueError('Audio is too short or rendered sample count/rate does not match the clip')
        last = first + sample_count
        end = Fraction(last * 1000, rate)
        if markers and markers[-1]['timeMs'] >= end-start:
            raise ValueError('Marker times must be within the exact clip duration')
        if version == 2:
            cues = select_cues(source_items, start, end, version=2, policy=policy)
        scene = {'lockId': lock_id, 'durationMs': ceil(end-start), 'markersMs': markers, 'cues': cues}
        if version == 2:
            scene.update(schemaVersion=2, sourceHashes=input_hashes, clip={
                'sampleRate': rate, 'startSample': first, 'endSample': last, 'sampleCount': sample_count,
                'endsAtEof': limit is None, 'requestedBounds': requested, 'subtitleBoundary': policy})
            (stage / 'timeline.json').write_text(json.dumps(scene, ensure_ascii=False, indent=2) + '\n',
                                                 encoding='utf-8', newline='\n')
        derived = render_derived(scene, input_hashes, start, end, first, last, rate,
                                 digest(files[0]))
        for file, name in zip(files[1:], ('captions.srt', 'captions.js', 'report.md')):
            file.write_bytes(derived[name])
        if digest(audio) != input_hashes['audioSha256'] or digest(srt) != input_hashes['srtSha256']:
            raise ValueError('Locked inputs changed during generation')
        if version == 2:
            write_manifest(stage)
            if check:
                if is_link_or_reparse(candidate):
                    raise ValueError(f'candidateDir must not be a symbolic link or reparse point: {candidate}')
                if (not strict_json_equal(verify_artifacts(stage), existing_manifest)
                        or not strict_json_equal(verify_artifacts(candidate / 'artifacts'), existing_manifest)):
                    raise ValueError(f'Candidate differs from the generated outputs: {candidate}')
            else:
                publish_candidate(stage, candidate)
        elif check:
            for generated, target in zip(files, targets):
                if not target.is_file() or digest(generated) != digest(target):
                    raise ValueError(f'Output missing or differs: {target}')
        else:
            publish_legacy(files, targets, force)
    return len(cues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True, type=Path, help='config path relative to current directory; paths inside config relative to config directory')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='compare generated output without modifying it')
    mode.add_argument('--force', action='store_true', help='overwrite existing output files')
    args = parser.parse_args()
    try:
        count = build(args.config, args.check, args.force)
    except KeyboardInterrupt:
        print('Timeline Engine: interrupted; check the candidate before using it', file=sys.stderr)
        return 130
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError, wave.Error) as exc:
        print(f'Timeline Engine: {exc}', file=sys.stderr)
        return 1
    print(f'{count} cues: ' + ('outputs match' if args.check else 'outputs generated'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
