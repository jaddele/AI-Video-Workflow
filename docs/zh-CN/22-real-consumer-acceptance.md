<a id="22--real-project-consumer-integration-and-production-evidence-acceptance"></a>
# 22｜真实项目消费者接入与生产证据验收

> [English](../22-real-consumer-acceptance.md) | 简体中文（完整译本；英文为唯一规范源）

本文补充 [生产流程与阶段门](02-production-workflow.md) 中的 shots.json 下游消费契约，以及 [Timeline Engine](../../timeline-engine/README.zh-CN.md) 的合成消费者示例。它定义真实项目接入后如何采集证据、如何描述验证范围；**不提供渲染器，也不把某一期的本机生产结果等同于公共仓库的通用能力验证。**

<a id="1-distinguish-evidence-levels"></a>
## 1. 区分证据等级

| 等级 | 标记 | 能证明什么 |
|---|---|---|
| 1 | DOCUMENTED | 存在设计、说明、计划或决策记录。 |
| 2 | STATIC_VERIFIED | 文件、配置、审批记录、契约及字节绑定已静态核对。 |
| 3 | UNIT_TESTED | 单元、Schema、契约或 CI 测试实际执行。 |
| 4 | SYNTHETIC_TESTED | 合成素材贯通接口、数据映射或失败分支。 |
| 5 | REAL_INPUT_CONSUMED | 真实项目的获批输入已被正式消费者读取，并有运行行为证据。 |
| 6 | FULL_PRODUCTION_VERIFIED | 真实审批、正式消费、全长输出及成片技术验收均可追溯。 |

证据等级描述的是已证明的范围，不是质量评分。文档、静态检查、单元测试或合成数据测试不能自动升级为真实项目生产验证。

<a id="2-minimum-real-project-acceptance-path"></a>
## 2. 最小真实项目验收路径

1. **固定获批输入。** 明确项目批准的 Timeline Lock、源 PCM WAV、工作 SRT、完整候选目录、分镜主表、`lock_id` 与精确有理帧率。使用 `storyboard.py --require-approval` 生成带批准绑定的 v2 `shots.json`。
2. **通过正式消费者加载。** 在制作工程入口调用 `load_production_shots`，传入本次交接的 `shots.json`、分镜、候选、批准记录、WAV、SRT、`lock_id` 和帧率。把函数返回的 `shots` 及其 `cue_ids` 直接交给调度器；按现有消费契约，从同一已验证版本的候选中解析所引用的 Cue。不要在校验后又绕过加载器重新读取未经验证的 JSON。
3. **证明下游确实消费。** 记录运行标识、输入文件摘要、批准摘要、镜头半开帧区间、调度结果及实际输出覆盖。对关键 Cue 和画面事件记录首个实际输出帧；如果要声明全部 Cue、焦点或锚点均已覆盖，应提供相应的完整映射证据。
4. **绑定真实输出。** 记录输出文件 SHA-256、分辨率、帧率、帧数和时长。按项目需要保留音频采样率、声道数、PCM 采样帧数/采样时钟，以及字幕文本与时码往返核验结果。输入摘要、运行轨迹与输出摘要应能相互定位。
5. **完成媒体验收。** 用 `ffprobe` 检查媒体流参数，并对全长文件严格解码至 EOF。解码完整性、连续播放、音画同步和真实设备播放是不同证据；分别记录测量方式与范围，不用其中一项代替其他项。
6. **只复验受影响范围。** 输入、调度和输出未变化时，结项引用已通过的 QA 与摘要。复用还要求检查实现、相关环境和范围相同；历史 PASS 不证明另一个提交或候选已通过。发生输入或成品变化，或出现有证据的新风险时，只重跑受影响的检查；不要把重复全片测试次数当作质量指标。

<a id="3-boundaries-for-status-claims"></a>
## 3. 状态声明边界

- **SYNTHETIC_TESTED** 只证明合成素材下的接口或行为，不证明真实项目消费者已接入。
- **REAL_INPUT_CONSUMED** 要求实际项目的获批输入被正式消费者读取，并有可追溯的运行行为；仅仅把真实文件放在目录里不算。
- **FULL_PRODUCTION_VERIFIED** 还要求正式输出覆盖完整项目时长，并完成适用的媒体技术验收。
- **PUBLIC REPRODUCIBILITY** 是另一项独立主张。只有外部使用者能够取得所需公开代码、输入/夹具和操作说明，并复现相应结果时，才可声称公共通用生产能力已公开复现。一个私有项目的本机成功，只能证明该项目和该环境中的接入结果。

<a id="4-blocking-conditions"></a>
## 4. 阻断条件

遇到批准记录缺失、输入摘要不匹配、加载器拒绝、镜头区间存在缺口或重叠、关键 Cue/事件未被实际调度、输出身份无法绑定，或全长解码失败时，停止依赖该交接的生产并查明原因。不得以截图、静态 JSON 或合成测试替代缺失的运行证据。

<a id="5-related-standards"></a>
## 5. 相关规范

- [shots.json 下游消费契约](02-production-workflow.md#shotsjson-downstream-consumer-contract)
- [Timeline Engine 的导出、校验与消费者接口](../../timeline-engine/README.zh-CN.md)
- [质量验收与媒体检查](08-quality-gates.md)
- [连续审片与交付检查](17-continuous-review-and-delivery.md)
