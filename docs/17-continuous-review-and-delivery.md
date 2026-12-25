# 连续审片、转场与音频交付检查

## 全片转场专项

Director 在扩展前审阅覆盖开场、解释、证据和结尾的代表性连续镜头。Executor 按项目帧记录每处转场的前后镜头、类型、叙事目的、背景与前景变化。相邻镜头反复使用同一模板时标记时间码，交 Director 决定是否调整。将连续 1× 全片审片结果与静态联系表分别登记，未完成连续审片不得标记视觉节奏通过。单个样片通过不代表全片通过。

## 交付与兼容性

保留锁定音频和无损母版。需要兼容播放版时以视频流复制、音频转换生成独立文件，记录编码、时长、哈希及视频流一致性。完整解码并复测音频峰值、尾音和同步。手机缩放检查与真实设备播放分开登记，缺少真机证据标记 UNVERIFIED。发布由创作者另行授权。

## 职责与证据

Director 决定视觉叙事和转场意图，Executor 实现并提交帧号、时间码与技术 QA。创作者决定接受瑕疵或返工。保留版本、锁定文件和审核证据，清理仅针对明确授权且逐项确认安全的文件。

## 创作者反馈与全片节奏门禁

反馈记录原意、适用镜头或全片范围、强度、意图及例外。含义不清时请 Director 澄清，禁止自行扩大为绝对禁令。转场选择由叙事决定，避免机械轮换。

Director 在扩展前核查首帧有效性、主题明确、口播直击痛点、视觉主体清晰。逐镜维护视觉节奏表，记录镜头目的、焦点、停留时间、运动、转场及音画关系。核对阅读时间和镜头重叠，发现音画争夺注意力时标记时间码并提交调整。

逐边界记录转场类型、动机、连续重复次数及局部集中区间。代表性连续镜头通过后，仍须对完整候选进行 1× 不间断 Director 审片，记录版本、时间码、结论和必修项。技术 QA 与创意 QA 分别签署。

## Knowledge persistence

At closeout, verify the approved public documentation on the remote branch and record its commit and content hashes. Store confidential records only in an explicitly authorized private remote location and verify retrieval. Track unresolved persistence separately. Local memory is a working cache. Review local cleanup candidates only after remote verification, preserving unique assets and uncommitted work. New projects read the current Director entry and linked standards.

结项复盘时同时筛选可通用的方法；版本发布前集中审查是否应迁移到公共核心，优先复用已有能力，不机械复制私人记忆。执行和证据要求见 [公共核心与知识演进治理](18-knowledge-evolution-governance.md#3-公共方法的持续提炼与社区维护)。


## 生产验证、私人复盘与公共方法回馈

视频制作阶段，团队以公共项目当前推荐版本为生产基准；私人记忆只在用户明确启用时作为可选个性化上下文，不是生产门禁。真实制作结果用于检验公共流程、Skill、模板和工程接口。

结项后，维护者先把复盘、失败、证据、成本和待验证假设沉淀到获授权的私人记忆仓库，再检查公共项目是否已有等价能力。只有具备通用价值的内容才脱敏、验证并通过 PR 回馈公共项目。公共更新达到合理质量门槛即可发布，不应为追求完美而长期搁置。详细治理见 [公共项目与知识演进治理](18-knowledge-evolution-governance.md)。
