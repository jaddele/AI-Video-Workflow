"""Exercise real CLI diagnostics and filesystem publication boundaries."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
ROOT = ENGINE.parent
sys.path.insert(0, str(ENGINE))
import artifacts


class CliIntegrationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.config = self.root / 'config.json'
        self.command = [sys.executable, '-B', str(ENGINE / 'timeline_engine.py'), '--config', str(self.config)]

    def run_config(self, raw):
        self.config.write_text(raw, encoding='utf-8')
        return subprocess.run(self.command, capture_output=True, text=True, timeout=30)

    def test_reports_malformed_json_missing_fields_and_invalid_version(self):
        for raw, message in (
            ('{"clip":', 'Expecting value'),
            ('{"schemaVersion":2}', 'Missing required config fields: clip, lockId, output, source'),
            ('{"schemaVersion":3}', 'Unsupported schemaVersion: 3'),
            ('{"schemaVersion":true}', 'schemaVersion'),
        ):
            with self.subTest(raw=raw):
                result = self.run_config(raw)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn(message, result.stderr)
                self.assertNotIn('Traceback', result.stderr)
                self.assertEqual(list(self.root.iterdir()), [self.config])

    def test_rejects_mixed_sample_and_millisecond_bounds_without_publication(self):
        wav = self.root / 'source.wav'
        srt = self.root / 'source.srt'
        wav.write_bytes(b'not decoded: configuration must fail first')
        srt.write_bytes(b'not parsed: configuration must fail first')
        cfg = {
            'schemaVersion': 2, 'lockId': 'L-synthetic',
            'source': {'audio': wav.name, 'srt': srt.name,
                       'audioSha256': hashlib.sha256(wav.read_bytes()).hexdigest(),
                       'srtSha256': hashlib.sha256(srt.read_bytes()).hexdigest()},
            'clip': {'sampleRate': 48000, 'startSample': 0, 'endMs': 1000},
            'output': {'candidateDir': 'candidate'},
        }
        result = self.run_config(json.dumps(cfg))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('do not mix', result.stderr)
        self.assertEqual(set(self.root.iterdir()), {self.config, wav, srt})

    def test_v1_example_check_is_byte_preserving_and_rejects_stale_output(self):
        out = self.root / 'example'
        generator = ROOT / 'examples/synthetic-timeline/generate.py'
        subprocess.run([sys.executable, '-B', str(generator), '--output', str(out)],
                       cwd=self.root, capture_output=True, check=True, timeout=60)
        check = [sys.executable, '-B', str(ENGINE / 'timeline_engine.py'),
                 '--config', str(out / 'config.json'), '--check']
        prior = {p.name: p.read_bytes() for p in out.iterdir()}
        self.assertTrue({'clip.wav', 'clip.srt', 'captions.js', 'lock.md'} <= prior.keys())
        subprocess.run(check, cwd=self.root, capture_output=True, check=True, timeout=60)
        self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, prior)
        changed = out / 'captions.js'
        changed.write_bytes(prior[changed.name] + b'// stale\n')
        expected = dict(prior, **{changed.name: changed.read_bytes()})
        result = subprocess.run(check, cwd=self.root, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('Output missing or differs', result.stderr)
        self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, expected)


class PublicationTests(unittest.TestCase):
    def test_stale_lock_blocks_legacy_publication_without_removing_owner_lock(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            generated, target = root / 'new.wav', root / 'clip.wav'
            generated.write_bytes(b'expected payload')
            lock = root / '.clip.wav.timeline-lock'
            lock.write_bytes(b'prior build')
            with self.assertRaisesRegex(ValueError, 'locked by another build or an interrupted build'):
                artifacts.publish_legacy([generated], [target], False)
            self.assertEqual(lock.read_bytes(), b'prior build')
            self.assertEqual(set(root.iterdir()), {generated, lock})

    def test_two_processes_publish_one_complete_shots_file_without_overwrite(self):
        worker = (
            'import sys\n'
            'from pathlib import Path\n'
            'sys.path.insert(0, sys.argv[1])\n'
            'from storyboard import write_shots\n'
            'import json\n'
            'if not sys.stdin.readline(): raise SystemExit(3)\n'
            'try:\n'
            '    write_shots(Path(sys.argv[2]), json.loads(sys.argv[3]))\n'
            'except ValueError as exc:\n'
            '    print(exc, file=sys.stderr)\n'
            '    raise SystemExit(1)\n'
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / 'shots.json'
            choices = [{'worker': 'first', 'frames': list(range(1000))},
                       {'worker': 'second', 'frames': list(range(1000, 2000))}]
            workers = []
            results = []
            try:
                for data in choices:
                    workers.append(subprocess.Popen(
                        [sys.executable, '-B', '-c', worker, str(ENGINE), str(target), json.dumps(data)],
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE))
                for proc in workers:
                    proc.stdin.write(b'go\n')
                    proc.stdin.flush()
                for proc in workers:
                    _, stderr = proc.communicate(timeout=30)
                    results.append((proc.returncode, stderr))
            finally:
                for proc in workers:
                    if proc.poll() is None:
                        proc.kill()
                        proc.communicate()
            self.assertEqual(sorted(code for code, _ in results), [0, 1], results)
            winner = next(i for i, (code, _) in enumerate(results) if code == 0)
            self.assertIn(b'shots.json already exists', results[1 - winner][1])
            self.assertEqual(json.loads(target.read_text(encoding='utf-8')), choices[winner])
            self.assertEqual(list(root.iterdir()), [target])


