<a id="05成本权限与安全策略"></a>
# 05 | Cost, permission and safety policy

> English (canonical) | [简体中文](zh-CN/05-cost-and-permission.md)

<a id="成本原则"></a>
## Cost principles
Use existing tools before adding dependencies; make low-cost previews before full rendering. Cost includes APIs, agent tokens, dependency downloads, model weights, GPU/CPU time, rendering time and rework.

Free open-source code does not make the entire workflow free of cost. Models, fonts, music, assets, cloud services and hosting may have separate terms or fees.

<a id="工具使用和审批边界"></a>
## Tool use and approval boundaries

Create the episode's `tool-plan.md` with the [tool plan template](../templates/TOOL_PLAN.md). Record stage confirmation and operation authorization separately. The Creator may explicitly grant both in one response, identifying candidates, operations and limits covered. Obtain separate confirmation for work outside that scope or a route needing new permissions.

Autonomous actions allowed:
- Search GitHub projects and official documentation.
- Read READMEs, source code, examples and licenses.
- Compare Skills, engines and dependencies.
- Propose tool combinations and cost estimates.
- Within the agreed workspace, use installed local tools for documentation preparation, version checks and project-specific read-only checks. Before execution, check whether a call may trigger installation, network downloads, external uploads or global changes.
- When the current stage is confirmed and the tool plan approved, run local samples and full previews within agreed output specifications, time, disk and cost limits. Record actual elapsed time, output paths and new costs.
- Create and edit this project's files within its current workspace.

Prior Creator consent is required for:
- Installing or upgrading dependencies or changing the global environment, including automatic installs, browser retrieval and first-time runtime downloads.
- Downloading large model weights or asset packages.
- Calling any paid API, cloud generation or subscription service.
- Rendering a master at final specifications; large, high-resolution or long-running renders; or operations exceeding approved preview limits. Final-specification rendering starts after full-preview acceptance.
- Changing user-level tool configuration, plugins, Hooks, PATH or system settings.
- Deleting or overwriting original user assets.
- Pushing to remote repositories, publishing Releases or uploading personal assets.

Prohibited:
- Disabling the safety sandbox or using unnecessary administrator elevation to complete a task.
- Reading, printing or uploading keys, credentials or auth files.
- Using fonts, music, images, video or models of unknown provenance without permission.
- Presenting estimates as measurements.

For an installed HyperFrames, prefer its pinned local CLI. Register the browser, FFmpeg/FFprobe, cache and write directories in advance. If a check finds missing components or a command may automatically acquire dependencies, pause operations dependent on that tool and record the impact and independent low-cost steps in the tool plan. Treat cloud Studio, generation services and paid APIs as separately authorized options.

<a id="审批记录"></a>
## Approval records

Submit the reason, specific command/operation, tool version, target stage and candidate, write/download paths, expected download/disk use, time per run, external cost cap and currency, low-cost fallback and cleanup method. Preserve the Creator's decision, date, source and scope in `tool-plan.md`. An estimate without a number may be marked “to be measured”; operations requiring a cap need an explicit Creator-set limit first. When candidates or environments change, check the original approval's coverage. Local rendering, cloud calls, purchases and publication each follow their own authorization scope.

<a id="默认低成本策略"></a>
## Default low-cost strategy
- Default to local code animation and existing assets.
- Prefer SVG, CSS, Canvas, HTML and reusable vector assets.
- Use a representative 5–10 second shot or segment for the sample. Low resolution and 30 fps are suggested starting points; use the episode Brief's aspect ratio. The MVP targets ¥0 in additional external spending; the Creator confirms actual limits.
- Do not load Three.js when spatial shots are unnecessary.
- Do not load PixiJS when large numbers of 2D sprites are unnecessary.
- Do not introduce character rigging when character performance is unnecessary.
- Do not download models again for every episode.
- Prefer direct use of narration time labels exported from 剪映.
- Check rights before reusing music/SFX; do not generate new music by default.

<a id="本机项目记忆的隐私边界"></a>
## Privacy boundaries for local project memory

Separately authorized local project/failure caches default to Git-ignored `.workflow-memory/` and are not committed or pushed with the repository. Do not store passwords, Tokens, Cookies, keys, personal identity numbers, private recordings/video or full chat histories in memory. Store only necessary project decisions, brief lessons, reproducible failures, verification status and provenance. Obtain explicit Creator authorization before saving personal preferences or long-term information that may influence future choices. The memory directory is local working data, without automatic synchronization or backup.

<a id="实验数据口径"></a>
## Experimental measurement definitions
File bytes are not tokens; returned tool text size is not model input tokens; one request's tokens are not the whole session's tokens; a plugin's self-reported “kept out” is not subscription quota savings. Comparative experiments must record model, reasoning effort, session boundaries, tool calls, token definitions and anomalies.

<a id="单期制作成本账本"></a>
## Episode production cost ledger

Create one primary ledger per episode from the [blank template](../templates/production-cost-ledger.template.json), appending stage records under the [Schema](../resources/production-cost-ledger.schema.json). Its in-repository private location is `.workflow-memory/production-cost-ledger/<project_id>.json`, covered by existing Git ignore rules; a private project directory outside the repository is also allowed. Choose one location per episode. Actual ledgers, quota screenshots and bills remain PRIVATE / LOCAL ONLY and must not enter the public repository; evidence fields retain only necessary private references. Budgets and estimates belong in the tool plan. Use `UNKNOWN` for missing evidence; write `0` only for a measured zero. Empty arrays mean no entries yet.

| Dimension | Measurement definition |
| --- | --- |
| AI resources | Record request counts, input/output/cache tokens by stage, role and model. State session scope and whether cache is included in input; do not add already-included cache again. |
| People and time | Record timezone-qualified start/end, active minutes, machine execution seconds and waiting seconds by role. Count overlapping windows for the same person/resource only once; deduplicate the same machine job. Measure stage wall time as time intervals and aggregate human, machine and waiting time separately. |
| Rework and communication | Record issue ID, first discovery stage and earliest expected discovery stage. Distinguish creative changes, technical retries, quality-defect fixes and Creator-approved scope changes. One consolidated feedback set or grouped handoff counts as one batch; multiple messages or cross-issue references to that batch do not add counts. Do not add rework time again when included in human or machine time. |
| Production resources | Reuse job logs to record attempts, render-command wall time, exit codes, QA, sampled peak working-directory size, downloads, dependencies and fees. Deduplicate by job ID or evidence path. Measure free volume space, directory peak and actually deleted bytes separately. |

Select the Schema from `ledger_version`. Each version has a unique `$id` matching its file location. If the version is missing or unknown, pause validation of that ledger; do not guess.

- `1.0.0`: historical ledgers use the [v1 Schema](../resources/production-cost-ledger-v1.schema.json). Only `$id` was updated; original validation rules and role enumeration remain.
- `2.0.0`: new ledgers use the [current Schema](../resources/production-cost-ledger.schema.json) and the blank template above. Both role fields use `CREATOR`, `PRODUCER`, `DIRECTOR`, `REVIEWER`.

Do not migrate automatically. Only after separate authorization, validate the original against 1.0.0, then map old technical execution value `EXECUTOR` to `PRODUCER` in `ai_usage[].role` and `phase_time[].role` in a copy; other roles remain unchanged. Set the copy's `ledger_version` to `2.0.0` and revalidate. Retain the original ledger, historical evidence and version mapping; do not invent review records.

The Reviewer records actual independent verification scope and usage. The Director records their usage, reviews and feedback. The Producer reuses command results, disk samples and QA and records their usage. The Creator confirms their active time, quality acceptance and available quota evidence. Add entries by stage or significant anomaly, avoiding per-message bookkeeping.

- `VERIFIED`: directly supported by platform metering, original logs, measurements or explicit acceptance.
- `RECONSTRUCTED`: reconstructed from timestamps/logs under a verifiable definition, with calculation basis retained.
- `INFERRED`: inferred from existing evidence; explain separately and exclude from measured totals.
- `UNKNOWN`: insufficient evidence.

Recover only traceable data for historical projects. Before comparison, align task scope, complexity, delivery specifications, quality gates and measurement definitions; do not infer efficiency changes while differences remain unaligned.

<a id="plus-周额度验证"></a>
### Plus weekly quota validation

If the project sets a private weekly quota target, separately record actual metered items, beginning/end readings, units, reset window, total window allowance, capture time and evidence. Divide attributable usage by the window allowance in the same unit. For remaining quota, subtract the ending reading from the beginning; for cumulative usage, subtract the beginning from the ending. Percentage readings use 100 as the total allowance. Evaluate different reset windows or metered items separately.

Use `DIRECT_PROJECT` for platform-provided project attribution. Account readings are directly attributable only in the same exclusive window with no other activity (`EXCLUSIVE_WINDOW`). If shared readings yield only a rounding-inclusive conservative upper bound (`CONSERVATIVE_UPPER_BOUND`), mark `PASS` only when that bound does not exceed the confirmed private target; otherwise mark `UNKNOWN`. Only attributable evidence of excess supports `FAIL`. Missing readings, attribution or platform data mean `UNKNOWN`. Model usage and stage budgets can manage effort but cannot be converted into quota percentages.

<a id="质量与净节省"></a>
### Quality and net savings

Record process exit codes and QA independently. Finally record `PASS`, `FAIL` or `UNKNOWN` separately for content, visuals, audio, technology and Creator acceptance. Long-term adoption requires an actual reduction in developer or client cost while maintaining agreed quality. Compare old and new approaches at equal scope and units, including initial adaptation, ongoing maintenance, human work, AI, machines, rework and external costs. Present unlike units separately. Count human work in minutes; convert to money only after separate Creator confirmation of the rate. Reference key ledger results from the [retrospective template](../templates/RETROSPECTIVE.md).
