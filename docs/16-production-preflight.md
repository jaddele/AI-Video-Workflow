<a id="16制作前预检与阶段启动"></a>
# 16 | Production preflight and stage startup

> English (canonical) | [简体中文](zh-CN/16-production-preflight.md)

<a id="目的与原则"></a>
## Purpose and principles

Before an episode starts, cross-agent/device handoff, first production-tool call, scope expansion or a new render round, confirm project state, input provenance, tool environment and authorization. Detect actual blockers early without equating “not in this directory” with “tool does not exist,” or “file exists” with a loaded/activated Skill.

This is a lightweight checklist, not a requirement to rescan the computer or reread the whole repository. Check only current-stage inputs, tools and permissions. By default, add no dependencies, install/download nothing, use no network and change no user configuration. If remote state or network search is necessary, treat it as a separate operation under `docs/05-cost-and-permission.md`. Any check that may install, download, call cloud services or make global changes must pause for confirmation first.

This preflight applies to formal production, not [Standalone Analysis](../skills/video-reverse-analysis/SKILL.md#standalone-analysis) startup. Portable Mode uses public standards/project files without locating private repositories. Only for tasks requesting [remote integration](19-personal-memory-integration.md) and actually depending on private context, mark unrecovered required memory `BLOCKED`; project input, permission and stage-confirmation requirements remain unchanged.

<a id="结果状态"></a>
## Result states

| State | Meaning | Handling |
|---|---|---|
| PASS | Evidence supports every required prerequisite for the current stage | Continue within approved scope |
| BLOCKED | Confirmed required-file absence, hash mismatch, unavailable tool, insufficient authorization or input conflict | Stop work dependent on that condition and report the specific reason |
| UNVERIFIED | Insufficient evidence to judge a condition; not necessarily failure | Do not claim success; continue only authorized reversible preparation independent of it, or request evidence |

Do not block an episode because an unrelated/optional item is UNVERIFIED. Do not downgrade an actual missing prerequisite to UNVERIFIED to proceed.

<a id="预检顺序"></a>
## Preflight order

<a id="1-确认仓库项目和工作区"></a>
### 1. Confirm repository, project and workspace

- Confirm repository root, episode directory, branch and HEAD.
- Check Git status for uncommitted/untracked work; do not overwrite, clean or reset existing user content.
- Confirm current stage, target candidate version, inputs and output directory.
- If local cache reference is separately authorized, check current project state, verification date, `lock_id`, authoritative files/decisions and versions. Mark “unlocked” before lock. Label stale snapshots and replacement evidence; current artifacts and confirmed decisions prevail. Detailed references stay in local private records.
- If outside a Git repository, record that explicitly instead of assuming the current directory is project root.
- Do not `git fetch` by default. Only when the task depends on latest remote state, check and record it as a separate network operation.

<a id="2-确认导演交付与角色边界"></a>
### 2. Confirm Director deliverables and role boundaries

Director entry: [Director Read First](DIRECTOR_READ_FIRST.md). Producer entry: [Video Workflow Skill](../skills/video-workflow/SKILL.md). For independent acceptance, record Reviewer, scope and risks; the Creator retains final authority.

First apply [task triggers and dependencies](02-production-workflow.md#task-triggers-and-dependencies). Check only inputs used by the current task; record omitted work/reasons in the existing record without an extra approval or status system. No voice/music means no fabricated voice/music input. Beat Map and sample are required only when triggered. Independent tasks continue when another dependency is BLOCKED. If the formal production loader is selected, retain all its existing approval/input validation. Before formal production, check applicable Creator-confirmed files:

- Brief and factual sources;
- Finalized script;
- Art/style guide;
- Storyboard and motion intent for relevant shots;
- Applicable sound direction and asset/license constraints;
- Stage acceptance criteria, output path and approved scope.
- Check applicable [P0 stage gates](08-quality-gates.md#stage-acceptance-conditions), recording conclusions/evidence. Leave later-stage items for their stages.

The Director decides expression, visual concept, composition, focus, shot/motion semantics, rhythm and aesthetic trade-offs; the Producer handles technical implementation/evidence. Missing Director decisions affecting current work must be requested first. Only explicit authorization permits a small “technical feasibility validation” prototype; it is not an approved design or formal sample.

<a id="3-分别记录-skill-的存在发现和运行状态"></a>
### 3. Record Skill existence, discovery and runtime states separately

Do not conflate:

- FILE_EXISTS: Skill files exist on disk;
- DISCOVERED: current agent/session Skill list discovers it;
- LOADED: current-session evidence shows instructions were read/loaded;
- ACTIVATED: evidence shows the task executed under this Skill.

File existence does not establish discovery; reading does not automatically prove runtime activation. Without a separate activation receipt, record UNVERIFIED honestly. If installed in `.agents/skills/`, compare its file hashes with repository sources. On mismatch, label entry-point version mismatch and do not claim current repository rules were used before confirming an update. Do not overwrite installed copies or change user-level configuration without authorization.

The Skill may be in `skills/video-workflow/` or `.agents/skills/video-workflow/`. Locate repository root before resolving `docs/` and `templates/`. Do not resolve `../../docs` against an installed copy, which would point to the wrong directory.

<a id="4-解析工具路径不要只看-path"></a>
### 4. Resolve tool paths beyond PATH

For each tool actually required now:

1. Check exact path/version in episode `tool-plan.md` or verified tool records first.
2. Check PATH command resolution.
3. Check known project-local entries such as `node_modules/.bin/`, recorded user caches or explicitly configured paths.
4. Read version/help at the exact discovered path; check for automatic installs, browser downloads, cloud access or global changes.
5. Mark NOT_FOUND only after all evidence-based locations above fail.

“Not in PATH” means command resolution failed, not that the tool is absent or the environment unusable. Do not scan whole disks, temporarily download through `npx`/package managers or auto-initialize just to try it. If an exact path and usable version exist, record them and continue. If a required tool truly cannot be resolved, mark BLOCKED and stop its dependent stage.

<a id="5-核验输入锁定和时间基准"></a>
### 5. Verify inputs, lock and timebase

For narration, identify its approved version and project timebase. Run the following detailed lock/source checks only when the selected subtitle, synchronization or formal handoff path requires them; do not demand an unused SRT merely because narration exists:

- Confirm script version, original recording, original SRT, working SRT and current `lock_id`;
- Recompute actual audio/working-SRT SHA-256 and compare with `voice/timeline-lock.md`;
- Check duration, sample rate, channels, frame rate, time zero, SRT endpoints, key anchors, typos/terms and timecodes;
- Preserve original recording/SRT; save working subtitles separately. Any input change creates a new version/lock without overwriting old evidence;
- Storyboards and timeline artifacts explicitly reference the same valid `lock_id`.

Passing whole-track waveform/overall-offset checks does not validate synchronization of key actions to specific spoken words. For precise actions, record actual spoken landing points, corresponding frames/shots and measurements. If unmeasurable, label unverified; never claim one-frame precision.

<a id="6-核对资产与权利"></a>
### 6. Check assets and rights

- Inspect only Creator-supplied or explicitly authorized locations, not whole disks.
- Distinguish actual production assets, style references, structural references and pending candidates.
- Verify provenance, licenses, attribution and usage scope for planned assets.
- Check animation suitability: alpha/separate layers, cutout/reconstruction needs, and baked-in titles/progress bars. A flat reference image is not automatically a production-ready layered asset.
- Unapproved candidates must not enter formal visuals; assets without rights evidence must not be treated as authorized.

<a id="7-确认范围授权资源与输出路径"></a>
### 7. Confirm scope, authorization, resources and output paths

- Check tools, versions, commands, inputs, outputs, caches, cost, disk and time caps against `tool-plan.md`.
- State whether authorization covers preparation, sample, full preview, master or publication; do not infer one stage from another.
- Ensure the output path is absent or explicitly use a new version path; no silent overwrite.
- For long/high-resolution renders, check available disk, temporary directories and per-run time caps under the plan.
- If a check/command may install dependencies, download browsers/models, call cloud services, upload or alter user configuration, stop and confirm authorization first.

<a id="8-多文件交接验证"></a>
### 8. Verify multi-file handoffs

Follow [handoff integrity](15-handoff-integrity.md) and the [handoff manifest](../templates/HANDOFF_MANIFEST.csv), citing their conclusions. Stop dependent work if the receipt or ZIP preflight fails.

<a id="预检记录"></a>
## Preflight record

Copy the [preflight template](../templates/PREFLIGHT_REPORT.md) into the episode directory and record:

- Project/stage/candidate, repository root, branch, HEAD and workspace state;
- Director deliverable versions and Creator-confirmed scope;
- Four Skill states and evidence;
- Required tools' exact paths, versions and resolution methods;
- Inputs, `lock_id`, SHA-256 and media parameters;
- Assets/licenses, handoff status, outputs, resource caps and authorization source;
- PASS / BLOCKED / UNVERIFIED conclusion, open items and next steps.

Do not collect unavailable token, reasoning-effort or wall-clock data. Write “unavailable/unmeasured” instead of guessing.

<a id="注意力与范围纪律"></a>
## Attention and scope discipline

- Advance one clear current-stage goal per run. Resolve current blockers without starting unrelated refactors, tool experiments or features.
- Production conversations serve the current video first; repository improvements belong in explicit development tasks. Log discovered improvements in retrospective/backlog; do not switch unless they directly block the stage and the Creator agrees.
- Read only stage-required files and a few relevant memories; avoid full repository scans, repeated verified reads and duplicate keyword searches.
- Check only current-stage tools/permissions; do not expand work because later stages are unprepared.

<a id="阶段启动规则"></a>
## Stage startup rule

Preflight applies only to the current stage/candidate. Recheck affected items after changes to script, locked inputs, project, dependencies, output specifications or authorization. Sample acceptance permits only the explicitly approved next stage; it does not automatically authorize full rendering, masters, upload or publication.
