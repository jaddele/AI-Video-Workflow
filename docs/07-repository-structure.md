# 仓库与单期目录

本仓库的入口、工具、文档、模板、Skill 和合成演示分别在根目录的 `README.md`、`timeline-engine/`、`docs/`、`templates/`、`skills/`、`examples/`。多 Agent 职责入口见 `docs/DIRECTOR_READ_FIRST.md`；导演 Agent 先从该文件进入，执行 Agent 从 `skills/video-workflow/SKILL.md` 进入。本机私有记忆运行时目录为 `.workflow-memory/`，已被 `.gitignore` 排除，不属于公共仓库内容。文件来源见 [文件清单](../MANIFEST.md)。

每期在仓库外建立单独工作目录，按需将 `templates/VIDEO_BRIEF.md`、`SCRIPT.md`、`STYLE_GUIDE.md`、`TIMELINE_LOCK.md`、`STORYBOARD.md`、`TOOL_PLAN.md`、`REVIEW.md` 及两份清单模板复制为可编辑文件。按需创建素材、录音、引擎和输出目录。私人录音、字幕、日志和成片应留在单期目录，未经授权不加入公开仓库。项目记忆与失败经验仅保存必要的文字摘要，默认放在 `.workflow-memory/`；需要跨仓库共用时，通过 `AI_VIDEO_WORKFLOW_MEMORY_DIR` 指向仓库外的私有目录。

输出候选应区分样片、全片预览、母版和发布版并标版本；审片记录同时标注对应的脚本、锁定和候选版本。实际布局由本期规模决定，不要求固定引擎目录。
