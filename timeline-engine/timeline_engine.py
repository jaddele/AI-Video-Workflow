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
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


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


def read_cues(path, clip_start, clip_end):
    content = path.read_text(encoding='utf-8-sig').replace('\r\n', '\n').replace('\r', '\n').strip()
    if not content:
        raise ValueError('SRT is empty')
    selected, ids = [], set()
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
        if start >= end or start < previous_end:
            raise ValueError(f'Invalid, unordered or overlapping SRT cue: {number}')
        previous_end = end
        if start < clip_end and end > clip_start:
            if start < clip_start or end > clip_end:
                raise ValueError(f'SRT cue {number} crosses clip boundary [{clip_start}, {clip_end})')
            selected.append({'sourceId': number, 'cueId': f'C{len(selected)+1:04d}',
                             'startMs': start-clip_start, 'endMs': end-clip_start,
                             'text': '\n'.join(lines[2:])})
    if not selected:
        raise ValueError('No subtitles fully contained in clip')
    return selected


def build(config_path, check=False, force=False):
    if check and force:
        raise ValueError('--check and --force cannot be combined')
    config_path = config_path.resolve()
    cfg = json.loads(config_path.read_text(encoding='utf-8-sig'))
    if not isinstance(cfg, dict):
        raise ValueError('Configuration must be an object')
    base = config_path.parent
    def path(value, name):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f'{name} must be a nonempty path')
        return (base / value).resolve()
    source, clip, output = cfg['source'], cfg['clip'], cfg['output']
    if not all(isinstance(part, dict) for part in (source, clip, output)):
        raise ValueError('source, clip and output must be objects')
    audio, srt = path(source['audio'], 'source.audio'), path(source['srt'], 'source.srt')
    if not audio.is_file() or not srt.is_file():
        raise ValueError('Source audio and SRT must be existing files')
    for file, key in ((audio, 'audioSha256'), (srt, 'srtSha256')):
        expected = source[key]
        if not isinstance(expected, str) or not re.fullmatch(r'[0-9a-fA-F]{64}', expected):
            raise ValueError(f'{key} must be a SHA-256 hexadecimal digest')
        if digest(file) != expected.lower():
            raise ValueError(f'SHA-256 mismatch: {file}')
    start = integer(clip['startMs'], 'clip.startMs')
    end = integer(clip['endMs'], 'clip.endMs', 1)
    rate = integer(clip['sampleRate'], 'clip.sampleRate', 1)
    if end <= start or start * rate % 1000 or end * rate % 1000:
        raise ValueError('Clip must be nonempty and both boundaries must land on whole samples')
    first, last = start * rate // 1000, end * rate // 1000
    cues = read_cues(srt, start, end)
    markers = cfg.get('markersMs', [])
    if not isinstance(markers, list):
        raise ValueError('markersMs must be an array of {name, timeMs}')
    names, prev = set(), -1
    for marker in markers:
        if not isinstance(marker, dict) or set(marker) != {'name', 'timeMs'} or not isinstance(marker['name'], str) or not marker['name'].strip():
            raise ValueError('Each marker needs a nonempty name and timeMs')
        ms = integer(marker['timeMs'], 'marker.timeMs')
        if marker['name'] in names or ms <= prev or ms >= end-start:
            raise ValueError('Marker names must be unique and times strictly increasing within the clip')
        names.add(marker['name']); prev = ms
    lock_id = cfg['lockId']
    if not isinstance(lock_id, str) or not lock_id.strip() or '\n' in lock_id or '\r' in lock_id:
        raise ValueError('lockId must be a nonempty single-line string')
    targets = [path(output[k], 'output.' + k) for k in ('wav', 'srt', 'javascript', 'report')]
    if len(set(targets + [audio, srt, config_path])) != 7:
        raise ValueError('Input, config and output paths must all be distinct')
    if not check and not force:
        for target in targets:
            if target.exists():
                raise ValueError(f'Output already exists: {target}; use --force to overwrite')
    for command in ('ffmpeg', 'ffprobe'):
        if not shutil.which(command):
            raise ValueError(f'{command} is required and must be on PATH')
    probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
                            'stream=sample_rate', '-of', 'json', str(audio)], capture_output=True, text=True, check=True)
    streams = json.loads(probe.stdout)['streams']
    if not streams or int(streams[0]['sample_rate']) != rate:
        raise ValueError('Audio sample rate does not match clip.sampleRate')
    scene = {'lockId': lock_id, 'durationMs': end-start, 'markersMs': markers, 'cues': cues}
    with tempfile.TemporaryDirectory(prefix='timeline-engine-') as tmp:
        files = [Path(tmp) / name for name in ('audio.wav', 'captions.srt', 'captions.js', 'report.md')]
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-n', '-i', str(audio), '-map', '0:a:0',
                        '-af', f'atrim=start_sample={first}:end_sample={last},asetpts=PTS-STARTPTS',
                        '-c:a', 'pcm_s16le', str(files[0])], check=True)
        with wave.open(str(files[0]), 'rb') as wav:
            if wav.getframerate() != rate or wav.getnframes() != last-first:
                raise ValueError('Audio is too short or rendered sample count/rate does not match the clip')
        files[1].write_text('\n\n'.join(f"{i}\n{format_time(c['startMs'])} --> {format_time(c['endMs'])}\n{c['text']}" for i, c in enumerate(cues, 1)) + '\n', encoding='utf-8', newline='\n')
        files[2].write_text('// Generated by Timeline Engine.\nwindow.sampleTimeline = ' + json.dumps(scene, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8', newline='\n')
        report = (f'# Timeline lock: {lock_id}\n\n'
                  f'- Source audio SHA-256: `{digest(audio)}`\n- Source SRT SHA-256: `{digest(srt)}`\n'
                  f'- Source interval: `[{start}, {end})` ms; samples `[{first}, {last})` at {rate} Hz.\n'
                  f'- WAV SHA-256: `{digest(files[0])}`\n- SRT SHA-256: `{digest(files[1])}`\n'
                  f'- JavaScript SHA-256: `{digest(files[2])}`\n\n'
                  '| Source ID | Output ID | Local interval (ms) |\n|---|---|---|\n' +
                  ''.join(f"| {c['sourceId']} | {c['cueId']} | [{c['startMs']}, {c['endMs']}) |\n" for c in cues))
        files[3].write_text(report, encoding='utf-8', newline='\n')
        if check:
            for generated, target in zip(files, targets):
                if not target.is_file() or generated.read_bytes() != target.read_bytes():
                    raise ValueError(f'Output missing or differs: {target}')
        else:
            for generated, target in zip(files, targets):
                target.parent.mkdir(parents=True, exist_ok=True)
                if force:
                    shutil.copyfile(generated, target)
                else:
                    with generated.open('rb') as source_file, target.open('xb') as output_file:
                        shutil.copyfileobj(source_file, output_file)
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
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError, wave.Error) as exc:
        print(f'Timeline Engine: {exc}', file=sys.stderr)
        return 1
    print(f'{count} cues: ' + ('outputs match' if args.check else 'outputs generated'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
