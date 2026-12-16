import hashlib
import json
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import timeline_engine as engine


class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.audio = self.root / 'source.wav'
        with wave.open(str(self.audio), 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(1000)
            w.writeframes(b''.join(struct.pack('<h', i) for i in range(3000)))
        self.srt = self.root / 'source.srt'
        self.write_srt('17\n00:00:00,500 --> 00:00:01,000\nFirst\n\n43\n00:00:01,200 --> 00:00:01,800\nSecond\n')
        self.cfg = {'lockId': 'test', 'source': {'audio': 'source.wav', 'srt': 'source.srt',
                    'audioSha256': engine.digest(self.audio), 'srtSha256': engine.digest(self.srt)},
                    'clip': {'startMs': 500, 'endMs': 2000, 'sampleRate': 1000},
                    'output': {'wav': 'out/audio.wav', 'srt': 'out/captions.srt',
                               'javascript': 'out/captions.js', 'report': 'out/lock.md'},
                    'markersMs': [{'name': 'opening', 'timeMs': 0}, {'name': 'end', 'timeMs': 1400}]}
        self.config = self.root / 'config.json'

    def write_srt(self, value):
        self.srt.write_text(value, encoding='utf-8')

    def run_build(self, check=False, force=False):
        self.config.write_text(json.dumps(self.cfg), encoding='utf-8')
        return engine.build(self.config, check, force)

    def refresh_srt(self):
        self.cfg['source']['srtSha256'] = engine.digest(self.srt)

    def test_audio_subtitles_and_nonsequential_numbers(self):
        self.assertEqual(self.run_build(), 2)
        with wave.open(str(self.root / 'out/audio.wav'), 'rb') as w:
            self.assertEqual(w.getnframes(), 1500)
            samples = struct.unpack('<1500h', w.readframes(1500))
            self.assertEqual(samples, tuple(range(500, 2000)))
        text = (self.root / 'out/captions.srt').read_text(encoding='utf-8')
        self.assertEqual(text, '1\n00:00:00,000 --> 00:00:00,500\nFirst\n\n2\n00:00:00,700 --> 00:00:01,300\nSecond\n')
        js = (self.root / 'out/captions.js').read_text(encoding='utf-8')
        self.assertIn('"sourceId": 17', js)
        self.assertIn('"sourceId": 43', js)

    def test_different_range(self):
        self.cfg['clip'].update(startMs=1000, endMs=2000)
        self.cfg['markersMs'] = []
        self.assertEqual(self.run_build(), 1)
        self.assertIn('00:00:00,200 --> 00:00:00,800', (self.root / 'out/captions.srt').read_text())

    def test_hash_mismatch(self):
        self.cfg['source']['audioSha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'): self.run_build()

    def test_invalid_timestamp(self):
        self.write_srt('1\n00:00:60,000 --> 00:01:01,000\nInvalid\n'); self.refresh_srt()
        with self.assertRaisesRegex(ValueError, 'timestamp'): self.run_build()

    def test_overlap(self):
        self.write_srt('1\n00:00:00,500 --> 00:00:01,300\na\n\n2\n00:00:01,200 --> 00:00:01,800\nb\n'); self.refresh_srt()
        with self.assertRaisesRegex(ValueError, 'overlapping'): self.run_build()

    def test_both_boundary_crossings(self):
        for start, end in [(600, 2000), (500, 1500)]:
            with self.subTest(start=start, end=end):
                self.cfg['clip'].update(startMs=start, endMs=end); self.cfg['markersMs'] = []
                with self.assertRaisesRegex(ValueError, 'crosses clip boundary'): self.run_build()

    def test_rate_mismatch(self):
        self.cfg['clip']['sampleRate'] = 2000
        with self.assertRaisesRegex(ValueError, 'sample rate'): self.run_build()

    def test_check_non_destructive_success_and_failure(self):
        self.run_build()
        files = [p for p in self.root.rglob('*') if p.is_file()]
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in files}
        # Invoke CLI directly so even the config file is not rewritten by the test helper.
        command = [sys.executable, str(ROOT / 'timeline_engine.py'), '--config', str(self.config), '--check']
        subprocess.run(command, check=True, capture_output=True)
        self.assertEqual(before, {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in files})
        target = self.root / 'out/captions.srt'; target.write_text('changed')
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in files}
        self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
        self.assertEqual(before, {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in files})

    def test_repeat_identical(self):
        self.run_build()
        before = {p.name: p.read_bytes() for p in (self.root / 'out').iterdir()}
        self.run_build(force=True)
        self.assertEqual(before, {p.name: p.read_bytes() for p in (self.root / 'out').iterdir()})

    def test_refuses_overwrite_and_force_replaces(self):
        self.run_build()
        target = self.root / 'out/captions.srt'
        target.write_text('changed', encoding='utf-8')
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in (self.root / 'out').iterdir()}
        command = [sys.executable, str(ROOT / 'timeline_engine.py'), '--config', str(self.config)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('--force', result.stderr)
        self.assertEqual(before, {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in (self.root / 'out').iterdir()})
        subprocess.run(command + ['--force'], check=True, capture_output=True)
        self.assertIn('First', target.read_text(encoding='utf-8'))
        subprocess.run(command + ['--check'], check=True, capture_output=True)
        self.assertNotEqual(subprocess.run(command + ['--check', '--force'], capture_output=True).returncode, 0)

    def test_one_existing_later_output_prevents_all_writes(self):
        existing = self.root / 'out/lock.md'
        existing.parent.mkdir()
        existing.write_text('preserve', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Output already exists'):
            self.run_build()
        self.assertEqual(existing.read_text(encoding='utf-8'), 'preserve')
        self.assertEqual(list(existing.parent.iterdir()), [existing])

    def test_relative_config_and_paths_from_different_working_directories(self):
        self.config.write_text(json.dumps(self.cfg), encoding='utf-8')
        command = [sys.executable, str(ROOT / 'timeline_engine.py'), '--config']
        subprocess.run(command + ['config.json'], cwd=self.root, check=True, capture_output=True)
        # --config itself is relative to cwd; paths inside it remain relative to its directory.
        nested = self.root / 'elsewhere'
        nested.mkdir()
        subprocess.run(command + ['../config.json', '--check'], cwd=nested, check=True, capture_output=True)
        subprocess.run(command + [str(self.config), '--check'], cwd=ROOT, check=True, capture_output=True)

    def test_invalid_markers_and_output_collision(self):
        self.cfg['markersMs'] = {'a': 0}
        with self.assertRaisesRegex(ValueError, 'array'): self.run_build()
        self.cfg['markersMs'] = []
        self.cfg['output']['wav'] = 'source.wav'
        with self.assertRaisesRegex(ValueError, 'distinct'): self.run_build()

    def test_clip_past_audio_end(self):
        self.cfg['clip']['endMs'] = 4000
        with self.assertRaisesRegex(ValueError, 'too short'): self.run_build()


if __name__ == '__main__': unittest.main()
