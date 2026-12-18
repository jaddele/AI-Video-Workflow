# 开源工具资源地图与能力目录

本页是人工阅读入口。机器可读目录位于 `resources/capability-catalog.json`，字段定义见同目录的 `capability-catalog.schema.json`。

## 目录定位

能力目录用于减少 Agent 每次从零搜索、筛选和重复评估的成本。它是候选资源索引，不是安装清单、可信名单或自动执行许可。目录中的记录可能过期；检索结果必须结合当前任务重新判断。

首版目录从本页原有候选项目转录而来，保留来源说明。2026-12-17 已复核核心工具与音频候选；2026-12-18 新增 4 个科普动效参考资源，并检查其 README、许可证及选定示例。当前共 24 项，其中 13 项为资料复核（reviewed）、11 项仍为候选（candidate）；**复核只代表完成资料审阅，不代表已经安装或在本工作流中实测。** 不得把仓库许可证等同于其全部依赖、模型、字体或素材的许可证。

## 本地检索与 GitHub 发现

能力发现器也会同时检索仓库外的本机私有项目记忆和失败经验；默认每类最多返回 2 条匹配摘要。记忆格式、隐私边界和维护方式见 [项目记忆与失败经验](11-workflow-memory.md)。记忆目录不会提交到公开仓库。

仓库提供两个无第三方依赖的入口。日常优先使用一体化发现器：

```bash
python tools/capability_discovery.py "spatial motion graphics"
python tools/capability_discovery.py "audio transcription" --language Python --limit 5
python tools/capability_discovery.py "motion graphics" --offline
python tools/capability_discovery.py "motion graphics" --refresh --always-discover
```

发现器先检索本地目录：有匹配时默认直接返回，不发起网络请求；无匹配时才调用一次 GitHub Repository Search API。远端结果缓存到用户本机（默认 7 天），不写入仓库；缓存过期后才重新请求。网络失败时优先返回已有的过期缓存。`--offline` 只读缓存，`--refresh` 强制刷新，`--always-discover` 用于确实需要将本地结果与 GitHub 新结果对比的情况。可通过 `AI_VIDEO_WORKFLOW_CACHE_DIR` 指定缓存位置。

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

## Agent 检索流程

1. **只运行一次入口命令**：从任务提炼 2–5 个能力关键词，运行 `python tools/capability_discovery.py "<concise task keywords>"`。该命令已经包含本地检索和必要时的 GitHub 搜索；不要随后再用浏览器或其他 GitHub 搜索重复查询。
2. **先看短结果**：默认最多返回 5 个仓库摘要。只根据用途、语言、Stars、最近推送、许可证声明和主题标签做初筛，不要把搜索结果当成质量排名。
3. **复用已有复核**：本地记录若为 `reviewed` 且 `reviewed_at` 在 90 天内，先复用已有结论；不要每次重新抓 README/LICENSE。只有任务涉及未覆盖的 API/安装细节、上游出现重大变化或记录超过 90 天时，才针对性复核。
4. **只深读新候选前 1–3 个**：打开入选仓库 README、LICENSE 和必要的安装/依赖文档。若没有明显候选，先调整关键词，不要扫描整个仓库或逐个抓取全部文件。
5. **检查许可与风险**：区分仓库许可证与第三方素材/模型/字体条款。没有明确许可证的代码不得默认可自由复用。
6. **小范围试验**：在隔离或项目局部环境中验证安装、运行、输出质量、性能和兼容性。未验证前不得把候选标记为推荐。
7. **更新目录**：只有在有证据时才更新状态、版本、许可证核验日期、测试结果和替代关系。

## 状态定义

| 状态 | 含义 |
|---|---|
| `candidate` | 已收录，尚未完成当前任务所需的评估 |
| `reviewed` | 已阅读当前文档、维护情况和许可信息，但尚未在目标工作流中验证 |
| `tested` | 已在明确环境和任务中实际运行，并记录证据 |
| `recommended` | 在特定任务范围内通过验证，可优先考虑；不是所有场景的通用最佳选择 |
| `deprecated` | 有替代或维护/兼容性原因，不建议新项目采用 |
| `rejected` | 有明确理由不纳入当前能力集合 |

状态不是永久属性。版本、许可证、维护情况和项目目标变化时，应重新审查。

## 首批上游复核（2026-12-17）

以下六项已检查当前 README、仓库元数据和对应许可证文件。它们的状态提升为 `reviewed`，**不代表已经在本工作流中安装或实测**。上游版本和维护数据是检查当日快照，之后可能变化。

| 项目 | 已核对信息 | 采用时的注意事项 |
|---|---|---|
| HyperFrames | Apache-2.0；观察到发布版 v0.10.46 | 开源框架与托管 Studio/生成服务是不同层；优先按本地 CLI/框架需求评估 |
| Motion Canvas | MIT；观察到发布版 v3.17.2 | 发布版日期较早，但仓库有后续提交；采用前核对 npm 包版本和变更记录 |
| GSAP AI Skills | Skill 仓库 MIT；README 明确列出 Codex 支持 | Skill 仓库许可不等于运行库、插件或素材的全部许可 |
| FFmpeg | README 说明主体 LGPL、可选组件 GPL；检查了 LGPLv2.1 与 GPLv2 文本 | 具体二进制的许可义务取决于构建选项；GitHub API 的 SPDX 字段为 NOASSERTION |
| WhisperX | BSD-2-Clause；观察到发布版 v3.8.6 | 依赖、模型和 CUDA 环境较重，不应作为轻量默认依赖 |
| Three.js | MIT；观察到发布版 r187 | 完整历史仓库较大；只需要运行库时优先评估 npm 包，不要默认克隆完整历史 |

机器目录中的 `upstream` 保存默认分支、最近推送时间、发布快照、仓库许可证元数据和核验日期；`review.evidence` 保存复核结论。许可证的 `verified` 仅表示已检查相应上游许可证文本，不覆盖第三方依赖、模型、素材或具体二进制构建。

## 目录字段

每条记录包含稳定 ID、仓库地址、资源类型、领域、能力标签、检索词、适用/不适用提示、许可证声明、评估状态和来源。后续可以增加版本、最近发布、维护活跃度、依赖、替代关系、测试证据和适配器，但应由真实需求驱动。

## 何时搜索 GitHub

优先使用结构化的仓库搜索，而不是无边界地扫描代码。GitHub REST API 的仓库搜索可按关键词和限定符缩小范围；代码搜索有单独的认证和速率限制。搜索结果也可能不完整，因此应检查项目原始仓库和具体版本。参见 [GitHub REST API 搜索文档](https://docs.github.com/en/rest/search/search)。

## 许可与安全边界

- 仓库许可证不一定覆盖其中的模型、数据集、字体、示例、图片、音乐或其他第三方资产。
- 自定义条款、无许可证或许可范围不清楚的项目，保持候选状态；不得擅自复制、分发或集成。
- 记录仓库地址和来源，不等于复制其代码。优先通过官方安装方式、包管理器、CLI、API、MCP 或 Skill 接口使用。
- 检查安装脚本、依赖来源、网络访问、凭据需求和运行权限；未经用户授权，不安装大型依赖、不运行不可信脚本、不调用付费服务。
- 能力目录本身不授权 Agent 修改公共仓库、替换生产依赖或发布内容。

## 音频分析与音效设计候选（2026-12-17）

本轮针对 BGM 节奏/段落分析和按叙事检索 SFX 做了定向调研。以下项目均完成 README、许可文本和仓库元数据的资料审阅，但尚未在本工作流实测，状态只标记为 reviewed：

| 项目 | 适用能力 | 当前判断 |
|---|---|---|
| [librosa](https://github.com/librosa/librosa) | 音频特征、onset、tempo/beat tracking、频谱分析 | 首选底层分析候选；ISC，发布活跃。可帮助找节奏锚点，但不会判断音乐叙事适配或自动设计混音。 |
| [All-In-One](https://github.com/mir-aidj/all-in-one) | BPM、beat/downbeat、intro/verse/chorus 等结构标签 | 只在确实需要段落标签时评估；MIT，但依赖 PyTorch、NATTEN、Demucs 等，且上游最近提交较早，不作为默认依赖。 |
| [foley](https://github.com/reeleehq/foley) | 按叙事语境检索、索引、筛选和编排音效，支持 MCP/CLI | 方向最贴近 SFX 自动化痛点；MIT，近期仍在开发，但版本号和社区采用度显示仍属早期。先隔离验证检索/编排，默认关闭生成和付费后端。 |

Essentia 的音频分析能力也很广，但其上游 README 标示 AGPL-3.0；在明确接受该许可义务前，不作为默认候选。Freesound API 可用于搜索声音及元数据，但需 API key，素材许可与商业用途必须逐条核验。

本工作流当前采用轻量路线：FFmpeg/ffprobe 负责媒体、响度、峰值、裁切与混音；需要节拍/频谱特征时再引入 librosa；需要语义化音效检索时再对 foley 做隔离验证。不要为了“自动化”一次安装全部工具。完整方法见 [配乐分析与音效设计](14-audio-direction-and-sound-design.md) 与 [音频方案模板](../templates/AUDIO_PLAN.md)。

## 科普动效参考集合（2026-12-18）

以下资源已加入机器可读能力目录，供 Agent 通过本地检索发现。它们是参考来源，不是自动安装清单，也不代表已经在当前工作流中实测。

| 资源 | 适合检索什么 | 当前边界 |
|---|---|---|
| [Awesome Code Video](https://github.com/imjszhang/awesome-code-video) | 精选的 video-as-code 案例、模板、镜头配方和风格参考 | 仓库索引为 CC0-1.0；每个被链接项目仍需单独核验许可证、字体和媒体条款。优先用它缩小候选范围。 |
| [html-video](https://github.com/nexu-io/html-video) | HyperFrames HTML/CSS/GSAP 的 kinetic type、暖纸纹理、编辑式图表和决策树模板 | 根仓库 Apache-2.0；查看 `templates/NOTICE.md` 和每个模板 YAML。部分模板声明的 HyperFrames 版本与本机环境兼容性未验证。 |
| [Motion Graphic Style Library](https://github.com/TheRollerBlader/motion-graphic-style-library) | 风格 tokens、命名动效片段、palette/type/shape/motion 规则 | MIT；只借鉴风格描述与片段命名的组织方式，不安装其 Python 依赖，不扩充当前科普风格库。 |
| [Paper Cut](https://github.com/HeiGeAi/Paper-Cut) | 已批准插画拆层、纸片组装/分离/碰撞/重组和视差 | MIT；需要图像生成和掩码拆层，属于中高成本的可选参考，不是默认每镜头流程。 |

Agent 使用时先运行 `capability_discovery.py`，再从索引中选择 1–3 个最相关例子，回到原始仓库检查 README、LICENSE、NOTICE、示例源码和依赖。不得将索引仓库许可证当作所有链接资源的许可，不得因发现参考项目就安装新引擎。

## 当前首批候选

目前目录共 24 项，其中 13 项已完成上游资料复核（`reviewed`），11 项仍为 `candidate`；没有项目被标记为 `tested` 或 `recommended`。详细记录、检索标签和来源见 [机器可读能力目录](../resources/capability-catalog.json)。

后续应按实际生产任务逐项复核，而不是一次性追求目录数量。优先补齐最常用的动画、音视频处理、音频分析、字幕、素材检索和平台发布相关能力。
