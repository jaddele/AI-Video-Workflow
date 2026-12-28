import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from fractions import Fraction

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_phase_f2_contracts as fixtures
import artifacts
import storyboard
import timeline_lock


class SnapshotTests(unittest.TestCase):
    setUp = fixtures.ApprovalTests.setUp
    build = fixtures.ApprovalTests.build
    verify = fixtures.ApprovalTests.verify
    board_with = fixtures.ApprovalTests.board_with

    def prepare(self):
        self.build()
        self.board_with()
        self.verify()

    def reseal(self, name):
        folder = self.candidate / 'artifacts'
        path = folder / name
        path.write_bytes(path.read_bytes() + b'\\n' + b'altered')
        artifacts.write_manifest(folder)

    def test_original_and_read_only(self):
        self.build()
        before = {p.name: p.read_bytes() for p in (self.candidate / 'artifacts').iterdir()}
        self.verify()
        self.assertEqual(before, {p.name: p.read_bytes() for p in (self.candidate / 'artifacts').iterdir()})

    def test_resealed_srt(self):
        self.prepare()
        self.reseal('captions.srt')
        with self.assertRaisesRegex(ValueError, 'Derived candidate'):
            self.verify()

    def test_resealed_js(self):
        self.prepare()
        self.reseal('captions.js')
        with self.assertRaisesRegex(ValueError, 'Derived candidate'):
            self.verify()

    def test_resealed_report(self):
        self.prepare()
        self.reseal('report.md')
        with self.assertRaisesRegex(ValueError, 'Derived candidate'):
            self.verify()

    def mutate_during_read(self, name):
        self.prepare()
        original = artifacts.snapshot_file
        target = self.candidate / 'artifacts' / name
        fired = False

        def read_then_change(path):
            nonlocal fired
            result = original(path)
            if path == target and not fired:
                fired = True
                path.write_bytes(result[0] + b'changed')
            return result

        with patch.object(artifacts, 'snapshot_file', side_effect=read_then_change):
            with self.assertRaises(ValueError):
                self.verify()
        self.assertTrue(fired)

    def test_timeline_changed(self):
        self.mutate_during_read('timeline.json')

    def test_audio_changed(self):
        self.mutate_during_read('audio.wav')

    def test_srt_changed(self):
        self.mutate_during_read('captions.srt')

    def test_manifest_changed(self):
        self.mutate_during_read('manifest.json')

    def link(self, path, target, directory=False):
        try:
            path.symlink_to(target, target_is_directory=directory)
        except OSError as exc:
            self.skipTest(f'Symlink creation unavailable: {exc}')

    def test_candidate_root_link(self):
        self.prepare()
        link = self.root / 'linked'
        self.link(link, self.candidate, True)
        with self.assertRaises(ValueError):
            timeline_lock.read_candidate(link)

    def test_artifacts_link(self):
        self.prepare()
        folder = self.candidate / 'artifacts'
        moved = self.root / 'moved'
        folder.rename(moved)
        self.link(folder, moved, True)
        with self.assertRaises(ValueError):
            timeline_lock.read_candidate(self.candidate)

    def check_file_link(self, name):
        self.prepare()
        folder = self.candidate / 'artifacts'
        path = folder / name
        moved = self.root / name
        path.rename(moved)
        self.link(path, moved)
        with self.assertRaises(ValueError):
            timeline_lock.read_candidate(self.candidate)

    def test_manifest_link(self):
        self.check_file_link('manifest.json')

    def test_audio_link(self):
        self.check_file_link('audio.wav')

    def test_srt_link(self):
        self.check_file_link('captions.srt')

    def test_timeline_link(self):
        self.check_file_link('timeline.json')

    def test_output_force_regular(self):
        path = self.root / 'shots.json'
        storyboard.write_shots(path, {'version': 1})
        storyboard.write_shots(path, {'version': 2}, force=True)
        self.assertEqual(json.loads(path.read_bytes()), {'version': 2})

    def test_output_links_with_force(self):
        for name in ('other.json', 'source.wav', 'source.srt', 'missing.json'):
            with self.subTest(name=name):
                target = self.root / name
                if name != 'missing.json':
                    target.write_bytes(b'protected')
                link = self.root / ('link-' + name + '.json')
                self.link(link, target)
                with self.assertRaises(ValueError):
                    storyboard.write_shots(link, {}, force=True)
                if target.exists():
                    self.assertEqual(target.read_bytes(), b'protected')

    def test_production_requires_approval(self):
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'Production mode'):
            storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001),
                                     require_approval=True)
        data = storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001))
        path = self.root / 'shots.json'
        path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'non-null'):
            storyboard.load_production_shots(path, self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001),
                                             approval=self.approval, audio=self.audio, srt=self.working)

    def test_production_consumes_verified_shots(self):
        self.prepare()
        data = storyboard.compile_shots(self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001),
                                         approval=self.approval, audio=self.audio, srt=self.working, require_approval=True)
        path = self.root / 'shots.json'
        path.write_text(json.dumps(data))
        result = storyboard.load_production_shots(path, self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001),
                                                  approval=self.approval, audio=self.audio, srt=self.working)
        self.assertEqual(result, data)
        data['shots'][0]['start_frame'] += 1
        path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'differ'):
            storyboard.load_production_shots(path, self.board, self.candidate, 'L-synthetic', Fraction(30000, 1001),
                                             approval=self.approval, audio=self.audio, srt=self.working)

    def test_root_replaced_after_snapshot(self):
        self.prepare()
        state = timeline_lock.read_candidate(self.candidate)
        self.candidate.rename(self.root / 'original')
        self.candidate.mkdir()
        with self.assertRaises((ValueError, OSError)):
            state[1].assert_current()

    def test_reparse_points_are_rejected_without_link_privileges(self):
        self.prepare()
        original = artifacts.is_link_or_reparse
        for path in (self.candidate, self.candidate / 'artifacts',
                     self.candidate / 'artifacts' / 'manifest.json',
                     self.candidate / 'artifacts' / 'audio.wav'):
            with self.subTest(path=path):
                with patch.object(artifacts, 'is_link_or_reparse',
                                  side_effect=lambda p: p == path or original(p)):
                    with self.assertRaises(ValueError):
                        timeline_lock.read_candidate(self.candidate)

    def test_legacy_output_links_rejected_before_resolve(self):
        from timeline_engine import build
        self.build()
        target = self.root / 'protected.wav'
        target.write_bytes(b'original')
        link = self.root / 'output.wav'
        self.link(link, target)
        with self.assertRaises(ValueError):
            artifacts.safe_output(link)
        self.assertEqual(target.read_bytes(), b'original')
