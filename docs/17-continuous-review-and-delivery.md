# 连续审片、转场与音频交付检查

本文件规定整期候选的连续审查、状态追踪与交付证据。每个候选的具体证据统一记录在单期 review.md；其他文档引用该记录，不重复建立平行表格。

## 全片转场专项与连续 1× 审片

Director 在全片扩展前审阅覆盖开场、解释、证据和结尾的代表性连续镜头。Executor 按项目帧或毫秒时间码，为全片每一个镜头边界建立转场台账，至少记录前后镜头、边界时间、转场类型（包括直接切）、叙事目的、背景/前景变化、相邻重复次数及局部扎堆区间，并关联问题 ID。相邻镜头反复使用同一模板时标记证据，交 Director 判断是否调整。

全片候选完成后，Director 必须从第一帧到最后一帧进行完整、连续、1× 播放审片，并在 review.md 记录候选版本、文件、时长、审片人、日期、播放方式、连续完成状态和结论。不得跳播、拖动进度条、倍速或以静态联系表替代。若播放中断、跳转或速度发生变化，该次记录不能作为连续审片 PASS；应从头重新完成一次 1× 连续审片。审片问题可同步记下时间码，但不得为了局部检查而把分段观看记作全片连续通过。

静态联系表、自动检测、单个样片和代表性镜头通过，都不能证明全片创意节奏通过。未完成完整 1× 连续审片时，创意节奏保持 UNVERIFIED；未关闭的必修问题保持开放。

## 整期状态快照

Director 在每次阶段交接、候选版本发生重大变化或发现跨工作流阻塞时，更新该候选的 review.md「整期状态快照」。至少覆盖内容、视觉、音频、技术和交付五条工作流，并记录每条工作流的当前版本、负责人、已批准范围、状态、证据位置、阻塞/依赖及下一步。状态使用 NOT STARTED / IN PROGRESS / PASS / BLOCKED / UNVERIFIED；不得把一个子系统的 PASS 推断为整期 PASS。

快照必须明确当前候选版本和 lock_id（如适用），并列出未关闭必修问题及尚未验证的门禁。阶段推进只依据当前候选的实际证据和已授权范围；专项工作完成后，Director 仍需回看整期状态与上下游依赖。

## 三方独立验收与版本约束

每个需要验收的候选版本分别记录三项结论，均须指向同一个确切候选文件/版本：

- **技术 QA — Executor：** 检查解码、规格、帧/时间轴完整性、音画同步、音频完整性、字幕与技术可复现性，并提供可定位证据。
- **创意 QA — Director：** 检查事实表达、开场主题建立、叙事理解、观众焦点、阅读停留、镜头连续性、转场台账和完整 1× 审片。
- **创作者验收 — Creator：** 决定是否接受当前候选、接受哪些已说明的主观瑕疵，以及是否授权进入下一阶段或发布。

三项结论分别使用 PASS / REVISE AND REVIEW AGAIN / PAUSE，并记录审查人、日期、候选版本、证据、必修问题和复验结果。技术 PASS 不等于创意 PASS；Director 的创意 PASS 不等于 Creator 接受；Creator 对某个候选的接受也不自动授权公开发布。候选文件或关键输入发生变化时，旧候选的 PASS 不自动转移，必须复查受影响项目和相关上下游依赖。

## 创作者反馈与问题重复提醒

反馈记录原意、适用范围（镜头、章节或全片）、强度、意图及例外。含义不清时由 Director 澄清，禁止自行把局部肯定扩大为全片模板，或把局部否定扩大为绝对禁令。转场由前后镜头关系、叙事功能、节奏和视觉材料决定，不机械轮换。

每项持续问题使用稳定 Issue ID。Creator 再次指出已经记录过的问题时，在 review.md「创作者重复提醒记录」追加一条，保留日期、对应 Issue ID、反馈摘要/出处、Director 的具体响应和后续复验候选。只有 Creator 实际重复提醒才增加记录；初次反馈不计作重复提醒。历史次数未知时填写 UNKNOWN，不预填零，也不以抽象口号的重复复述代替问题整改。

## 交付与兼容性

保留锁定音频和无损母版。需要兼容播放版时，以视频流复制、音频转换生成独立文件，记录编码、时长、哈希及视频流一致性。完整解码并复测音频峰值、尾音和同步。手机缩放检查与真实设备播放分开登记，缺少真机证据标记 UNVERIFIED。发布由 Creator 另行明确授权。

## 职责与证据

Director 决定观众理解目标、视觉叙事、镜头焦点、节奏和转场意图，并负责整期状态与创意 QA。Executor 实现已确认意图，提交帧号、时间码、转场边界、技术 QA 和可复现证据。Creator 决定接受瑕疵、要求返工及是否授权下一阶段/发布。保留版本、锁定文件、审查证据和确认出处；清理仅针对明确授权且逐项确认安全的文件。

## Knowledge persistence

At closeout, verify the approved public documentation on the remote branch and record its commit and content hashes. Store confidential records only in an explicitly authorized private remote location and verify retrieval. Track unresolved persistence separately. Local memory is a working cache. Review local cleanup candidates only after remote verification, preserving unique assets and uncommitted work. New projects read the current Director entry and linked standards.
