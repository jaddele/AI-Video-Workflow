<a id="repository-and-episode-directories"></a>
# 仓库与单期目录

> [English](../07-repository-structure.md) | 简体中文（完整译本；英文为唯一规范源）

本仓库的入口、工具、文档、模板、Skill 和合成演示分别在根目录的 `README.md`、`timeline-engine/`、`docs/`、`templates/`、`skills/`、`examples/`。可选的本机项目缓存目录为 `.workflow-memory/`，已被 `.gitignore` 排除，不属于公共仓库内容。文件来源见 [文件清单](../../MANIFEST.zh-CN.md)。

每期在仓库外建立单独工作目录，按需将 `templates/VIDEO_BRIEF.md`、`SCRIPT.md`、`STYLE_GUIDE.md`、`TIMELINE_LOCK.md`、`STORYBOARD.md`、`TOOL_PLAN.md`、`REVIEW.md` 及两份清单模板复制为可编辑文件。按需创建素材、录音、引擎和输出目录。私人录音、字幕、日志和成片应留在单期目录，未经授权不加入公开仓库。显式授权后，项目与失败缓存仅保存必要的文字摘要，默认放在 `.workflow-memory/`；需要跨仓库共用时，通过 `AI_VIDEO_WORKFLOW_MEMORY_DIR` 指向仓库外的授权目录。这不会启用私人远端接入或同步。

输出候选应区分样片、全片预览、母版和发布版并标版本；审片记录同时标注对应的脚本、锁定和候选版本。实际布局由本期规模决定，不要求固定引擎目录。
