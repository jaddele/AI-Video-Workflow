<a id="file-inventory-and-provenance"></a>
# 文件清单与来源

> [English](MANIFEST.md) | 简体中文（完整译本；英文为唯一规范源）

下表逐路径登记当前审查候选的 Git 已跟踪及未忽略新增文件，包含本次文档本地化新增内容。历史来源归入相应文件。未列入 Git 的运行目录、依赖、私人记忆和生产资产不纳入公开归档。

| 文件 | 来源与用途 |
| --- | --- |
| `.gitattributes` | 入口及忽略规则；排除本机私有 `.workflow-memory/`，仅为历史账本 Schema 固定 LF 换行 |
| `.github/workflows/python-tests.yml` | 授权候选的权威 CI 定义，固定 Action 与媒体工具。六格配置和实际运行分开记录 |
| `.gitignore` | 入口及忽略规则；排除本机私有 `.workflow-memory/`，仅为历史账本 Schema 固定 LF 换行；从独立 Timeline Engine 原样复制 |
| `AGENTS.md` | 公共默认模式、可选个人恢复、角色分工与生产授权边界；入口见 `README.md` 和 `docs/02-production-workflow.md` |
| `FINAL_RELEASE_REPORT.md` | 整理、检查和发布准备记录 |
| `LICENSE` | 标准 MIT License 全文；版权署名 Copyright (c) 2026 Jared |
| `MANIFEST.md` | 本仓库源码交付清单、来源与排除规则 |
| `PRIVACY_LICENSE_REVIEW.md` | 整理、检查和发布准备记录 |
| `README.md` | 公开工作流入口、开发环境说明与使用边界 |
| `RELEASE_READINESS.md` | 整理、检查和发布准备记录 |
| `REVIEW_MATRIX.md` | 当前本地工程证据与远端、生产验收边界 |
| `THIRD_PARTY_NOTICES.md` | 必需外部工具与仅链接候选的许可边界 |
| `docs/01-product-charter.md` | 依据设计包 v0.2 总纲改写，移除个人偏好及未实现能力的暗示 |
| `docs/02-production-workflow.md` | 设计包 v0.2 生产流程；沿用生产版阶段流程与质量规范，参考 V0.2 的独立审核和角色分工，加入四项 P0 的阶段、判据与停止条件 |
| `docs/03-visual-language.md` | 依据设计包 v0.2 视觉语言改写为按期选择 |
| `docs/04-resource-map.md` | 资源地图、机器可读能力目录、上游复核证据、低 token 本地优先检索和 GitHub 缓存流程 |
| `docs/05-cost-and-permission.md` | 设计包 v0.2 成本与权限规范；采用 V0.2 工作树的单期账本段落，额度阈值由项目私有目标决定 |
| `docs/06-engine-routing.md` | 工具选择原则、单命令本地优先发现、搜索缓存和 Agent token/注意力预算 |
| `docs/07-repository-structure.md` | 根据本候选实际结构及设计包的单期目录原则重新编写 |
| `docs/08-quality-gates.md` | 设计包 v0.2 质量检查规范；沿用生产版阶段流程与质量规范，参考 V0.2 的独立审核和角色分工，加入四项 P0 的阶段、判据与停止条件 |
| `docs/09-license-and-attribution.md` | 设计包 v0.2 许可规范，移除私人项目名称 |
| `docs/10-voice-and-timeline.md` | 设计包 v0.2 音频时间轴规范，补充现有引擎输入限制 |
| `docs/11-workflow-memory.md` | 本机项目记忆与失败经验的格式、检索、隐私和生命周期规范 |
| `docs/12-audience-interaction-design.md` | 以信息缺口、预测、预期反转和叙事回收为核心的短视频观众互动与悬念设计规范 |
| `docs/13-creator-voice-profile.md` | 可选的创作者写作样本分析、风格校准、复用与隐私规范；由导演使用已有文本分析能力，不新增分析器或依赖 |
| `docs/14-audio-direction-and-sound-design.md` | 基于现有素材的 BGM 分析、叙事配乐结构、SFX 事件匹配、混音和许可流程；明确轻量工具路线及开源候选边界 |
| `docs/15-handoff-integrity.md` | 跨 Agent/目录交接的文件清单、ZIP 结构、SHA-256、锁定来源核验规范；首轮复用系统工具，不新增验证器 |
| `docs/16-production-preflight.md` | 采用 V0.2 已提交的预检与表单，引用生产 SHA-256 交接规则，补当前阶段门和私有记忆新鲜度 |
| `docs/17-continuous-review-and-delivery.md` | 沿用连续审片与交付规范，按适用范围核验持久化、单独审查清理候选，区分公共贡献和授权私人复盘 |
| `docs/18-knowledge-evolution-governance.md` | 公共流程与工程规范 |
| `docs/19-personal-memory-integration.md` | 公共流程与工程规范 |
| `docs/20-code-review-and-release-gates.md` | 代码审查、分支保护建议与发布门 |
| `docs/21-install-and-verify.md` | Python/FFmpeg 三平台安装与验证、Skill 宿主安装、发现和激活说明 |
| `docs/22-real-consumer-acceptance.md` | 真实项目消费者接入验收步骤和证据等级边界；不提供内置渲染器，不声称公共生产可复现 |
| `docs/DIRECTOR_READ_FIRST.md` | 采用 V0.2 工作树角色契约，补事实核验、人工听辨、完整性职责与入口互引，审核细则指向质量规范 |
| `docs/FUTURE_DEVELOPMENT_BACKLOG.md` | 公开的、脱敏后的延后开发方向、风险约束、验证指标和重启条件；不代表已实现能力，不承载私人开发者记忆 |
| `examples/synthetic-timeline/README.md` | 合成 v1/v2 示例、输出边界与只读复验 |
| `examples/synthetic-timeline/config-v2.reference.json` | 从真实合成 v2 示例生成的配置与 shots 实测样例 |
| `examples/synthetic-timeline/generate.py` | 仓库合成示例生成器。v1 源码在 E2-B 参考提交中存在，v2 支持由后续整改加入 |
| `examples/synthetic-timeline/index.html` | 合成 v1 交互演示入口 |
| `examples/synthetic-timeline/shots-v2.reference.json` | 从真实合成 v2 示例生成的配置与 shots 实测样例 |
| `examples/synthetic-timeline/storyboard-v2.md` | 合成 v2 候选的分镜样例 |
| `resources/capability-catalog.json` | 包含 20 个项目；9 项含 2026-12-17 上游复核记录，11 项保持候选状态；不包含第三方代码或素材 |
| `resources/capability-catalog.schema.json` | 本次新增的机器可读能力目录 JSON Schema |
| `resources/failure-memory.schema.json` | 本机私有项目记忆与失败经验的 JSON Schema；实际记录不进入仓库 |
| `resources/personal-memory-integration.schema.json` | 公开数据或接口 Schema |
| `resources/production-cost-ledger-v1.schema.json` | 历史兼容 Schema，适用于 `ledger_version` 为 `1.0.0` 的旧账本，保留原验证规则。见[版本选择及迁移说明](docs/zh-CN/05-cost-and-permission.md)。 |
| `resources/production-cost-ledger.schema.json` | 当前 Schema，新账本使用此 Schema，`ledger_version` 为 `2.0.0`。 |
| `resources/project-memory.schema.json` | 本机私有项目记忆与失败经验的 JSON Schema；实际记录不进入仓库 |
| `resources/shots.schema.json` | 派生分镜 JSON 的 v1/v2 结构契约 |
| `resources/timeline-lock-approval.schema.json` | Timeline Lock 批准侧车结构 |
| `skills/video-reverse-analysis/SKILL.md` | 依据 Director 批准的 C01–C12 与 E2-B 范围原创编写；独立分析、按需生产调用和统一报告，示例为合成文字 |
| `skills/video-reverse-analysis/references/report-format.md` | 依据 Director 批准的 C01–C12 与 E2-B 范围原创编写；独立分析、按需生产调用和统一报告，示例为合成文字 |
| `skills/video-workflow/SKILL.md` | 本次依据工作流和用户要求编写并迭代；包含本地优先能力发现和候选审查边界，无第三方 Skill 副本；沿用生产版的工具发现与记忆原则，采用 V0.2 的根路径解析和门禁检查方法，接入获批 P0 |
| `templates/ASSET_MANIFEST.csv` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `templates/AUDIO_PLAN.md` | 每期配乐候选、时间安排、音效事件、混音、素材权利和审听记录模板；基于生产模板及 EP005 要求，加入录前预选、锁后 Beat Map、人工听辨和视觉验证 |
| `templates/CODE_RELEASE_SIGNOFF.md` | PR 与合并 CI、独立签收、联合验收及推荐版本证据 |
| `templates/CREATOR_VOICE_PROFILE.md` | 通用创作者口播风格档案空白模板；实际填写的个人档案保存在本机私有目录，不提交公开仓库 |
| `templates/DEPENDENCY_MANIFEST.csv` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `templates/HANDOFF_MANIFEST.csv` | 跨 Agent/目录交接的文件清单模板；登记必需性、用途、lock_id、字节数与 SHA-256，不自引用清单文件 |
| `templates/PREFLIGHT_REPORT.md` | 采用 V0.2 已提交的预检与表单，引用生产 SHA-256 交接规则，补当前阶段门和私有记忆新鲜度 |
| `templates/RETROSPECTIVE.md` | 采用 V0.2 工作树的复盘模板，未知数据记 `UNKNOWN`，成本明细引用既有账本 |
| `templates/REVIEW.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板；在生产模板补真实手机扬声器实听与改版复验 |
| `templates/SCRIPT.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板；基于生产模板，扩充 V0.2 工作树的录音前审核记录为 Retention Audit |
| `templates/STORYBOARD.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板；基于生产模板及 V0.2 工作树的视觉作用范围做法，补重要节点的 Visual Rhythm Map |
| `templates/STYLE_GUIDE.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板 |
| `templates/TIMELINE_LOCK.md` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `templates/TOOL_PLAN.md` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `templates/VIDEO_BRIEF.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板 |
| `templates/personal-memory-integration.example.yaml` | 制作或治理模板，填写后的项目记录属于项目目录 |
| `templates/production-cost-ledger.template.json` | 当前 `2.0.0` 空白账本模板，与 `resources/production-cost-ledger.schema.json` 配套使用。 |
| `tests/test_capability_discovery.py` | 发现器单元测试，使用模拟 HTTP 响应、临时缓存和临时私有记忆，不访问真实网络 |
| `tests/test_capability_search.py` | 能力检索器单元测试，使用临时合成目录和仓库目录样例 |
| `tests/test_ci_tests.py` | FFmpeg/ffprobe 缺失时阻止测试发现的回归 |
| `tests/test_personal_memory.py` | 公开仓库自动化检查，使用合成或临时夹具 |
| `tests/test_phase_f2_schema_contracts.py` | Schema 标识和分镜版本的静态契约检查 |
| `tests/test_video_reverse_analysis.py` | E2-B Skill 与报告的结构及证据边界检查，仅用合成示例，不代表真实视频验收 |
| `tests/test_workflow_memory.py` | 项目/失败记忆初始化、检索、置信度、归档和 CLI 单元测试，使用临时目录 |
| `timeline-engine/.gitignore` | 本仓库候选的实现、规则或说明文件 |
| `timeline-engine/README.md` | v1/v2 引擎用法、生成与只读校验，说明媒体工具构建与 Python 测试证据 |
| `timeline-engine/artifacts.py` | R2 发布及路径检查实现，来源提交 c5cf80c997ee036ee5632e100d52516f607e4238。本地累计候选另含 F.3 的审批输入与候选快照、Manifest 和链接防护 |
| `timeline-engine/config.example.json` | 从独立 Timeline Engine 原样复制 |
| `timeline-engine/storyboard.py` | R2 分镜校验和导出自 c5cf80c997ee036ee5632e100d52516f607e4238 引入，其后 57a2d76cb52f3e9d28165daf36c7615eba6af381 补批准锁定 ID。当前包含先前 F.3 导出与消费校验 |
| `timeline-engine/subtitle_preflight.py` | 只读核验批准侧车、WAV、候选和字幕映射 |
| `timeline-engine/tests/test_batch_20261228.py` | 配置诊断、混合时基、v1 只读校验、陈旧锁及双进程原子分镜发布回归 |
| `timeline-engine/tests/test_phase_f2_contracts.py` | 合成批准、音频、分镜、字幕映射与诊断回归 |
| `timeline-engine/tests/test_phase_f31.py` | 候选快照、真实文件系统链接及严格 Manifest 验证 |
| `timeline-engine/tests/test_phase_f32.py` | 候选快照、真实文件系统链接及严格 Manifest 验证 |
| `timeline-engine/tests/test_reliability.py` | R2 端到端及可靠性回归，自 c5cf80c997ee036ee5632e100d52516f607e4238 起，57a2d76cb52f3e9d28165daf36c7615eba6af381 补分镜锁定检查。输入为合成夹具 |
| `timeline-engine/tests/test_timeline_engine.py` | 公开仓库自动化检查，使用合成或临时夹具 |
| `timeline-engine/timeline_engine.py` | 早期独立时间轴引擎，后续 R2 累计候选加入 v2 和原子发布，当前工作树保有 F.3 派生内容校验及已实施的配置诊断 |
| `timeline-engine/timeline_lock.py` | 只读核验批准侧车、WAV、候选和字幕映射 |
| `tools/capability_discovery.py` | Python 标准库本地优先发现器；默认公开目录与公开仓库检索，本机项目／失败摘要需显式启用；不安装或执行候选项目 |
| `tools/capability_search.py` | Python 标准库离线关键词检索器；只读本地能力目录，不联网、不安装或执行候选项目 |
| `tools/ci_tests.py` | 行为测试和静态契约分组、FFmpeg 预检及计数 |
| `tools/personal_memory.py` | 本仓库候选的实现、规则或说明文件 |
| `tools/workflow_memory.py` | Python 标准库项目与失败记录缓存；本机初始化、检索、记录、查看和归档，无网络访问 |
| `AGENTS.zh-CN.md` | `AGENTS.md` 的完整简体中文阅读译本；规则与接口一致 |
| `MANIFEST.zh-CN.md` | `MANIFEST.md` 的完整简体中文阅读译本；规则与接口一致 |
| `README.zh-CN.md` | `README.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/DOCUMENTATION_INDEX.md` | 完整规范源与本地化路径对应表 |
| `docs/DOCUMENTATION_LANGUAGE_POLICY.md` | 规范源语言、完整本地化及同步审阅政策 |
| `docs/HISTORICAL_MATERIALS.md` | 原文保留证据／声明的导航与范围说明 |
| `docs/documentation-map.json` | 语言对应、已审阅 LF 规范化内容摘要及原文保留例外 |
| `docs/zh-CN/01-product-charter.md` | `docs/01-product-charter.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/02-production-workflow.md` | `docs/02-production-workflow.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/03-visual-language.md` | `docs/03-visual-language.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/04-resource-map.md` | `docs/04-resource-map.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/05-cost-and-permission.md` | `docs/05-cost-and-permission.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/06-engine-routing.md` | `docs/06-engine-routing.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/07-repository-structure.md` | `docs/07-repository-structure.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/08-quality-gates.md` | `docs/08-quality-gates.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/09-license-and-attribution.md` | `docs/09-license-and-attribution.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/10-voice-and-timeline.md` | `docs/10-voice-and-timeline.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/11-workflow-memory.md` | `docs/11-workflow-memory.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/12-audience-interaction-design.md` | `docs/12-audience-interaction-design.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/13-creator-voice-profile.md` | `docs/13-creator-voice-profile.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/14-audio-direction-and-sound-design.md` | `docs/14-audio-direction-and-sound-design.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/15-handoff-integrity.md` | `docs/15-handoff-integrity.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/16-production-preflight.md` | `docs/16-production-preflight.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/17-continuous-review-and-delivery.md` | `docs/17-continuous-review-and-delivery.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/18-knowledge-evolution-governance.md` | `docs/18-knowledge-evolution-governance.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/19-personal-memory-integration.md` | `docs/19-personal-memory-integration.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/20-code-review-and-release-gates.md` | `docs/20-code-review-and-release-gates.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/21-install-and-verify.md` | `docs/21-install-and-verify.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/22-real-consumer-acceptance.md` | `docs/22-real-consumer-acceptance.md` 的完整简体中文阅读译本；证据等级及边界一致 |
| `docs/zh-CN/DIRECTOR_READ_FIRST.md` | `docs/DIRECTOR_READ_FIRST.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/DOCUMENTATION_INDEX.md` | `docs/DOCUMENTATION_INDEX.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/DOCUMENTATION_LANGUAGE_POLICY.md` | `docs/DOCUMENTATION_LANGUAGE_POLICY.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/FUTURE_DEVELOPMENT_BACKLOG.md` | `docs/FUTURE_DEVELOPMENT_BACKLOG.md` 的完整简体中文阅读译本；规则与接口一致 |
| `docs/zh-CN/HISTORICAL_MATERIALS.md` | `docs/HISTORICAL_MATERIALS.md` 的完整简体中文阅读译本；规则与接口一致 |
| `examples/synthetic-timeline/zh-CN/README.md` | `examples/synthetic-timeline/README.md` 的完整简体中文阅读译本；规则与接口一致 |
| `examples/synthetic-timeline/zh-CN/storyboard-v2.md` | `examples/synthetic-timeline/storyboard-v2.md` 的完整简体中文阅读译本；规则与接口一致 |
| `skills/video-reverse-analysis/SKILL.zh-CN.md` | `skills/video-reverse-analysis/SKILL.md` 的完整简体中文阅读译本；规则与接口一致 |
| `skills/video-reverse-analysis/references/zh-CN/report-format.md` | `skills/video-reverse-analysis/references/report-format.md` 的完整简体中文阅读译本；规则与接口一致 |
| `skills/video-workflow/SKILL.zh-CN.md` | `skills/video-workflow/SKILL.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/AUDIO_PLAN.md` | `templates/AUDIO_PLAN.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/CODE_RELEASE_SIGNOFF.md` | `templates/CODE_RELEASE_SIGNOFF.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/CREATOR_VOICE_PROFILE.md` | `templates/CREATOR_VOICE_PROFILE.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/PREFLIGHT_REPORT.md` | `templates/PREFLIGHT_REPORT.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/RETROSPECTIVE.md` | `templates/RETROSPECTIVE.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/REVIEW.md` | `templates/REVIEW.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/SCRIPT.md` | `templates/SCRIPT.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/STORYBOARD.md` | `templates/STORYBOARD.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/STYLE_GUIDE.md` | `templates/STYLE_GUIDE.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/TIMELINE_LOCK.md` | `templates/TIMELINE_LOCK.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/TOOL_PLAN.md` | `templates/TOOL_PLAN.md` 的完整简体中文阅读译本；规则与接口一致 |
| `templates/zh-CN/VIDEO_BRIEF.md` | `templates/VIDEO_BRIEF.md` 的完整简体中文阅读译本；规则与接口一致 |
| `tests/test_documentation_localization.py` | 文档回归与双语分镜接口等价检查 |
| `tests/test_video_reverse_analysis_english.py` | 保留中文 Skill 契约检查的英文等价测试 |
| `timeline-engine/README.zh-CN.md` | `timeline-engine/README.md` 的完整简体中文阅读译本；规则与接口一致 |
| `tools/check_documentation.py` | 离线语言覆盖、对应摘要、结构及本地链接检查器；不改变生产行为 |

<a id="boundaries-and-historical-provenance"></a>
## 边界与历史来源

EP005 启动前补丁沿用生产基线 9536271bb60e928d2fe2cf79f2060556b408d757 与 V0.2 候选 3a913d4594608d8c99fad4745ac66c44a3535879。仅登记公开规范和模板，不纳入私有预检证据。

examples/synthetic-timeline/generated/、.workflow-memory/、浏览器缓存、Python 编译缓存、外部依赖和真实生产资产排除。能力目录只记录外部项目公开元数据和链接，不提供第三方软件、素材或安装授权。
