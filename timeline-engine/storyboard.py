"""Validate the main Markdown storyboard table and optionally export shots.json."""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import ceil
from pathlib import Path

from artifacts import verify_artifacts
from timeline_engine import integer


COLUMNS = ('shot_id', 'start_ms', 'end_ms', 'cue_ids')
LOCK_FIELD = r'^[ \t]*-[ \t]+(?:`?lock_id`?(?![\w-])|人声与字幕锁定编号|时间轴锁定)'
LOCK_NOTE = r'[ \t]*(?:（见[ \t]+`voice/timeline-lock\.md`）|\(见[ \t]+`voice/timeline-lock\.md`\))'
LOCK_DECLARATION = re.compile(
    r'^[ \t]*-[ \t]+(?:lock_id|`lock_id`|时间轴锁定|人声与字幕锁定编号(?:[ \t]+`lock_id`)?'
    rf'(?:{LOCK_NOTE})?)[ \t]*[:：][ \t]*(?P<value>.+?)'
    rf'(?:{LOCK_NOTE})?[ \t]*$'
)


def storyboard_lock_id(text):
    declarations = [line for line in text.splitlines() if re.match(LOCK_FIELD, line)]
    if not declarations:
        raise ValueError('Storyboard lock_id declaration is missing')
    if len(declarations) != 1:
        raise ValueError('Storyboard has duplicate lock_id declarations; expected exactly one')
    match = LOCK_DECLARATION.fullmatch(declarations[0])
    value = match['value'].strip() if match else ''
    if value.startswith('`') and value.endswith('`'):
        value = value[1:-1].strip()
    if not value or '`' in value:
        raise ValueError('Storyboard lock_id declaration is malformed; supply a nonempty value after the colon')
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
    for line in lines[header+2:]:
        row = cells(line)
        if not row:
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


def compile_shots(board, candidate, lock_id, fps):
    fps = Fraction(fps)
    if fps <= 0:
        raise ValueError('fps must be positive')
    directory = candidate / 'artifacts'
    manifest = verify_artifacts(directory)
    timeline = directory / 'timeline.json'
    content = timeline.read_bytes()
    if hashlib.sha256(content).hexdigest() != manifest['files']['timeline.json']['sha256']:
        raise ValueError('Timeline changed while reading candidate')
    data = json.loads(content)
    if data['schemaVersion'] != 2:
        raise ValueError('Expected a version 2 candidate')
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
        expected = {cue['sourceCueId'] for cue in cues[first:last]}
        if expected != set(references):
            raise ValueError(f'{shot_id}: cue_ids do not match intersecting source cues; '
                             f'missing={sorted(expected-set(references))}, '
                             f'non-intersecting={sorted(set(references)-expected)}')
        shots.append({'shot_id': shot_id, 'start_ms': start, 'end_ms': end, 'cue_ids': references,
                      'start_frame': start_frame, 'end_frame': end_frame})
        previous = end
    if previous != duration_ms:
        raise ValueError(f'Storyboard ends at {previous} ms; uncovered tail to {duration_ms} ms')
    return {'schemaVersion': 1, 'lock_id': lock_id, 'source_hashes': data['sourceHashes'],
            'sample_rate': clip['sampleRate'], 'sample_count': clip['sampleCount'],
            'fps': {'numerator': fps.numerator, 'denominator': fps.denominator},
            'duration_ms': duration_ms, 'total_frames': total_frames, 'shots': shots}


def write_shots(destination, data, force=False):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.shots-', dir=destination.parent) as tmp:
        staged = Path(tmp) / 'shots.json'
        staged.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        if force:
            os.replace(staged, destination)
        else:
            os.link(staged, destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--storyboard', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True, help='Full-length version 2 candidate directory')
    parser.add_argument('--lock-id', required=True, help='Approved lock identifier')
    parser.add_argument('--fps', required=True, help='Approved integer or rational frame rate, e.g. 30 or 30000/1001')
    parser.add_argument('--output', type=Path, help='Optional derived shots.json; omit for read-only validation')
    parser.add_argument('--force', action='store_true', help='Replace an existing derived shots.json')
    args = parser.parse_args()
    try:
        if args.force and args.output is None:
            raise ValueError('--force requires --output')
        if not re.fullmatch(r'[0-9]+(?:/[0-9]+)?', args.fps) or (fps := Fraction(args.fps)) <= 0:
            raise ValueError('fps must be a positive integer or ratio')
        data = compile_shots(args.storyboard, args.candidate, args.lock_id, fps)
        if args.output is not None:
            destination = args.output.resolve()
            if (destination.suffix != '.json' or destination == args.storyboard.resolve()
                    or destination.is_relative_to(args.candidate.resolve())):
                raise ValueError('Output must be a separate JSON file outside the candidate')
            write_shots(destination, data, force=args.force)
    except (KeyError, TypeError, ValueError, OSError, ZeroDivisionError) as exc:
        print(f'Storyboard: {exc}', file=sys.stderr)
        return 1
    print(f'{len(data["shots"])} shots; {data["total_frames"]} frames validated')
    return 0


if __name__ == '__main__':
    sys.exit(main())
