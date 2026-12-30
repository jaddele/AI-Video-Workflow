"""Document coverage/link regressions and real bilingual storyboard parsing."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import check_documentation as docs


class DocumentationLocalizationTests(unittest.TestCase):
    def test_complete_repository_documentation(self):
        errors, _ = docs.validate(ROOT)
        self.assertEqual(errors, [])

    def test_checker_rejects_missing_translation_drift_links_and_language_routing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'docs').mkdir()
            original = {
                'README.md': '# Entry\n\n[Chinese](README.zh-CN.md)\n[Guide](guide.md#details)\n',
                'README.zh-CN.md': '# 入口\n\n[English](README.md)\n[指南](guide.zh-CN.md#details)\n',
                'guide.md': '# Guide\n\n[Chinese](guide.zh-CN.md)\n\n## Details\n\nRequired evidence.\n',
                'guide.zh-CN.md': '# 指南\n\n[English](guide.md)\n\n<a id="details"></a>\n## 细节\n\n必需证据。\n',
                'notice.md': '# Historical notice\n\nOriginal evidence.\n',
            }
            def reset():
                for name, value in original.items():
                    (root / name).write_text(value, encoding='utf-8')
                data = {'pairs': [], 'exceptions': [{'path': 'notice.md', 'reason': 'historical', 'sha256': docs.digest(root / 'notice.md')}]}
                for name in ('README', 'guide'):
                    data['pairs'].append({'canonical': name+'.md', 'zh_CN': name+'.zh-CN.md',
                                          'canonical_sha256': docs.digest(root/(name+'.md')),
                                          'translation_sha256': docs.digest(root/(name+'.zh-CN.md'))})
                (root/'docs/documentation-map.json').write_text(json.dumps(data), encoding='utf-8')
            reset()
            self.assertEqual(docs.validate(root)[0], [])
            for replacement, expected in [
                (original['README.md'].replace('#details', '#absent'), 'missing anchor'),
                (original['README.md'].replace('guide.md#details', 'missing.md'), 'missing link'),
                (original['README.md'].replace('guide.md#details', 'guide.zh-CN.md#details'), 'English navigation'),
                (original['README.md']+'\n未经翻译的正文。\n', 'Chinese prose'),
            ]:
                with self.subTest(expected=expected):
                    reset()
                    (root/'README.md').write_text(replacement, encoding='utf-8')
                    errors, _ = docs.validate(root)
                    self.assertTrue(any(expected in e for e in errors), errors)
                    self.assertTrue(any('digest mismatch' in e for e in errors), errors)
            reset()
            (root/'README.zh-CN.md').write_text(
                original['README.zh-CN.md'].replace('guide.zh-CN.md#details', 'guide.md#details'),
                encoding='utf-8')
            self.assertTrue(any('Chinese navigation' in e for e in docs.validate(root)[0]))
            reset()
            (root/'guide.zh-CN.md').unlink()
            self.assertTrue(any('missing registered file' in e for e in docs.validate(root)[0]))
            reset()
            (root/'notice.md').write_text('# Rewritten evidence', encoding='utf-8')
            self.assertTrue(any('preserved evidence/notice changed' in e for e in docs.validate(root)[0]))
            reset()
            (root/'unpaired.md').write_text('# New maintained guide', encoding='utf-8')
            self.assertTrue(any('unregistered Markdown' in e for e in docs.validate(root)[0]))

    def test_bilingual_storyboard_machine_interfaces(self):
        sys.path.insert(0, str(ROOT/'timeline-engine'))
        try:
            from storyboard import storyboard_lock_id, main_shots
            example = ROOT/'examples/synthetic-timeline'
            en = (example/'storyboard-v2.md').read_text(encoding='utf-8')
            zh = (example/'zh-CN/storyboard-v2.md').read_text(encoding='utf-8')
            self.assertEqual(storyboard_lock_id(en), 'synthetic-example')
            self.assertEqual(storyboard_lock_id(zh), 'synthetic-example')
            self.assertEqual(list(main_shots(en)), list(main_shots(zh)))
            expected = [('S01', 0, 1250, ['C0011']), ('S02', 1250, 3000, ['C0024'])]
            self.assertEqual(list(main_shots(en)), expected)
            for name in ('templates/STORYBOARD.md', 'templates/zh-CN/STORYBOARD.md'):
                text = (ROOT/name).read_text(encoding='utf-8')
                # Fill only the existing interface field and placeholder row as a user would.
                import re
                text = re.sub(r'^(- .*lock_id.*?[:：])\s*$', r'\1 L01', text, flags=re.M)
                text = re.sub(r'^\| S01 \|.*$', '| S01 | 0 | 1000 | C0001 | | | | | | |', text, flags=re.M)
                self.assertEqual(storyboard_lock_id(text), 'L01')
                self.assertEqual(list(main_shots(text)), [('S01', 0, 1000, ['C0001'])])
        finally:
            sys.path.remove(str(ROOT/'timeline-engine'))


if __name__ == '__main__':
    unittest.main()
