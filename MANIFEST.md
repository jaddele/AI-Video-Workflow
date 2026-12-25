# 文件清单与来源

本文件列出仓库候选全部文件；路径均相对本仓库。设计包和 Timeline Engine 来源均为本次任务提供的本地工作成果；未纳入历史样片。归档前应由权利人确认这些自有内容的公开与许可范围。

| 文件 | 来源与处理 |
|---|---|
| `README.md`、`.gitignore` | 本次新写的入口和忽略规则；`.gitignore` 排除本机私有 `.workflow-memory/` |
| `AGENTS.md` | 沿用生产远端 main 的强制分阶段记忆恢复规则；入口见 `README.md` 和 `docs/02-production-workflow.md` |
| `LICENSE` | 标准 MIT License 全文；版权署名 Copyright (c) 2026 Jared |
| `THIRD_PARTY_NOTICES.md` | 必需外部工具与仅链接候选的许可边界 |
| `MANIFEST.md`、`PRIVACY_LICENSE_REVIEW.md`、`RELEASE_READINESS.md`、`FINAL_RELEASE_REPORT.md` | 整理、检查和发布准备记录 |
| `timeline-engine/timeline_engine.py`、`README.md`、`tests/test_timeline_engine.py` | 以独立 Timeline Engine 为基础，仅增加默认拒绝覆盖、`--force`、路径说明和相关测试；测试输入合成 |
| `timeline-engine/config.example.json`、`.gitignore` | 从独立 Timeline Engine 原样复制 |
| `docs/01-product-charter.md` | 依据设计包 v0.2 总纲改写，移除个人偏好及未实现能力的暗示 |
| `docs/02-production-workflow.md` | 设计包 v0.2 生产流程 |
| `docs/03-visual-language.md` | 依据设计包 v0.2 视觉语言改写为按期选择 |
| `docs/04-resource-map.md` | 资源地图、机器可读能力目录、上游复核证据、低 token 本地优先检索和 GitHub 缓存流程 |
| `docs/05-cost-and-permission.md` | 设计包 v0.2 成本与权限规范 |
| `docs/06-engine-routing.md` | 工具选择原则、单命令本地优先发现、搜索缓存和 Agent token/注意力预算 |
| `docs/07-repository-structure.md` | 根据本候选实际结构及设计包的单期目录原则重新编写 |
| `docs/08-quality-gates.md` | 设计包 v0.2 质量检查规范 |
| `docs/09-license-and-attribution.md` | 设计包 v0.2 许可规范，移除私人项目名称 |
| `docs/10-voice-and-timeline.md` | 设计包 v0.2 音频时间轴规范，补充现有引擎输入限制 |
| `docs/11-workflow-memory.md` | 私有项目记忆与失败经验的格式、检索、隐私和生命周期规范 |
| `docs/12-audience-interaction-design.md` | 以信息缺口、预测、预期反转和叙事回收为核心的短视频观众互动与悬念设计规范 |
| `templates/VIDEO_BRIEF.md`、`SCRIPT.md`、`STYLE_GUIDE.md`、`STORYBOARD.md`、`REVIEW.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板 |
| `templates/CREATOR_VOICE_PROFILE.md` | 通用创作者口播风格档案空白模板；实际填写的个人档案保存在本机私有目录，不提交公开仓库 |
| `docs/13-creator-voice-profile.md` | 可选的创作者写作样本分析、风格校准、复用与隐私规范；复用 GPT/Codex 现有文本分析能力，不新增分析器或依赖 |
| `docs/14-audio-direction-and-sound-design.md` | 基于现有素材的 BGM 分析、叙事配乐结构、SFX 事件匹配、混音和许可流程；明确轻量工具路线及开源候选边界 |
| `docs/15-handoff-integrity.md` | 跨 Agent/目录交接的文件清单、ZIP 结构、SHA-256、锁定来源核验规范；首轮复用系统工具，不新增验证器 |
| `docs/17-continuous-review-and-delivery.md` | 保留 Repository-Candidate 的完整连续审片与交付规范；仅追加 EP005 Persistence 提交 `4f3f7a6bec851fc741fdf3e8c78b7d8717435a4e` 中的 Knowledge persistence |
| `docs/FUTURE_DEVELOPMENT_BACKLOG.md` | 公开的、脱敏后的延后开发方向、风险约束、验证指标和重启条件；不代表已实现能力，不承载私人开发者记忆 |
| `templates/AUDIO_PLAN.md` | 每期配乐候选、时间安排、音效事件、混音、素材权利和审听记录模板 |
| `templates/TIMELINE_LOCK.md`、`TOOL_PLAN.md`、`ASSET_MANIFEST.csv`、`DEPENDENCY_MANIFEST.csv` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `templates/HANDOFF_MANIFEST.csv` | 跨 Agent/目录交接的文件清单模板；登记必需性、用途、lock_id、字节数与 SHA-256，不自引用清单文件 |
| `skills/video-workflow/SKILL.md` | 本次依据工作流和用户要求编写并迭代；包含本地优先能力发现和候选审查边界，无第三方 Skill 副本 |
| `skills/video-reverse-analysis/SKILL.md`、`skills/video-reverse-analysis/references/report-format.md` | 依据 Director 批准的 C01–C12 与 E2-B 范围原创编写；独立分析、按需生产调用和统一报告，示例为合成文字 |
| `tests/test_video_reverse_analysis.py` | E2-B Skill 与报告的结构及证据边界检查，仅用合成示例，不代表真实视频验收 |
| `examples/synthetic-timeline/generate.py`、`index.html`、`README.md` | 本次新写；合成正弦测试音、虚构字幕和简单浏览器演示 |
| `examples/synthetic-timeline/generated/` | 运行演示时才生成，已由根 `.gitignore` 忽略；本轮已清除，不属于候选源文件 |
| `resources/capability-catalog.schema.json` | 本次新增的机器可读能力目录 JSON Schema |
| `resources/project-memory.schema.json`、`resources/failure-memory.schema.json` | 本机私有项目记忆与失败经验的 JSON Schema；实际记录不进入仓库 |
| `resources/capability-catalog.json` | 包含 20 个项目；9 项含 2026-12-17 上游复核记录，11 项保持候选状态；不包含第三方代码或素材 |
| `tools/capability_search.py` | Python 标准库离线关键词检索器；只读本地能力目录，不联网、不安装或执行候选项目 |
| `tests/test_capability_search.py` | 能力检索器单元测试，使用临时合成目录和仓库目录样例 |
| `tools/capability_discovery.py` | Python 标准库本地优先发现器；整合本机项目/失败记忆、能力目录、单次 GitHub 搜索和用户本机 7 天缓存，不安装或执行候选项目 |
| `tools/workflow_memory.py` | Python 标准库私有记忆管理器；本机初始化、检索、记录、查看和归档，无网络访问 |
| `tests/test_capability_discovery.py` | 发现器单元测试，使用模拟 HTTP 响应、临时缓存和临时私有记忆，不访问真实网络 |
| `tests/test_workflow_memory.py` | 项目/失败记忆初始化、检索、置信度、归档和 CLI 单元测试，使用临时目录 |
| `.github/workflows/python-tests.yml` | 在推送 main 及面向 main 或 E2-A 基线的 Pull Request 上运行现有 Python 测试；E2-B 复用同一作业，不新增依赖 |

`.workflow-memory/` 是运行时私有目录，不属于本仓库发布内容；其实际 JSON 记录不应提交。

## EP005 启动前补丁来源

生产提交基线为 `9536271bb60e928d2fe2cf79f2060556b408d757`。V0.2 来源指向候选 HEAD `3a913d4594608d8c99fad4745ac66c44a3535879` 及下表明确列出的候选工作树草稿。EP005 的 P0 要求来自获批的启动前补丁范围。

| 文件 | 采用来源与变更 |
|---|---|
| `README.md`、`MANIFEST.md` | 依据生产基线和获批范围更新入口、清单与变更来源。 |
| `docs/DIRECTOR_READ_FIRST.md` | 采用 V0.2 工作树角色契约，补事实核验、人工听辨、完整性职责与入口互引，审核细则指向质量规范。 |
| `docs/16-production-preflight.md`、`templates/PREFLIGHT_REPORT.md` | 采用 V0.2 已提交的预检与表单，引用生产 SHA-256 交接规则，补当前阶段门和私有记忆新鲜度。 |
| `docs/02-production-workflow.md`、`docs/08-quality-gates.md` | 沿用生产版阶段流程与质量规范，参考 V0.2 的独立审核和角色分工，加入四项 P0 的阶段、判据与停止条件。 |
| `skills/video-workflow/SKILL.md` | 沿用生产版的工具发现与记忆原则，采用 V0.2 的根路径解析和门禁检查方法，接入获批 P0。 |
| `templates/SCRIPT.md` | 基于生产模板，扩充 V0.2 工作树的录音前审核记录为 Retention Audit。 |
| `templates/AUDIO_PLAN.md` | 基于生产模板及 EP005 要求，加入录前预选、锁后 Beat Map、人工听辨和视觉验证。 |
| `templates/STORYBOARD.md` | 基于生产模板及 V0.2 工作树的视觉作用范围做法，补重要节点的 Visual Rhythm Map。 |
| `templates/REVIEW.md` | 在生产模板补真实手机扬声器实听与改版复验。 |
| `docs/05-cost-and-permission.md` | 采用 V0.2 工作树的单期账本段落，额度阈值由项目私有目标决定。 |
| `resources/production-cost-ledger.schema.json`、`templates/production-cost-ledger.template.json` | 原样采用 V0.2 工作树的 Stage 06B Schema 和空白模板。 |
| `templates/RETROSPECTIVE.md` | 采用 V0.2 工作树的复盘模板，未知数据记 `UNKNOWN`，成本明细引用既有账本。 |

本机安装的 Skill 副本同步自仓库源文件，沿用本机排除规则。填好的账本及私有预检证据仅保留在本机。

不复制依赖源码或二进制。能力目录只记录外部项目的公开元数据和链接，不构成安装或使用许可。FFmpeg 和 ffprobe 在运行时使用用户自行提供的本地版本；外部资源条款、版本和许可需在实际采用前核对。

## 公共核心与知识演进治理

`docs/18-knowledge-evolution-governance.md` 为本仓库原创的通用治理与维护规范；`docs/01-product-charter.md` 和 `docs/17-continuous-review-and-delivery.md` 提供入口及结项触发。仅纳入可公开的通用原则，不包含私人记忆、原始评审材料或私人来源定位；本次文档变更不代表功能实现或验收完成。


## 公共项目与私人记忆治理

- docs/18-knowledge-evolution-governance.md：明确公共项目是默认生产入口，私人记忆是可选个人扩展和维护者复盘层；规定使用者/开发者角色切换、双仓库维护、版本显示、分支清理、隐私边界及 R1/R2 联合验收要求。
- docs/01-product-charter.md、docs/17-continuous-review-and-delivery.md：补充公共生产验证、私人复盘和公共方法回馈的关系。
- 本规范不包含具体用户的私人仓库定位、个人偏好或原始复盘材料；文档本身不证明 R1/R2 已实现。
