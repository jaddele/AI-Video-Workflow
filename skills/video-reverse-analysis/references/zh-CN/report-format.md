<a id="video-reverse-analysis--standard-report"></a>
# 视频逆向分析｜标准报告

> [English](../report-format.md) | 简体中文（完整译本；英文为唯一规范源）

每个源版本复制本结构填写一份 `reverse-analysis.md`。长表、完整可辨转录、关键帧和测量报告用相对链接作为附件，只在本报告维护结论。按权限决定保存与共享范围；原始视频、完整转录、私有提示词、个人信息和未授权资产不进入公开仓库。未执行的节保留标题，注明原因和影响。

**时间轴：** 一律显示相对源时间。保留原始 PTS、timebase、轨道、源零点与转换关系；代理另记与源的映射。按同一轨道的时基将 PTS 换算为时间，再映射到共同源零点，保留轨道起点偏移。主镜头用半开区间 `[start, end)`，软转场、画中画和镜内事件另列。可变帧率使用实际显示时间，不用平均帧率反推帧号。毫秒显示不代表毫秒精度；注明采样分辨率、边界范围或误差。

**证据类型：** `实际观察` / `工具提取` / `客观测量` / `技术推测` / `创作解释` / `UNKNOWN`。每项关键结论引用证据 ID，能追溯到源版本 → 时间码/轨道 → 帧或附件 → 提取/测量方法 → 人工复核状态。缺少证据时写 `UNKNOWN`、原因和影响；受权限或前置条件阻塞的操作标为 `BLOCKED`。

<a id="1-task-and-source-integrity"></a>
## 1. 任务和素材完整性

- 问题、目标情境、模式（`QUICK` / `TARGETED` / `FULL`）、执行步骤、未执行步骤及原因：
- 来源、版本、字节数、SHA-256、允许的操作及授权出处、成本上限、报告与派生物去向：
- 容器与轨道、编码、时长、显示尺寸／旋转、色彩、帧率模式、PTS/timebase、源零点与代理映射：
- 工具及版本、实际解码覆盖／异常、证据 ID：

<a id="2-actual-viewing-coverage"></a>
## 2. 实际观看覆盖

`WATCHED_FULL` 为该版本正常速度完整连续观看；`WATCHED_PARTIAL` 为实际连续观看的一部分；`FRAME_SAMPLED` 为仅查看抽帧；`TRANSCRIPT_ONLY` 为仅查看转录／文字；无可确认记录用 `UNKNOWN`。分别记录实际观察者；解码、静帧或一方观看不能为另一方补足覆盖。只有一名分析者时，另一方标 `UNKNOWN` 并注明没有独立观察。

| 角色 | 源版本 | 覆盖状态 | 区间／速度／媒介 | 实际可听轨道／中断 | 独立首遍记录及证据 ID |
|---|---|---|---|---|---|
| Director | | | | | |
| Producer | | | | | |

<a id="3-overall-video-structure"></a>
## 3. 视频整体结构

简述内容、观众问题和结构；以「相对源区间｜主张、例证、反转或结论｜证据 ID」逐段记录；没有完整观看就说明覆盖边界。

<a id="4-complete-intelligible-narration-and-timecodes"></a>
## 4. 完整可辨识口播及时间码

| 相对源区间／轨道 | 说话人（如可辨） | 实际口播 | 字幕轨／画面字幕差异、听不清或重叠 | 专名、数字、否定词复核及证据 ID |
|---|---|---|---|---|
| | | | | |

<a id="5-screen-text-and-prompt-inventory"></a>
## 5. 屏幕文字和提示词清单

| 文本 ID | 类别 | 相对源区间／帧／画面区域 | 可见文字或未核提取／重建内容 | OCR 原始输出 | 人工逐字校对稿及截断／遮挡 | `text_class` | `provenance` | `verification_status` | `execution_status` | 证据 ID（含执行证据，如有） |
|---|---|---|---|---|---|---|---|---|---|---|
| | 屏幕文字／字幕／提示词 | | | | | | | | | |

| `text_class` | 定义 |
|---|---|
| `VERBATIM` | 人工核对并与可读来源逐字一致；保留原语、标点、换行及可见边界。 |
| `OCR_EXTRACTED` | 尚未逐字人工核对的原始 OCR，保留工具版本、帧、区域和可用的置信信息。 |
| `INFERRED` | 分析者根据效果或上下文做的重建；只进入 §11 的重建分表，不冒充作者原文。 |
| `UNKNOWN` | 证据不足、冲突、不可辨识或无权访问；说明原因。 |

- `provenance`：`SCREEN_VISIBLE` / `OCR_TOOL` / `CREATOR_SUPPLIED` / `SOURCE_PROJECT_FILE` / `ANALYST_RECONSTRUCTION`。有多个来源时逐一关联证据；无可确认来源写 `UNKNOWN`。
- `verification_status`：`HUMAN_VERIFIED` / `UNVERIFIED` / `CONFLICTING`。
- `execution_status`：`EXECUTION_VERIFIED` / `VISIBLE_ONLY` / `UNKNOWN`。可见不等于执行，OCR 不等于人工确认，推测不等于原文。文字已核对且只证明屏幕可见时记 `VISIBLE_ONLY`；未核 OCR 或推测内容缺乏执行证据时记 `UNKNOWN`。经核实的源工程、运行日志或作者确认能把确切文本与实际运行关联时，才写 `EXECUTION_VERIFIED` 并引用对应证据。
- 原始 OCR 和人工修订稿分列，不覆盖原稿；被裁切、遮挡的文字标明缺口，不补全。

<a id="6-complete-shot-timeline"></a>
## 6. 完整镜头时间轴

| `shot_id` | 相对源 `[start, end)`／边界容差 | 关键帧 | 切点候选与人工判定 | 焦点／声画要点 | 证据 ID |
|---|---|---|---|---|---|
| | | | | | |

列出覆盖缺口、软转场的交叠区间和镜内事件。工具发现的变化标作候选，人工判定硬切、叠化、遮挡、闪光、画中画或镜内变化。

<a id="7-visual-design-analysis"></a>
## 7. 视觉设计分析

以镜头或区间记录构图、景深、空间层级、焦点、色彩／明暗、材质、排版与阅读停留。每项分开写「现象｜对理解的作用｜证据类型和 ID」。

<a id="8-animation-camera-motion-and-transitions"></a>
## 8. 动画、运镜与转场

以层或转场区间填写「初始状态｜进入／运动／落稳／停留／退出｜方向、相对位移、时长、遮挡、视差｜时码与证据 ID」。无法区分的实现链接到 §11。

<a id="9-audio-structure-and-audiovisual-relationships"></a>
## 9. 音频结构和声画关系

| 相对源区间／轨道 | 人声／BGM／SFX／静默／重拍或乐句 | 画面对应事件／领先或滞后 | 独立轨或混音判断、方法／误差 | 证据 ID |
|---|---|---|---|---|
| | | | | |

<a id="10-narrative-attention-and-information-payoff"></a>
## 10. 叙事、注意力和信息兑现

逐段列「承诺或问题｜解释和证据｜回收或未兑现｜引导、阅读负荷及抢焦点｜证据类型和 ID」。没有观众数据，注意力与留存只作为解释或待验证假设。

<a id="11-technical-routes-and-alternative-implementations"></a>
## 11. 技术路线与备选实现

| 效果及依据 | 最小可行路线 | 备选实现／反证 | 区分所需证据 | 未知模型、参数或工程栈 | 证据 ID |
|---|---|---|---|---|---|
| | | | | | |

**重建提示词单独列：**

| 文本 ID | 重建内容／重建选择 | `text_class` | `provenance` | `verification_status` | `execution_status` | 支持、反证与证据 ID |
|---|---|---|---|---|---|---|
| | | `INFERRED` | `ANALYST_RECONSTRUCTION` | `UNVERIFIED` | `UNKNOWN` | |

<a id="12-principles-transfer-and-failure-conditions"></a>
## 12. 原理提炼、迁移和失效条件

| 问题 | 可观察现象 | 原理解释 | 实现证据 ID | 适用条件 | 反例或失效条件 | 目标改造 | 原则／代码／资产及权限 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

<a id="13-minimum-cost-validation-and-measurements"></a>
## 13. 最低成本验证及实测结果

| 目标／对照 | 通过和失败条件／容差 | 媒介选择及成本上限 | 版本、输入和操作 | 执行状态 | 实测、差异、成本及证据 ID |
|---|---|---|---|---|---|
| | | | | 方案／已执行／BLOCKED | |

<a id="14-unknown-counterexamples-disagreements-and-limits"></a>
## 14. UNKNOWN、反例、分歧和限制

| 涉及的结论／范围 | 未知、反例、分歧或限制 | 支持或反证 ID | 复核结果、影响和下一步 |
|---|---|---|---|
| | | | |

<a id="15-evidence-index-and-both-parties-signatures"></a>
## 15. 证据索引和双方签署

- Reviewer 独立核验范围、风险和结论（缺席填未执行）：

| 证据 ID | 结论 ID／证据类型 | 源版本 | 相对源时间／轨道 | 原始 PTS、timebase、零点及转换 | 帧或附件 | 提取／测量方法、工具版本和误差 | 人工复核状态 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- Producer 技术签署（日期、报告版本、核验范围、未决项）：
- Director 创意签署（日期、报告版本、解读和迁移结论、未决项）：
- Creator 采用／公开决定（如适用）：

没有实际独立交叉复核或第二方签署时，注明未执行；不以同一分析者的另一份笔记代签。保留本节，不把缺项计为通过。

<a id="synthetic-filled-example-fictional-not-executed"></a>
### 合成填写示例（虚构，未运行）

假设 `SYNTH-01` 的合成画面显示一张写有「蓝色方块」的卡片。下文引用的中文原句及 OCR 误识内容有意作为合成证据原样保留；重建句表示“蓝色方块居中，缓慢入画”，OCR 行有意将最后一个字识别错误。下表展示填写规则，不是一次实际观看、OCR 或执行记录。示例中的 `E-S01` 假定对应 `v:0` 的 PTS `50`、timebase `1/25`、源零点 `0`、相对时间 `2 s` 的画面区域；`E-S02` 假定关联同一帧的原始 OCR。两项均未就真实媒体取证。

| 示例 | 文本 | `text_class` | `provenance` | `verification_status` | `execution_status` | 证据 ID |
|---|---|---|---|---|---|---|
| 假定已人工核对画面 | 蓝色方块 | `VERBATIM` | `SCREEN_VISIBLE` | `HUMAN_VERIFIED` | `VISIBLE_ONLY` | `E-S01` |
| 假定 OCR 误读，保留原稿 | 蓝色方决 | `OCR_EXTRACTED` | `OCR_TOOL` | `UNVERIFIED` | `UNKNOWN` | `E-S02` |
| 分析者另拟复现描述 | 蓝色方块居中，缓慢入画 | `INFERRED` | `ANALYST_RECONSTRUCTION` | `UNVERIFIED` | `UNKNOWN` | `E-S01`，仅支持可见方块 |
| 未取得实际运行输入 | UNKNOWN | `UNKNOWN` | `UNKNOWN` | `UNVERIFIED` | `UNKNOWN` | — |
