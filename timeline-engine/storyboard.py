"""Validate the main Markdown storyboard table and optionally export shots.json."""
import argparse
import errno
import json
import os
import re
import sys
import tempfile
import wave
from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import ceil
from pathlib import Path

from artifacts import safe_output, strict_json_equal
from timeline_lock import parse_fps, read_candidate, verify_lock
from timeline_engine import integer


COLUMNS = ('shot_id', 'start_ms', 'end_ms', 'cue_ids')
LOCK_NOTE = r'[ \t]*(?:（见[ \t]+`voice/timeline-lock\.md`）|\(见[ \t]+`voice/timeline-lock\.md`\))'
LOCK_FIELD = re.compile(
    r'^[ \t]*-[ \t]+(?:lock_id|`lock_id`|时间轴锁定|人声与字幕锁定编号(?:[ \t]+`lock_id`)?)'
    rf'(?:{LOCK_NOTE})?[ \t]*(?:[:：=]|$)'
)
LOCK_DECLARATION = re.compile(
    r'^[ \t]*-[ \t]+(?:lock_id|`lock_id`|时间轴锁定|人声与字幕锁定编号(?:[ \t]+`lock_id`)?'
    rf'(?:{LOCK_NOTE})?)[ \t]*[:：][ \t]*(?P<value>.+?)'
    rf'(?:{LOCK_NOTE})?[ \t]*$'
)


def storyboard_lock_id(text):
    declarations = []
    title_seen = False
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped:
            continue
        if not title_seen and not declarations and stripped.startswith('# '):
            title_seen = True
            continue
        if not re.match(r'^-[ \t]+', stripped):
            break
        if LOCK_FIELD.match(line):
            declarations.append((number, line))
    if not declarations:
        raise ValueError('Storyboard lock_id declaration is missing from the opening metadata list')
    if len(declarations) != 1:
        at = ', '.join(str(number) for number, _ in declarations)
        raise ValueError(f'Storyboard has duplicate lock_id declarations on lines {at}')
    number, line = declarations[0]
    match = LOCK_DECLARATION.fullmatch(line)
    value = match['value'].strip() if match else ''
    if value.startswith('`') and value.endswith('`'):
        value = value[1:-1].strip()
    if not value or '`' in value:
        raise ValueError(f'Storyboard lock_id declaration is malformed on line {number}; supply a value after the colon')
    return value


def cells(line):
    line = line.strip()
    if not (line.startswith('|') and line.endswith('|')):
        return []
    return [part.strip() for part in re.split(r'(?<!\\)\|', line[1:-1])]


def main_shots(text):
    lines = text.splitlines()
    headers = [i for i, line in enumerate(lines) if tuple(cells(line)[:4]) == COLUMNS]
    if len(headers) != 1:
        raise ValueError('Expected one main storyboard table starting with shot_id, start_ms, end_ms, cue_ids')
    header, = headers
    width = len(cells(lines[header]))
    divider = cells(lines[header+1]) if header+1 < len(lines) else []
    if len(divider) != width or any(not re.fullmatch(r':?-+:?', cell) for cell in divider):
        raise ValueError('Missing or invalid Markdown divider in main storyboard table')
    for offset in range(header + 2, len(lines)):
        line = lines[offset]
        row = cells(line)
        if not row:
            if not line.strip():
                next_row = next((i for i in range(offset + 1, len(lines)) if lines[i].strip()), None)
                if next_row is not None and cells(lines[next_row]):
                    next_divider = cells(lines[next_row + 1]) if next_row + 1 < len(lines) else []
                    if not next_divider or not all(re.fullmatch(r':?-+:?', item) for item in next_divider):
                        raise ValueError(f'Blank line {offset + 1} interrupts main storyboard table '
                                         f'before data on line {next_row + 1}')
            elif line.lstrip().startswith('|'):
                raise ValueError(f'Malformed main storyboard table row on line {offset + 1}')
            break
        if len(row) != width:
            raise ValueError(f'Invalid column count in main shot row: {row[0]}')
        shot_id, start, end, cues = row[:4]
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*', shot_id):
            raise ValueError(f'Invalid shot_id: {shot_id!r}')
        if not re.fullmatch(r'[0-9]+', start) or not re.fullmatch(r'[0-9]+', end):
            raise ValueError(f'{shot_id}: start_ms and end_ms must be nonnegative integers')
        references = [] if cues == '—' else [ref.strip() for ref in cues.split(',')]
        if any(not re.fullmatch(r'C[0-9]{4,}', ref) for ref in references) or len(set(references)) != len(references):
            raise ValueError(f'{shot_id}: Invalid or duplicate cue_ids (use — for an empty interval)')
        yield shot_id, int(start), int(end), references


def compile_shots(board, candidate, lock_id, fps, *, approval=None, audio=None, srt=None, require_approval=False):
    if require_approval and any(value is None for value in (approval, audio, srt)):
        raise ValueError("Production mode requires --approval, --audio and --srt")
    fps = Fraction(fps)
    if fps <= 0:
        raise ValueError('fps must be positive')
    state = read_candidate(candidate)
    data, _, candidate_hash = state
    approval_hash = None
    if approval is not None or audio is not None or srt is not None:
        if approval is None or audio is None or srt is None:
            raise ValueError('--approval, --audio and --srt must be supplied together')
        approval_hash = verify_lock(approval, audio, srt, candidate, expected_fps=fps, candidate_state=state)
    if data['lockId'] != lock_id:
        raise ValueError('Timeline candidate lockId does not match CLI --lock-id')
    clip = data['clip']
    if clip['startSample'] != 0 or not clip['endsAtEof']:
        raise ValueError('Storyboard validation requires an origin-to-EOF candidate, not a segment')
    duration = Fraction(integer(clip['sampleCount'], 'sampleCount', 1),
                        integer(clip['sampleRate'], 'sampleRate', 1))
    duration_ms = ceil(duration * 1000)
    total_frames = ceil(duration * fps)
    fps_ms = fps / 1000
    cues = data['cues']
    cue_starts = [cue['sourceStartMs'] for cue in cues]
    cue_ends = [cue['sourceEndMs'] for cue in cues]
    known = {cue['sourceCueId'] for cue in cues}

    text = board.read_text(encoding='utf-8-sig')
    if storyboard_lock_id(text) != lock_id:
        raise ValueError('Storyboard lock_id does not match CLI --lock-id')
    ids, shots = set(), []
    previous = 0
    for shot_id, start, end, references in main_shots(text):
        if shot_id in ids:
            raise ValueError(f'Duplicate shot_id: {shot_id}')
        ids.add(shot_id)
        if not 0 <= start < end <= duration_ms:
            raise ValueError(f'{shot_id}: invalid interval [{start}, {end}); duration_ms={duration_ms}')
        if start != previous:
            problem = 'gap' if start > previous else 'overlap or unordered row'
            raise ValueError(f'{shot_id}: {problem}; expected start_ms={previous}, got {start}')
        start_frame = min(total_frames, ceil(start * fps_ms))
        end_frame = min(total_frames, ceil(end * fps_ms))
        if start_frame >= end_frame:
            raise ValueError(f'{shot_id}: interval has no display frame at the approved fps')
        for ref in references:
            if ref not in known:
                raise ValueError(f'{shot_id}: unknown source Cue ID {ref}')
        first = bisect_right(cue_ends, start)
        last = bisect_left(cue_starts, min(end, duration * 1000))
        expected = [cue['sourceCueId'] for cue in cues[first:last]]
        if set(expected) != set(references):
            raise ValueError(f'{shot_id}: cue_ids do not match intersecting source cues; '
                             f'missing={sorted(set(expected)-set(references))}, '
                             f'non-intersecting={sorted(set(references)-set(expected))}')
        if references != expected:
            raise ValueError(f'{shot_id}: cue_ids must be in source time order: {", ".join(expected)}')
        shots.append({'shot_id': shot_id, 'start_ms': start, 'end_ms': end, 'cue_ids': references,
                      'start_frame': start_frame, 'end_frame': end_frame})
        previous = end
    if previous != duration_ms:
        raise ValueError(f'Storyboard ends at {previous} ms; uncovered tail to {duration_ms} ms')
    state[1].assert_current()
    return {'schemaVersion': 2, 'lock_id': lock_id, 'source_hashes': data['sourceHashes'],
            'cue_id_namespace': 'sourceCueId', 'candidate_manifest_sha256': candidate_hash,
            'approval_sha256': approval_hash,
            'sample_rate': clip['sampleRate'], 'sample_count': clip['sampleCount'],
            'fps': {'numerator': fps.numerator, 'denominator': fps.denominator},
            'duration_ms': duration_ms, 'total_frames': total_frames, 'shots': shots}


def load_production_shots(path, board, candidate, lock_id, fps, *, approval, audio, srt):
    """Validate the exact bytes a production consumer will use against current approved inputs."""
    if any(value is None for value in (approval, audio, srt)):
        raise ValueError('Production consumption requires approval, audio and SRT')
    raw = path.read_bytes()
    data = json.loads(raw)
    if not isinstance(data, dict) or data.get('schemaVersion') != 2 or not data.get('approval_sha256'):
        raise ValueError('Production consumption requires non-null v2 approval_sha256')
    expected = compile_shots(board, candidate, lock_id, fps, approval=approval,
                             audio=audio, srt=srt, require_approval=True)
    if not strict_json_equal(data, expected):
        raise ValueError('Production shots differ from the verified candidate or approval')
    return data


def write_shots(destination, data, force=False):
    destination = safe_output(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.shots-', dir=destination.parent) as tmp:
        staged = Path(tmp) / 'shots.json'
        staged.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        if force:
            os.replace(staged, destination)
        else:
            try:
                os.link(staged, destination)
            except FileExistsError as exc:
                raise ValueError('shots.json already exists; use --check-output to verify, a new path '
                                 'to keep both versions, or --force to replace the derived file') from exc
            except OSError as exc:
                winerror = getattr(exc, 'winerror', None)
                # Win32 ERROR_INVALID_FUNCTION (1) and ERROR_NOT_SUPPORTED (50).
                if winerror in (1, 50) or (
                        winerror is None and exc.errno in (errno.EOPNOTSUPP, errno.ENOTSUP)):
                    detail = 'Hard-link publication is unsupported at this output location.'
                elif winerror is None and exc.errno == errno.EPERM:
                    # EPERM can indicate a permission restriction or lack of filesystem support.
                    detail = ('Hard-link publication was denied at this output location. '
                              'Check permissions and filesystem support.')
                else:
                    raise
                raise ValueError(f'{detail} Output path is {destination}. '
                                 'Choose a local output directory on a filesystem that supports hard links, '
                                 'such as NTFS or ext4. Use --force only when you intend to allow replacing '
                                 'an existing output.') from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--storyboard', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True, help='Full-length version 2 candidate directory')
    parser.add_argument('--lock-id', required=True, help='Approved lock identifier')
    parser.add_argument('--fps', required=True, help='Approved integer or rational frame rate, e.g. 30 or 30000/1001')
    parser.add_argument('--require-approval', action='store_true', help='Require verified approval inputs for production')
    parser.add_argument('--approval', type=Path, help='JSON Timeline Lock approval record')
    parser.add_argument('--audio', type=Path, help='Approved source PCM WAV')
    parser.add_argument('--srt', type=Path, help='Approved working SRT')
    output_mode = parser.add_mutually_exclusive_group()
    output_mode.add_argument('--output', type=Path, help='Write the derived shots.json')
    output_mode.add_argument('--check-output', type=Path, metavar='SHOTS_JSON',
                             help='Check an existing shots.json against current inputs without writing')
    parser.add_argument('--force', action='store_true', help='Replace an existing derived shots.json')
    args = parser.parse_args()
    try:
        if args.force and args.output is None:
            raise ValueError('--force requires --output')
        fps = parse_fps(args.fps)
        data = compile_shots(args.storyboard, args.candidate, args.lock_id, fps,
                             approval=args.approval, audio=args.audio, srt=args.srt, require_approval=args.require_approval)
        if args.check_output is not None:
            actual = json.loads(args.check_output.read_text(encoding='utf-8-sig'))
            if isinstance(actual, dict) and actual.get('schemaVersion') == 1 and args.approval is None:
                for key in ('cue_id_namespace', 'candidate_manifest_sha256', 'approval_sha256'):
                    del data[key]
                data['schemaVersion'] = 1
            if json.dumps(actual, sort_keys=True) != json.dumps(data, sort_keys=True):
                raise ValueError('Stale or incompatible shots.json; regenerate against the approved inputs')
        if args.output is not None:
            destination = safe_output(args.output)
            inputs = [p for p in (args.storyboard, args.approval, args.audio, args.srt) if p is not None]
            if (destination.suffix != '.json' or any(destination == p.resolve() for p in inputs)
                    or destination.is_relative_to(args.candidate.resolve())):
                raise ValueError('Output must be a separate JSON file outside the candidate and approved inputs')
            write_shots(destination, data, force=args.force)
    except (KeyError, TypeError, ValueError, OSError, ZeroDivisionError, wave.Error, EOFError) as exc:
        print(f'Storyboard: {exc}', file=sys.stderr)
        return 1
    print(f'{len(data["shots"])} shots; {data["total_frames"]} frames validated')
    return 0


if __name__ == '__main__':
    sys.exit(main())
