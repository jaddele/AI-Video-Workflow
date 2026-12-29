import json
import os
import subprocess
import sys
import tempfile
import unittest
import wave
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import artifacts
import storyboard
import timeline_engine as engine


class ReliabilityTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.audio = self.root / 'source.wav'
        self.srt = self.root / 'source.srt'
        self.config = self.root / 'config.json'
        self.board = self.root / 'storyboard.md'
        self.wav(44100, 88201)
        self.srt.write_text(
            '17\n00:00:00,100 --> 00:00:00,700\nFirst\n\n43\n00:00:01,100 --> 00:00:01,600\nSecond\n',
            encoding='utf-8')
        self.cfg = {
            'schemaVersion': 2, 'lockId': 'L01', 'source': {'audio': self.audio.name, 'srt': self.srt.name},
            'clip': {'sampleRate': 44100}, 'output': {'candidateDir': 'v1'},
        }

    def wav(self, rate, samples):
        with wave.open(str(self.audio), 'wb') as output:
            output.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
            output.writeframes(bytes(2 * samples))

    def write_config(self):
        self.cfg['source'].update(audioSha256=engine.digest(self.audio), srtSha256=engine.digest(self.srt))
        self.config.write_text(json.dumps(self.cfg), encoding='utf-8')

    def build(self, **kwargs):
        self.write_config()
        return engine.build(self.config, **kwargs)

    def candidate(self):
        return self.root / self.cfg['output']['candidateDir']

    def scene(self):
        return json.loads((self.candidate() / 'artifacts/timeline.json').read_text(encoding='utf-8'))

    def set_board(self, rows, lock_id='L01'):
        self.board.write_text(
            f'# Mock\n\n- 人声与字幕锁定编号 `lock_id`（见 `voice/timeline-lock.md`）：{lock_id}\n\n'
            '| shot_id | start_ms | end_ms | cue_ids | note |\n|---|---:|---:|---|---|\n'
            + ''.join(f'| {shot} | {start} | {end} | {cues} | draft |\n' for shot, start, end, cues in rows),
            encoding='utf-8')

    def compile(self, fps=Fraction(30)):
        return storyboard.compile_shots(self.board, self.candidate(), 'L01', fps)

    def test_unknown_config_keys_are_rejected_before_media_or_output(self):
        cases = (
            (self.cfg['clip'], 'endSamples', 44100, r'clip\.endSamples'),
            (self.cfg, 'markers_ms', [], r'config\.markers_ms'),
            (self.cfg['clip'], 'subtitleBoundry', 'clip', r'clip\.subtitleBoundry'),
            (self.cfg['source'], 'audioSHA256', 'unused', r'source\.audioSHA256'),
        )
        for target, key, value, message in cases:
            with self.subTest(key=key):
                target[key] = value
                try:
                    with patch.object(engine.subprocess, 'run') as media:
                        with self.assertRaisesRegex(ValueError, message):
                            self.build()
                        media.assert_not_called()
                    self.assertFalse(self.candidate().exists())
                finally:
                    del target[key]

    def test_version_one_rejects_version_two_only_clip_keys(self):
        self.cfg['schemaVersion'] = 1
        self.cfg['clip'].update(startMs=0, endMs=2000, subtitleBoundary='clip')
        with self.assertRaisesRegex(ValueError, r'clip\.subtitleBoundary'):
            self.build()

    def test_stable_source_id_and_local_order_across_segments(self):
        self.cfg['clip'].update(startMs=0, endMs=1800)
        self.assertEqual(self.build(), 2)
        whole = self.scene()['cues'][1]
        self.cfg['clip'].update(startMs=1000, endMs=1800)
        self.cfg['output']['candidateDir'] = 'v2'
        self.assertEqual(self.build(), 1)
        part, = self.scene()['cues']
        self.assertEqual((whole['sourceCueId'], part['sourceCueId']), ('C0043', 'C0043'))
        self.assertEqual((whole['cueId'], part['cueId']), ('C0002', 'C0001'))
        self.assertEqual((whole['localIndex'], part['localIndex']), (2, 1))
        self.assertEqual((part['sourceStartMs'], part['startMs']), (1100, 100))

    def test_exact_eof_and_ms_rounding_at_both_sample_rates(self):
        self.srt.write_text('', encoding='utf-8')
        for rate, expected in ((44100, 45), (48000, 48)):
            with self.subTest(rate=rate):
                self.wav(rate, rate + 1)
                self.cfg['clip'] = {'sampleRate': rate, 'startMs': 1}
                self.cfg['output']['candidateDir'] = str(rate)
                self.assertEqual(self.build(), 0)
                clip = self.scene()['clip']
                self.assertEqual((clip['startSample'], clip['endSample']), (expected, rate+1))
                with wave.open(str(self.candidate() / 'artifacts/audio.wav'), 'rb') as actual:
                    self.assertEqual(actual.getnframes(), rate+1-expected)
                self.assertEqual(self.build(check=True), 0)

    def test_adjacent_ms_bounds_partition_44100_sample_stream(self):
        self.srt.write_text('', encoding='utf-8')
        self.cfg['clip'].update(startMs=0, endMs=1)
        self.build()
        left = self.scene()['clip']
        self.cfg['output']['candidateDir'] = 'adjacent'
        self.cfg['clip'].update(startMs=1, endMs=2)
        self.build()
        right = self.scene()['clip']
        self.assertEqual((left['endSample'], right['startSample'], right['endSample']), (45, 45, 89))

    def test_explicit_samples_and_sub_millisecond_projection(self):
        self.cfg['clip'].update(startSample=4409, endSample=4411, subtitleBoundary='clip')
        self.build()
        scene = self.scene()
        self.assertEqual(scene['clip']['sampleCount'], 2)
        cue, = scene['cues']
        self.assertEqual((cue['startMs'], cue['endMs']), (1, 1))
        self.assertEqual((self.candidate() / 'artifacts/captions.srt').read_bytes(), b'')
        self.assertEqual(cue['sourceCueId'], 'C0017')

    def test_clip_policy_for_both_edges_preserves_inputs(self):
        self.cfg['clip'].update(startMs=500, endMs=1300)
        with self.assertRaisesRegex(ValueError, 'crosses clip boundary'):
            self.build()
        self.cfg['clip']['subtitleBoundary'] = 'clip'
        before = [p.read_bytes() for p in (self.audio, self.srt)]
        self.assertEqual(self.build(), 2)
        cues = self.scene()['cues']
        self.assertEqual([(c['sourceCueId'], c['startMs'], c['endMs'], c['clipped']) for c in cues],
                         [('C0017', 0, 200, True), ('C0043', 600, 800, True)])
        self.assertEqual(before, [p.read_bytes() for p in (self.audio, self.srt)])

    def test_silent_interval_with_no_cue_even_under_strict_boundary_policy(self):
        self.cfg['clip'].update(startMs=1600, endMs=2000)
        self.assertEqual(self.build(), 0)
        self.assertEqual(self.scene()['cues'], [])
        self.assertEqual((self.candidate() / 'artifacts/captions.srt').read_bytes(), b'')
        with wave.open(str(self.candidate() / 'artifacts/audio.wav'), 'rb') as audio:
            self.assertEqual(audio.readframes(audio.getnframes()), bytes(2 * 17640))

    def test_overlapping_source_cues_are_explicitly_unsupported(self):
        self.srt.write_text('17\n00:00:00,100 --> 00:00:00,700\na\n\n'
                            '43\n00:00:00,600 --> 00:00:01,100\nb\n', encoding='utf-8')
        self.cfg['clip']['subtitleBoundary'] = 'clip'
        with self.assertRaisesRegex(ValueError, 'overlapping SRT cue 43.*previous cue 17'):
            self.build()

    def test_prepublication_write_failure_and_rename_interrupt_are_retryable(self):
        self.build()
        previous = artifacts.verify_artifacts(self.candidate() / 'artifacts')
        old = self.candidate()
        self.cfg['output']['candidateDir'] = 'retry'

        def partial(stage):
            (stage / 'manifest.json').write_text('partial', encoding='utf-8')
            raise OSError('injected partial write')

        with patch.object(engine, 'write_manifest', side_effect=partial):
            with self.assertRaisesRegex(OSError, 'injected partial'):
                self.build()
        self.assertFalse(self.candidate().exists())
        with patch.object(Path, 'rename', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.build()
        self.assertFalse(self.candidate().exists())
        self.assertEqual(artifacts.verify_artifacts(old / 'artifacts'), previous)
        self.build()
        self.assertEqual(artifacts.verify_artifacts(self.candidate() / 'artifacts'), previous)

    def test_actual_process_exit_leaves_detectable_incomplete_version(self):
        self.write_config()
        code = ('import os, sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); '
                'import timeline_engine as engine; Path.rename = lambda *args: os._exit(23); '
                'engine.build(Path(sys.argv[2]))')
        stopped = subprocess.run([sys.executable, '-B', '-c', code, str(ROOT), str(self.config)])
        self.assertEqual(stopped.returncode, 23)
        self.assertTrue(self.candidate().is_dir())
        self.assertTrue(list(self.root.glob('.v1.staging-*')))
        with self.assertRaisesRegex(ValueError, 'Incomplete candidate'):
            self.build(check=True)
        with self.assertRaisesRegex(ValueError, 'path exists'):
            self.build()
        self.cfg['output']['candidateDir'] = 'after-interruption'
        self.assertEqual(self.build(), 2)

    def test_target_race_and_tampered_candidate(self):
        def rival(stage, candidate):
            candidate.mkdir()
            (candidate / 'sentinel').write_text('other writer', encoding='utf-8')
            artifacts.publish_candidate(stage, candidate)

        with patch.object(engine, 'publish_candidate', side_effect=rival):
            with self.assertRaisesRegex(ValueError, 'path exists'):
                self.build()
        self.assertEqual((self.candidate() / 'sentinel').read_text(encoding='utf-8'), 'other writer')
        self.cfg['output']['candidateDir'] = 'next'
        self.assertEqual(self.build(), 2)
        (self.candidate() / 'artifacts/captions.srt').write_text('changed', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'hash or size mismatch'):
            self.build(check=True)
        with self.assertRaisesRegex(ValueError, 'immutable'):
            self.build(force=True)

    def test_legacy_partial_publication_rollback_and_retry(self):
        self.cfg.pop('schemaVersion')
        self.cfg['output'] = {k: 'legacy/' + name for k, name in
                              zip(('wav', 'srt', 'javascript', 'report'), artifacts.LEGACY_FILES)}
        self.cfg['clip'].update(startMs=0, endMs=2000)
        link_file, replace_file = os.link, os.replace

        def fail_third(incoming, target):
            if target.suffix == '.js':
                raise OSError('legacy publication fault')
            link_file(incoming, target)

        with patch.object(artifacts.os, 'link', side_effect=fail_third):
            with self.assertRaisesRegex(OSError, 'legacy publication fault'):
                self.build()
        self.assertEqual(list((self.root / 'legacy').iterdir()), [])
        self.assertEqual(self.build(), 2)
        target = self.root / 'legacy/captions.srt'
        target.write_text('older candidate', encoding='utf-8')
        before = {p.name: p.read_bytes() for p in target.parent.iterdir()}

        def fail_force(incoming, target):
            if incoming.name == 'incoming' and target.suffix == '.js':
                raise OSError('legacy force fault')
            replace_file(incoming, target)

        with patch.object(artifacts.os, 'replace', side_effect=fail_force):
            with self.assertRaisesRegex(OSError, 'legacy force fault'):
                self.build(force=True)
        self.assertEqual(before, {p.name: p.read_bytes() for p in target.parent.iterdir()})
        self.build(force=True)
        self.build(check=True)
        script = (target.parent / 'captions.js').read_text(encoding='utf-8')
        scene = json.loads(script.split('window.sampleTimeline = ', 1)[1].rstrip(';\n'))
        self.assertEqual(set(scene), {'lockId', 'durationMs', 'markersMs', 'cues'})
        self.assertEqual(scene['cues'][0], {
            'sourceId': 17, 'cueId': 'C0001', 'startMs': 100, 'endMs': 700, 'text': 'First',
        })

    def test_storyboard_validation_and_cli_export(self):
        self.build()
        self.set_board([('S01', 0, 350, 'C0017'), ('S02', 350, 800, 'C0017'),
                        ('S03', 800, 1000, '—'), ('S04', 1000, 2001, 'C0043')])
        destination = self.root / 'shots.json'
        command = [sys.executable, '-B', str(ROOT / 'storyboard.py'), '--storyboard', str(self.board),
                   '--candidate', str(self.candidate()), '--lock-id', 'L01', '--fps', '30',
                   '--output', str(destination)]
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        self.assertIn('4 shots; 61 frames', result.stdout)
        data = json.loads(destination.read_text(encoding='utf-8'))
        self.assertEqual([(shot['start_frame'], shot['end_frame']) for shot in data['shots']],
                         [(0, 11), (11, 24), (24, 30), (30, 61)])
        self.assertEqual(data['shots'][2]['cue_ids'], [])
        before = destination.read_bytes()
        self.assertEqual(subprocess.run(command, capture_output=True).returncode, 1)
        self.assertEqual(destination.read_bytes(), before)
        subprocess.run(command + ['--force'], check=True, capture_output=True)
        self.assertEqual(destination.read_bytes(), before)

    def test_shots_consumer_resolves_frames_and_cues_and_rejects_stale_export(self):
        self.build()
        self.set_board([('S01', 0, 1100, 'C0017'), ('S02', 1100, 2001, 'C0043')])
        destination = self.root / 'shots.json'
        command = [sys.executable, str(ROOT / 'storyboard.py'), '--storyboard', str(self.board),
                   '--candidate', str(self.candidate()), '--lock-id', 'L01', '--fps', '30']
        subprocess.run(command + ['--output', str(destination)], check=True, capture_output=True)
        saved = destination.read_bytes()
        saved_stat = destination.stat()
        data = json.loads(saved)
        active = [shot for shot in data['shots'] if shot['start_frame'] <= 33 < shot['end_frame']]
        cues = {cue['sourceCueId']: cue['text'] for cue in self.scene()['cues']}
        self.assertEqual([(shot['shot_id'], [cues[ref] for ref in shot['cue_ids']]) for shot in active],
                         [('S02', ['Second'])])
        check = command + ['--check-output', str(destination)]
        subprocess.run(check, check=True, capture_output=True)
        self.assertEqual(destination.read_bytes(), saved)
        self.assertEqual(destination.stat().st_mtime_ns, saved_stat.st_mtime_ns)
        self.assertEqual(destination.stat().st_ino, saved_stat.st_ino)
        self.set_board([('S01', 0, 1100, 'C0017'), ('S03', 1100, 2001, 'C0043')])
        result = subprocess.run(check, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Stale or incompatible shots.json', result.stderr)
        self.assertEqual(destination.read_bytes(), saved)
        self.assertEqual(destination.stat().st_mtime_ns, saved_stat.st_mtime_ns)
        self.assertEqual(destination.stat().st_ino, saved_stat.st_ino)

    def test_storyboard_rejects_gaps_overlap_duplicates_and_bad_cues(self):
        self.build()
        first = ('S01', 0, 800, 'C0017')
        cases = [
            ('gap', [first, ('S02', 801, 2001, 'C0043')]),
            ('overlap', [first, ('S02', 799, 2001, 'C0043')]),
            ('Duplicate shot_id', [first, ('S01', 800, 2001, 'C0043')]),
            ('unknown source Cue ID', [('S01', 0, 2001, 'C0001')]),
            ('non-intersecting', [('S01', 0, 800, 'C0017, C0043'), ('S02', 800, 2001, 'C0043')]),
            ('missing=', [('S01', 0, 2001, '—')]),
            ('uncovered tail', [first, ('S02', 800, 2000, 'C0043')]),
            ('invalid interval', [('S01', 0, 0, '—')]),
        ]
        for message, rows in cases:
            with self.subTest(message=message):
                self.set_board(rows)
                with self.assertRaisesRegex(ValueError, message):
                    self.compile()
        self.set_board([('S01', 0, 2001, 'C0017, C0043')], lock_id='wrong')
        with self.assertRaisesRegex(ValueError, 'Storyboard lock_id'):
            self.compile()

    def test_storyboard_requires_exactly_one_well_formed_lock_id(self):
        self.build()
        self.set_board([('S01', 0, 2001, 'C0017, C0043')])
        lines = self.board.read_text(encoding='utf-8').splitlines()
        declaration = lines[2]
        examples = [
            ('missing', []),
            ('duplicate', [declaration, '- lock_id: L01']),
            ('malformed', ['- lock_id = L01']),
            ('malformed', ['- `lock_id`:']),
            ('malformed', ['- `lock_id`: `L01']),
            ('does not match', ['- lock_id: L02']),
        ]
        for diagnostic, metadata in examples:
            with self.subTest(metadata=metadata):
                self.board.write_text('\n'.join([*lines[:2], *metadata, *lines[3:]]), encoding='utf-8')
                with self.assertRaisesRegex(ValueError, diagnostic):
                    self.compile()

    def test_storyboard_lock_id_accepts_observed_metadata_formats(self):
        self.build()
        self.set_board([('S01', 0, 2001, 'C0017, C0043')])
        lines = self.board.read_text(encoding='utf-8').splitlines()
        for declaration in (lines[2], '- lock_id: `L01`', '-   人声与字幕锁定编号：L01',
                            '- 时间轴锁定：L01（见 `voice/timeline-lock.md`）'):
            with self.subTest(declaration=declaration):
                self.board.write_text('\n'.join([*lines[:2], declaration, *lines[3:]]), encoding='utf-8')
                self.assertEqual(self.compile()['lock_id'], 'L01')
        with self.assertRaisesRegex(ValueError, 'candidate lockId'):
            storyboard.compile_shots(self.board, self.candidate(), 'L02', Fraction(30))

    def test_precise_total_frame_cap_and_zero_frame_shot(self):
        self.wav(44100, 1470)
        self.srt.write_text('', encoding='utf-8')
        self.build()
        self.set_board([('S01', 0, 34, '—')])
        self.assertEqual(self.compile()['total_frames'], 1)
        self.assertEqual(self.compile(Fraction(30000, 1001))['shots'][0]['end_frame'], 1)
        self.set_board([('S01', 0, 1, '—'), ('S02', 1, 34, '—')])
        with self.assertRaisesRegex(ValueError, 'no display frame'):
            self.compile()


if __name__ == '__main__':
    unittest.main()
