import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from fractions import Fraction
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_phase_f2_contracts as fixtures
import artifacts
import storyboard
import timeline_lock


class StableInputTests(unittest.TestCase):
    setUp = fixtures.ApprovalTests.setUp
    build = fixtures.ApprovalTests.build
    verify = fixtures.ApprovalTests.verify
    board_with = fixtures.ApprovalTests.board_with

    def prepare(self):
        self.build()
        self.board_with()
        self.verify()

    def test_swap_restore_audio_during_pcm_uses_snapshot(self):
        self.prepare()
        original = self.audio.read_bytes()
        original_stat = self.audio.stat()
        altered = bytearray(original)
        altered[-2] ^= 1
        verify_pcm = timeline_lock.verify_pcm_slice
        seen = []

        def swap(source, candidate, start, count):
            self.audio.write_bytes(altered)
            try:
                seen.append(source)
                return verify_pcm(source, candidate, start, count)
            finally:
                self.audio.write_bytes(original)
                os.utime(self.audio, ns=(original_stat.st_atime_ns, original_stat.st_mtime_ns))

        with patch.object(timeline_lock, 'verify_pcm_slice', side_effect=swap):
            self.verify()
        self.assertEqual(seen, [original])
        self.assertEqual(self.audio.read_bytes(), original)

    def test_swap_restore_srt_during_parse_uses_snapshot(self):
        self.prepare()
        original = self.working.read_bytes()
        original_stat = self.working.stat()
        parse = timeline_lock.parse_source_cues
        seen = []

        def swap(raw):
            self.working.write_bytes(original.replace(b'First', b'Other'))
            try:
                seen.append(raw)
                return parse(raw)
            finally:
                self.working.write_bytes(original)
                os.utime(self.working, ns=(original_stat.st_atime_ns, original_stat.st_mtime_ns))

        with patch.object(timeline_lock, 'parse_source_cues', side_effect=swap):
            self.verify()
        self.assertEqual(seen, [original])

    def test_audio_change_after_capture_rejected(self):
        self.prepare()
        pcm = timeline_lock.verify_pcm_slice

        def change(*args):
            self.audio.write_bytes(self.audio.read_bytes() + b'changed')
            return pcm(*args)

        with patch.object(timeline_lock, 'verify_pcm_slice', side_effect=change):
            with self.assertRaisesRegex(ValueError, 'Approved input changed'):
                self.verify()

    def test_srt_change_after_capture_rejected(self):
        self.prepare()
        parse = timeline_lock.parse_source_cues

        def change(raw):
            self.working.write_bytes(raw + b'changed')
            return parse(raw)

        with patch.object(timeline_lock, 'parse_source_cues', side_effect=change):
            with self.assertRaisesRegex(ValueError, 'Approved input changed'):
                self.verify()

    def test_approval_change_after_capture_rejected(self):
        self.prepare()
        pcm = timeline_lock.verify_pcm_slice

        def change(*args):
            self.approval.write_bytes(self.approval.read_bytes() + b' ')
            return pcm(*args)

        with patch.object(timeline_lock, 'verify_pcm_slice', side_effect=change):
            with self.assertRaisesRegex(ValueError, 'Approved input changed'):
                self.verify()

    def test_inputs_unchanged(self):
        self.prepare()
        paths = (self.approval, self.audio, self.working)
        before = [p.read_bytes() for p in paths]
        timeline_lock.verify_lock(self.approval, self.audio, self.working, self.candidate)
        self.assertEqual(before, [p.read_bytes() for p in paths])

    def test_snapshot_hashes_match_contents(self):
        self.prepare()
        state = artifacts.ApprovedInputSnapshot(self.approval, self.audio, self.working)
        for name, data in state.contents.items():
            self.assertEqual(state.hashes[name], artifacts.bytes_digest(data))

    def test_timeline_types(self):
        self.prepare()
        folder = self.candidate / 'artifacts'
        path = folder / 'timeline.json'
        original = path.read_bytes()
        for field, value in [('startMs', False), ('startMs', 0.0),
                             ('sourceStartMs', False), ('localIndex', True)]:
            with self.subTest(field=field, value=value):
                data = json.loads(original)
                data['cues'][0][field] = value
                path.write_text(json.dumps(data), encoding='utf8')
                artifacts.write_manifest(folder)
                with self.assertRaises(ValueError):
                    self.verify()

    def test_shots_types_and_shape(self):
        self.prepare()
        args = (self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001))
        kwargs = dict(approval=self.approval, audio=self.audio, srt=self.working)
        valid = storyboard.compile_shots(*args, **kwargs)
        path = self.root / 'shots.json'
        for key, value in [('start_ms', False), ('start_ms', 0.0),
                           ('start_frame', False), ('start_frame', 0.0)]:
            with self.subTest(key=key, value=value):
                data = json.loads(json.dumps(valid))
                data['shots'][0][key] = value
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    storyboard.load_production_shots(path, *args, **kwargs)
        for change in ('version', 'missing', 'extra'):
            data = json.loads(json.dumps(valid))
            if change == 'version':
                data['schemaVersion'] = True
            elif change == 'missing':
                del data['fps']
            else:
                data['extra'] = 1
            path.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                storyboard.load_production_shots(path, *args, **kwargs)

    def test_manifest_invalid_roots_and_entries(self):
        self.prepare()
        path = self.candidate / 'artifacts' / 'manifest.json'
        original = json.loads(path.read_bytes())
        extra = json.loads(json.dumps(original))
        extra['files']['extra'] = {}
        bad_entry = json.loads(json.dumps(original))
        bad_entry['files']['audio.wav']['bytes'] = False
        for value in ([], None, 'text', {}, {'version': 1, 'files': []},
                      {'version': 1}, extra, bad_entry):
            with self.subTest(value=value):
                path.write_text(json.dumps(value))
                with self.assertRaises(ValueError):
                    timeline_lock.read_candidate(self.candidate)

    def test_manifest_cli_error_no_traceback(self):
        self.prepare()
        (self.candidate / 'artifacts' / 'manifest.json').write_text('[]')
        result = subprocess.run([sys.executable, str(Path(timeline_lock.__file__)),
                                 '--approval', str(self.approval), '--audio', str(self.audio),
                                 '--srt', str(self.working), '--candidate', str(self.candidate)],
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('manifest', result.stderr.lower())
        self.assertNotIn('Traceback', result.stderr)

    @unittest.skipUnless(os.name == 'nt', 'Windows junction test')
    def test_windows_real_junction(self):
        self.prepare()
        link = self.root / 'junction'
        result = subprocess.run(['cmd', '/d', '/c', 'mklink', '/J', str(link), str(self.candidate)],
                                capture_output=True)
        if result.returncode:
            self.skipTest('Junction creation unavailable')
        try:
            self.assertTrue(artifacts.is_link_or_reparse(link))
            with self.assertRaises(ValueError):
                timeline_lock.read_candidate(link)
        finally:
            os.rmdir(link)


class PhaseF321Tests(unittest.TestCase):
    setUp = fixtures.ApprovalTests.setUp
    build = fixtures.ApprovalTests.build
    verify = fixtures.ApprovalTests.verify
    board_with = fixtures.ApprovalTests.board_with

    def _prepare_candidate(self):
        self.build()
        return self.candidate / 'artifacts'

    def _run_engine_check_cli(self, config_path):
        import timeline_engine
        return subprocess.run(
            [sys.executable, str(Path(timeline_engine.__file__)), '--config', str(config_path), '--check'],
            capture_output=True, text=True, encoding='utf-8', errors='replace',
        )

    def _write_config_for(self, candidate_dir, name='check-config.json'):
        cfg = json.loads(self.config.read_text(encoding='utf-8'))
        cfg['output']['candidateDir'] = str(candidate_dir)
        cfg_path = self.root / name
        cfg_path.write_text(json.dumps(cfg), encoding='utf-8')
        return cfg_path

    def test_p204_manifest_strict_schema_unified(self):
        folder = self._prepare_candidate()
        manifest_path = folder / 'manifest.json'
        original = json.loads(manifest_path.read_text(encoding='utf-8'))

        cases = []
        # 1. version=true
        c = json.loads(json.dumps(original)); c['version'] = True; cases.append(('version_bool', c))
        # 2. version=1.0
        c = json.loads(json.dumps(original)); c['version'] = 1.0; cases.append(('version_float', c))
        # 3. version="1"
        c = json.loads(json.dumps(original)); c['version'] = '1'; cases.append(('version_str', c))
        # 4. missing version
        c = json.loads(json.dumps(original)); del c['version']; cases.append(('missing_version', c))
        # 5. extra top-level field
        c = json.loads(json.dumps(original)); c['extra'] = 1; cases.append(('extra_top_field', c))
        # 6. files as array
        c = json.loads(json.dumps(original)); c['files'] = []; cases.append(('files_array', c))
        # 7. missing file
        c = json.loads(json.dumps(original)); del c['files']['report.md']; cases.append(('missing_file', c))
        # 8. extra file
        c = json.loads(json.dumps(original)); c['files']['extra.txt'] = {'bytes': 0, 'sha256': '0' * 64}; cases.append(('extra_file', c))
        # 9. bytes=true
        c = json.loads(json.dumps(original)); c['files']['audio.wav']['bytes'] = True; cases.append(('bytes_bool', c))
        # 10. bytes=1.0
        c = json.loads(json.dumps(original)); c['files']['audio.wav']['bytes'] = 1.0; cases.append(('bytes_float', c))
        # 11. invalid sha256 (uppercase, short, non-hex)
        for label, bad_sha in [('sha_upper', original['files']['audio.wav']['sha256'].upper()),
                               ('sha_short', 'a' * 63),
                               ('sha_nonhex', 'g' * 64)]:
            c = json.loads(json.dumps(original))
            c['files']['audio.wav']['sha256'] = bad_sha
            cases.append((label, c))
        # 12. extra entry field
        c = json.loads(json.dumps(original)); c['files']['audio.wav']['extra'] = 1; cases.append(('entry_extra_field', c))

        for label, bad_manifest in cases:
            with self.subTest(case=label):
                manifest_path.write_text(json.dumps(bad_manifest), encoding='utf-8')
                with self.assertRaises(ValueError):
                    artifacts.verify_artifacts(folder)
                with self.assertRaises(ValueError):
                    artifacts.CandidateSnapshot(self.candidate)
                with self.assertRaises(ValueError):
                    timeline_lock.read_candidate(self.candidate)

    def test_p204_valid_manifest_passes_check(self):
        import timeline_engine
        folder = self._prepare_candidate()
        manifest = artifacts.verify_artifacts(folder)
        self.assertIs(type(manifest['version']), int)
        self.assertEqual(manifest['version'], 1)
        timeline_engine.build(self.config, check=True)
        res = self._run_engine_check_cli(self.config)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn('outputs match', res.stdout)

    def test_p204_end_to_end_bool_version_rejected_by_check(self):
        import timeline_engine
        folder = self._prepare_candidate()
        manifest_path = folder / 'manifest.json'
        data = json.loads(manifest_path.read_text(encoding='utf-8'))
        data['version'] = True
        manifest_path.write_text(json.dumps(data), encoding='utf-8')

        with self.assertRaises(ValueError):
            timeline_engine.build(self.config, check=True)

        res = self._run_engine_check_cli(self.config)
        self.assertNotEqual(res.returncode, 0)
        self.assertNotIn('outputs match', res.stdout)
        self.assertNotIn('Traceback', res.stderr)

    def _try_symlink(self, link, target, is_dir=False):
        try:
            link.symlink_to(target, target_is_directory=is_dir)
        except OSError as exc:
            self.skipTest(f'Symlink creation unavailable: {exc}')

    def test_p205_symlink_candidate_root_rejected_by_check(self):
        import timeline_engine
        self._prepare_candidate()
        link = self.root / 'cand-symlink'
        self._try_symlink(link, self.candidate, is_dir=True)
        cfg = self._write_config_for(link, 'cfg-root-sym.json')
        with self.assertRaises(ValueError):
            timeline_engine.build(cfg, check=True)
        with self.assertRaises(ValueError):
            artifacts.verify_artifacts(link / 'artifacts')

    def test_p205_symlink_artifacts_dir_rejected_by_check(self):
        import timeline_engine
        folder = self._prepare_candidate()
        alt = self.root / 'cand-art-symlink'
        alt.mkdir()
        self._try_symlink(alt / 'artifacts', folder, is_dir=True)
        cfg = self._write_config_for(alt, 'cfg-art-sym.json')
        with self.assertRaises(ValueError):
            timeline_engine.build(cfg, check=True)
        with self.assertRaises(ValueError):
            artifacts.verify_artifacts(alt / 'artifacts')

    def test_p205_symlink_candidate_files_rejected_by_check(self):
        import timeline_engine
        folder = self._prepare_candidate()
        targets = ('manifest.json', 'audio.wav', 'captions.srt', 'captions.js', 'report.md', 'timeline.json')
        for name in targets:
            with self.subTest(file=name):
                alt_root = self.root / f'cand-file-sym-{name}'
                alt_art = alt_root / 'artifacts'
                alt_art.mkdir(parents=True)
                for other in targets:
                    src = folder / other
                    dst = alt_art / other
                    if other == name:
                        try:
                            dst.symlink_to(src)
                        except OSError as exc:
                            self.skipTest(f'File symlink creation unavailable: {exc}')
                    else:
                        dst.write_bytes(src.read_bytes())
                cfg = self._write_config_for(alt_root, f'cfg-file-{name}.json')
                with self.assertRaises(ValueError):
                    timeline_engine.build(cfg, check=True)
                with self.assertRaises(ValueError):
                    artifacts.verify_artifacts(alt_art)

    @unittest.skipUnless(os.name == 'nt', 'Windows junction test')
    def test_p205_windows_junction_candidate_root_rejected_by_check(self):
        import timeline_engine
        self._prepare_candidate()
        link = self.root / 'cand-junction'
        mk = subprocess.run(['cmd', '/d', '/c', 'mklink', '/J', str(link), str(self.candidate)],
                            capture_output=True)
        if mk.returncode:
            self.skipTest('Junction creation unavailable')
        try:
            self.assertTrue(artifacts.is_link_or_reparse(link))
            cfg = self._write_config_for(link, 'cfg-root-junc.json')
            with self.assertRaises(ValueError):
                timeline_engine.build(cfg, check=True)
            with self.assertRaises(ValueError):
                artifacts.verify_artifacts(link / 'artifacts')
            res = self._run_engine_check_cli(cfg)
            self.assertNotEqual(res.returncode, 0)
            self.assertNotIn('outputs match', res.stdout)
        finally:
            os.rmdir(link)

    @unittest.skipUnless(os.name == 'nt', 'Windows junction test')
    def test_p205_windows_junction_artifacts_dir_rejected_by_check(self):
        import timeline_engine
        folder = self._prepare_candidate()
        alt = self.root / 'cand-art-junction'
        alt.mkdir()
        link = alt / 'artifacts'
        mk = subprocess.run(['cmd', '/d', '/c', 'mklink', '/J', str(link), str(folder)],
                            capture_output=True)
        if mk.returncode:
            self.skipTest('Junction creation unavailable')
        try:
            self.assertTrue(artifacts.is_link_or_reparse(link))
            cfg = self._write_config_for(alt, 'cfg-art-junc.json')
            with self.assertRaises(ValueError):
                timeline_engine.build(cfg, check=True)
            with self.assertRaises(ValueError):
                artifacts.verify_artifacts(link)
            res = self._run_engine_check_cli(cfg)
            self.assertNotEqual(res.returncode, 0)
            self.assertNotIn('outputs match', res.stdout)
        finally:
            os.rmdir(link)

    @unittest.skipUnless(os.name == 'nt', 'Windows file reparse test')
    def test_p205_windows_file_reparse_point_rejected_by_check(self):
        import timeline_engine
        folder = self._prepare_candidate()
        alt_root = self.root / 'cand-win-file-link'
        alt_art = alt_root / 'artifacts'
        alt_art.mkdir(parents=True)
        for name in ('manifest.json', 'audio.wav', 'captions.srt', 'captions.js', 'report.md', 'timeline.json'):
            src = folder / name
            dst = alt_art / name
            if name == 'manifest.json':
                mk = subprocess.run(['cmd', '/d', '/c', 'mklink', str(dst), str(src)],
                                    capture_output=True)
                if mk.returncode:
                    self.skipTest('Windows file symlink/reparse creation requires elevated privilege or Developer Mode')
            else:
                dst.write_bytes(src.read_bytes())
        self.assertTrue(artifacts.is_link_or_reparse(alt_art / 'manifest.json'))
        cfg = self._write_config_for(alt_root, 'cfg-win-file-link.json')
        with self.assertRaises(ValueError):
            timeline_engine.build(cfg, check=True)
        with self.assertRaises(ValueError):
            artifacts.verify_artifacts(alt_art)
