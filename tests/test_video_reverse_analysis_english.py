"""Canonical English equivalents of all eleven retained Chinese Skill test methods."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / 'skills/video-reverse-analysis'
SKILL = (SKILL_DIR / 'SKILL.md').read_text(encoding='utf-8')
REPORT = (SKILL_DIR / 'references/report-format.md').read_text(encoding='utf-8')
PRODUCTION = (ROOT / 'skills/video-workflow/SKILL.md').read_text(encoding='utf-8')


class ReverseAnalysisEnglishContractTests(unittest.TestCase):
    def assert_has_tokens(self, text, *tokens):
        for token in tokens:
            with self.subTest(token=token):
                self.assertIn(token, text)

    def test_metadata_and_relative_report_reference(self):
        match = re.match(r'\A---\n(.*?)\n---\n', SKILL, re.S)
        self.assertIsNotNone(match)
        metadata = dict(line.split(': ', 1) for line in match[1].splitlines())
        self.assertEqual(metadata['name'], SKILL_DIR.name)
        self.assertTrue(metadata['description'].strip())
        self.assertIn('skip for ordinary content summaries', metadata['description'])
        self.assertIn('(references/report-format.md)', SKILL)

    def test_twelve_actionable_steps_in_order(self):
        sections = re.split(r'^### C(\d{2}) .+\n', SKILL, flags=re.M)
        self.assertEqual(sections[1::2], [f'{n:02}' for n in range(1, 13)])
        for step, body in zip(sections[1::2], sections[2::2]):
            with self.subTest(step=step):
                self.assert_has_tokens(body, '**Input:**', '**Action:**', '**Evidence and output:**')
                self.assertRegex(body, r'§\d+')

    def test_mode_selection_and_scope(self):
        modes = dict(re.findall(r'^\| `(QUICK|TARGETED|FULL)` \| (.+) \|$', SKILL, re.M))
        self.assertEqual(set(modes), {'QUICK', 'TARGETED', 'FULL'})
        self.assert_has_tokens(modes['QUICK'], 'C01', 'C02', 'C03 structural overview')
        self.assert_has_tokens(modes['TARGETED'], 'C01', 'C02', 'C04', 'C05/C07')
        self.assertIn('all C01–C12', modes['FULL'])
        self.assert_has_tokens(SKILL, 'unexecuted steps and reasons', 'do not automatically invoke this Skill or upgrade to `FULL`')

    def test_actual_coverage_recorded_independently(self):
        for document in (SKILL, REPORT):
            self.assert_has_tokens(document, 'WATCHED_FULL', 'WATCHED_PARTIAL', 'FRAME_SAMPLED', 'TRANSCRIPT_ONLY', 'UNKNOWN')
        self.assert_has_tokens(REPORT, '| Director |', '| Producer |', 'Interval / speed / medium',
                               "one party's viewing cannot fill the other's coverage",
                               'mark the other party `UNKNOWN`',
                               'another note by the same analyst cannot substitute for a second signature')

    def test_report_sections_and_evidence_traceability(self):
        self.assertEqual(re.findall(r'^## (\d+)\. ', REPORT, re.M), [str(n) for n in range(1, 16)])
        self.assert_has_tokens(REPORT, 'actual observation', 'tool extraction', 'objective measurement',
                               'technical inference', 'creative interpretation', 'UNKNOWN',
                               'Evidence ID', 'Source version', 'Frame / attachment',
                               'Extraction / measurement method', 'Human verification status',
                               "both parties' signatures")

    def test_synthetic_prompt_classes_stay_distinct(self):
        example = REPORT.split('### Synthetic filled example', 1)[1]
        rows = {}
        for line in example.splitlines():
            if line.startswith(('| Assumed', "| Analyst's", '| Actual execution')):
                cells = [cell.strip().replace('`', '') for cell in line.strip('|').split('|')]
                rows[cells[2]] = (cells[1], *cells[3:6])
        # Exact quoted source evidence and its deliberate OCR error are not translated.
        self.assertEqual(rows, {
            'VERBATIM': ('蓝色方块', 'SCREEN_VISIBLE', 'HUMAN_VERIFIED', 'VISIBLE_ONLY'),
            'OCR_EXTRACTED': ('蓝色方决', 'OCR_TOOL', 'UNVERIFIED', 'UNKNOWN'),
            'INFERRED': ('蓝色方块居中，缓慢入画', 'ANALYST_RECONSTRUCTION', 'UNVERIFIED', 'UNKNOWN'),
            'UNKNOWN': ('UNKNOWN', 'UNKNOWN', 'UNVERIFIED', 'UNKNOWN'),
        })

    def test_prompt_source_verification_and_execution_fields(self):
        prompts = REPORT.split('## 5. ', 1)[1].split('## 6. ', 1)[0]
        self.assert_has_tokens(prompts, '`text_class`', '`provenance`', '`verification_status`', '`execution_status`',
                               'CREATOR_SUPPLIED', 'SOURCE_PROJECT_FILE', 'CONFLICTING', 'EXECUTION_VERIFIED',
                               'execution logs', 'Visibility does not prove execution', 'OCR is not human confirmation',
                               'Keep raw OCR and human revisions in separate columns',
                               'Mark gaps in cropped/occluded text; do not complete them')

    def test_source_timebase_and_track_contract(self):
        self.assert_has_tokens(REPORT, 'source-relative time', 'PTS', 'timebase', 'track',
                               'source zero and conversion', '[start, end)', 'actual presentation time',
                               'Millisecond display does not imply millisecond precision')

    def test_stop_degrade_and_private_media_boundaries(self):
        guard = SKILL.split('## Startup, stopping and degradation', 1)[1].split('## Select mode', 1)[0]
        self.assert_has_tokens(guard, 'copyright', 'operation authorization', 'cost cap', '`BLOCKED`', '`UNKNOWN`',
                               'independent of them', 'originals read-only', 'authorized directories', 'private video',
                               'full transcripts', 'private prompts', 'unauthorized assets must not enter the repository',
                               'only as evidence')

    def test_production_invocation_does_not_bypass_gates(self):
        entry = PRODUCTION.split('## Research: on-demand reverse analysis', 1)[1].split('\n## ', 1)[0]
        self.assert_has_tokens(entry, '(../video-reverse-analysis/SKILL.md)', 'narration', 'visible-prompt',
                               'Ordinary content summaries do not automatically invoke', 'add no production stages',
                               'do not change existing gates, approvals or memory recovery rules',
                               'Creator decides adoption', 'style-guide.md', 'storyboard.md', 'tool-plan.md',
                               'review.md', 'retrospective.md')

    def test_reproduction_and_real_video_validation_stay_separate(self):
        self.assert_has_tokens(SKILL, 'Unexecuted work is a plan only', 'two real diagnostic videos',
                               'one unseen holdout video', 'convert it to a regression sample',
                               'Static, unit and Skill runtime checks must never serve as evidence of passing real-video analysis capability')


if __name__ == '__main__':
    unittest.main()
