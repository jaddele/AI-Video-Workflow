# 仓库与单期目录

本仓库的入口、工具、文档、模板、Skill 和合成演示分别在根目录的 README.md、timeline-engine/、docs/、templates/、skills/、examples/。多 Agent 职责入口见 docs/DIRECTOR_READ_FIRST.md；导演 Agent 先从该文件进入，执行 Agent 从 skills/video-workflow/SKILL.md 进入。制作前预检见 docs/16-production-preflight.md。本机私有记忆运行时目录为 .workflow-memory/，已被 .gitignore 排除，不属于公共仓库内容。文件来源见 MANIFEST.md。

## 单期目录与模板映射

每期在仓库外建立独立工作目录。将模板复制为下表所列的单期工作文件名；源模板保留大写，单期工作文件统一使用下表命名，避免大小写或别名混用。

| 单期工作文件 | 源模板 | 用途 |
|---|---|---|
| preflight.md | templates/PREFLIGHT_REPORT.md | 每期/阶段启动前的环境、输入、权限与阻塞检查 |
| brief.md | templates/VIDEO_BRIEF.md | 选题、受众、平台、规格、预算和目标 |
| script.md | templates/SCRIPT.md | 定稿口播、事实核查、互动与悬念 |
| style-guide.md | templates/STYLE_GUIDE.md | 本期美术、视觉层级和动效导演方案 |
| voice/timeline-lock.md | templates/TIMELINE_LOCK.md | 配音、工作 SRT、lock_id 与 SHA-256 |
| storyboard.md | templates/STORYBOARD.md | 镜头时间轴、cue 映射、视觉/动效意图 |
| tool-plan.md | templates/TOOL_PLAN.md | 工具路径、依赖、输出规格、成本与授权 |
| asset-manifest.csv | templates/ASSET_MANIFEST.csv | 素材来源、许可、用途和状态 |
| dependency-manifest.csv | templates/DEPENDENCY_MANIFEST.csv | 软件依赖版本、来源和许可证 |
| audio-plan.md | templates/AUDIO_PLAN.md | BGM/SFX 叙事方向、素材权利和混音 |
| review.md | templates/REVIEW.md | 样片、全片预览和最终发布版审片历史 |
| HANDOFF_MANIFEST.csv | templates/HANDOFF_MANIFEST.csv | 多文件跨 Agent/设备交接的文件完整性清单 |

复杂选题可另建 research.md；项目结束后可另建 retrospective.md。这两份文件目前没有独立模板，不要求每期都创建。CREATOR_VOICE_PROFILE.md 是可选的私人档案模板；填写后的个人档案必须保存在私有目录，不得提交公开仓库。

按需创建 assets/、voice/、engine/、output/、reviews/ 等目录。私人录音、字幕、日志和成片应留在单期目录，未经授权不加入公开仓库。项目记忆与失败经验仅保存必要的文字摘要，默认放在 .workflow-memory/；需要跨仓库共用时，通过 AI_VIDEO_WORKFLOW_MEMORY_DIR 指向仓库外的私有目录。

输出候选应区分样片、全片预览、母版和发布版并标版本；审片记录同时标注对应的脚本、锁定和候选版本。实际布局由本期规模决定，不要求固定引擎目录。跨 Agent 多文件交接按 docs/15-handoff-integrity.md 执行。
