# 仓库与单期目录

本仓库的入口、工具、文档、模板、Skill 和合成演示分别在根目录的 `README.md`、`timeline-engine/`、`docs/`、`templates/`、`skills/`、`examples/`。本机私有记忆运行时目录为 `.workflow-memory/`，已被 `.gitignore` 排除，不属于公共仓库内容。文件来源见 [文件清单](../MANIFEST.md)。

## 单期目录与模板映射

每期在仓库外建立单独工作目录，按阶段和用途复制模板。公共模板保留原文件名，单期使用下列文件名。

| 单期工作文件 | 源模板 |
|---|---|
| `preflight.md` | [PREFLIGHT_REPORT.md](../templates/PREFLIGHT_REPORT.md) |
| `brief.md` | [VIDEO_BRIEF.md](../templates/VIDEO_BRIEF.md) |
| `script.md` | [SCRIPT.md](../templates/SCRIPT.md) |
| `style-guide.md` | [STYLE_GUIDE.md](../templates/STYLE_GUIDE.md) |
| `voice/timeline-lock.md` | [TIMELINE_LOCK.md](../templates/TIMELINE_LOCK.md) |
| `storyboard.md` | [STORYBOARD.md](../templates/STORYBOARD.md) |
| `tool-plan.md` | [TOOL_PLAN.md](../templates/TOOL_PLAN.md) |
| `asset-manifest.csv` | [ASSET_MANIFEST.csv](../templates/ASSET_MANIFEST.csv) |
| `dependency-manifest.csv` | [DEPENDENCY_MANIFEST.csv](../templates/DEPENDENCY_MANIFEST.csv) |
| `audio-plan.md` | [AUDIO_PLAN.md](../templates/AUDIO_PLAN.md) |
| `review.md` | [REVIEW.md](../templates/REVIEW.md) |
| `retrospective.md` | [RETROSPECTIVE.md](../templates/RETROSPECTIVE.md) |
| `HANDOFF_MANIFEST.csv`（交接包根目录） | [HANDOFF_MANIFEST.csv](../templates/HANDOFF_MANIFEST.csv) |

制作期间在单期根目录滚动维护 `retrospective.md`，逐阶段登记实测耗时、实际复用、返工和候选改进；收官时汇总并关联单期私有成本账本。复杂选题可另建 `research.md`。填好的创作者口播风格档案属于私有资料，另行保管。

按需创建素材、录音、引擎和输出目录。私人录音、字幕、日志和成片应留在单期目录，未经授权不加入公开仓库。项目记忆与失败经验仅保存必要的文字摘要，默认放在 `.workflow-memory/`；需要跨仓库共用时，通过 `AI_VIDEO_WORKFLOW_MEMORY_DIR` 指向仓库外的私有目录。

输出候选应区分样片、全片预览、母版和发布版并标版本；审片记录同时标注对应的脚本、锁定和候选版本。实际布局由本期规模决定，不要求固定引擎目录。
