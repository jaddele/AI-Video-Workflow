"""Check a single-track working SRT and optionally verify its editorial cue map."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from artifacts import digest
from timeline_engine import source_cues


def check_subtitles(working, original=None, mapping=None):
    if (original is None) != (mapping is None):
        raise ValueError('--original and --map must be supplied together')
    working_hash = digest(working)
    working_rows = source_cues(working)
    if original is not None:
        if original.samefile(working):
            raise ValueError('Original and normalized working SRT must be separate files')
        original_hash = digest(original)
        originals = source_cues(original, allow_overlap=True)
        mapping_bytes = mapping.read_bytes()
        mapping_hash = hashlib.sha256(mapping_bytes).hexdigest()
        manifest = json.loads(mapping_bytes.decode('utf-8-sig'))
        if (not isinstance(manifest, dict)
                or set(manifest) != {'schema_version', 'original_sha256', 'working_sha256', 'cues'}
                or type(manifest['schema_version']) is not int or manifest['schema_version'] != 1
                or not isinstance(manifest['cues'], list)):
            raise ValueError('Invalid version 1 SRT mapping')
        if (manifest['original_sha256'] != original_hash or manifest['working_sha256'] != working_hash):
            raise ValueError('Original or working SRT hash differs from cue map')
        original_times = {row['sourceId']: (row['sourceStartMs'], row['sourceEndMs']) for row in originals}
        working_times = {row['sourceId']: (row['sourceStartMs'], row['sourceEndMs']) for row in working_rows}
        original_ids, working_ids = original_times.keys(), working_times.keys()
        order = {row['sourceId']: index for index, row in enumerate(working_rows)}
        covered_original, covered_working = set(), set()
        for row in manifest['cues']:
            required = {'original_id', 'working_ids', 'reason'}
            if not isinstance(row, dict) or not required <= row.keys() or row.keys() - required - {'timing_evidence'}:
                raise ValueError('Each cue mapping requires original_id, working_ids and reason')
            origin, targets, reason = row['original_id'], row['working_ids'], row['reason']
            if type(origin) is not int or origin not in original_ids or origin in covered_original:
                raise ValueError('Cue map refers to an unknown or duplicate original ID')
            if (not isinstance(targets, list) or any(type(i) is not int or i not in working_ids for i in targets)
                    or len(set(targets)) != len(targets) or sorted(targets, key=order.__getitem__) != targets):
                raise ValueError('Mapped working IDs must be valid, unique and ordered by cue time')
            if not isinstance(reason, str) or not reason.strip():
                raise ValueError('Each cue map entry needs an editorial reason, including removals')
            timing_evidence = row.get('timing_evidence', '')
            if 'timing_evidence' in row and (not isinstance(timing_evidence, str) or not timing_evidence.strip()):
                raise ValueError('timing_evidence must be a nonempty reviewed reference')
            start, end = original_times[origin]
            if not timing_evidence:
                for target in targets:
                    other_start, other_end = working_times[target]
                    if not (start < other_end and other_start < end):
                        raise ValueError(f'Original cue {origin} and mapped working cue {target} do not overlap; '
                                         'document the intentional timing change in timing_evidence')
            covered_original.add(origin)
            covered_working.update(targets)
        if covered_original != original_ids or covered_working != working_ids:
            raise ValueError('Cue map must cover all original and working IDs')
        if digest(original) != original_hash or digest(mapping) != mapping_hash:
            raise ValueError('Original SRT or cue map changed during preflight')
    if digest(working) != working_hash:
        raise ValueError('Working SRT changed during preflight')
    return len(working_rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--working', required=True, type=Path)
    parser.add_argument('--original', type=Path)
    parser.add_argument('--map', dest='mapping', type=Path)
    args = parser.parse_args()
    try:
        count = check_subtitles(args.working, args.original, args.mapping)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f'SRT preflight: {exc}', file=sys.stderr)
        return 1
    print(f'{count} working cues verified. Editorial intent requires human review.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
