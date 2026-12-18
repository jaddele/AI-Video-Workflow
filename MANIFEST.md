# 文件清单与来源

本文件列出仓库候选全部文件；路径均相对本仓库。设计包和 Timeline Engine 来源均为本次任务提供的本地工作成果；未纳入历史样片。归档前应由权利人确认这些自有内容的公开与许可范围。

| 文件 | 来源与处理 |
|---|---|
| `README.md`、`.gitignore` | 本次新写的入口和忽略规则；`.gitignore` 排除本机私有 `.workflow-memory/` |
| `LICENSE` | 标准 MIT License 全文；版权署名 Copyright (c) 2026 Jared |
| `THIRD_PARTY_NOTICES.md` | 必需外部工具与仅链接候选的许可边界 |
| `MANIFEST.md`、`PRIVACY_LICENSE_REVIEW.md`、`RELEASE_READINESS.md`、`FINAL_RELEASE_REPORT.md` | 整理、检查和发布准备记录 |
| `timeline-engine/timeline_engine.py`、`README.md`、`tests/test_timeline_engine.py` | 以独立 Timeline Engine 为基础，仅增加默认拒绝覆盖、`--force`、路径说明和相关测试；测试输入合成 |
| `timeline-engine/config.example.json`、`.gitignore` | 从独立 Timeline Engine 原样复制 |
| `docs/01-product-charter.md` | 依据设计包 v0.2 总纲改写，移除个人偏好及未实现能力的暗示 |
| `docs/02-production-workflow.md` | 设计包 v0.2 生产流程，并链接多 Agent 职责边界 |
| `docs/DIRECTOR_READ_FIRST.md` | 多 Agent 导演入口与职责契约：区分创意/审美决策和技术执行，定义动效设计与动画实现边界、开源参考分工和交接规则 |
| `docs/16-production-preflight.md` | 从 EP002 经验整理的阶段启动预检：Git/工作区、Skill 状态、工具路径、锁定输入、资产权利、授权和交接检查 |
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
| `docs/formats/educational-explainer.md` | 科普知识型短视频格式档案：观众价值、口播优先、文字/图表主体、背景辅助、节奏与 EP003 验证；不作为全局默认风格 |
| `docs/FUTURE_DEVELOPMENT_BACKLOG.md` | 公开的、脱敏后的延后开发方向、风险约束、验证指标和重启条件；不代表已实现能力，不承载私人开发者记忆 |
| `templates/AUDIO_PLAN.md` | 每期配乐候选、时间安排、音效事件、混音、素材权利和审听记录模板 |
| `templates/TIMELINE_LOCK.md`、`TOOL_PLAN.md`、`ASSET_MANIFEST.csv`、`DEPENDENCY_MANIFEST.csv` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `templates/HANDOFF_MANIFEST.csv` | 跨 Agent/目录交接的文件清单模板；登记必需性、用途、lock_id、字节数与 SHA-256，不自引用清单文件 |
| `templates/PREFLIGHT_REPORT.md` | 单期制作前预检记录模板，区分 PASS / BLOCKED / UNVERIFIED，并分别记录 Skill、工具、锁定输入和授权证据 |
| `skills/video-workflow/SKILL.md` | 本次依据工作流和用户要求编写并迭代；包含本地优先能力发现和候选审查边界，无第三方 Skill 副本 |
| `examples/synthetic-timeline/generate.py`、`index.html`、`README.md` | 本次新写；合成正弦测试音、虚构字幕和简单浏览器演示 |
| `examples/synthetic-timeline/generated/` | 运行演示时才生成，已由根 `.gitignore` 忽略；本轮已清除，不属于候选源文件 |
| `resources/capability-catalog.schema.json` | 本次新增的机器可读能力目录 JSON Schema |
| `resources/project-memory.schema.json`、`resources/failure-memory.schema.json` | 本机私有项目记忆与失败经验的 JSON Schema；实际记录不进入仓库 |
| `resources/capability-catalog.json` | 包含 24 个项目；13 项含截至 2026-12-18 的上游资料复核记录，11 项保持候选状态；新增科普动效精选索引与参考候选，不包含第三方代码或素材 |
| `tools/capability_search.py` | Python 标准库离线关键词检索器；只读本地能力目录，不联网、不安装或执行候选项目 |
| `tests/test_capability_search.py` | 能力检索器单元测试，使用临时合成目录和仓库目录样例 |
| `tools/capability_discovery.py` | Python 标准库本地优先发现器；整合本机项目/失败记忆、能力目录、单次 GitHub 搜索和用户本机 7 天缓存，不安装或执行候选项目 |
| `tools/workflow_memory.py` | Python 标准库私有记忆管理器；本机初始化、检索、记录、查看和归档，无网络访问 |
| `tests/test_capability_discovery.py` | 发现器单元测试，使用模拟 HTTP 响应、临时缓存和临时私有记忆，不访问真实网络 |
| `tests/test_workflow_memory.py` | 项目/失败记忆初始化、检索、置信度、归档和 CLI 单元测试，使用临时目录 |
| `.github/workflows/python-tests.yml` | 在推送和面向 main 的 Pull Request 上运行 Timeline Engine 与能力发现单元测试；仅使用 Python 标准库 |

`.workflow-memory/` 是运行时私有目录，不属于本仓库发布内容；其实际 JSON 记录不应提交。

不复制依赖源码或二进制。能力目录只记录外部项目的公开元数据和链接，不构成安装或使用许可。FFmpeg 和 ffprobe 在运行时使用用户自行提供的本地版本；外部资源条款、版本和许可需在实际采用前核对。
