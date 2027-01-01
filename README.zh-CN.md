# AI Video Workflow

> [English](README.md) | 简体中文（完整译本；英文为唯一规范源）

面向创作者与协作者的视频制作工作流：从选题、脚本、美术和时间轴到分镜、样片和审片。创作者决定内容和视觉方向；工作流不绑定特定 Agent 平台。

本仓库提供制作规范、模板与时间轴预处理工具，可产出经校验的 WAV、字幕和分镜数据。完整视频渲染需要单独配置的下游制作环境。


文档维护：[语言政策](docs/zh-CN/DOCUMENTATION_LANGUAGE_POLICY.md) · [完整双语对应表](docs/zh-CN/DOCUMENTATION_INDEX.md) · [历史原文导读](docs/zh-CN/HISTORICAL_MATERIALS.md)。


<a id="formal-versions"></a>
## 正式版本

[**v0.2.0**](https://github.com/jaddele/AI-Video-Workflow/releases/tag/v0.2.0) 是当前最新正式 Release，也是唯一推荐版本。

[历史 Tag v0.1.0](https://github.com/jaddele/AI-Video-Workflow/tree/v0.1.0) 保留供查阅。

<a id="quick-start"></a>
## 快速开始

<a id="1-solo-lite-route-portable-mode-default"></a>
### 1. 单人 Lite 路径（Portable Mode，默认）

**Brief → Script → Timeline Lock → v2 Candidate → Storyboard → shots.json**

1. 从 [Brief](templates/zh-CN/VIDEO_BRIEF.md) 和 [Script](templates/zh-CN/SCRIPT.md) 确定目标、受众、脚本及拟录版本。录音前完成适用的内容审核并确认。
2. 保存原始录音与 SRT，记录批准的帧率、输入哈希和 [Timeline Lock](templates/zh-CN/TIMELINE_LOCK.md)。用 [Timeline Engine v2](timeline-engine/README.zh-CN.md#v2-exact-time-and-complete-candidates) 从锁定输入生成候选。
3. 按锁定时长写 [Storyboard](templates/zh-CN/STORYBOARD.md)，用 [分镜导出命令](timeline-engine/README.zh-CN.md#validate-storyboard-and-export-render-intervals) 生成并校验 shots.json。遇到改版，重查受影响的锁定、候选和分镜。
4. 单人可以完成这些步骤。确有多人交接、收费工具或独立验收需要时，再按下方完整流程启用相应记录。

先按 [安装与复验](docs/zh-CN/21-install-and-verify.md) 准备 Python 3.10 或更新版本，以及可从 PATH 调用的 FFmpeg 和 ffprobe。验明三个命令后，从仓库根运行合成示例。

```text
python --version
ffmpeg -version
ffprobe -version
python examples/synthetic-timeline/generate.py --v2 --output examples/synthetic-timeline/generated
```

命令生成新目录、v2 候选和 shots.json，并复验输出。重跑时选新的空闲目标路径。手动流程可以直接使用本文档与 CLI。需要 Skill 时，按 [安装、发现与激活](docs/zh-CN/21-install-and-verify.md#skill-installation-discovery-and-activation) 选择对应宿主，再从仓库根定位制作规范。

<a id="2-standalone-video-reverse-analysis-skill"></a>
### 2. 独立使用 Video Reverse Analysis Skill

复制 [Video Reverse Analysis Skill](skills/video-reverse-analysis/SKILL.md) 整个目录（包括 `references/`）到获准位置，使用当前平台支持的加载方式，或直接提供 `SKILL.md` 路径。`SKILL.md` 是实际执行入口；[SKILL.zh-CN.md](skills/video-reverse-analysis/SKILL.zh-CN.md) 仅供中文阅读。提供获准视频、分析问题、允许的操作及报告目录。Skill 从自身目录读取[英文规范报告格式](skills/video-reverse-analysis/references/report-format.md)；[中文报告格式](skills/video-reverse-analysis/references/zh-CN/report-format.md) 是独立的本地化阅读入口。无需生产仓库、私人记忆或制作预检。

<a id="3-full-production-workflow-portable-mode-default"></a>
### 3. 使用完整制作工作流（Portable Mode，默认）

1. 执行时读取根目录英文权威入口 [AGENTS.md](AGENTS.md)；[AGENTS.zh-CN.md](AGENTS.zh-CN.md) 是中文阅读译本。使用公开规范、模板与当前项目文件，不查找私人记忆、其他对话或个人资料。没有私人记忆不是阻塞项。创作者（Creator）确定目标、授权与最终验收；制片（Producer）组织项目、协调资源、执行工程并留存技术证据；导演（Director）负责选题、叙事、事实表达、视觉与声音；审查者（Reviewer）独立核验风险与验收证据。缺少独立审查时如实记录。
2. Director 从 [Director Read First](docs/zh-CN/DIRECTOR_READ_FIRST.md) 进入，按 [生产流程与阶段门](docs/zh-CN/02-production-workflow.md) 确认当前阶段。开始制作或阶段交接前，按 [制作前预检](docs/zh-CN/16-production-preflight.md) 填写 [预检记录](templates/zh-CN/PREFLIGHT_REPORT.md)。按需复制 [模板](templates/zh-CN) 到独立单期工作目录。
3. Producer 实际加载 [Video Workflow Skill](skills/video-workflow/SKILL.md)，按当前平台支持的方式加载，或直接提供该文件路径；[SKILL.zh-CN.md](skills/video-workflow/SKILL.zh-CN.md) 供中文阅读。单期制作需要逆向分析时，按英文规范源 [Integrated Production](skills/video-reverse-analysis/SKILL.md#integrated-production) 接入已有阶段门。
4. 使用 [Timeline Engine](timeline-engine/README.zh-CN.md) 将已锁定的音频和 SRT 转为音频片段、字幕、JavaScript 和报告。需要 Python 3.10 或更新版本以及本机 FFmpeg、ffprobe。引擎使用 Python 标准库。默认拒绝覆盖已有输出；明确允许覆盖时使用 `--force`。`--config` 相对启动目录，配置文件内部的相对路径相对配置文件所在目录。
5. [能力发现器](tools/capability_discovery.py) 默认使用公开目录和公开搜索缓存：`python tools/capability_discovery.py "motion graphics" --offline`。获准联网时可去掉 `--offline`，目录无命中才搜索 GitHub 上的公开候选；不读取私人记忆。
6. 使用 [合成演示](examples/synthetic-timeline/zh-CN/README.md) 验证生成和非顺序 seek；演示是时间轴交互，不是成片渲染器。
7. 依据 [成本与权限](docs/zh-CN/05-cost-and-permission.md)、[许可与署名](docs/zh-CN/09-license-and-attribution.md) 管理实际工具与素材。

<a id="4-optional-private-memory-extension-personal-mode"></a>
### 4. 可选的私人记忆扩展（Personal Mode）

如需个性化上下文，在宿主中授权自己的私人 Git 远端，按[接入契约](docs/zh-CN/19-personal-memory-integration.md)维护远端清单。清单缺失或禁用时继续 Portable。远端不可用仅阻塞确实依赖私人上下文的工作。本机缓存不启用恢复。公共贡献与版本维护见[治理规范](docs/zh-CN/18-knowledge-evolution-governance.md)。

其他入口：[公开未来路线图](docs/zh-CN/FUTURE_DEVELOPMENT_BACKLOG.md) · [配乐分析与音效设计](docs/zh-CN/14-audio-direction-and-sound-design.md) · [音频方案模板](templates/zh-CN/AUDIO_PLAN.md) · [创作者口播风格档案](docs/zh-CN/13-creator-voice-profile.md) · [风格档案模板](templates/zh-CN/CREATOR_VOICE_PROFILE.md) · [选型资源地图](docs/zh-CN/04-resource-map.md) · [项目与失败记忆](docs/zh-CN/11-workflow-memory.md) · [观众互动与悬念设计](docs/zh-CN/12-audience-interaction-design.md) · [质量检查](docs/zh-CN/08-quality-gates.md) · [真实项目消费者验收](docs/zh-CN/22-real-consumer-acceptance.md) · [交接完整性校验](docs/zh-CN/15-handoff-integrity.md) · [交接清单模板](templates/HANDOFF_MANIFEST.csv) · [文件来源](MANIFEST.zh-CN.md) · [历史证据与声明导读](docs/zh-CN/HISTORICAL_MATERIALS.md)。

维护者见 [代码审查与发布门](docs/zh-CN/20-code-review-and-release-gates.md)，记录 PR head、测试合并提交与实际 main Push 的各自证据。

<a id="local-validation-and-ci"></a>
## 本地验证与 CI

在仓库根运行 `python -B tools/ci_tests.py workflow` 和 `python -B tools/ci_tests.py timeline`。第二条命令预检 FFmpeg 和 ffprobe。[安装与复验](docs/zh-CN/21-install-and-verify.md) 说明三平台的媒体工具安装和缺失影响。合成示例的逐步复验见 [示例说明](examples/synthetic-timeline/zh-CN/README.md#v2-candidate-and-storyboard)。

公开 v2 示例使用 440 Hz 合成音频、两条虚构字幕和两个镜头（共 90 帧），验证候选时间轴和分镜数据的生成与校验。部分 Skill 检查仅对文档做文本断言，例如 `video_reverse_analysis` 的检查不执行视频逆向分析。Workflow 测试结果仅覆盖套件中的检查项。

[Python tests](.github/workflows/python-tests.yml) 是 CI 权威入口。它区分行为、集成、Schema 契约及文档检查。最低支持 Python 3.10。v0.2.0 对应提交 36f0474db20396773c93b3e973891d7194e8e5e2 的 [main Push 运行 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) 通过全部六项托管作业，覆盖 Ubuntu 24.04 和 Windows Server 2022 上的 Python 3.10、3.11、3.14。Python 3.12、3.13 不在该矩阵中。

<a id="current-boundaries"></a>
## 当前边界

Timeline Engine 的测试使用合成数据。真实口播录音和长素材的公开端到端生产验证仍待完成。已有样片使用历史配置和 JavaScript 接口，与新引擎的兼容性需单独验证。本仓库不包含私人样片或第三方项目代码、素材，不提供 Asset Manager 或 Motion Engine。

<a id="license"></a>
## 许可证

创作者已选择 [MIT License](LICENSE) 授权本仓库自有内容。版权署名为 `Copyright (c) 2026 Jared`。Python、FFmpeg/ffprobe 和仅链接的候选工具保留各自的许可证；详见 [第三方声明](THIRD_PARTY_NOTICES.md)。能力目录中 9 个项目已复核上游 README/许可证，另 11 个仍为候选；复核不代表已经在本工作流中实测。

浏览器视觉验收和 Skill 官方校验仍缺少公开验证证据。此前的验证范围见[历史证据导读](docs/zh-CN/HISTORICAL_MATERIALS.md)。


<a id="production-approval-boundary"></a>
## 生产批准边界

生产使用 `storyboard.py` 时必须带 `--require-approval`，并同时传入 `--approval`、`--audio` 和 `--srt`。批准记录必须来自项目获授权的批准流程。校验器检查一致性和哈希，不能认证批准人的身份。合成示例可以省略批准，此时 `approval_sha256` 为 `null`。这类导出不能由 `load_production_shots` 加载。生产消费者应使用权威输入调用该函数，并消费它返回的数据。

候选校验会捕获文件内容和身份，用相同生成函数核对派生字幕与报告，并在返回前重新核查路径。消费者必须使用已验证快照，或在使用前重新验证；文件在验证后仍可能变化。目录检查覆盖候选根目录、`artifacts` 及它们的直接文件，拒绝 Windows 重解析点和 POSIX 符号链接。候选根目录之外的父目录仍由调用方负责。
