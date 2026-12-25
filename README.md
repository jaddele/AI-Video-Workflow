# AI Video Workflow

面向创作者与协作者的视频制作工作流：从选题、脚本、美术和时间轴到分镜、样片和审片。创作者决定内容和视觉方向；工作流不绑定特定 Agent 平台。

## 快速开始

### 1. 独立使用 Video Reverse Analysis Skill

复制 [Video Reverse Analysis Skill](skills/video-reverse-analysis/) 整个目录（包括 `references/`）到获准位置，使用当前平台支持的加载方式，或直接提供 `SKILL.md` 路径。提供获准视频、分析问题、允许的操作及报告目录。Skill 从自身目录读取[报告格式](skills/video-reverse-analysis/references/report-format.md)；无需生产仓库、私人记忆或制作预检。

### 2. 使用完整制作工作流（Portable Mode，默认）

1. 读取根目录 [AGENTS.md](AGENTS.md)。使用公开规范、模板与当前项目文件，不查找私人记忆、其他对话或个人资料。没有私人记忆不是阻塞项。创作者（Creator）确定目标、授权与最终验收；制片（Producer）组织项目、协调资源、执行工程并留存技术证据；导演（Director）负责选题、叙事、事实表达、视觉与声音；审查者（Reviewer）独立核验风险与验收证据。缺少独立审查时如实记录。
2. Director 从 [Director Read First](docs/DIRECTOR_READ_FIRST.md) 进入，按 [生产流程与阶段门](docs/02-production-workflow.md) 确认当前阶段。开始制作或阶段交接前，按 [制作前预检](docs/16-production-preflight.md) 填写 [预检记录](templates/PREFLIGHT_REPORT.md)。按需复制 [模板](templates/) 到独立单期工作目录。
3. Producer 使用 [Video Workflow Skill](skills/video-workflow/SKILL.md)，按当前平台支持的方式加载，或直接提供文件路径。单期制作需要逆向分析时，按 [Integrated Production](skills/video-reverse-analysis/SKILL.md#integrated-production) 接入已有阶段门。
4. 使用 [Timeline Engine](timeline-engine/README.md) 将已锁定的音频和 SRT 转为音频片段、字幕、JavaScript 和报告。需要 Python 3.10+、本机 FFmpeg 与 ffprobe，无额外 Python 包。默认拒绝覆盖已有输出；明确允许覆盖时使用 `--force`。`--config` 相对启动目录，配置文件内部的相对路径相对配置文件所在目录。
5. [能力发现器](tools/capability_discovery.py) 默认使用公开目录和公开搜索缓存：`python tools/capability_discovery.py "motion graphics" --offline`。获准联网时可去掉 `--offline`，目录无命中才搜索 GitHub 上的公开候选；不读取私人记忆。
6. 使用 [合成演示](examples/synthetic-timeline/README.md) 验证生成和非顺序 seek；演示是时间轴交互，不是成片渲染器。
7. 依据 [成本与权限](docs/05-cost-and-permission.md)、[许可与署名](docs/09-license-and-attribution.md) 管理实际工具与素材。

### 3. 可选的私人记忆扩展（Personal Mode）

如需个性化上下文，在宿主中授权自己的私人 Git 远端，按[接入契约](docs/19-personal-memory-integration.md)维护远端清单。清单缺失或禁用时继续 Portable。远端不可用仅阻塞确实依赖私人上下文的工作。本机缓存不启用恢复。公共贡献与版本维护见[治理规范](docs/18-knowledge-evolution-governance.md)。

其他入口：[公开未来路线图](docs/FUTURE_DEVELOPMENT_BACKLOG.md) · [配乐分析与音效设计](docs/14-audio-direction-and-sound-design.md) · [音频方案模板](templates/AUDIO_PLAN.md) · [创作者口播风格档案](docs/13-creator-voice-profile.md) · [风格档案模板](templates/CREATOR_VOICE_PROFILE.md) · [选型资源地图](docs/04-resource-map.md) · [项目与失败记忆](docs/11-workflow-memory.md) · [观众互动与悬念设计](docs/12-audience-interaction-design.md) · [质量检查](docs/08-quality-gates.md) · [交接完整性校验](docs/15-handoff-integrity.md) · [交接清单模板](templates/HANDOFF_MANIFEST.csv) · [文件来源](MANIFEST.md) · [隐私与许可证检查](PRIVACY_LICENSE_REVIEW.md) · [发布准备检查](RELEASE_READINESS.md) · [最终发布报告](FINAL_RELEASE_REPORT.md)。

## 当前边界

当前为工程审查候选。推荐版本仅允许三种状态：① 有正式 Release；② 无 Release，但存在符合公开条件并经维护者接受的推荐 Commit；③ 两者皆无时明确标注“暂无推荐版本”。本仓库当前尚无正式 Release 或经维护者接受的推荐 Commit，故标注“暂无推荐版本”。使用前可自行固定所审查的提交，但不得将其称为项目推荐版本；后续按治理规范列出最近三个正式版本及唯一推荐版本。

Timeline Engine 的测试使用合成数据。已有样片使用历史配置和 JavaScript 接口，不能直接视为与新引擎兼容；兼容适配不在本仓库候选的当前范围。本仓库不包含私人样片或第三方项目代码、素材，不提供 Asset Manager 或 Motion Engine。

## 许可证

创作者已选择 [MIT License](LICENSE) 授权本仓库自有内容。版权署名为 `Copyright (c) 2026 Jared`。Python、FFmpeg/ffprobe 和仅链接的候选工具保留各自的许可证；详见 [第三方声明](THIRD_PARTY_NOTICES.md)。能力目录中 9 个项目已复核上游 README/许可证，另 11 个仍为候选；复核不代表已经在本工作流中实测。

浏览器视觉验收和 Skill 官方校验仍未完成，详见 [最终发布报告](FINAL_RELEASE_REPORT.md)。
