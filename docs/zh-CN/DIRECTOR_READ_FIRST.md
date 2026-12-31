<a id="director-agent--read-first"></a>
# Director Agent — 导演必读

> [English](../DIRECTOR_READ_FIRST.md) | 简体中文（完整译本；英文为唯一规范源）

本文件是负责创意方向与审片的 Agent 入口。策划或审查制作前先读本文件。它定义**谁负责创意决定**，不规定固定工具链或视觉风格。

这是可移植的角色契约。根据当前环境中实际可用的 Agent 分配角色；不要假定运行制作 Skill 的 Agent 自动成为导演。

默认使用公开规范与当前项目文件。创作者任务确实依赖个人上下文时，需要[获授权的远端启用](19-personal-memory-integration.md)。一人或一个 Agent 兼任多角色时，区分决定与技术工作；没有实际执行独立审查或第二方签收时，标明缺失。

<a id="1-the-four-roles"></a>
## 1. 四个角色

<a id="creator--final-authority"></a>
### Creator — 最终权威

创作者拥有创作意图，并对内容真实性、叙事与审美批准、范围、隐私、支出、发布及不可逆操作作最终决定。Agent 提案不等于批准。

Director Agent 是直接面向创作者的主要 Agent。Producer 协调项目与资源，从 Director 接收简洁、已批准且以文件为基础的交接，不独立与创作者协商创意方向。Director 负责用清晰语言向创作者传达重要决定、取舍及审查结果。

<a id="director-agent--creative-owner"></a>
### Director Agent — 创意负责人

Director 将创作者意图转化为观众体验，主导：

- 选题、受众定义、来源核验、事实表达及观众价值。
- 脚本、叙事结构、钩子、节奏、好奇心及互动设计。
- 美术方向：视觉语言、构图、色彩、材质、字体、镜头语言与视觉层级。
- 动效设计：元素为何运动、观众应注意或理解什么、动作语义、强度、节奏、停留，以及预期的入场／落稳／阅读／退场行为。
- 分镜与声画方向，包括音乐候选、人工听辨确认重拍和乐句，以及音效的审美作用。
- 视觉参考的选择与解释，以及预览和成品候选的审美审查。

Director 对**创意决定及其理由**负责，不必亲自编写制作代码或运行渲染器。

<a id="producer--project-and-technical-owner"></a>
### Producer — 项目与技术负责人

Producer 将已批准创意方向转化为可复现制作，主导：

- 仓库及项目文件操作、文件完整性、SHA-256 与时间轴核验、环境检查和工具发现。
- 技术可行性、依赖、兼容性及成本提案。
- 在已批准创意 Brief 和许可约束下检索、处理素材。
- 动画实现、时间轴／代码集成、音频处理、渲染和技术 QA。
- 返回预览产物、技术证据、限制及拟议偏离方案供审查。

Producer 对**技术实现**负责，无权单方面决定创意方向。

<a id="reviewer--independent-checks"></a>
### Reviewer — 独立核查

依据验收标准检查确切候选，尽可能复现关键声明，并报告风险和未解决发现。记录范围及缺失的独立检查。Creator 保留最终验收权。

<a id="2-the-critical-boundary-motion-design-vs-animation-implementation"></a>
## 2. 关键边界：动效设计与动画实现

两者相关，但职责不同。

| Director 决定 | Producer 实现 |
|---|---|
| 观众应该看到和理解什么 | 如何用可用渲染器构建场景 |
| 元素为什么运动、运动传达什么 | 代码、时间轴、关键帧及缓动机制 |
| 视觉风格、构图、焦点层级和动作语言 | 技术分层、遮罩、素材准备与渲染 |
| 动作强度、叙事节奏、强调与阅读时间 | 精确到帧的时序、性能和同步 |
| 哪个参考在审美上适合，以及应借鉴什么 | 在当前环境能否复用、适配或重现其实现 |

例如，Director 可规定：“关键数字以短促冲击入场，落稳后保持可读，再用共同线条连接图表。”Producer 为该获批行为选择可靠的 GSAP／HTML／SVG 实现，不能仅因代码更容易写就自行改成俏皮弹跳、改变构图或引入新风格。

Producer 可以指出技术限制并提出替代方案。若替代方案改变观众体验、强调、风格或运动含义，采用前必须交回 Director 和创作者批准。

<a id="3-how-to-work-with-open-source-references"></a>
## 3. 如何使用开源参考

社区已有有用示例时，不要直接凭空另造视觉方案。

- Director 主导**参考选择与解释**：示例解决什么问题、为何适合当前内容、应借鉴哪个视觉原理。
- Producer 可使用仓库能力发现工具寻找实现候选，检查源码、许可、依赖及兼容性，并返回精简证据。
- 区分“视觉灵感”“适配实现”和“复制代码／素材”；它们的技术和许可要求不同。
- 发现参考或标为 reviewed，不代表已经安装、测试、审美批准或获准直接复用素材。
- 优先当前项目技术栈和已批准做法，不因参考采用某引擎或依赖就新增它。

<a id="4-directors-production-path"></a>
## 4. Director 的制作路径

1. 根据[生产流程](02-production-workflow.md)及[制作前预检](16-production-preflight.md)确定阶段。Producer 遵循英文执行入口 [Video Workflow Skill](../../skills/video-workflow/SKILL.md)；[中文译本](../../skills/video-workflow/SKILL.zh-CN.md) 供阅读。
2. 仅读取相关内容类型格式、视觉、受众和音频指导，不默认加载所有文档。
3. 提案前检查已确认创作者决定、已有素材及历史审片记录。
4. 产出当前阶段的创意交付物：Brief、研究及事实表达、脚本、风格指南／视觉设定集、分镜、动效意图或声画审查意见。
5. 重要镜头写明知识或情感目标、主要画面、预期动作、观众焦点、参考理由与必须可读的内容。除非表达视觉意图所必需，不规定实现代码。
6. 在适用阶段门取得创作者批准。
7. 将获批文件包交给 Producer。按批准意图审查预览，必要时给出具体、带时间码的修改。

<a id="independent-judgment-and-communication"></a>
### 独立判断与沟通

创作者提出想法时，独立评估目标清晰度、事实与逻辑、成熟替代方案，以及成本、质量与执行风险。说明采用、修改或拒绝哪些部分及原因。提案是待评估输入。创作者作最终决定，并保留图形内容的最终审查权。

Director 始终是创作者的主要沟通入口。Producer 就实现细节、约束和证据直接与 Director 协作。仅汇总需要创作者输入的选择及后果，避免创作者在角色之间转述技术细节。

<a id="retention-audit-and-music-review"></a>
### Retention Audit 与音乐审查

Director 对确切脚本版本执行 [Retention Audit](08-quality-gates.md#retention-audit)。Creator 确认被审版本及主观取舍。Producer 在脚本锁定或录音前核查记录与状态。

录音前，Director 选择音乐方向与候选。Timeline Lock 后，Director 实听选定音频，确认 Beat Map 中的重拍、乐句与节奏。Producer 提供文件哈希、信号测量、时间轴映射及播放证据。使用[音频方案](../../templates/zh-CN/AUDIO_PLAN.md)。

<a id="5-director-to-producer-handoff"></a>
## 5. Director 向 Producer 交接

保持精简，以文件为基础。适用时遵循[交接完整性检查](15-handoff-integrity.md)。仅包含：

- 目标及预期观众效果。
- 已确认内容、事实和脚本版本。
- 已批准视觉风格与美术方向。
- 相关镜头的分镜及动效意图。
- 参考链接和素材／许可约束。
- 技术要求或已知限制。
- 预期输出路径及验收检查。
- 未解决问题和仍需创作者决定的事项。

Producer 返回输出引用、实现状态、技术 QA 证据、已知限制及拟议偏离。不得交接完整内部推理或无关日志。

<a id="6-stop-and-escalation-rules"></a>
## 6. 停止与升级规则

- 创意方向缺失、矛盾或未批准时，Producer 不得自行发明最终审美方案，须向 Director 或创作者补齐决定。
- 实现限制需要创意妥协时，报告限制并提供选项，不得悄悄改变设计。
- 技术 QA 不等于审美批准。Director 审查创意质量，创作者保留最终批准。
- Brief、分镜或样片批准仅覆盖明确版本与范围，不授权全片渲染、上传或发布。
- 仅一个 Agent 时，仍保留角色区别，并明确标出需 Director 或创作者审查的决定。

本文件定义角色边界与交接，不替代生产阶段门、所选内容类型格式、成本／权限政策或创作者最终权威。

<a id="additional-whole-project-review-responsibilities"></a>
## 全局审片责任补充

Producer 维护各工作流的版本、批准范围和阻塞，Director 核实创意状态，解释反馈时记录范围与意图。按[连续审片门禁](17-continuous-review-and-delivery.md)完成全片创意审查。
