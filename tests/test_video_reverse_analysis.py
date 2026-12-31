"""Static contract tests for the Skill; fixtures are text, not media validation."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "video-reverse-analysis"
# Retain the original Chinese semantic assertions on the complete reading editions.
# test_video_reverse_analysis_english.py checks the canonical English equivalents.
SKILL = (SKILL_DIR / "SKILL.zh-CN.md").read_text(encoding="utf-8")
REPORT = (SKILL_DIR / "references" / "zh-CN" / "report-format.md").read_text(encoding="utf-8")
PRODUCTION = (ROOT / "skills" / "video-workflow" / "SKILL.zh-CN.md").read_text(encoding="utf-8")


class ReverseAnalysisContractTests(unittest.TestCase):
    def assert_has_tokens(self, text, *tokens):
        for token in tokens:
            with self.subTest(token=token):
                self.assertIn(token, text)

    def test_metadata_and_relative_report_reference(self):
        canonical = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", canonical, re.DOTALL)
        self.assertIsNotNone(match)
        metadata = dict(line.split(": ", 1) for line in match[1].splitlines())
        self.assertEqual(metadata["name"], SKILL_DIR.name)
        self.assertTrue(metadata["description"].strip())
        self.assertIn("skip for ordinary content summaries", metadata["description"])
        self.assertIn("(references/zh-CN/report-format.md)", SKILL)

    def test_twelve_actionable_steps_in_order(self):
        sections = re.split(r"^### C(\d{2}) .+\n", SKILL, flags=re.MULTILINE)
        self.assertEqual(sections[1::2], [f"{n:02}" for n in range(1, 13)])
        for step, body in zip(sections[1::2], sections[2::2]):
            with self.subTest(step=step):
                self.assert_has_tokens(body, "**输入：**", "**动作：**", "**证据与输出：**")
                self.assertRegex(body, r"§\d+")

    def test_mode_selection_and_scope(self):
        modes = dict(re.findall(r"^\| `(QUICK|TARGETED|FULL)` \| (.+) \|$",
                                SKILL, re.MULTILINE))
        self.assertEqual(set(modes), {"QUICK", "TARGETED", "FULL"})
        self.assert_has_tokens(modes["QUICK"], "C01", "C02", "C03 的结构概览")
        self.assert_has_tokens(modes["TARGETED"], "C01", "C02", "C04", "C05/C07")
        self.assertIn("全部 C01–C12", modes["FULL"])
        self.assert_has_tokens(SKILL, "未执行的步骤及原因", "不自动升级为 `FULL`")

    def test_actual_coverage_recorded_independently(self):
        for document in (SKILL, REPORT):
            self.assert_has_tokens(document, "WATCHED_FULL", "WATCHED_PARTIAL",
                                   "FRAME_SAMPLED", "TRANSCRIPT_ONLY", "UNKNOWN")
        self.assert_has_tokens(REPORT, "| Director |", "| Producer |",
                               "区间／速度／媒介", "一方观看不能为另一方补足覆盖",
                               "另一方标 `UNKNOWN`", "不以同一分析者的另一份笔记代签")

    def test_report_sections_and_evidence_traceability(self):
        numbers = re.findall(r"^## (\d+)\. ", REPORT, re.MULTILINE)
        self.assertEqual(numbers, [str(n) for n in range(1, 16)])
        self.assert_has_tokens(REPORT, "实际观察", "工具提取", "客观测量", "技术推测",
                               "创作解释", "UNKNOWN", "证据 ID", "源版本", "帧或附件",
                               "提取／测量方法", "人工复核状态", "双方签署")

    def test_synthetic_prompt_classes_stay_distinct(self):
        example = REPORT.split("### 合成填写示例", 1)[1]
        rows = {}
        for line in example.splitlines():
            if line.startswith(("| 假定", "| 分析者", "| 未取得")):
                cells = [cell.strip().replace("`", "") for cell in line.strip("|").split("|")]
                rows[cells[2]] = (cells[1], *cells[3:6])
        self.assertEqual(rows, {
            "VERBATIM": ("蓝色方块", "SCREEN_VISIBLE", "HUMAN_VERIFIED", "VISIBLE_ONLY"),
            "OCR_EXTRACTED": ("蓝色方决", "OCR_TOOL", "UNVERIFIED", "UNKNOWN"),
            "INFERRED": ("蓝色方块居中，缓慢入画", "ANALYST_RECONSTRUCTION", "UNVERIFIED", "UNKNOWN"),
            "UNKNOWN": ("UNKNOWN", "UNKNOWN", "UNVERIFIED", "UNKNOWN"),
        })

    def test_prompt_source_verification_and_execution_fields(self):
        prompts = REPORT.split("## 5. ", 1)[1].split("## 6. ", 1)[0]
        self.assert_has_tokens(prompts, "`text_class`", "`provenance`",
                               "`verification_status`", "`execution_status`",
                               "CREATOR_SUPPLIED", "SOURCE_PROJECT_FILE", "CONFLICTING",
                               "EXECUTION_VERIFIED", "运行日志", "可见不等于执行",
                               "OCR 不等于人工确认", "原始 OCR 和人工修订稿分列",
                               "被裁切、遮挡的文字标明缺口，不补全")

    def test_source_timebase_and_track_contract(self):
        self.assert_has_tokens(REPORT, "相对源时间", "PTS", "timebase", "轨道",
                               "源零点与转换关系", "[start, end)", "实际显示时间",
                               "毫秒显示不代表毫秒精度")

    def test_stop_degrade_and_private_media_boundaries(self):
        guard = SKILL.split("## 启动、停止与降级", 1)[1].split("## 选择模式", 1)[0]
        self.assert_has_tokens(guard, "版权", "操作授权", "成本上限", "`BLOCKED`",
                               "`UNKNOWN`", "不依赖该项", "原件只读", "获准目录",
                               "私人视频", "完整转录", "私有提示词", "未授权资产不得入库",
                               "仅作为证据记录")

    def test_production_invocation_does_not_bypass_gates(self):
        entry = PRODUCTION.split("## 研究：按需逆向分析", 1)[1].split("\n## ", 1)[0]
        self.assert_has_tokens(entry, "(../video-reverse-analysis/SKILL.zh-CN.md)", "口播",
                               "可见提示词", "普通内容摘要不自动调用", "不新增生产阶段",
                               "不改变原有阶段门、审批或记忆恢复规则", "Creator 决定采用",
                               "style-guide.md", "storyboard.md", "tool-plan.md",
                               "review.md", "retrospective.md")

    def test_reproduction_and_real_video_validation_stay_separate(self):
        self.assert_has_tokens(SKILL, "未运行只标方案", "两条真实诊断视频", "一条未见留出视频",
                               "转为回归样本", "静态、单测与 Skill 运行时检查均不得"
                               "作为真实视频分析能力通过的证据")


if __name__ == "__main__":
    unittest.main()
