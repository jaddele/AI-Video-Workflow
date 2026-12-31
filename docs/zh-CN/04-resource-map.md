<a id="open-source-resource-map-and-capability-catalog"></a>
# 开源工具资源地图与能力目录

> [English](../04-resource-map.md) | 简体中文（完整译本；英文为唯一规范源）

本页是[能力目录](../../resources/capability-catalog.json)的人工阅读入口，字段定义见 [JSON Schema](../../resources/capability-catalog.schema.json)。

<a id="catalog-purpose"></a>
## 目录定位

能力目录是小规模、人工维护的候选资源索引，用于缩小选型范围。它只覆盖部分开源工具，不提供质量排名。记录可能过期，收录不代表经过实际运行。安装或投入生产前，应结合当前任务核对许可、依赖和运行条件。

当前目录共 **20 条记录**，首版沿用了本页的候选项目及来源说明。首批 6 个核心项目和后续 3 个音频分析与音效设计项目均完成了上游资料复核，合计 9 条 `reviewed`。其余 11 条为 `candidate`。最近一次资料复核日期为 2026-12-17。

- 项目评估（`review.status`）有 9 条 `reviewed`、11 条 `candidate`，`tested`、`recommended`、`deprecated` 和 `rejected` 均为 0 条。
- 许可证核验（`license.status`）有 9 条 `verified`、10 条 `unverified`、1 条 `custom`、0 条 `unknown`。
- **工作流实测记录为 0 条**，即没有记录的 `review.tested_in_workflow` 为 `true`。

<a id="local-search-and-github-discovery"></a>
## 本地检索与 GitHub 发现

能力发现器默认不查私人记忆。个人制作如显式授权检索本机 JSON 摘要，可按 [项目记忆与失败经验](11-workflow-memory.md) 指定目录；每类最多返回少量匹配。不要提交记忆目录。

日常从无第三方依赖的离线发现入口开始：

```bash
python tools/capability_discovery.py "motion graphics" --offline
python tools/capability_discovery.py "speech to text" --limit 5 --offline
```

获准联网后，如需对照最新结果：

```bash
python tools/capability_discovery.py "motion graphics" --refresh --always-discover
```

发现器先检索本地目录：有匹配时默认直接返回；无匹配时，联网获准才调用一次 GitHub Repository Search API，查询范围限公开仓库。远端结果缓存到用户本机（默认 7 天），不写入仓库；缓存过期后才重新请求。网络失败时优先返回已有的过期缓存。`--offline` 使用本地目录和缓存，不联网；`--refresh` 强制刷新，`--always-discover` 用于确实需要将本地结果与 GitHub 新结果对比的情况。可通过 `AI_VIDEO_WORKFLOW_CACHE_DIR` 指定缓存位置。

发现器只读取 GitHub 搜索结果中的仓库元数据，不逐个抓取 README，不下载代码，不安装或执行候选项目。可选使用环境变量 `GITHUB_TOKEN` 或 `GH_TOKEN` 提高 API 额度；令牌不会写入缓存。

旧的离线检索器仍可单独使用：

```bash
python tools/capability_search.py "speech to text" --domain speech-processing
python tools/capability_search.py "hand drawn SVG" --type library --limit 5
python tools/capability_search.py "video rendering" --json
```

- 默认读取仓库内的 `resources/capability-catalog.json`；可用 `--catalog` 指定其他目录文件。
- 支持 `--domain`、`--type`、`--status`、`--limit` 和 `--json`。
- 本地检索使用确定性的关键词匹配，要求查询词全部出现在同一条资源记录中；它不是语义向量检索。Agent 应先提炼 2–5 个具体能力关键词，而不是把整段任务描述原样塞进检索器。

<a id="agent-search-procedure"></a>
## Agent 检索流程

1. **只运行一次入口命令**：从任务提炼 2–5 个能力关键词，运行 `python tools/capability_discovery.py "<concise task keywords>"`。该命令已经包含本地检索和必要时的 GitHub 搜索；不要随后再用浏览器或其他 GitHub 搜索重复查询。
2. **先看短结果**：默认最多返回 5 个仓库摘要。只根据用途、语言、Stars、最近推送、许可证声明和主题标签做初筛，不要把搜索结果当成质量排名。
3. **复用已有复核**：`reviewed` 记录的 `review.last_reviewed` 在 90 天内时，可复用已有资料结论。上游发生重大变化时应提前复核，超过 90 天应重新检查相关信息。任务涉及尚未覆盖的 API 或安装细节时，针对性补查。
4. **只深读新候选前 1–3 个**：打开入选仓库 README、LICENSE 和必要的安装/依赖文档。若没有明显候选，先调整关键词，不要扫描整个仓库或逐个抓取全部文件。
5. **检查许可与风险**：区分仓库许可证与第三方素材/模型/字体条款。没有明确许可证的代码不得默认可自由复用。
6. **小范围试验**：在隔离或项目局部环境中验证安装、运行、输出质量、性能和兼容性。从 `reviewed` 升级为 `tested` 时，须记录实际运行的环境、任务和证据。从 `tested` 升级为 `recommended` 时，须记录适用的任务范围和通过的验证结果。
7. **更新目录**：分别记录许可证核验和工作流运行测试，两者不能互相替代。根据证据更新状态、版本、许可证核验日期、测试结果和替代关系。

<a id="status-definitions"></a>
## 状态定义

<a id="project-assessment-reviewstatus"></a>
### 项目评估（`review.status`）

这个字段记录项目的整体评估进度。

| 状态 | 含义 |
|---|---|
| `candidate` | 已收录，尚未完成当前任务所需的评估 |
| `reviewed` | 已审阅上游文档、维护情况和许可信息，工作流实测需另有证据 |
| `tested` | 已在明确环境和任务中实际运行，并记录证据 |
| `recommended` | 在特定任务范围内通过验证，可优先考虑；不是所有场景的通用最佳选择 |
| `deprecated` | 有替代或维护/兼容性原因，不建议新项目采用 |
| `rejected` | 有明确理由不纳入当前能力集合 |

状态不是永久属性。版本、许可证、维护情况和项目目标变化时，应重新审查。

<a id="license-verification-licensestatus"></a>
### 许可证核验（`license.status`）

这个字段单独记录许可证资料的核验情况。

| 状态 | 含义 |
|---|---|
| `verified` | 已检查相应的上游许可证文本 |
| `unverified` | 尚未完成许可证核验 |
| `custom` | 存在自定义条款 |
| `unknown` | 无法确认许可证情况 |

`license.status = verified` 的证据范围仅限所查阅的许可证文本。安装、实际运行和生产适用性均需另行验证。依赖及具体二进制构建的许可证，以及模型、字体、素材和示例资源的授权，也需分别核对。

<a id="first-upstream-review-2026-12-17"></a>
## 首批上游复核（2026-12-17）

以下六项已检查当前 README、仓库元数据和对应许可证文件。它们的状态提升为 `reviewed`，**不代表已经在本工作流中安装或实测**。上游版本和维护数据是检查当日快照，之后可能变化。

| 项目 | 已核对信息 | 采用时的注意事项 |
|---|---|---|
| HyperFrames | Apache-2.0；观察到发布版 v0.10.46 | 开源框架与托管 Studio/生成服务是不同层；优先按本地 CLI/框架需求评估 |
| Motion Canvas | MIT；观察到发布版 v3.17.2 | 发布版日期较早，但仓库有后续提交；采用前核对 npm 包版本和变更记录 |
| GSAP AI Skills | Skill 仓库 MIT；README 说明适用于多种 Agent | Skill 仓库许可不等于运行库、插件或素材的全部许可 |
| FFmpeg | README 说明主体 LGPL、可选组件 GPL；检查了 LGPLv2.1 与 GPLv2 文本 | 具体二进制的许可义务取决于构建选项；GitHub API 的 SPDX 字段为 NOASSERTION |
| WhisperX | BSD-2-Clause；观察到发布版 v3.8.6 | 依赖、模型和 CUDA 环境较重，不应作为轻量默认依赖 |
| Three.js | MIT；观察到发布版 r187 | 完整历史仓库较大；只需要运行库时优先评估 npm 包，不要默认克隆完整历史 |

机器目录中的 `upstream` 保存默认分支、最近推送时间、发布快照、仓库许可证元数据和核验日期。`review.evidence` 保存复核证据。

<a id="catalog-fields"></a>
## 目录字段

每条记录包含稳定 ID、仓库地址、资源类型、领域、能力标签、检索词、适用/不适用提示、许可证声明、评估状态和来源。后续可以增加版本、最近发布、维护活跃度、依赖、替代关系、测试证据和适配器，但应由真实需求驱动。

<a id="when-to-search-github"></a>
## 何时搜索 GitHub

优先使用结构化的仓库搜索，而不是无边界地扫描代码。GitHub REST API 的仓库搜索可按关键词和限定符缩小范围；代码搜索有单独的认证和速率限制。搜索结果也可能不完整，因此应检查项目原始仓库和具体版本。参见 [GitHub REST API 搜索文档](https://docs.github.com/en/rest/search/search)。

<a id="license-and-safety-boundaries"></a>
## 许可与安全边界

- 仓库许可证不一定覆盖其中的模型、数据集、字体、示例、图片、音乐或其他第三方资产。
- 自定义条款、无许可证或许可范围不清楚的项目，保持候选状态；不得擅自复制、分发或集成。
- 记录仓库地址和来源，不等于复制其代码。优先通过官方安装方式、包管理器、CLI、API、MCP 或 Skill 接口使用。
- 检查安装脚本、依赖来源、网络访问、凭据需求和运行权限；未经用户授权，不安装大型依赖、不运行不可信脚本、不调用付费服务。
- 能力目录本身不授权 Agent 修改公共仓库、替换生产依赖或发布内容。

<a id="audio-analysis-and-sound-design-candidates-2026-12-17"></a>
## 音频分析与音效设计候选（2026-12-17）

本轮针对 BGM 节奏/段落分析和按叙事检索 SFX 做了定向调研。以下项目均完成 README、许可文本和仓库元数据的资料审阅，但尚未在本工作流实测，状态只标记为 reviewed：

| 项目 | 适用能力 | 当前判断 |
|---|---|---|
| [librosa](https://github.com/librosa/librosa) | 音频特征、onset、tempo/beat tracking、频谱分析 | 底层分析候选，采用 ISC 许可证，发布活跃。可帮助找节奏锚点，但不会判断音乐叙事适配或自动设计混音。 |
| [All-In-One](https://github.com/mir-aidj/all-in-one) | BPM、beat/downbeat、intro/verse/chorus 等结构标签 | 只在确实需要段落标签时评估；MIT，但依赖 PyTorch、NATTEN、Demucs 等，且上游最近提交较早，不作为默认依赖。 |
| [foley](https://github.com/reeleehq/foley) | 按叙事语境检索、索引、筛选和编排音效，支持 MCP/CLI | 方向最贴近 SFX 自动化痛点；MIT，近期仍在开发，但版本号和社区采用度显示仍属早期。先隔离验证检索/编排，默认关闭生成和付费后端。 |

Essentia 的音频分析能力也很广，但其上游 README 标示 AGPL-3.0；在明确接受该许可义务前，不作为默认候选。Freesound API 可用于搜索声音及元数据，但需 API key，素材许可与商业用途必须逐条核验。

本工作流以 FFmpeg/ffprobe 处理媒体、响度、峰值、裁切与混音。需要节拍或频谱特征时再评估 librosa，需要语义化音效检索时再对 foley 做隔离验证。完整方法见 [配乐分析与音效设计](14-audio-direction-and-sound-design.md) 与 [音频方案模板](../../templates/zh-CN/AUDIO_PLAN.md)。
