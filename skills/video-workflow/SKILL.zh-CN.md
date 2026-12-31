---
name: video-workflow
description: 指导从 Brief、脚本到分镜、预览及审片的分阶段视频制作，保留创作者决定并区分 Director 与 Producer 职责。
---

# Video Workflow

> [English](SKILL.md) | 简体中文（完整译本；英文为唯一规范源）

> 本文件是完整中文阅读译本，不是机器执行入口；执行使用英文 `SKILL.md`。

以用户目标和现有授权为准，先检查当前项目状态与已有决定，确定从哪个阶段继续。询问无法推断且影响方向的信息；先完成不依赖答案的准备工作。不要固定画面样式、镜头顺序或媒介，不把样片当作通用模板。优先复用成熟开源项目，不为已有能力重复造轮子。

开始前以仓库根目录为基准，按 [制作前预检](../../docs/zh-CN/16-production-preflight.md) 核对阶段、当前输入和权限。从安装副本运行时也按仓库根目录解析 `docs/` 和 `templates/`。Director 从 [Director Read First](../../docs/zh-CN/DIRECTOR_READ_FIRST.md) 进入。Director 决定叙事、音乐与视觉，Creator 审核并授权，Producer 协调资源、核验输入并落实已批准方案。Reviewer 独立核查候选与风险，记录实际审查范围。

默认使用 Portable Mode：只读取公开规范和当前项目文件，不查找私人记忆。仅当用户为依赖私人记忆的个人制作任务授权私人 Git 连接且远端清单启用时，按 [接入契约](../../docs/zh-CN/19-personal-memory-integration.md) 使用私人仓库给出的恢复入口；恢复失败只阻断该依赖项。

<a id="research-on-demand-reverse-analysis"></a>
<a id="research按需逆向分析"></a>
## 研究：按需逆向分析

单期制作需要逆向分析、提取口播或可见提示词、解释某个镜头或动效、或迁移参考视频的设计原理时，按需调用英文执行入口 [Video Reverse Analysis](../video-reverse-analysis/SKILL.md)；[中文译本](../video-reverse-analysis/SKILL.zh-CN.md) 供阅读。调用时明确选择其 `Integrated Production` 路线。交接源版本、授权范围、问题、目标镜头、成本上限和报告位置。按任务选 `QUICK`、`TARGETED` 或 `FULL`；提取或单镜问题通常用 `TARGETED`，普通内容摘要不自动调用，也不自动升级为 `FULL`。纯独立分析直接使用该 Skill，不进入本制作流程。

交付 `reverse-analysis.md` 和必要附件；按当前阶段把设计判断、镜头调整、验证方案、复验记录或经验分别引用到已有的 `style-guide.md`、`storyboard.md`、`tool-plan.md`、`review.md` 或 `retrospective.md`。Producer 交证据，Director 独立判断迁移价值，Creator 决定采用。C01–C12 不新增生产阶段，不改变原有阶段门、审批或记忆恢复规则，不自动修改已批准内容。

<a id="open-source-capability-discovery"></a>
## 开源能力发现

在选择第三方工具、Skill 或素材处理项目时，从仓库根目录运行一次 `python tools/capability_discovery.py "<2-5 concise capability keywords>" --offline`。默认只查公开能力目录和已有公开搜索缓存，不读私人摘要；本机缓存检索需要另行显式启用。获准联网后可去掉 `--offline`，本地目录有匹配时不联网，无匹配时才查询公开 GitHub 仓库并将精简结果缓存 7 天。默认最多返回 5 个候选。不要重复查询，也不要把私人信息作为公开搜索关键词。

仅在确实需要比较最新项目时使用 `--always-discover`；缓存过期或信息明显陈旧时才使用 `--refresh --always-discover`；`--offline` 禁止网络访问。最多深读前 1–3 个新候选的 README、LICENSE 和必要的安装/依赖说明。若本地项目状态为 `reviewed` 且 `reviewed_at` 在 90 天内，复用目录中的已有结论，不重复读取相同文档；只有上游重大变化或当前任务需要未覆盖细节时才定点补读。搜索结果只是候选，不是质量排名、可信背书或安装许可。

发现器不会逐个读取项目源码，不安装依赖、不运行脚本、不下载模型、不调用付费服务，也不会自动改写正式能力目录。阅读上游文档、版本、许可证、依赖和安装脚本；区分仓库许可证与模型、字体、示例素材等第三方条款。没有明确许可证的代码不得默认可自由复用。测试后再更新能力目录和证据。

仅在明确获准使用私人摘要时，按 [记忆规范](../../docs/zh-CN/11-workflow-memory.md) 复用相关短摘要；当前用户指令和已批准版本优先。只有获准写入且项目决定已确认、做法可复用或故障原因／修复已验证时才记录，未确认原因标记为假设。

1. 协助 Director 准备选题、受众、事实来源、目标、平台、预算和限制，形成 Brief。按[任务触发与依赖](../../docs/zh-CN/02-production-workflow.md#task-triggers-and-dependencies)选择研究、音乐、人声、素材及 Beat Map，与现有规划合并 Tool Routing。优先继承 Creator 最近认可的视觉体系并注明版本，不机械复制镜头。可选口播风格档案按 `docs/13-creator-voice-profile.md` 仅使用授权样本。
2. 保留 Script／内容规划，将 [Retention Audit](../../docs/zh-CN/08-quality-gates.md#retention-audit) 内置于创作，默认不另开一轮或增加 Agent。有旁白时 Director 提交拟录脚本和美术方向给 Creator；Producer 核对 `script.md`、版本、`PASS`、Creator 确认和必修项关闭。缺记录、版本不匹配、`REVISE` 或未关闭必修项时，停止口播稿锁定及录音准备。事实和安全问题必须修复并复核。无旁白时保留内容检查与适当提纲，不制造人声 WAV/SRT 或录音门禁。
3. 需要音乐时 Director 在 `audio-plan.md` 预选并核对权利；音乐约束口播时须在录音前完成。旁白启用时明确获批音频版本和时基；仅所选字幕、同步或正式交接路径需要时，才按 `docs/10-voice-and-timeline.md` 核对 WAV/SRT 及 Timeline Lock。只有音乐需要精确节奏／同步时，才按 `templates/AUDIO_PLAN.md` 建立正式 Beat Map。Producer 核验实际音乐／输入版本、SHA-256 和适用 `lock_id`；仅已有或获批工具可测 BPM、beat、onset。无工具时保留未测项和带时码听辨证据。Director 实听并确认该 Beat Map 版本；确认前只暂停依赖该图的动效，无依赖且获准工作可继续。音乐版本／映射变化时复核受影响事件。选择正式生产 loader 时全部既有批准／输入验证仍必须满足，不得削弱。
4. 分镜细度按复杂度，按 `templates/STORYBOARD.md` 保持状态、焦点、转场和阅读停留。仅音乐关联动效使用已确认 Beat Map；无图时按明确的项目时基与叙事节奏工作。素材／音频按需准备并追溯权利，复用授权本地素材及 FFmpeg/ffprobe；SFX 按有意义事件安排。stems 仅在工具、格式与授权明确时导出。默认使用已有素材，未经授权不生成音乐或调用付费服务。
5. 只核对启用工作真正需要的工具、规格、成本、许可和范围，复用已验证工具规划。跨 Agent／目录交接按 `docs/15-handoff-integrity.md`。安装、下载、付费、上传、覆盖和发布分别按授权处理。无依赖任务可并行，但不得并行改同一文件；失败只阻塞依赖任务。
6. 不确定性、集成风险或高返工成本触发样片，Producer 提交技术 QA，Director 审片，Creator 确认后才扩展依赖工作。跳过样片仍必须全片制作和全片预览。对实际声音执行 `templates/REVIEW.md` 中适用的 Mobile Audio Review，分别记录技术测量、桌面实听、手机扬声器实听和 Creator 结论；缺少必需实听证据保持 `UNVERIFIED`。无声时听审不适用，不制造 PASS。
7. 变更后复核受影响字幕、画面、节拍或听审项。Render 按约定交付触发，最终发布版在发布时准备，均保留适用授权。默认在现有记录中简记结果／问题／经验／未知；深度成本／ROI 分析需有价值问题和证据，不要求 Creator 计时或维护第二套账本。

仓库内可用 [阶段流程](../../docs/zh-CN/02-production-workflow.md)、[模板](../../templates/zh-CN)、[成本规范](../../docs/zh-CN/05-cost-and-permission.md)、[观众互动与悬念设计](../../docs/zh-CN/12-audience-interaction-design.md)、[创作者口播风格档案](../../docs/zh-CN/13-creator-voice-profile.md)、[配乐分析与音效设计](../../docs/zh-CN/14-audio-direction-and-sound-design.md) 与 [质量检查](../../docs/zh-CN/08-quality-gates.md)。文档链接供仓库源文件浏览。执行时从已核实的仓库根目录寻找对应文件。
