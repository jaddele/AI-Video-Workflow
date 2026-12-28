"""The CI entry point must fail early when media tools are unavailable."""
import contextlib
import importlib.util
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


ENTRY = Path(__file__).resolve().parents[1] / 'tools' / 'ci_tests.py'
SPEC = importlib.util.spec_from_file_location('ci_tests', ENTRY)
ci_tests = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ci_tests)


class CiPreflightTests(unittest.TestCase):
    def test_missing_media_tools_fail_before_test_discovery(self):
        for missing in (('ffmpeg',), ('ffprobe',), ('ffmpeg', 'ffprobe')):
            with self.subTest(missing=missing), contextlib.redirect_stderr(io.StringIO()) as stderr:
                with patch.object(sys, 'argv', [str(ENTRY), 'timeline']), \
                        patch.object(ci_tests.shutil, 'which',
                                     side_effect=lambda tool: None if tool in missing else tool), \
                        patch.object(ci_tests.unittest.defaultTestLoader, 'discover') as discover:
                    self.assertEqual(ci_tests.main(), 2)
                    discover.assert_not_called()
                self.assertIn('Timeline preflight', stderr.getvalue())
                self.assertTrue(stderr.getvalue().strip().endswith(', '.join(missing)))

