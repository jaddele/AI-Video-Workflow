import errno
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import artifacts
import storyboard
import subtitle_preflight
import timeline_engine as engine
import timeline_lock


def srt(cues):
    return '\n'.join(f'{cue}\n{engine.format_time(start)} --> {engine.format_time(end)}\n{text}\n'
                     for cue, start, end, text in cues)


class ApprovalTests(unittest.TestCase):
    def setUp(self):
        storage = tempfile.TemporaryDirectory()
        self.addCleanup(storage.cleanup)
        self.root = Path(storage.name)
        self.audio = self.root / 'source.wav'
        self.working = self.root / 'working.srt'
        self.approval = self.root / 'approval.json'
        self.candidate = self.root / 'v2'
        self.config = self.root / 'config.json'
        self.board = self.root / 'storyboard.md'
        with wave.open(str(self.audio), 'wb') as file:
            file.setparams((1, 2, 48000, 0, 'NONE', 'not compressed'))
            file.writeframes(bytes(192000))
        self.working.write_text(srt([(43, 0, 500, 'First'), (17, 500, 1250, 'Second')]), encoding='utf-8')
        self.record = {
            'schema_version': 1, 'lock_id': 'L-synthetic',
            'source_audio_sha256': artifacts.digest(self.audio),
            'source_srt_sha256': artifacts.digest(self.working),
            'sample_rate': 48000, 'channels': 1, 'sample_count': 96000,
            'duration': {'numerator': 2, 'denominator': 1},
            'fps': {'numerator': 30000, 'denominator': 1001},
            'approver': 'SYNTHETIC TEST FIXTURE', 'approved_at': '2000-01-01T00:00:00Z',
            'approval_evidence': 'fixture: synthetic; no user approval',
        }
        self.cfg = {
            'schemaVersion': 2, 'lockId': self.record['lock_id'],
            'source': {'audio': self.audio.name, 'srt': self.working.name,
                       'audioSha256': self.record['source_audio_sha256'],
                       'srtSha256': self.record['source_srt_sha256']},
            'clip': {'sampleRate': 48000}, 'output': {'candidateDir': self.candidate.name},
        }

    def build(self):
        self.config.write_text(json.dumps(self.cfg), encoding='utf-8')
        return engine.build(self.config)

    def verify(self):
        self.approval.write_text(json.dumps(self.record), encoding='utf-8')
        return timeline_lock.verify_lock(self.approval, self.audio, self.working, self.candidate)

    def board_with(self, ids='C0043, C0017'):
        self.board.write_text(
            f'# Example\n\n- lock_id: L-synthetic\n\n| shot_id | start_ms | end_ms | cue_ids |\n'
            f'|---|---|---|---|\n| S01 | 0 | 2000 | {ids} |\n', encoding='utf-8')

    def test_approval_and_candidate_digest_are_bound_to_shots(self):
        self.build()
        self.board_with()
        expected = self.verify()
        shots = storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001),
                                         approval=self.approval, audio=self.audio, srt=self.working)
        self.assertEqual(shots['schemaVersion'], 2)
        self.assertEqual(shots['approval_sha256'], expected)
        self.assertEqual(shots['candidate_manifest_sha256'],
                         artifacts.digest(self.candidate / 'artifacts' / 'manifest.json'))
        self.assertEqual(shots['cue_id_namespace'], 'sourceCueId')
        self.assertEqual(shots['shots'][0]['cue_ids'], ['C0043', 'C0017'])
        with self.assertRaisesRegex(ValueError, 'does not match approved FPS'):
            storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30),
                                     approval=self.approval, audio=self.audio, srt=self.working)

    def test_v1_and_v2_output_keys_cannot_mix(self):
        self.cfg['output']['wav'] = 'loose.wav'
        with self.assertRaisesRegex(ValueError, r'output\.wav'):
            self.build()
        self.cfg['schemaVersion'] = 1
        with self.assertRaisesRegex(ValueError, r'output\.candidateDir'):
            self.build()

    def test_source_truncation_detected_even_when_header_declares_full_duration(self):
        original = self.audio.read_bytes()
        self.audio.write_bytes(original[:-2])
        with self.assertRaisesRegex(ValueError, 'fewer PCM frames than declared'):
            timeline_lock.wav_shape(self.audio)

    def test_clip_bounds_replay_for_partial_candidate(self):
        self.cfg['clip'].update(startSample=24000, endSample=60000)
        self.assertEqual(self.build(), 1)
        self.assertEqual(len(self.verify()), 64)

    def test_forged_candidate_interval_rejected_after_resealing_manifest(self):
        self.build()
        directory = self.candidate / 'artifacts'
        path = directory / 'timeline.json'
        scene = json.loads(path.read_bytes())
        scene['clip']['endSample'] -= 1
        path.write_text(json.dumps(scene), encoding='utf-8')
        artifacts.write_manifest(directory)
        with self.assertRaisesRegex(ValueError, 'sample interval'):
            self.verify()

    def test_resealed_wrong_candidate_wav_detected(self):
        self.build()
        directory = self.candidate / 'artifacts'
        with wave.open(str(directory / 'audio.wav'), 'wb') as file:
            file.setparams((2, 2, 48000, 0, 'NONE', 'not compressed'))
            file.writeframes(bytes(4 * 96000))
        artifacts.write_manifest(directory)
        with self.assertRaisesRegex(ValueError, 'Candidate WAV'):
            self.verify()

    def test_resealed_same_shape_wav_must_match_approved_pcm_samples(self):
        self.build()
        directory = self.candidate / 'artifacts'
        altered = directory / 'audio.wav'
        with wave.open(str(altered), 'wb') as file:
            file.setparams((1, 2, 48000, 0, 'NONE', 'not compressed'))
            file.writeframes(bytes.fromhex('0100') * 96000)
        artifacts.write_manifest(directory)
        with self.assertRaisesRegex(ValueError, 'PCM samples differ'):
            self.verify()

    def test_stereo_24bit_approval_counts_frames_per_channel(self):
        with wave.open(str(self.audio), 'wb') as file:
            file.setparams((2, 3, 48000, 0, 'NONE', 'not compressed'))
            file.writeframes(bytes.fromhex('cc34127856cd') * 96000)
        sha = artifacts.digest(self.audio)
        self.record.update(source_audio_sha256=sha, channels=2, pcm_bit_depth=24)
        self.cfg['source']['audioSha256'] = sha
        self.cfg['clip'].update(startSample=24000, endSample=60000)
        self.assertEqual(self.build(), 1)
        self.verify()
        self.record['pcm_bit_depth'] = 16
        with self.assertRaisesRegex(ValueError, 'PCM bit depth'):
            self.verify()
        self.record['pcm_bit_depth'] = 24
        self.record['sample_count'] *= 2
        with self.assertRaisesRegex(ValueError, 'sample count'):
            self.verify()

    def test_symbolic_manifest_is_not_read(self):
        path = self.candidate / 'artifacts' / 'manifest.json'
        original = artifacts.is_link_or_reparse
        with patch.object(artifacts, 'is_link_or_reparse', side_effect=lambda p: p == path or original(p)):
            with self.assertRaisesRegex(ValueError, 'symbolic links'):
                timeline_lock.read_candidate(self.candidate)

    def test_forged_source_shape_and_duration_rejected(self):
        self.build()
        self.record['sample_count'] -= 1
        with self.assertRaisesRegex(ValueError, 'Source WAV sample rate'):
            self.verify()
        self.record['sample_count'] += 1
        self.record['duration']['numerator'] = 3
        with self.assertRaisesRegex(ValueError, 'exact WAV duration'):
            self.verify()

    def test_approval_rejects_missing_and_unknown_fields(self):
        self.build()
        fields = self.record.copy()
        for key in fields:
            with self.subTest(missing=key):
                self.record = fields.copy()
                del self.record[key]
                with self.assertRaisesRegex(ValueError, 'Invalid version 1 approval record fields'):
                    self.verify()
        self.record = dict(fields, unexpected=True)
        with self.assertRaisesRegex(ValueError, 'Invalid version 1 approval record fields'):
            self.verify()

    def test_approval_rejects_wrong_source_hashes_and_lock_id(self):
        self.build()
        fields = self.record.copy()
        for key, value, message in (
            ('source_audio_sha256', '0' * 64, 'SHA-256 mismatch'),
            ('source_srt_sha256', '0' * 64, 'SHA-256 mismatch'),
            ('lock_id', 'different-lock', 'Candidate lockId'),
        ):
            with self.subTest(field=key):
                self.record = dict(fields, **{key: value})
                with self.assertRaisesRegex(ValueError, message):
                    self.verify()

    def test_invalid_approval_timestamp_has_no_authority_effect(self):
        self.build()
        self.record['approved_at'] = '2000-01-01'
        with self.assertRaisesRegex(ValueError, 'ISO 8601'):
            self.verify()

    def test_locked_working_srt_change_is_not_silently_adopted(self):
        self.build()
        self.working.write_text(srt([(43, 0, 500, 'Changed')]), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'working SRT SHA-256 mismatch'):
            self.verify()
        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
            engine.build(self.config, check=True)

    def test_read_only_lock_cli_leaves_inputs_and_manifest_untouched(self):
        self.build()
        self.verify()
        files = [self.approval, self.audio, self.working,
                 self.candidate / 'artifacts' / 'manifest.json']
        before = [artifacts.digest(path) for path in files]
        result = subprocess.run([sys.executable, '-B', str(HERE / 'timeline_lock.py'),
                                 '--approval', str(self.approval), '--audio', str(self.audio),
                                 '--srt', str(self.working), '--candidate', str(self.candidate)],
                                capture_output=True, text=True, check=True)
        self.assertIn('authority was not authenticated', result.stdout)
        self.assertEqual([artifacts.digest(path) for path in files], before)

    def test_source_time_order_is_not_numeric_order_or_local_id(self):
        self.build()
        self.board_with('C0017, C0043')
        with self.assertRaisesRegex(ValueError, 'source time order'):
            storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30))
        self.board_with('C0001, C0002')
        with self.assertRaisesRegex(ValueError, 'unknown source Cue ID'):
            storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30))

    def test_legacy_shots_can_be_rechecked_read_only(self):
        self.build()
        self.board_with()
        archive = self.root / 'archived-shots.json'
        old = storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30))
        self.assertIsNone(old['approval_sha256'])
        for field in ('cue_id_namespace', 'candidate_manifest_sha256', 'approval_sha256'):
            del old[field]
        old['schemaVersion'] = 1
        archive.write_text(json.dumps(old), encoding='utf-8')
        previous = archive.read_bytes()
        subprocess.run([sys.executable, '-B', str(HERE / 'storyboard.py'), '--storyboard', str(self.board),
                        '--candidate', str(self.candidate), '--lock-id', 'L-synthetic', '--fps', '30',
                        '--check-output', str(archive)], check=True, capture_output=True)
        self.assertEqual(archive.read_bytes(), previous)


class InputDiagnosticTests(unittest.TestCase):
    def test_only_opening_metadata_supplies_lock(self):
        text = '# Board\n\n- lock_id: L01\n\n## Notes\n- lock_id: historical example\n'
        self.assertEqual(storyboard.storyboard_lock_id(text), 'L01')

    def test_prose_in_metadata_list_is_not_a_second_lock_declaration(self):
        text = '# Board\n\n- lock_id: L01\n- lock_id usage note: compare only after approval\n'
        self.assertEqual(storyboard.storyboard_lock_id(text), 'L01')

    def test_duplicate_lock_line_numbers_are_reported(self):
        with self.assertRaisesRegex(ValueError, r'lines 3, 5'):
            storyboard.storyboard_lock_id('# Board\n\n- lock_id: L01\n\n- lock_id: L02\n')

    def test_blank_mid_table_rejects_trailing_rows(self):
        text = '| shot_id | start_ms | end_ms | cue_ids |\n|---|---|---|---|\n| S01 | 0 | 300 | — |\n\n| S02 | 300 | 500 | — |\n'
        with self.assertRaisesRegex(ValueError, 'Blank line 4.*line 5'):
            list(storyboard.main_shots(text))

    def test_zero_fps_denominator_has_explicit_error(self):
        with self.assertRaisesRegex(ValueError, 'fps denominator must be greater than zero'):
            timeline_lock.parse_fps('30/0')

    def test_existing_shots_output_names_the_safe_options(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'shots.json'
            path.write_text('original', encoding='utf-8')
            with self.assertRaises(ValueError) as caught:
                storyboard.write_shots(path, {})
            self.assertEqual(str(caught.exception),
                             'shots.json already exists; use --check-output to verify, a new path '
                             'to keep both versions, or --force to replace the derived file')
            self.assertEqual(path.read_text(encoding='utf-8'), 'original')
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_hardlink_limitations_explain_recovery_and_clean_staging(self):
        unsupported = 'Hard-link publication is unsupported at this output location'
        cases = [(OSError(code, 'unsupported operation'), unsupported)
                 for code in {errno.ENOTSUP, errno.EOPNOTSUPP}]
        for code in (1, 50):
            failure = OSError(errno.EINVAL, 'unsupported Windows operation')
            failure.winerror = code
            cases.append((failure, unsupported))
        cases.append((PermissionError(errno.EPERM, 'operation not permitted'),
                      'Hard-link publication was denied at this output location. Check permissions'))

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'shots.json'
            for failure, diagnostic in cases:
                with self.subTest(errno=failure.errno, winerror=getattr(failure, 'winerror', None)):
                    with patch.object(storyboard.os, 'link', side_effect=failure) as link:
                        with self.assertRaises(ValueError) as caught:
                            storyboard.write_shots(path, {})
                    self.assertIn(diagnostic, str(caught.exception))
                    self.assertIn('NTFS or ext4', str(caught.exception))
                    self.assertIn('--force only when you intend to allow replacing', str(caught.exception))
                    self.assertIs(caught.exception.__cause__, failure)
                    staged, destination = link.call_args.args
                    self.assertEqual(destination, path.resolve())
                    self.assertFalse(staged.parent.exists())
                    self.assertEqual(list(path.parent.iterdir()), [])

    def test_other_hardlink_errors_keep_os_diagnostics(self):
        denied = PermissionError(errno.EACCES, 'access denied')
        denied.winerror = 5
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'shots.json'
            for failure in (PermissionError(errno.EACCES, 'permission denied'), denied,
                            OSError(errno.ENOSPC, 'disk full'), OSError(errno.EIO, 'I/O failure')):
                with self.subTest(errno=failure.errno, winerror=getattr(failure, 'winerror', None)):
                    with patch.object(storyboard.os, 'link', side_effect=failure):
                        with self.assertRaises(OSError) as caught:
                            storyboard.write_shots(path, {})
                    self.assertIs(caught.exception, failure)
                    self.assertEqual(list(path.parent.iterdir()), [])

    def test_ffprobe_failure_includes_stderr(self):
        failure = subprocess.CalledProcessError(3, ['ffprobe'], stderr='invalid sample stream')
        with patch.object(engine.subprocess, 'run', side_effect=failure):
            with self.assertRaisesRegex(ValueError, r'ffprobe failed \(exit 3\): invalid sample stream'):
                engine.run_media(['ffprobe'], 60)

    def test_media_timeout_reaches_process_and_diagnostic(self):
        with patch.object(engine.subprocess, 'run',
                          side_effect=subprocess.TimeoutExpired(['ffmpeg'], 1800, stderr=b'hung')) as media:
            with self.assertRaisesRegex(ValueError, 'ffmpeg timed out after 1800s: hung'):
                engine.run_media(['ffmpeg'], 1800)
            self.assertEqual(media.call_args.kwargs['timeout'], 1800)

    def test_srt_timestamp_settings_are_explicitly_outside_subset(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'working.srt'
            path.write_text('17\n00:00:00,000 --> 00:00:00,400 X1:00\nText\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Invalid SRT interval for cue 17'):
                engine.source_cues(path)


class SubtitlePreflightTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.original = root / 'original.srt'
        self.working = root / 'working.srt'
        self.map = root / 'cue-map.json'
        self.original.write_text(srt([(17, 0, 900, 'First'), (43, 500, 1500, 'Second')]), encoding='utf-8')
        self.working.write_text(srt([(17, 0, 500, 'First'),
                                     (43, 500, 1000, 'Second, part one'),
                                     (44, 1000, 1500, 'Second, part two')]), encoding='utf-8')
        self.mapping = {
            'schema_version': 1, 'original_sha256': artifacts.digest(self.original),
            'working_sha256': artifacts.digest(self.working),
            'cues': [{'original_id': 17, 'working_ids': [17], 'reason': 'Synthetic timing adjustment'},
                     {'original_id': 43, 'working_ids': [43, 44], 'reason': 'Synthetic split'}],
        }

    def check(self):
        self.map.write_text(json.dumps(self.mapping), encoding='utf-8')
        return subtitle_preflight.check_subtitles(self.working, self.original, self.map)

    def test_overlap_on_working_srt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unsupported overlapping SRT cue 43'):
            subtitle_preflight.check_subtitles(self.original)

    def test_normalized_split_map_preserves_both_inputs(self):
        before = [self.original.read_bytes(), self.working.read_bytes()]
        self.assertEqual(self.check(), 3)
        self.assertEqual([self.original.read_bytes(), self.working.read_bytes()], before)

    def test_nonoverlapping_mapping_requires_explicit_timing_evidence(self):
        self.working.write_text(srt([(17, 0, 500, 'First'), (43, 1500, 2000, 'Second, part one'),
                                     (44, 2000, 2500, 'Second, part two')]), encoding='utf-8')
        self.mapping['working_sha256'] = artifacts.digest(self.working)
        before = [self.original.read_bytes(), self.working.read_bytes()]
        with self.assertRaisesRegex(ValueError, 'do not overlap'):
            self.check()
        self.mapping['cues'][1]['timing_evidence'] = 'fixture: explicit relocation, no actual approval'
        self.assertEqual(self.check(), 3)
        self.assertEqual([self.original.read_bytes(), self.working.read_bytes()], before)

    def test_missing_working_cue_and_hash_drift_are_rejected(self):
        self.mapping['cues'][1]['working_ids'] = [43]
        with self.assertRaisesRegex(ValueError, 'cover all original and working IDs'):
            self.check()
        self.working.write_text(srt([(17, 0, 500, 'Changed')]), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'differs from cue map'):
            self.check()


if __name__ == '__main__':
    unittest.main()
