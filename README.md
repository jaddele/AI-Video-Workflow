# AI Video Workflow

面向创作者与多 Agent 协作的视频制作工作流候选仓库：从选题、脚本、美术和时间轴到分镜、样片和审片。导演 Agent 负责创意与审美方向，制作执行 Agent 负责技术实现；创作者保留最终决定权。本仓库不规定每期的画面结构，也不是自动出片系统。

## 快速开始

1. 导演 Agent 先阅读 [Director Agent — Read First](docs/DIRECTOR_READ_FIRST.md)，再阅读 [生产流程与阶段门](docs/02-production-workflow.md)，按需复制 [模板](templates/) 到独立单期工作目录。
2. 制作执行 Agent 按需使用 [Video Workflow Skill](skills/video-workflow/SKILL.md)。若当前使用 Codex，将该目录放入所用 Codex 环境的技能目录，或提供文件路径；其加载方式以当前环境为准。该 Skill 负责执行，不授予执行 Agent 创意导演权。
3. 开始制作、跨 Agent 交接或调用新工具前，先按 [制作前预检](docs/16-production-preflight.md) 填写单期 [预检记录模板](templates/PREFLIGHT_REPORT.md)。
4. 使用 [Timeline Engine](timeline-engine/README.md) 将已锁定的音频和 SRT 转为音频片段、字幕、JavaScript 和报告。需要 Python 3.10+、本机 FFmpeg 与 ffprobe，无额外 Python 包。默认拒绝覆盖已有输出；明确允许覆盖时使用 `--force`。`--config` 相对启动目录，配置文件内部的相对路径相对配置文件所在目录。
5. 首次使用时可运行 `python tools/workflow_memory.py init` 初始化本机私有记忆；随后 [能力发现器](tools/capability_discovery.py) 一条命令同时检索项目记忆、失败经验和能力目录：`python tools/capability_discovery.py "spatial motion graphics"`。本地命中时不联网；无能力目录命中时才搜索 GitHub，并将结果缓存 7 天。
6. 使用 [合成演示](examples/synthetic-timeline/README.md) 验证生成和非顺序 seek；演示是时间轴交互，不是成片渲染器。
7. 依据 [成本与权限](docs/05-cost-and-permission.md)、[许可与署名](docs/09-license-and-attribution.md) 管理实际工具与素材。

其他入口：[导演 Agent 阅读入口](docs/DIRECTOR_READ_FIRST.md) · [科普知识型短视频格式档案](docs/formats/educational-explainer.md) · [公开未来路线图](docs/FUTURE_DEVELOPMENT_BACKLOG.md) · [配乐分析与音效设计](docs/14-audio-direction-and-sound-design.md) · [音频方案模板](templates/AUDIO_PLAN.md) · [创作者口播风格档案](docs/13-creator-voice-profile.md) · [风格档案模板](templates/CREATOR_VOICE_PROFILE.md) · [选型资源地图](docs/04-resource-map.md) · [项目与失败记忆](docs/11-workflow-memory.md) · [观众互动与悬念设计](docs/12-audience-interaction-design.md) · [质量检查](docs/08-quality-gates.md) · [交接完整性校验](docs/15-handoff-integrity.md) · [交接清单模板](templates/HANDOFF_MANIFEST.csv) · [文件来源](MANIFEST.md) · [隐私与许可证检查](PRIVACY_LICENSE_REVIEW.md) · [发布准备检查](RELEASE_READINESS.md) · [最终发布报告](FINAL_RELEASE_REPORT.md)。

## 当前边界

Timeline Engine 的测试使用合成数据。已有样片使用历史配置和 JavaScript 接口，不能直接视为与新引擎兼容；兼容适配不在本仓库候选的当前范围。本仓库不包含私人样片或第三方项目代码、素材，不提供 Asset Manager 或 Motion Engine。

## 许可证

创作者已选择 [MIT License](LICENSE) 授权本仓库自有内容。版权署名为 `Copyright (c) 2026 Jared`。Python、FFmpeg/ffprobe 和仅链接的候选工具保留各自的许可证；详见 [第三方声明](THIRD_PARTY_NOTICES.md)。能力目录中 9 个项目已复核上游 README/许可证，另 11 个仍为候选；复核不代表已经在本工作流中实测。

浏览器视觉验收和 Skill 官方校验仍未完成，详见 [最终发布报告](FINAL_RELEASE_REPORT.md)。
