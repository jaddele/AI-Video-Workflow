<a id="02--production-workflow-and-stage-gates"></a>
# 02｜生产流程与阶段门

> [English](../02-production-workflow.md) | 简体中文（完整译本；英文为唯一规范源）

对适用工作先交付可检查文件，再由创作者确认具体版本；复用现有记录，不为每个阶段另开文件。可在同一次回复中确认多份交付物，逐项写明阶段与版本即可。

执行时遵循根目录英文权威入口 [AGENTS.md](../../AGENTS.md)；[AGENTS.zh-CN.md](../../AGENTS.zh-CN.md) 仅供中文阅读。默认使用 Portable Mode，按公开规范与当前项目文件确定阶段；不查找私人记忆。只有创作者为依赖私人记忆的个人任务授权私人远端且该仓库清单明确启用时，才按 [Personal Mode](19-personal-memory-integration.md) 交由私人仓库指导恢复。恢复失败只阻断依赖该记忆的工作，不替代或放宽本文件的阶段确认、锁定与操作授权。

角色以 [Director Read First](DIRECTOR_READ_FIRST.md) 为准。按 [制作前预检](16-production-preflight.md) 核对当前阶段的输入、权限和必需证据。Reviewer 对约定范围做独立检查，标明风险和验收结论；未执行时如实记录。Creator 保留最终决定权。

<a id="task-triggers-and-dependencies"></a>
## 任务触发与依赖

原始决策称本工作流为“13 个环节”，但实际列举了更多环节名称。保留这一历史口径及下方既有阶段标签；本表不重新定义或编号。按 Brief 和真实依赖选择工作，不要求每期完成每一行。省略事项及原因只需简记在现有项目记录中，不另建跳过阶段报告，也不增加审批。

| 环节 | 触发条件与依赖 |
|---|---|
| Brief | 必须；明确受众、目标、交付、限制和适用工作。 |
| Research | 事实、争议观点或来源需要调查时触发；未解决发现只阻塞依赖它的主张或工作。事实准确性始终有效。 |
| Script | 保留内容／脚本环节。有旁白时需要带版本的拟录脚本；无旁白时使用所需细度的精简内容／画面文字提纲。 |
| Retention Audit | 内置于内容创作和修订；核对观众理解、承诺与兑现，默认不另开审查轮或增加 Agent。有旁白的脚本锁定仍须满足下方同版本审核与必修项关闭要求。 |
| Art Direction | 必须明确视觉方向；优先继承 Creator 最近一期明确认可的视觉体系并注明版本，继承原则而非机械复制镜头。改变方向仍需适用批准。 |
| 音乐预选 | 需要音乐时触发。在依赖音乐的工作前确认方向和权利；选定音乐约束口播时须在录音前完成。无 BGM 不产生音乐预选依赖。 |
| Voice | 使用旁白时触发；录音依赖获批脚本及适用录音门禁。无旁白不制造人声 WAV/SRT 或人声锁定。 |
| Beat Map | 音乐精确参与节奏或同步时触发；依赖所选音乐版本及实际使用的时基／锁定输入。其确认只阻塞绑定该图的动作或事件。 |
| Storyboard | 必须，细化程度按复杂度：简单内容可用镜头顺序；复杂动效需状态、焦点、转场和时序。仅在旁白／Beat Map 启用时依赖相应锁定输入。 |
| Tool Routing | 与现有项目规划合并，复用已验证技术栈；仅在能力、依赖、费用或限制变化时重新规划。 |
| Assets & Audio | 仅对真正需要的素材、声音或处理触发，依赖相应方向和权利明确。 |
| Sample | 新技术／视觉语言不确定、集成风险或高返工成本时触发，并选择代表性范围。已知低风险工作可在获批范围内直接全片制作。 |
| Full Production | 必须覆盖约定全时长；依赖获批方向和实际使用输入，只有触发样片时才依赖样片。 |
| Full Preview | 必须，连续审查全时长的叙事、事实、画面、文字及实际声音；样片不能替代。 |
| Render | 按最终交付规格触发，依赖通过的全片预览、适用技术检查和渲染授权。 |
| Final Release | 实际准备发布时触发；核对发布候选，发布操作另行授权。 |
| Retrospective | 默认在现有记录中简记结果、重要问题、可复用经验和未知项。仅在有明确决策价值及足够证据时深入时间／成本／ROI，不要求 Creator 手动计时。 |

无依赖工作可并行，例如研究、已获准的视觉参考、权利核对和既有工具准备可在不依赖未决事项时重叠进行。旁白时序等待锁定录音；音乐同步事件等待相关 Beat Map 确认。失败只阻塞依赖任务。不得并行修改同一文件或锁定输入。

跳过环节不豁免事实准确、权利、可读性、适用技术验证、全片审查及 Creator 决定权。声音／设备实听针对实际声音；无声内容不制造听审证据。旁白始终需获批版本和时基，但旁白本身不自动要求 SRT。Timeline Lock、摘要、Manifest、字幕规范化和深度消费者检查按所选路径的需要适用。一旦选择正式生产 loader，下方契约的全部批准／输入验证仍然必须满足，工作流按需不削弱 API。

以下交付细节仅适用于已触发工作。

| 阶段 | 工作内容 | 主要负责人 | 交付物 | 提交确认时应具备 |
|---|---|---|---|---|
| 0 Brief | 选题、受众、平台、时长、目标 | Director + Creator | `brief.md` | 方向、画幅、目标输出与预算已明确 |
| 1 Research | 事实核验、来源、争议点 | Director | `script.md` 的事实核查表，复杂选题另用 `research.md` | 核心事实有出处，争议与未核验项有标注 |
| 2 Script | 口播结构、钩子、节奏、互动点 | Director + Creator | `script.md` | 拟录脚本有版本号，内含受众视角审核 |
| 2A Retention Audit | 在创作中以目标观众视角审核脚本 | Director 审核，Creator 确认 | `script.md` 审核记录 | 同版本 PASS、Creator 确认且必修项已关闭，才可锁定口播稿和开始录音 |
| 3 Art Direction | 画风、构图、色彩、材质、镜头语言 | Director + Creator | `style-guide.md` | 风格、目标画幅下的可读性和镜头需求明确 |
| 3A 音乐预选 | 确认音乐风格、候选、情绪结构及授权范围 | Director + Creator | `audio-plan.md` 录前预选 | 选定音乐约束口播时在录音前完成 |
| 4 Voice | 明确旁白版本／时基；字幕或所选交接需要时导出并校订 SRT | Creator + Producer | `voice/`、`voice/timeline-lock.md` | 音频、时间基准、SRT 与锁定记录一致 |
| 4A 正式 Beat Map | WAV/SRT 完成 Timeline Lock 后分析所选音乐，人工听辨重拍和乐句 | Producer 核验与测量，Director 听辨确认 | `audio-plan.md` Beat Map 与事件表 | 仅绑定已触发 Beat Map 的动效在确认前暂停，允许已授权的粗分镜和非时码准备 |
| 5 Storyboard | 按所需细度完成分镜，仅在启用时使用锁定音频和 Beat Map | Director 设计，Producer 映射时码与核对可行性 | `storyboard.md`，制作交接见 [shots.json 下游消费契约](#shotsjson-downstream-consumer-contract) | 覆盖锁定时长，重要视觉节点含状态变化、观众焦点、阅读停留、转场和节拍或留白 |
| 6 Tool Routing | 确定最小可行工具与范围 | Producer 提案，Director 审查 | `tool-plan.md`、`dependency-manifest.csv` | 引擎、依赖、费用、预览限额和替代方案明确，适用的审批已记录 |
| 7 Assets & Audio | 准备插画、图表、录屏、实拍、BGM、音效、字体，并依据锁定人声形成声音方案 | Director 定方向，Producer 处理，Creator 审听 | `assets/`、`asset-manifest.csv`、`audio-plan.md` | 素材来源和许可可追踪；配乐结构、音效事件和 stems 方案可审 |
| 8A 样片 | 实现一个代表性片段并审片 | Producer 实现，Director 审片，Creator 确认 | `engine/`、`output/sample-vNN.mp4`、`review.md` | 触发样片时，通过其门禁后才扩展依赖的全片工作 |
| 8B 全片制作 | 扩展场景、动画、镜头和音画同步 | Producer | `engine/`、全片预览候选 | 全时长可审，交给第 9 阶段 |
| 9 全片预览 | 检查叙事、重点画面、字幕、音画 | Director 与 Creator 审片，Producer 提供技术证据 | `output/preview-vNN.mp4`、`review.md` | 完成适用的 Mobile Audio Review，必修项已关闭且最终渲染授权已记录 |
| 10 Render | 最终规格渲染、转码、混音 | Producer | `output/master-vNN.mp4` | 母版技术检查通过，可进入后期 |
| 11 最终发布版 | 剪映等后期、字幕、封面、最终检查 | Creator + Director + Producer | `output/release-vNN.mp4`、按需配套的 SRT、封面、`review.md` | 最终候选音频如有变化，复验受影响的听审项目。发布动作另行确认 |
| 12 Retrospective | 默认简记结果、问题和经验；时间成本仅在有价值和证据时分析 | Director + Producer | [复盘记录](../../templates/zh-CN/RETROSPECTIVE.md)、[单期私有成本账本](05-cost-and-permission.md#episode-production-cost-ledger) | 归档适用审片／授权；仅在相关时引用已有账本 |

收官时按[知识持久化规则](17-continuous-review-and-delivery.md#knowledge-persistence)核对约定的存储位置；公开制作不要求配置私人远端。

<a id="shotsjson-downstream-consumer-contract"></a>
## shots.json 下游消费契约

真实项目消费者接入后的证据采集、全长输出验收与证据等级见 [真实项目消费者接入与生产证据验收](22-real-consumer-acceptance.md)。本节定义数据契约，该文档补充实际消费与成片证据边界。

无旁白／音频的项目可按明确的项目时长和时基使用轻量分镜，不必制造 WAV/SRT 或调用正式 loader；选择正式 loader 时，下方既有要求全部保留。

项目选择现有基于音频的 shots.json 正式交接路径时，用 [`storyboard.py`](../../timeline-engine/storyboard.py) 将 `storyboard.md` 主表与从第 0 个采样帧到音频末尾的完整 v2 候选编译为派生文件 `shots.json`。交接时同时提供同版本的分镜、候选目录、项目确认的 `lock_id` 和帧率。生产导出须使用 `--require-approval`，并一并传入 `--approval`（项目正式批准的 Timeline Lock JSON）、`--audio`（已锁定的源 PCM WAV）、`--srt`（已锁定的工作 SRT）。参数和复验命令见 [Timeline Engine](../../timeline-engine/README.zh-CN.md#validate-existing-shotsjson)。

**顶层字段**

| 字段 | 下游用途 |
|---|---|
| `schemaVersion` | 选择读取规则。当前编译输出 v2，历史文件可为 v1。 |
| `lock_id`、`source_hashes` | `lock_id` 关联分镜和候选的时间轴锁定，生产校验同时核对批准记录。候选提供的 `source_hashes` 含源 WAV 的 `audioSha256` 与工作 SRT 的 `srtSha256`。 |
| `sample_rate`、`sample_count` | 候选的每秒采样帧数和每声道采样数。`sample_count` 不乘声道数，确切秒数为 `sample_count / sample_rate`。 |
| `fps`、`duration_ms`、`total_frames` | `fps` 用正整数 `numerator`、`denominator` 表示有理数帧率，可精确表示 `30000/1001`。毫秒覆盖长度为 `ceil(sample_count * 1000 / sample_rate)`，整片显示帧数为 `ceil(sample_count * fps / sample_rate)`。 |
| `shots` | 按主表时间顺序输出的镜头数组，用于定位帧、关联字幕和分镜制作备注。 |
| `cue_id_namespace`、`candidate_manifest_sha256`、`approval_sha256` | v2 要求这三项。`cue_id_namespace` 固定为 `sourceCueId`，两个摘要分别对应候选 `artifacts/manifest.json` 与批准 JSON 的文件字节。未传入批准输入时，`approval_sha256` 为 `null`。 |

**镜头边界与 Cue**

- `shot_id`、`start_ms`、`end_ms`、`cue_ids` 来自主表。镜头 ID 在表内唯一，毫秒区间为左闭右开的 `[start_ms, end_ms)`，按表顺序无缝覆盖 `[0, duration_ms)`，无重叠。
- `start_frame`、`end_frame` 由编译器派生。每个毫秒边界 `t` 投影为 `min(total_frames, ceil(t * fps / 1000))`，每个镜头至少有一帧。这些左闭右开区间连续覆盖 `[0, total_frames)`。制作工程直接使用已编译的帧边界与 `total_frames`。
- 用 `cue_ids` 查候选 `artifacts/timeline.json` 中 `cues[].sourceCueId`。工作 SRT 序号左补零至至少四位并加 `C` 前缀，例如序号 11 对应 `C0011`。候选的局部 `cueId` 属于另一套编号。编译器用 `sourceStartMs`、`sourceEndMs` 取与镜头有正长度交集的所有源 Cue，镜头右端最多取确切音频时长。列表按源时间排列，同一 Cue 可以跨镜头，无交集时主表填写 `—`，导出为空数组。字幕显示时段取候选中对应 Cue 的局部时码 `startMs` 和 `endMs`。

**读取、验证和接入**

1. [shots.json Schema](../../resources/shots.schema.json) 用于校验字段、类型和版本结构。它支持读取 v1 和 v2。v1 没有 v2 的三项绑定字段，未提供批准输入时，CLI 会把当前重编译结果投影为 v1 再比较，旧文件须完全匹配（包括 Cue 顺序）才能通过 `--check-output` 只读复验。生产消费要求带批准摘要的 v2。
2. 在下游 Python 适配器中调用 `load_production_shots(path, board, candidate, lock_id, fps, approval=approval, audio=audio, srt=srt)`。将仓库的 `timeline-engine/` 加入模块搜索路径后，从 `storyboard` 导入该函数。以项目确认的交接记录选取参数，文件及目录使用 `Path`，帧率使用精确的 `Fraction`（如 `Fraction("30000/1001")`）。`path` 是待消费的导出文件，`board`、`candidate`、`approval`、`audio`、`srt` 指向该次交接的分镜、完整候选、批准 JSON、源 WAV 与工作 SRT。
3. 加载器要求 v2 和非空批准摘要，按上述权威输入重编译，再严格比较解析后的完整 JSON 数据，包括字段、值、类型及数组顺序。跨文件核验包括候选清单和文件摘要、锁定编号、源 WAV/SRT 摘要、采样规格、确切时长、帧率、候选 PCM 与源 PCM 的一致性，以及工作 SRT 的 Cue 映射和候选派生产物。批准人的身份和权限由项目批准流程确认。
4. 缺输入、读取失败或校验报错时，停止依赖该交接的制作并查明差异，待权威输入确认后重新导出或复验。成功后直接消费函数返回的数据，避免重新读取未核验的 `shots.json`。配套候选与媒体应使用已验证的版本，文件变化时重新核验。
5. 适配器用返回的 `fps` 和 `total_frames` 设置工程时间基准，按 `shots` 顺序把镜头放在 `start_frame`，长度取 `end_frame - start_frame`。按 `shot_id` 回查分镜中的镜头描述、素材、屏幕文字和音效安排，按源 Cue ID 关联字幕。Remotion、HyperFrames 或 GSAP 可由下游项目适配。仓库提供分镜编译与加载校验，目前没有内置渲染器或官方生产消费者，实际接入须经项目验收。

[合成示例](../../examples/synthetic-timeline/zh-CN/README.md#v2-candidate-and-storyboard) 用 3 秒 440 Hz 测试音和两条字幕生成并复验 v2 候选及分镜导出。30 fps 下两个镜头分别覆盖 `[0, 38)` 与 `[38, 90)`。示例的 `approval_sha256` 为 `null`，验证范围限于合成候选、镜头导出及其只读复验。生产批准与实际渲染需要项目证据。

<a id="handoff-integrity-gate-across-agents-directories-or-devices"></a>
## 交接完整性门（跨 Agent、目录或设备传递时适用）

当交接包含多个文件、压缩包、锁定音频/字幕或可继续制作的工程时，按 [交接包完整性与锁定来源校验](15-handoff-integrity.md) 执行。交接前生成 HANDOFF_MANIFEST.csv；接收方在新目录完成 ZIP 结构、必需文件、文件大小、SHA-256 和 lock_id 交叉核验后，才能将状态标记为 HANDOFF VERIFIED。任一必需文件缺失、哈希不符或锁定来源不一致，状态为 HANDOFF BLOCKED，停止依赖该包的后续制作。简单的单文件交接可在交接说明中直接注明文件版本与哈希，无需为了形式增加 ZIP。


可选的创作者口播风格校准与私有档案见 [创作者口播风格档案](13-creator-voice-profile.md) 和 [档案模板](../../templates/zh-CN/CREATOR_VOICE_PROFILE.md)。原始样本和已填写档案不得提交公开仓库。

配乐候选分析、BGM 时间安排、SFX 事件表、混音与许可记录见 [配乐分析与音效设计](14-audio-direction-and-sound-design.md) 和 [音频方案模板](../../templates/zh-CN/AUDIO_PLAN.md)。

文件命名与模板映射见 [仓库与单期目录](07-repository-structure.md)。音频与 SRT 的版本、时码和改版规则见 [真人配音与时间轴](10-voice-and-timeline.md)。脚本中的信息缺口、悬念、观众心理参与和结尾尾巴见 [观众互动与悬念设计](12-audience-interaction-design.md)。

<a id="three-review-confirmation-points"></a>
## 三个审片确认点

| 确认点 | 证据 | 通过后可推进 |
|---|---|---|
| 样片 | 按风险触发样片时，依据实际项目时基选取 5–10 秒代表片段；有旁白时使用锁定录音。记录来源时间范围、画幅、预览规格和候选版本。创作者确认镜头语言、画面风格、字幕可读性与口播关键落点。 | 按已确认工具计划扩展全片，制作全片预览。 |
| 全片预览 | 低成本全时长候选。审查事实、叙事连续性、全片音画与字幕、重要画面和未关闭问题。对有声音的候选按 [Mobile Audio Review](08-quality-gates.md#mobile-audio-review) 记录手机实听。 | 在已有授权覆盖最终规格、时长和费用的前提下开始母版渲染。 |
| 最终发布版 | 对母版或剪映实际导出的发布文件复查编码、帧率、尺寸、音画、字幕、封面和素材权利。需提供源文件与交付物的版本关联。 | 归档已通过的发布版。如需上传或公开，再确认平台、范围与操作。 |

每次在 `review.md` 记录阶段、候选文件、锁定编号、审查者（Reviewer）及独立核验范围、证据、必修问题、复验结果和创作者结论。结论用「通过 / 修改后再审 / 暂停」。必修项全部关闭后提交通过申请。候选有变更时生成新版本，复查受影响的条目及相关上下游；当前待交付版本需要新的确认记录。具体验收项见 [质量验收](08-quality-gates.md)，工具和费用授权见 [成本与权限](05-cost-and-permission.md)。

<a id="key-rules"></a>
## 关键规则

- **将 Retention Audit 内置于脚本创作；录音前满足适用旁白门禁。** 只有音乐约束口播时须在录音前预选。旁白启用时使用锁定 WAV/SRT，仅精确音乐关联动效依赖已确认 Beat Map。较简短的视频可将低成本预览同时提交为样片和全片预览，仍分别确认两组验收项。
- **脚本阶段检查观众互动。** 默认寻找一个与知识内容自然结合的预测、判断、选择或具体评论问题，并设计揭晓/反馈；不适合时允许不加，不为互动而互动。已完成并确认的脚本不因新增规范而自动返工。
- **先复用本地环境。** 先在低成本预览中检查构图、镜头、节奏和性能。新增工具按 `tool-plan.md` 申报用途、替代方案、成本、许可与回滚方式。

<a id="additional-continuous-shot-review"></a>
## 连续镜头审查补充

触发样片时，扩展依赖的全片工作前由 Director 审核代表性连续镜头，记录转场意图和重复情况。全片完成后执行 1× 连续审片并登记时间码。执行办法见[连续审片与交付检查](17-continuous-review-and-delivery.md)。

<a id="global-project-state"></a>
## 全局项目状态

Producer 协调资源并维护项目状态表，Director 核对创意决定和批准范围，逐项记录内容、视觉、音频、技术、交付的当前版本、负责人、批准范围、阻塞和下一步。每次交接核对各工作流及依赖，避免局部任务挤占其他任务。具体门禁见[连续审片规范](17-continuous-review-and-delivery.md)。
