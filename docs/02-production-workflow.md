# 02｜生产流程与阶段门

每阶段先交付可检查文件，再由创作者对该阶段的具体版本确认。可在同一次回复中确认多份交付物，逐项写明阶段与版本即可。

遵循根目录 [AGENTS.md](../AGENTS.md)。默认使用 Portable Mode，按公开规范与当前项目文件确定阶段；不查找私人记忆。只有创作者为依赖私人记忆的个人任务授权私人远端且该仓库清单明确启用时，才按 [Personal Mode](19-personal-memory-integration.md) 交由私人仓库指导恢复。恢复失败只阻断依赖该记忆的工作，不替代或放宽本文件的阶段确认、锁定与操作授权。

角色以 [Director Read First](DIRECTOR_READ_FIRST.md) 为准。按 [制作前预检](16-production-preflight.md) 核对当前阶段的输入、权限和必需证据。Reviewer 对约定范围做独立检查，标明风险和验收结论；未执行时如实记录。Creator 保留最终决定权。

| 阶段 | 工作内容 | 主要负责人 | 交付物 | 提交确认时应具备 |
|---|---|---|---|---|
| 0 Brief | 选题、受众、平台、时长、目标 | Director + Creator | `brief.md` | 方向、画幅、目标输出与预算已明确 |
| 1 Research | 事实核验、来源、争议点 | Director | `script.md` 的事实核查表，复杂选题另用 `research.md` | 核心事实有出处，争议与未核验项有标注 |
| 2 Script | 口播结构、钩子、节奏、互动点 | Director + Creator | `script.md` | 拟录脚本有版本号，进入独立审核 |
| 2A Retention Audit | 以目标观众视角独立审核脚本 | Director 审核，Creator 确认 | `script.md` 审核记录 | 同版本 PASS、Creator 确认且必修项已关闭，才可锁定口播稿和开始录音 |
| 3 Art Direction | 画风、构图、色彩、材质、镜头语言 | Director + Creator | `style-guide.md` | 风格、目标画幅下的可读性和镜头需求明确 |
| 3A 音乐预选 | 确认音乐风格、候选、情绪结构及授权范围 | Director + Creator | `audio-plan.md` 录前预选 | 录音前完成 |
| 4 Voice | 真人录音，导出并校订 SRT | Creator + Producer | `voice/`、`voice/timeline-lock.md` | 音频、时间基准、SRT 与锁定记录一致 |
| 4A 正式 Beat Map | WAV/SRT 完成 Timeline Lock 后分析所选音乐，人工听辨重拍和乐句 | Producer 核验与测量，Director 听辨确认 | `audio-plan.md` Beat Map 与事件表 | Beat Map 确认前暂停正式动效细化，允许已授权的粗分镜和非时码准备 |
| 5 Storyboard | 依据锁定音频和 Beat Map 完成分镜与 Visual Rhythm Map | Director 设计，Producer 映射时码与核对可行性 | `storyboard.md` | 覆盖锁定时长，重要视觉节点含状态变化、观众焦点、阅读停留、转场和节拍或留白 |
| 6 Tool Routing | 确定最小可行工具与范围 | Producer 提案，Director 审查 | `tool-plan.md`、`dependency-manifest.csv` | 引擎、依赖、费用、预览限额和替代方案明确，适用的审批已记录 |
| 7 Assets & Audio | 准备插画、图表、录屏、实拍、BGM、音效、字体，并依据锁定人声形成声音方案 | Director 定方向，Producer 处理，Creator 审听 | `assets/`、`asset-manifest.csv`、`audio-plan.md` | 素材来源和许可可追踪；配乐结构、音效事件和 stems 方案可审 |
| 8A 样片 | 实现一个代表性片段并审片 | Producer 实现，Director 审片，Creator 确认 | `engine/`、`output/sample-vNN.mp4`、`review.md` | 通过样片门后扩展全片 |
| 8B 全片制作 | 扩展场景、动画、镜头和音画同步 | Producer | `engine/`、全片预览候选 | 全时长可审，交给第 9 阶段 |
| 9 全片预览 | 检查叙事、重点画面、字幕、音画 | Director 与 Creator 审片，Producer 提供技术证据 | `output/preview-vNN.mp4`、`review.md` | 完成 Mobile Audio Review，必修项已关闭且最终渲染授权已记录 |
| 10 Render | 最终规格渲染、转码、混音 | Producer | `output/master-vNN.mp4` | 母版技术检查通过，可进入后期 |
| 11 最终发布版 | 剪映等后期、字幕、封面、最终检查 | Creator + Director + Producer | `output/release-vNN.mp4`、按需同名 SRT、封面、`review.md` | 最终候选音频如有变化，复验受影响的听审项目。发布动作另行确认 |
| 12 Retrospective | 记录时间、成本、问题和可复用组件 | Director + Producer | [复盘记录](../templates/RETROSPECTIVE.md)、[单期私有成本账本](05-cost-and-permission.md#单期制作成本账本) | 审片和授权记录已归档，复盘引用账本摘要 |

收官时按[知识持久化规则](17-continuous-review-and-delivery.md#knowledge-persistence)核对约定的存储位置；公开制作不要求配置私人远端。

## 交接完整性门（跨 Agent、目录或设备传递时适用）

当交接包含多个文件、压缩包、锁定音频/字幕或可继续制作的工程时，按 [交接包完整性与锁定来源校验](15-handoff-integrity.md) 执行。交接前生成 HANDOFF_MANIFEST.csv；接收方在新目录完成 ZIP 结构、必需文件、文件大小、SHA-256 和 lock_id 交叉核验后，才能将状态标记为 HANDOFF VERIFIED。任一必需文件缺失、哈希不符或锁定来源不一致，状态为 HANDOFF BLOCKED，停止依赖该包的后续制作。简单的单文件交接可在交接说明中直接注明文件版本与哈希，无需为了形式增加 ZIP。


可选的创作者口播风格校准与私有档案见 [创作者口播风格档案](13-creator-voice-profile.md) 和 [档案模板](../templates/CREATOR_VOICE_PROFILE.md)。原始样本和已填写档案不得提交公开仓库。

配乐候选分析、BGM 时间安排、SFX 事件表、混音与许可记录见 [配乐分析与音效设计](14-audio-direction-and-sound-design.md) 和 [音频方案模板](../templates/AUDIO_PLAN.md)。

文件命名与模板映射见 [仓库与单期目录](07-repository-structure.md)。音频与 SRT 的版本、时码和改版规则见 [真人配音与时间轴](10-voice-and-timeline.md)。脚本中的信息缺口、悬念、观众心理参与和结尾尾巴见 [观众互动与悬念设计](12-audience-interaction-design.md)。

## 三个审片确认点

| 确认点 | 证据 | 通过后可推进 |
|---|---|---|
| 样片 | 锁定录音下的 5–10 秒代表片段。记录来源时间范围、画幅、预览规格和候选版本。创作者确认镜头语言、画面风格、字幕可读性与口播关键落点。 | 按已确认工具计划扩展全片，制作全片预览。 |
| 全片预览 | 低成本全时长候选。审查事实、叙事连续性、全片音画与字幕、重要画面和未关闭问题。对候选按 [Mobile Audio Review](08-quality-gates.md#mobile-audio-review) 记录手机实听。 | 在已有授权覆盖最终规格、时长和费用的前提下开始母版渲染。 |
| 最终发布版 | 对母版或剪映实际导出的发布文件复查编码、帧率、尺寸、音画、字幕、封面和素材权利。需提供源文件与交付物的版本关联。 | 归档已通过的发布版。如需上传或公开，再确认平台、范围与操作。 |

每次在 `review.md` 记录阶段、候选文件、锁定编号、审查者（Reviewer）及独立核验范围、证据、必修问题、复验结果和创作者结论。结论用「通过 / 修改后再审 / 暂停」。必修项全部关闭后提交通过申请。候选有变更时生成新版本，复查受影响的条目及相关上下游；当前待交付版本需要新的确认记录。具体验收项见 [质量验收](08-quality-gates.md)，工具和费用授权见 [成本与权限](05-cost-and-permission.md)。

## 关键规则

- **先完成 Retention Audit 和音乐预选，再录音。** 用录后锁定的 WAV/SRT 和已确认的 Beat Map 设计正式动效。较简短的视频可将低成本预览同时提交为样片和全片预览，仍分别确认两组验收项。
- **脚本阶段检查观众互动。** 默认寻找一个与知识内容自然结合的预测、判断、选择或具体评论问题，并设计揭晓/反馈；不适合时允许不加，不为互动而互动。已完成并确认的脚本不因新增规范而自动返工。
- **先复用本地环境。** 先在低成本预览中检查构图、镜头、节奏和性能。新增工具按 `tool-plan.md` 申报用途、替代方案、成本、许可与回滚方式。

## 连续镜头审查补充

全片扩展前由 Director 审核代表性连续镜头，记录转场意图和重复情况。全片完成后执行 1× 连续审片并登记时间码。执行办法见[连续审片与交付检查](17-continuous-review-and-delivery.md)。

## 全局项目状态

Producer 协调资源并维护项目状态表，Director 核对创意决定和批准范围，逐项记录内容、视觉、音频、技术、交付的当前版本、负责人、批准范围、阻塞和下一步。每次交接核对各工作流及依赖，避免局部任务挤占其他任务。具体门禁见[连续审片规范](17-continuous-review-and-delivery.md)。
