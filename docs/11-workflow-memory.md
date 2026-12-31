<a id="11项目记忆与失败经验"></a>
# 11 | Project memory and failure experience

> English (canonical) | [简体中文](zh-CN/11-workflow-memory.md)

<a id="目标"></a>
## Goal

Save project decisions, validated capabilities and failure lessons that remain useful across stages as short searchable records, avoiding repeated document reading, tool comparisons and mistakes.

Memory is a retrieval hint, not automatic execution authorization or a substitute for current-version checks. Return only a small number of records matching current keywords; do not put entire memory files into context.

## Portable Mode

Default to public standards, templates, current project files and authorized assets. No cache initialization, private repository access or enablement marker is required. Standalone analysis uses its corresponding Skill directly.

## Personal Mode

Only a user-authorized private Git remote may declare enablement; see [remote integration](19-personal-memory-integration.md) for the contract, states and failure isolation. The private repository maintains the recovery entry point and its rules. The Producer hands evidence to the Director only within authorization. Independent public work continues when private context is unavailable.

The tools below manage only local project/failure record caches. Their use may be separately authorized in either mode. Directory existence, successful queries or local writes do not establish remote enablement, backup, synchronization or cross-session recovery.

<a id="隐私与存储位置"></a>
## Privacy and storage

When explicitly using local JSON memory tools, storage defaults to repository-root `.workflow-memory/`:

- `projects.json`: project context, stable decisions, constraints and validated methods.
- `failures.json`: failure symptoms, causes, resolutions and prevention.

Root `.gitignore` excludes this directory; ignore rules do not protect tracked or force-added files. Store actual project data in an authorized external directory by explicitly setting `AI_VIDEO_WORKFLOW_MEMORY_DIR` or `--memory-dir`. These JSON files are optional local summaries, without cloud sync, and do not replace the remote manifest. Do not initialize, write or migrate memory without authorization; never commit actual records publicly.

First use:

```bash
python tools/workflow_memory.py init
```

The discoverer works without initialization; missing memory files are treated as empty and do not affect other searches.

**Do not store** passwords, API Tokens, Cookies, keys, personal identity numbers, private recordings/video, full chat histories or unauthorized third-party assets. Store only necessary summaries, decisions, tags and source notes. Do not copy local private memory into the public repository.

<a id="一次检索包含记忆"></a>
## One search, including memory

Public capability search needs one entry point and skips private summaries by default. Retain `--offline` without network authorization:

```bash
python tools/capability_discovery.py "motion graphics" --offline
```

Arguments determine the discoverer's scope:

1. Explicitly authorized private project summaries (at most two by default when enabled).
2. Explicitly authorized private failure summaries (at most two by default when enabled).
3. Public capability catalog; no GitHub access when suitable local resources exist.
4. Only with no local catalog match, query GitHub under existing rules and use the seven-day cache.

Memory search is local keyword matching requiring all terms, not semantic search. Agents read matching summaries only; do not default to reading both complete JSON files to “understand context.” Retrieve a full record by ID when needed:

```bash
python tools/workflow_memory.py show <memory-id>
```

If separately authorized to search private JSON summaries, use `--memory-dir "<authorized local summary directory>" --memory-limit 2`. `--memory-limit 0` prevents reading memory even with a path. The discoverer does not implicitly use an environment-specified summary directory. Online searches use public capability keywords only; never append private summaries, filenames or project records to queries.

<a id="记录项目记忆"></a>
## Record project memory

Save only project facts with lasting value, such as confirmed visual direction, output limits, tool selection, Creator-approved process decisions and validated reuse methods. Capability entries use “capability -> tool -> status -> experience,” distinguishing candidate, used and verified.

```bash
python tools/workflow_memory.py record-project --project "EP001" --title "Approved visual direction" --summary "State stable context and conclusions in one or two sentences." --tag "motion graphics" --tag "visual direction" --capability "2D/2.5D parallax -> Motion Canvas -> verified: Record the usage result" --decision "Record a confirmed decision." --known-good "Record a validated reusable method." --constraint "Record a still-applicable limit." --source "Project Brief or review record path/name" --confidence confirmed
```

`--capability` uses “capability -> tool -> status -> experience”; `candidate` means a candidate, `used` means used, and `verified` means validated in the target project. Do not label a candidate verified.

Examples use single-line commands runnable in PowerShell or CMD. Do not save duplicate decisions; search existing records first. Use `update-project <memory-id>` to revise decisions or add capabilities:

```bash
python tools/workflow_memory.py update-project <memory-id> --capability "audio timeline -> Timeline Engine -> verified: Passed in the project"
```

<a id="记录失败经验"></a>
## Record failure experience

Distinguish “what was observed” from “what was confirmed”:

- `hypothesis`: the cause is a guess; status is usually `open`.
- `observed`: symptoms are reproducible, but cause or fix is not fully verified.
- `confirmed`: cause and resolution are verified.

`status=resolved` requires `confidence=confirmed`; otherwise retain `status=open` to avoid recording temporary mitigation as resolution.

```bash
python tools/workflow_memory.py record-failure --project "EP001" --title "Preview render stalls" --symptom "Describe the specific reproducible behavior." --cause "Record the verified cause; explicitly label an unconfirmed cause a hypothesis." --resolution "Record the actually validated resolution; state when unresolved." --prevention "Record how to detect or avoid it earlier next time." --tag "preview" --tag "render" --source "Reproduction record, test report or issue" --confidence confirmed --status resolved --severity medium
```

“Temporarily works after retry” is not a confirmed root cause. Save unresolved issues as `hypothesis` + `open` first. After verification, use `update-failure` for cause, fix and status:

```bash
python tools/workflow_memory.py update-failure <memory-id> --cause "Reproduced and confirmed root cause" --resolution "Verified fix steps" --confidence confirmed --status resolved --last-confirmed 2026-12-17
```

<a id="生命周期"></a>
## Lifecycle

| Field | Use |
|---|---|
| Project memory `active` | Still applicable to the current project; included in default search |
| Project memory `archived` | Project ended or conclusion no longer applies; excluded from default search |
| Failure memory `open` | Unresolved; avoid repeating investigation |
| Failure memory `resolved` | Verified reusable resolution exists |
| Failure memory `obsolete` | No longer applies after environment/version changes; excluded from default search |

Archive by ID:

```bash
python tools/workflow_memory.py archive <memory-id>
```

Every record includes provenance and update time. When versions, tools or project constraints change, check old records before reuse; do not treat outdated conclusions as facts.

<a id="agent-的记忆纪律"></a>
## Agent memory discipline

1. Call the discovery entry point once per task; do not additionally scan memory directories.
2. Use only a few matching records; with no match, continue normally without reading the whole database.
3. Follow current user instructions first; old memory cannot override explicit new decisions.
4. Record only stable decisions, reusable lessons and verified failures, not incidental process details.
5. Label confidence explicitly for unclear sources, unproven causality or unverified effects; do not promote them to facts.
6. Keep records short, preferably one decision or failure per entry.
7. Ask before storing personal preferences, sensitive information or long-term memory that may influence future choices unless the user explicitly authorized storage.
8. Memory does not authorize dependency installation, third-party code execution, model downloads, paid calls, asset overwrites or publication.

<a id="文件与接口"></a>
## Files and interfaces

- Machine-readable formats: `resources/project-memory.schema.json`, `resources/failure-memory.schema.json`.
- Local implementation: `tools/workflow_memory.py`.
- On-demand retrieval: `tools/capability_discovery.py`.
- Automated tests: `tests/test_workflow_memory.py` and `tests/test_capability_discovery.py`.
