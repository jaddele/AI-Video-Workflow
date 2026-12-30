"""Run CI suites separately and fail before timeline tests when media tools are missing."""
import argparse
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEST_GROUPS = {
    'ReverseAnalysisContractTests': 'documentation',
    'ReverseAnalysisEnglishContractTests': 'documentation',
    'DocumentationLocalizationTests': 'documentation',
    'RoleTests': 'documentation',
    'SchemaContractTests': 'schema contract',
    'TimelineTests': 'integration',
    'CliIntegrationTests': 'integration',
    'PublicationTests': 'integration',
    'ReliabilityTests': 'integration',
    'SnapshotTests': 'integration',
    'StableInputTests': 'integration',
    'PhaseF321Tests': 'integration',
    'ApprovalTests': 'integration',
}


def test_cases(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from test_cases(item)
        else:
            yield item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('suite', choices=('timeline', 'workflow'))
    args = parser.parse_args()
    if args.suite == 'timeline':
        missing = [tool for tool in ('ffmpeg', 'ffprobe') if shutil.which(tool) is None]
        if missing:
            print('Timeline preflight: install FFmpeg and put these commands on PATH: '
                  + ', '.join(missing), file=sys.stderr)
            return 2
        try:
            for tool in ('ffmpeg', 'ffprobe'):
                result = subprocess.run([tool, '-version'], check=True, capture_output=True, text=True, timeout=15)
                print(result.stdout.splitlines()[0], flush=True)
        except (subprocess.SubprocessError, OSError, IndexError) as exc:
            print(f'Timeline preflight: cannot verify FFmpeg tools: {exc}', file=sys.stderr)
            return 2
    directory = 'timeline-engine/tests' if args.suite == 'timeline' else 'tests'
    discovered = unittest.defaultTestLoader.discover(str(ROOT / directory), pattern='test_*.py')
    groups = {label: [] for label in ('behavioral', 'integration', 'schema contract', 'documentation')}
    for test in test_cases(discovered):
        groups[TEST_GROUPS.get(type(test).__name__, 'behavioral')].append(test)
    total = sum(map(len, groups.values()))
    counts = ', '.join(f'{len(items)} {label}' for label, items in groups.items())
    print(f'{args.suite}: {total} discovered ({counts})', flush=True)
    if total == 0:
        return 2
    passed = True
    for label, items in groups.items():
        if items:
            print(f'{args.suite} / {label}', flush=True)
            result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(items))
            passed = result.wasSuccessful() and passed
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())
