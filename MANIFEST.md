# 文件清单与来源

本文件列出仓库候选全部文件；路径均相对本仓库。设计包和 Timeline Engine 来源均为本次任务提供的本地工作成果；未纳入历史样片。归档前应由权利人确认这些自有内容的公开与许可范围。

| 文件 | 来源与处理 |
|---|---|
| `README.md`、`.gitignore` | 本次新写的入口和忽略规则 |
| `LICENSE` | 标准 MIT License 全文；版权署名 Copyright (c) 2026 Jared |
| `THIRD_PARTY_NOTICES.md` | 必需外部工具与仅链接候选的许可边界 |
| `MANIFEST.md`、`PRIVACY_LICENSE_REVIEW.md`、`RELEASE_READINESS.md`、`FINAL_RELEASE_REPORT.md` | 整理、检查和发布准备记录 |
| `timeline-engine/timeline_engine.py`、`README.md`、`tests/test_timeline_engine.py` | 以独立 Timeline Engine 为基础，仅增加默认拒绝覆盖、`--force`、路径说明和相关测试；测试输入合成 |
| `timeline-engine/config.example.json`、`.gitignore` | 从独立 Timeline Engine 原样复制 |
| `docs/01-product-charter.md` | 依据设计包 v0.2 总纲改写，移除个人偏好及未实现能力的暗示 |
| `docs/02-production-workflow.md` | 设计包 v0.2 生产流程；补充单期复盘模板入口与滚动记录原则 |
| `docs/03-visual-language.md` | 依据设计包 v0.2 视觉语言改写为按期选择 |
| `docs/04-resource-map.md` | 从设计包 v0.2 摘录官方链接和许可证记录；FFmpeg 链接及许可提示为本次补充。未复制第三方项目代码或素材 |
| `docs/05-cost-and-permission.md` | 设计包 v0.2 成本与权限规范 |
| `docs/06-engine-routing.md` | 依据设计包 v0.2 工具选择原则重新编写，去除个人默认技术栈 |
| `docs/07-repository-structure.md` | 根据本候选实际结构及设计包的单期目录原则重新编写；加入复盘模板与单期记录约定 |
| `docs/08-quality-gates.md` | 设计包 v0.2 质量检查规范 |
| `docs/09-license-and-attribution.md` | 设计包 v0.2 许可规范，移除私人项目名称 |
| `docs/10-voice-and-timeline.md` | 设计包 v0.2 音频时间轴规范，补充现有引擎输入限制 |
| `templates/VIDEO_BRIEF.md`、`SCRIPT.md`、`STYLE_GUIDE.md`、`STORYBOARD.md`、`REVIEW.md` | 设计包 v0.2 的选题、口播、美术、分镜和审片模板 |
| `templates/RETROSPECTIVE.md` | 本次新增的单期制作复盘模板，记录阶段耗时、工具复用、返工和可复用改进候选 |
| `templates/TIMELINE_LOCK.md`、`TOOL_PLAN.md`、`ASSET_MANIFEST.csv`、`DEPENDENCY_MANIFEST.csv` | 设计包 v0.2 的锁定、工具和权利登记模板 |
| `skills/video-workflow/SKILL.md` | 本次依据工作流和用户要求新写；无第三方 Skill 副本 |
| `examples/synthetic-timeline/generate.py`、`index.html`、`README.md` | 本次新写；合成正弦测试音、虚构字幕和简单浏览器演示 |
| `examples/synthetic-timeline/generated/` | 运行演示时才生成，已由根 `.gitignore` 忽略；本轮已清除，不属于候选源文件 |

不复制依赖源码或二进制。FFmpeg 和 ffprobe 在运行时使用用户自行提供的本地版本；外部资源条款、版本及可用性需在实际采用前核对。
