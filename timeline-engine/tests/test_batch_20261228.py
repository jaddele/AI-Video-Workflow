"""Exercise real CLI diagnostics and filesystem publication boundaries."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
ROOT = ENGINE.parent
sys.path.insert(0, str(ENGINE))
import artifacts
from storyboard import load_production_shots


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


    def test_synthetic_approval_requires_v2(self):
        out = self.root / 'example'
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'examples/synthetic-timeline/generate.py'),
                                 '--with-approval', '--output', str(out)],
                                cwd=self.root, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn('--with-approval requires --v2', result.stderr)
        self.assertFalse(out.exists())

    def test_v2_example_approval_cli_export_is_consumable(self):
        out = self.root / 'approved'
        command = [sys.executable, '-B', str(ROOT / 'examples/synthetic-timeline/generate.py'), '--v2']
        result = subprocess.run(command + ['--with-approval', '--output', str(out)],
                                cwd=self.root, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        approval = out / 'approval.json'
        audio = out / 'synthetic.wav'
        srt = out / 'synthetic.srt'
        candidate = out / 'candidate-v01'
        lock_id = 'synthetic-example'
        fps = Fraction(30)
        sha = artifacts.digest(approval)
        self.assertIn(f'Timeline Lock consistency verified: {sha}', result.stdout)
        self.assertEqual(result.stdout.count('2 shots; 90 frames validated'), 2)

        schema = json.loads((ROOT / 'resources/timeline-lock-approval.schema.json').read_bytes())
        record = json.loads(approval.read_bytes())
        self.assertEqual(set(record), set(schema['required']) | {'pcm_bit_depth'})
        self.assertIn(record['pcm_bit_depth'], schema['properties']['pcm_bit_depth']['enum'])
        self.assertEqual(record, {
            'schema_version': 1, 'lock_id': lock_id,
            'source_audio_sha256': artifacts.digest(audio), 'source_srt_sha256': artifacts.digest(srt),
            'sample_rate': 48000, 'sample_count': 144000, 'channels': 1, 'pcm_bit_depth': 16,
            'duration': {'numerator': 3, 'denominator': 1}, 'fps': {'numerator': 30, 'denominator': 1},
            'approver': 'Synthetic example only — not a real approver',
            'approved_at': '2000-01-01T00:00:00Z',
            'approval_evidence': 'Synthetic fixture for mechanical validation only; not evidence of human authorization',
        })
        shots = out / 'shots.json'
        data = load_production_shots(shots, out / 'storyboard.md', candidate, lock_id, fps,
                                     approval=approval, audio=audio, srt=srt)
        self.assertEqual(data, json.loads(shots.read_bytes()))
        self.assertEqual(data['schemaVersion'], 2)
        self.assertEqual(data['approval_sha256'], sha)
        self.assertEqual(data['total_frames'], 90)
        self.assertIn('Synthetic consumer S01: [0, 38) cues=C0011', result.stdout)
        self.assertIn('Synthetic consumer S02: [38, 90) cues=C0024', result.stdout)
        self.assertIn('SYNTHETIC_TESTED: loader consumed 2 shots; 90/90 frames; no rendering', result.stdout)
        self.assertEqual([(shot['start_frame'], shot['end_frame']) for shot in data['shots']],
                         [(0, 38), (38, 90)])
        self.assertEqual([shot['cue_ids'] for shot in data['shots']], [['C0011'], ['C0024']])
        # Compare this fixture to every applicable constraint in the existing approval Schema.
        for key, value in record.items():
            prop = schema['properties'][key]
            with self.subTest(schema_field=key):
                if prop.get('type') == 'integer':
                    self.assertIs(type(value), int)
                    if 'minimum' in prop:
                        self.assertGreaterEqual(value, prop['minimum'])
                elif prop.get('type') == 'string':
                    self.assertIsInstance(value, str)
                    self.assertGreaterEqual(len(value), prop.get('minLength', 0))
                    if 'pattern' in prop:
                        self.assertRegex(value, prop['pattern'])
                elif '$ref' in prop:
                    ratio = schema['$defs']['ratio']
                    self.assertEqual(set(value), set(ratio['required']))
                    for part, number in value.items():
                        self.assertIs(type(number), int)
                        self.assertGreaterEqual(number, ratio['properties'][part]['minimum'])
                elif 'const' in prop:
                    self.assertIs(type(value), type(prop['const']))
                    self.assertEqual(value, prop['const'])
                else:
                    self.fail(f'Unhandled approval fixture constraint: {key}')
                if 'const' in prop:
                    self.assertEqual(value, prop['const'])
                if 'enum' in prop:
                    self.assertIn(value, prop['enum'])
        from datetime import datetime
        self.assertIsNotNone(datetime.fromisoformat(record['approved_at'].replace('Z', '+00:00')).tzinfo)
        before = {str(path.relative_to(out)): path.read_bytes() for path in out.rglob('*') if path.is_file()}
        repeated = subprocess.run(command + ['--with-approval', '--output', str(out)],
                                  cwd=self.root, capture_output=True, timeout=30)
        self.assertNotEqual(repeated.returncode, 0)
        self.assertEqual({str(path.relative_to(out)): path.read_bytes()
                          for path in out.rglob('*') if path.is_file()}, before)


        ordinary = self.root / 'ordinary'
        subprocess.run(command + ['--output', str(ordinary)], cwd=self.root,
                       capture_output=True, check=True, timeout=60)
        self.assertFalse((ordinary / 'approval.json').exists())
        ordinary_shots = json.loads((ordinary / 'shots.json').read_bytes())
        self.assertIsNone(ordinary_shots['approval_sha256'])
        self.assertEqual(ordinary_shots['shots'], data['shots'])
        with self.assertRaisesRegex(ValueError, 'non-null v2 approval_sha256'):
            load_production_shots(ordinary / 'shots.json', ordinary / 'storyboard.md',
                                  ordinary / 'candidate-v01', lock_id, fps,
                                  approval=approval, audio=ordinary / 'synthetic.wav',
                                  srt=ordinary / 'synthetic.srt')
        # Exercise rejection through the actual approval-requiring CLI and loader.
        original_approval = approval.read_bytes()
        check = [sys.executable, '-B', str(ENGINE / 'storyboard.py'),
                 '--storyboard', str(out / 'storyboard.md'), '--candidate', str(candidate),
                 '--lock-id', lock_id, '--fps', str(fps), '--require-approval',
                 '--approval', str(approval), '--audio', str(audio), '--srt', str(srt),
                 '--check-output', str(shots)]
        protected_shots = shots.read_bytes()
        for field, value, message in [('lock_id', 'wrong-lock', 'Candidate lockId'),
                                      ('source_audio_sha256', '0' * 64, 'SHA-256 mismatch')]:
            with self.subTest(invalid_approval=field):
                changed = dict(record, **{field: value})
                approval.write_text(json.dumps(changed), encoding='utf-8')
                rejected = subprocess.run(check, capture_output=True, text=True, timeout=30)
                self.assertNotEqual(rejected.returncode, 0)
                self.assertIn(message, rejected.stderr)
                with self.assertRaisesRegex(ValueError, message):
                    load_production_shots(shots, out / 'storyboard.md', candidate, lock_id, fps,
                                          approval=approval, audio=audio, srt=srt)
                self.assertEqual(shots.read_bytes(), protected_shots)
        approval.write_bytes(original_approval)
        original_srt = srt.read_bytes()
        srt.write_bytes(original_srt + b'\n')
        rejected = subprocess.run(check, capture_output=True, text=True, timeout=30)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn('SHA-256 mismatch', rejected.stderr)
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
            load_production_shots(shots, out / 'storyboard.md', candidate, lock_id, fps,
                                  approval=approval, audio=audio, srt=srt)
        self.assertEqual(shots.read_bytes(), protected_shots)
        srt.write_bytes(original_srt)
        self.assertEqual(load_production_shots(shots, out / 'storyboard.md', candidate, lock_id, fps,
                                              approval=approval, audio=audio, srt=srt), data)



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


