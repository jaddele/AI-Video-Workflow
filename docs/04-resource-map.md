<a id="开源工具资源地图与能力目录"></a>
# Open-source resource map and capability catalog

> English (canonical) | [简体中文](zh-CN/04-resource-map.md)

This page is the human-readable entry point for the [capability catalog](../resources/capability-catalog.json). Field definitions are in the [JSON Schema](../resources/capability-catalog.schema.json).

<a id="目录定位"></a>
## Catalog purpose

The catalog is a small, manually maintained index of candidate resources for narrowing tool choices. It covers only some open-source tools and provides no quality ranking. Records may become outdated; inclusion does not establish actual execution. Before installation or production use, check licenses, dependencies and runtime conditions against the current task.

The current catalog has **20 records**. Its first edition reused this page's candidates and provenance notes. The first six core projects and three subsequent audio analysis/sound design projects have undergone upstream documentation review: nine records are `reviewed`; eleven remain `candidate`. The latest documentation review date is 2026-12-17.

- Project assessment (`review.status`): 9 `reviewed`, 11 `candidate`, and 0 each of `tested`, `recommended`, `deprecated` and `rejected`.
- License verification (`license.status`): 9 `verified`, 10 `unverified`, 1 `custom`, 0 `unknown`.
- **There are 0 recorded workflow tests**: no record has `review.tested_in_workflow` set to `true`.

<a id="本地检索与-github-发现"></a>
## Local search and GitHub discovery

The discoverer does not search private memory by default. If personal production explicitly authorizes searching local JSON summaries, specify a directory under [project memory and failure experience](11-workflow-memory.md); only a small number of matches per category are returned. Do not commit the memory directory.

Start routine work with the offline discovery entry point, which needs no third-party dependencies:

```bash
python tools/capability_discovery.py "motion graphics" --offline
python tools/capability_discovery.py "speech to text" --limit 5 --offline
```

After network authorization, to compare fresh results:

```bash
python tools/capability_discovery.py "motion graphics" --refresh --always-discover
```

The discoverer searches the local catalog first and returns matches directly by default. With no match and network authorization, it makes one GitHub Repository Search API request restricted to public repositories. Remote results are cached on the user's machine for seven days by default, outside the repository; another request occurs after expiry. On network failure it prefers an existing stale cache. `--offline` uses the local catalog and cache without networking; `--refresh` forces refresh; `--always-discover` is for an actual need to compare local results with new GitHub results. Set the cache location with `AI_VIDEO_WORKFLOW_CACHE_DIR`.

The discoverer reads only repository metadata from GitHub search results. It does not fetch each README, download code, install or execute candidates. Optionally use `GITHUB_TOKEN` or `GH_TOKEN` to increase the API allowance; tokens are not written to the cache.

The older offline searcher remains independently usable:

```bash
python tools/capability_search.py "speech to text" --domain speech-processing
python tools/capability_search.py "hand drawn SVG" --type library --limit 5
python tools/capability_search.py "video rendering" --json
```

- It reads repository `resources/capability-catalog.json` by default; use `--catalog` for another catalog file.
- It supports `--domain`, `--type`, `--status`, `--limit` and `--json`.
- Local search uses deterministic keyword matching: all query terms must occur in the same resource record. It is not semantic vector search. Agents should extract 2–5 specific capability keywords instead of passing an entire task description unchanged.

<a id="agent-检索流程"></a>
## Agent search procedure

1. **Run the entry command once:** extract 2–5 capability keywords and run `python tools/capability_discovery.py "<concise task keywords>"`. This already includes local search and GitHub search when needed; do not repeat the query through a browser or another GitHub search.
2. **Read short results first:** at most five repository summaries are returned by default. Initially filter by purpose, language, Stars, latest push, license declaration and topics. Do not treat results as a quality ranking.
3. **Reuse existing reviews:** for `reviewed` entries whose `review.last_reviewed` is within 90 days, reuse existing documentation findings. Recheck sooner after major upstream changes; after 90 days, recheck relevant information. Investigate specifically when the task needs API or installation details not previously covered.
4. **Read only the top 1–3 new candidates in depth:** open their README, LICENSE and necessary installation/dependency documents. If no candidate is apparent, adjust keywords first instead of scanning whole repositories or fetching every file.
5. **Check licenses and risks:** distinguish repository licenses from third-party asset/model/font terms. Do not assume code without an explicit license is freely reusable.
6. **Run a small trial:** verify installation, operation, output quality, performance and compatibility in an isolated or project-local environment. Promotion from `reviewed` to `tested` requires the actual environment, task and evidence. Promotion from `tested` to `recommended` requires the applicable task scope and successful validation results.
7. **Update the catalog:** record license verification and workflow execution tests separately; neither substitutes for the other. Update status, version, license verification date, test results and replacement relationships from evidence.

<a id="状态定义"></a>
## Status definitions

<a id="项目评估reviewstatus"></a>
### Project assessment (`review.status`)

This field records overall project assessment progress.

| Status | Meaning |
|---|---|
| `candidate` | Listed; assessment required for the current task is not complete |
| `reviewed` | Upstream documentation, maintenance and license information reviewed; workflow execution needs separate evidence |
| `tested` | Actually run in a specified environment and task, with evidence recorded |
| `recommended` | Validated for a specific task scope and worth considering first; not a universal best choice |
| `deprecated` | Not advised for new projects because of a replacement, maintenance or compatibility issue |
| `rejected` | Excluded from the current capability set for an explicit reason |

Status is not permanent. Reassess when versions, licenses, maintenance or project goals change.

<a id="许可证核验licensestatus"></a>
### License verification (`license.status`)

This field separately records verification of license information.

| Status | Meaning |
|---|---|
| `verified` | The relevant upstream license text has been checked |
| `unverified` | License verification is incomplete |
| `custom` | Custom terms exist |
| `unknown` | The license situation cannot be established |

Evidence for `license.status = verified` covers only the license text inspected. Installation, execution and production suitability need separate validation. Check dependency and specific binary-build licenses, as well as authorization for models, fonts, assets and sample resources, separately.

<a id="首批上游复核2026-12-17"></a>
## First upstream review (2026-12-17)

The following six entries had their then-current README, repository metadata and corresponding license files checked. They were promoted to `reviewed`; **this does not mean installation or testing in this workflow**. Upstream versions and maintenance data are snapshots from the review date and may change.

| Project | Information checked | Considerations when adopting |
|---|---|---|
| HyperFrames | Apache-2.0; release v0.10.46 observed | The open-source framework and hosted Studio/generation services are separate layers; evaluate local CLI/framework needs first |
| Motion Canvas | MIT; release v3.17.2 observed | The release is older but the repository has later commits; check npm version and changelog before adoption |
| GSAP AI Skills | Skill repository MIT; README describes support for multiple agents | The Skill repository license does not cover all runtime, plugin or asset licenses |
| FFmpeg | README describes LGPL for the main code and GPL for optional components; LGPLv2.1 and GPLv2 texts checked | Obligations for a specific binary depend on build options; GitHub API SPDX value is NOASSERTION |
| WhisperX | BSD-2-Clause; release v3.8.6 observed | Dependencies, models and CUDA environment are substantial; not a lightweight default dependency |
| Three.js | MIT; release r187 observed | Full repository history is large; evaluate the npm package first if only the runtime is needed, without defaulting to a full-history clone |

Catalog `upstream` stores the default branch, latest push, release snapshot, repository license metadata and verification date. `review.evidence` stores review evidence.

<a id="目录字段"></a>
## Catalog fields

Each record contains a stable ID, repository URL, resource type, domains, capability tags, search terms, suitability/unsuitability notes, license declaration, assessment status and provenance. Versions, latest releases, maintenance activity, dependencies, alternatives, test evidence and adapters may be added later when real needs justify them.

<a id="何时搜索-github"></a>
## When to search GitHub

Prefer structured repository search over unbounded code scanning. GitHub REST repository search supports keywords and qualifiers; code search has separate authentication and rate limits. Results may be incomplete, so check the original repository and specific version. See [GitHub REST search documentation](https://docs.github.com/en/rest/search/search).

<a id="许可与安全边界"></a>
## License and safety boundaries

- A repository license does not necessarily cover its models, datasets, fonts, examples, images, music or other third-party assets.
- Projects with custom terms, no license or unclear scope remain candidates; do not copy, distribute or integrate them without authorization.
- Recording a repository URL and provenance is not copying its code. Prefer official installation methods, package managers, CLI, API, MCP or Skill interfaces.
- Check installation scripts, dependency sources, network access, credential needs and runtime privileges. Without user authorization, do not install large dependencies, execute untrusted scripts or call paid services.
- The catalog itself does not authorize an agent to modify public repositories, replace production dependencies or publish content.

<a id="音频分析与音效设计候选2026-12-17"></a>
## Audio analysis and sound design candidates (2026-12-17)

This round specifically researched BGM rhythm/section analysis and narrative-based SFX retrieval. README, license text and repository metadata were reviewed for all entries below, but they have not been tested in this workflow; their status is only `reviewed`:

| Project | Applicable capabilities | Current assessment |
|---|---|---|
| [librosa](https://github.com/librosa/librosa) | Audio features, onset, tempo/beat tracking, spectral analysis | Low-level analysis candidate under ISC, with active releases. Helps locate rhythm anchors; does not judge narrative music fit or automatically design a mix. |
| [All-In-One](https://github.com/mir-aidj/all-in-one) | BPM, beat/downbeat, structure labels such as intro/verse/chorus | Evaluate only when section labels are needed. MIT, but depends on PyTorch, NATTEN, Demucs and others, and the latest upstream commit is older; not a default dependency. |
| [foley](https://github.com/reeleehq/foley) | Narrative-context retrieval, indexing, filtering and sequencing of SFX; MCP/CLI support | Closest to the SFX automation need. MIT and recently active, but version and adoption indicate an early project. Validate retrieval/sequencing in isolation first; keep generation and paid backends disabled by default. |

Essentia also offers broad audio analysis, but its upstream README states AGPL-3.0; it is not a default candidate until those obligations are explicitly accepted. Freesound API can search sounds and metadata but needs an API key; check each asset's license and commercial use individually.

This workflow uses FFmpeg/ffprobe for media handling, loudness, peaks, trimming and mixing. Evaluate librosa when beat or spectral features are needed, and validate foley in isolation when semantic SFX search is needed. See [audio direction and sound design](14-audio-direction-and-sound-design.md) and the [audio plan template](../templates/AUDIO_PLAN.md) for the full method.
