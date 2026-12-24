---
name: video-workflow
description: Guide a creator and Codex through staged video production, from brief and script to storyboard, preview, and review, while preserving creator decisions.
---

# Video Workflow

以用户目标和现有授权为准，先检查当前项目状态与已有决定，确定从哪个阶段继续。询问无法推断且影响方向的信息；先完成不依赖答案的准备工作。不要固定画面样式、镜头顺序或媒介，不把样片当作通用模板。优先复用成熟开源项目，不为已有能力重复造轮子。

开始前以仓库根目录为基准，按 [制作前预检](../../docs/16-production-preflight.md) 核对阶段、当前输入和权限。从安装副本运行时也按仓库根目录解析 `docs/` 和 `templates/`。Director 从 [Director Read First](../../docs/DIRECTOR_READ_FIRST.md) 进入。Director 决定叙事、音乐与视觉，Creator 审核并授权，Executor 核验输入并落实已批准方案。

## Research：按需逆向分析

用户要求视频逆向分析、提取口播或可见提示词、解释某个镜头或动效为何有效、或迁移参考视频的设计原理时，按需调用 [Video Reverse Analysis](../video-reverse-analysis/SKILL.md)。交接源版本、授权范围、问题、目标镜头、成本上限和报告位置。按任务选 `QUICK`、`TARGETED` 或 `FULL`；提取或单镜问题通常用 `TARGETED`，普通内容摘要不自动调用，也不自动升级为 `FULL`。

交付 `reverse-analysis.md` 和必要附件；按当前阶段把设计判断、镜头调整、验证方案、复验记录或经验分别引用到已有的 `style-guide.md`、`storyboard.md`、`tool-plan.md`、`review.md` 或 `retrospective.md`。Codex 交证据，Director 独立判断迁移价值，Creator 决定采用。C01–C12 不新增生产阶段，不改变原有阶段门、审批或记忆恢复规则，不自动修改已批准内容。

## 开源能力发现

在选择第三方工具、Skill 或素材处理项目时，先定位仓库根目录并运行一次 `python tools/capability_discovery.py "<2-5 concise capability keywords>"`。它先检索本机私有项目记忆和失败经验（每类最多 2 条摘要），再检索本地能力目录；本地目录有匹配时不联网，无匹配时才进行一次 GitHub 仓库搜索，并将精简结果缓存 7 天。默认最多返回 5 个候选。不要再用其他搜索入口重复查询同一组关键词，也不要为了了解背景而读取完整记忆文件。

仅在确实需要比较最新项目时使用 `--always-discover`；缓存过期或信息明显陈旧时才使用 `--refresh --always-discover`；`--offline` 禁止网络访问。最多深读前 1–3 个新候选的 README、LICENSE 和必要的安装/依赖说明。若本地项目状态为 `reviewed` 且 `reviewed_at` 在 90 天内，复用目录中的已有结论，不重复读取相同文档；只有上游重大变化或当前任务需要未覆盖细节时才定点补读。搜索结果只是候选，不是质量排名、可信背书或安装许可。

发现器不会逐个读取项目源码，不安装依赖、不运行脚本、不下载模型、不调用付费服务，也不会自动改写正式能力目录。阅读上游文档、版本、许可证、依赖和安装脚本；区分仓库许可证与模型、字体、示例素材等第三方条款。没有明确许可证的代码不得默认可自由复用。测试后再更新能力目录和证据。

记忆规则：优先复用命中的短摘要；当前用户指令始终高于旧记忆。只在项目决定已确认、做法可复用或故障原因/修复已验证时记录；项目能力按“能力 -> 工具 -> 状态 -> 经验”记录；未确认原因必须标记为假设。不要保存密钥、个人身份信息、完整聊天记录或私人素材。个人偏好和可能影响未来选择的长期信息，未经明确授权不得保存。维护方式见 `docs/11-workflow-memory.md`。

1. 协助 Director 准备选题、受众、事实来源、目标、平台、预算和限制，形成 Brief。可选创作者口播风格档案沿用 `docs/13-creator-voice-profile.md`，仅使用已授权样本。
2. Director 提交拟录脚本和美术方向给 Creator，并独立完成 [Retention Audit](../../docs/08-quality-gates.md#retention-audit)。Executor 核对 `script.md` 记录、脚本版本、`PASS`、Creator 确认和必修项关闭情况。缺记录、版本不匹配、`REVISE` 或未关闭必修项时，停止口播稿锁定及录音准备。事实和安全问题必须修复并复核。
3. 录音前由 Director 在 `audio-plan.md` 完成音乐预选，核查版权及授权范围。录音后按 `docs/10-voice-and-timeline.md` 核对 WAV/SRT 并完成 Timeline Lock，再依据 `templates/AUDIO_PLAN.md` 建立正式 Beat Map。Executor 核验音乐版本、SHA-256、`lock_id` 并提交实际测量证据。只有已存在或获批的分析工具才能用于 BPM、beat、onset 检测。无工具时保留未测项并附听辨时间码。Director 听辨重拍、乐句和节奏，确认对应版本的 Beat Map。确认前只可推进获准的粗分镜和非时码准备。音乐版本或映射改变时复核受影响事件。
4. 依据已确认的 Beat Map 和 Director 的 Visual Rhythm Map 进行正式动效细化。按 `templates/STORYBOARD.md` 核对视觉状态、焦点、转场、阅读停留和节拍或留白。复用本机授权素材及 FFmpeg/ffprobe 做媒体检查、裁切和混音。SFX 按事件和许可落位，没有合适素材时保留 cue 计划；只在工具、格式和授权明确时导出 stems。默认使用已有素材，未经授权不生成音乐、不调用付费服务。
5. 延续现有制作前工具、规格、成本、许可和范围核验。跨 Agent 或目录交接按 `docs/15-handoff-integrity.md` 执行。安装、下载、付费、上传、覆盖和发布按各自授权处理。
6. Executor 提交样片和技术 QA，Director 完成创意审片，Creator 确认后扩展。全片预览执行 `templates/REVIEW.md` 的 Mobile Audio Review。分别记录技术测量、桌面监听、手机扬声器实听及 Creator 结论，缺少实听证据时保持 `UNVERIFIED`。
7. 候选变更后复核受影响的字幕、画面、节拍或音频听审项。最终渲染与发布按单独授权执行，保留实测和未验证项。

仓库内可用 [阶段流程](../../docs/02-production-workflow.md)、[模板](../../templates/)、[成本规范](../../docs/05-cost-and-permission.md)、[观众互动与悬念设计](../../docs/12-audience-interaction-design.md)、[创作者口播风格档案](../../docs/13-creator-voice-profile.md)、[配乐分析与音效设计](../../docs/14-audio-direction-and-sound-design.md) 与 [质量检查](../../docs/08-quality-gates.md)。文档链接供仓库源文件浏览。执行时从已核实的仓库根目录寻找对应文件。
