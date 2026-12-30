# AI Video Workflow

面向创作者与协作者的视频制作工作流：从选题、脚本、美术和时间轴到分镜、样片和审片。创作者决定内容和视觉方向；工作流不绑定特定 Agent 平台。

本仓库提供制作规范、模板与时间轴预处理工具，可产出经校验的 WAV、字幕和分镜数据。完整视频渲染需要单独配置的下游制作环境。

## 正式版本

[**v0.2.0**](https://github.com/jaddele/AI-Video-Workflow/releases/tag/v0.2.0) 是当前最新正式 Release，也是唯一推荐版本。

[历史 Tag v0.1.0](https://github.com/jaddele/AI-Video-Workflow/tree/v0.1.0) 保留供查阅。

## 快速开始

### 1. 单人 Lite 路径（Portable Mode，默认）

**Brief → Script → Timeline Lock → v2 Candidate → Storyboard → shots.json**

1. 从 [Brief](templates/VIDEO_BRIEF.md) 和 [Script](templates/SCRIPT.md) 确定目标、受众、脚本及拟录版本。录音前完成适用的内容审核并确认。
2. 保存原始录音与 SRT，记录批准的帧率、输入哈希和 [Timeline Lock](templates/TIMELINE_LOCK.md)。用 [Timeline Engine v2](timeline-engine/README.md#v2精确时间与完整候选) 从锁定输入生成候选。
3. 按锁定时长写 [Storyboard](templates/STORYBOARD.md)，用 [分镜导出命令](timeline-engine/README.md#校验分镜与导出渲染区间) 生成并校验 shots.json。遇到改版，重查受影响的锁定、候选和分镜。
4. 单人可以完成这些步骤。确有多人交接、收费工具或独立验收需要时，再按下方完整流程启用相应记录。

先按 [安装与复验](docs/21-install-and-verify.md) 准备 Python 3.10 或更新版本，以及可从 PATH 调用的 FFmpeg 和 ffprobe。验明三个命令后，从仓库根运行合成示例。

```text
python --version
ffmpeg -version
ffprobe -version
python examples/synthetic-timeline/generate.py --v2 --output examples/synthetic-timeline/generated
```

命令生成新目录、v2 候选和 shots.json，并复验输出。重跑时选新的空闲目标路径。手动流程可以直接使用本文档与 CLI。需要 Skill 时，按 [安装、发现与激活](docs/21-install-and-verify.md#skill-的安装发现与激活) 选择对应宿主，再从仓库根定位制作规范。

### 2. 独立使用 Video Reverse Analysis Skill

复制 [Video Reverse Analysis Skill](skills/video-reverse-analysis/) 整个目录（包括 `references/`）到获准位置，使用当前平台支持的加载方式，或直接提供 `SKILL.md` 路径。提供获准视频、分析问题、允许的操作及报告目录。Skill 从自身目录读取[报告格式](skills/video-reverse-analysis/references/report-format.md)；无需生产仓库、私人记忆或制作预检。

### 3. 使用完整制作工作流（Portable Mode，默认）

1. 读取根目录 [AGENTS.md](AGENTS.md)。使用公开规范、模板与当前项目文件，不查找私人记忆、其他对话或个人资料。没有私人记忆不是阻塞项。创作者（Creator）确定目标、授权与最终验收；制片（Producer）组织项目、协调资源、执行工程并留存技术证据；导演（Director）负责选题、叙事、事实表达、视觉与声音；审查者（Reviewer）独立核验风险与验收证据。缺少独立审查时如实记录。
2. Director 从 [Director Read First](docs/DIRECTOR_READ_FIRST.md) 进入，按 [生产流程与阶段门](docs/02-production-workflow.md) 确认当前阶段。开始制作或阶段交接前，按 [制作前预检](docs/16-production-preflight.md) 填写 [预检记录](templates/PREFLIGHT_REPORT.md)。按需复制 [模板](templates/) 到独立单期工作目录。
3. Producer 使用 [Video Workflow Skill](skills/video-workflow/SKILL.md)，按当前平台支持的方式加载，或直接提供文件路径。单期制作需要逆向分析时，按 [Integrated Production](skills/video-reverse-analysis/SKILL.md#integrated-production) 接入已有阶段门。
4. 使用 [Timeline Engine](timeline-engine/README.md) 将已锁定的音频和 SRT 转为音频片段、字幕、JavaScript 和报告。需要 Python 3.10 或更新版本以及本机 FFmpeg、ffprobe。引擎使用 Python 标准库。默认拒绝覆盖已有输出；明确允许覆盖时使用 `--force`。`--config` 相对启动目录，配置文件内部的相对路径相对配置文件所在目录。
5. [能力发现器](tools/capability_discovery.py) 默认使用公开目录和公开搜索缓存：`python tools/capability_discovery.py "motion graphics" --offline`。获准联网时可去掉 `--offline`，目录无命中才搜索 GitHub 上的公开候选；不读取私人记忆。
6. 使用 [合成演示](examples/synthetic-timeline/README.md) 验证生成和非顺序 seek；演示是时间轴交互，不是成片渲染器。
7. 依据 [成本与权限](docs/05-cost-and-permission.md)、[许可与署名](docs/09-license-and-attribution.md) 管理实际工具与素材。

### 4. 可选的私人记忆扩展（Personal Mode）

如需个性化上下文，在宿主中授权自己的私人 Git 远端，按[接入契约](docs/19-personal-memory-integration.md)维护远端清单。清单缺失或禁用时继续 Portable。远端不可用仅阻塞确实依赖私人上下文的工作。本机缓存不启用恢复。公共贡献与版本维护见[治理规范](docs/18-knowledge-evolution-governance.md)。

其他入口：[公开未来路线图](docs/FUTURE_DEVELOPMENT_BACKLOG.md) · [配乐分析与音效设计](docs/14-audio-direction-and-sound-design.md) · [音频方案模板](templates/AUDIO_PLAN.md) · [创作者口播风格档案](docs/13-creator-voice-profile.md) · [风格档案模板](templates/CREATOR_VOICE_PROFILE.md) · [选型资源地图](docs/04-resource-map.md) · [项目与失败记忆](docs/11-workflow-memory.md) · [观众互动与悬念设计](docs/12-audience-interaction-design.md) · [质量检查](docs/08-quality-gates.md) · [真实项目消费者验收](docs/22-real-consumer-acceptance.md) · [交接完整性校验](docs/15-handoff-integrity.md) · [交接清单模板](templates/HANDOFF_MANIFEST.csv) · [文件来源](MANIFEST.md) · [隐私与许可证检查](PRIVACY_LICENSE_REVIEW.md) · [历史发布准备检查](RELEASE_READINESS.md) · [历史发布报告](FINAL_RELEASE_REPORT.md)。

维护者见 [代码审查与发布门](docs/20-code-review-and-release-gates.md)，记录 PR head、测试合并提交与实际 main Push 的各自证据。

## 本地验证与 CI

在仓库根运行 `python -B tools/ci_tests.py workflow` 和 `python -B tools/ci_tests.py timeline`。第二条命令预检 FFmpeg 和 ffprobe。[安装与复验](docs/21-install-and-verify.md) 说明三平台的媒体工具安装和缺失影响。合成示例的逐步复验见 [示例说明](examples/synthetic-timeline/README.md#v2-候选与分镜)。

公开 v2 示例使用 440 Hz 合成音频、两条虚构字幕和两个镜头（共 90 帧），验证候选时间轴和分镜数据的生成与校验。部分 Skill 检查仅对文档做文本断言，例如 `video_reverse_analysis` 的检查不执行视频逆向分析。Workflow 测试结果仅覆盖套件中的检查项。

[Python tests](.github/workflows/python-tests.yml) 是 CI 权威入口。它区分行为、集成、Schema 契约及文档检查。最低支持 Python 3.10。v0.2.0 对应提交 36f0474db20396773c93b3e973891d7194e8e5e2 的 [main Push 运行 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) 通过全部六项托管作业，覆盖 Ubuntu 24.04 和 Windows Server 2022 上的 Python 3.10、3.11、3.14。Python 3.12、3.13 不在该矩阵中。

## 当前边界

Timeline Engine 的测试使用合成数据。真实口播录音和长素材的公开端到端生产验证仍待完成。已有样片使用历史配置和 JavaScript 接口，与新引擎的兼容性需单独验证。本仓库不包含私人样片或第三方项目代码、素材，不提供 Asset Manager 或 Motion Engine。

## 许可证

创作者已选择 [MIT License](LICENSE) 授权本仓库自有内容。版权署名为 `Copyright (c) 2026 Jared`。Python、FFmpeg/ffprobe 和仅链接的候选工具保留各自的许可证；详见 [第三方声明](THIRD_PARTY_NOTICES.md)。能力目录中 9 个项目已复核上游 README/许可证，另 11 个仍为候选；复核不代表已经在本工作流中实测。

浏览器视觉验收和 Skill 官方校验仍缺少公开验证证据。此前的验证范围见[历史发布报告](FINAL_RELEASE_REPORT.md)。

## Production approval boundary

Use storyboard.py with --require-approval and all of --approval, --audio and
--srt for production. The approval record must come from the project's
authorized approval process. The verifier checks consistency and hashes,
and cannot authenticate the approver's identity. Synthetic examples can
omit approval and produce a null approval_sha256. Such exports cannot be
loaded by load_production_shots. Production consumers should use that
function with the authoritative inputs and consume its returned data.

Candidate validation captures file contents and identities, checks the
derived captions and report against the same generation functions, and
rechecks the paths before returning. Consumers must use the validated
snapshot or revalidate before use. Files can change after validation.
Directory checks cover the candidate root, artifacts and their direct
files. Windows reparse points and POSIX symlinks are rejected. Parent
directories outside the candidate root remain the caller's responsibility.
