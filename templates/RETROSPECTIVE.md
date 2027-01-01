<a id="单期制作复盘记录"></a>
# Episode production retrospective

> English (canonical) | [简体中文](zh-CN/RETROSPECTIVE.md)

Default to a short review in the existing project record: outcome/accepted version, an important problem, reusable lesson and unknowns. Sections 1, 6 and 7 may supply only the relevant lines; do not require every field/table or a separate report. Sections 2 and 8 are optional deep time/cost/value analysis only for a concrete decision and adequate evidence. Do not require Creator timing, reconstruct active labor from machine/wall-clock time, or maintain a second ledger. Without reliable comparable data, net savings/ROI remain UNKNOWN. Use section 9 only for an actual closeout/cleanup task with its own authorization.

- Project:
- Review scope / version:
- Status: in progress / stage retrospective / final retrospective
- Record date:
- Corresponding brief / script / storyboard / lock_id:

> Update during production without waiting for completion. Record only facts supported by production records, file timestamps, command output or explicit feedback. Label estimates; use `UNKNOWN` for missing data. Completed retrospectives stay in episode directories. Do not commit private assets, original voice, subtitles, logs, absolute paths, credentials or unauthorized information publicly.

<a id="1-本阶段结果"></a>
## 1. Stage results

- Completed:
- Creator-confirmed candidate and version:
- Unfinished / paused:
- Most effective method this stage:

<a id="2-时间工具与成本"></a>
## 2. Time, tools and cost

- Private primary-ledger reference (project, version, stages):
- AI usage summary (Creator / Producer / Director / Reviewer by actual role and scope):
- Human active minutes / machine execution seconds:
- Key rework and feedback / handoff batches:
- External spending (amount, currency, scope):
- Content, visual, audio, technical and Creator acceptance:
- Net-savings conclusion: section 8.

Only when time/cost analysis is triggered, reference key stage/final-snapshot results from available evidence; leave unmeasured items UNKNOWN. Complete details and measurement evidence follow the [primary cost ledger](../docs/05-cost-and-permission.md#episode-production-cost-ledger).

<a id="3-仓库能力复用情况"></a>
## 3. Repository capability reuse

Record only actual usage; planned usage is not reuse.

| Existing module / file | Usage (unchanged / adapted / unused) | Actual effect | Improvement needed? | Evidence |
|---|---|---|---|---|
| | | | | |

<a id="4-问题与返工"></a>
## 4. Problems and rework

Prioritize recurring, time-consuming or quality-risk issues. Distinguish confirmed causes from unverified guesses.

| Problem | Stage / location | Confirmed cause / hypothesis | Temporary workaround | Time or quality impact | Recurred? |
|---|---|---|---|---|---|
| | | | | | |

<a id="5-可复用改进候选"></a>
## 5. Reusable improvement candidates

Do not turn every project exception into a public feature. Assess reuse next episode before deciding repository changes.

| Idea | Target (prefer existing file) | Practice evidence | Expected benefit | Risks / test needs | Decision (defer / experiment / include) |
|---|---|---|---|---|---|
| | | | | | |

<a id="6-下一期可直接沿用"></a>
## 6. Ready for next episode

- Validated for direct reuse:
- Revalidate before reuse:
- Project-specific methods not to generalize:
- One highest-priority issue next time:

<a id="7-复盘结论"></a>
## 7. Retrospective conclusions

Answer briefly:

1. What consumed most time, with what evidence?
2. Which existing capability actually saved time or reduced errors?
3. Which improvement belongs publicly, and why?
4. Which issues should remain under observation without development yet?

<a id="8-项目价值验证与失败记忆"></a>
## 8. Project value validation and failure memory

- Intended developer/client problem:
- Original cost baseline: existing method cost, task scope, workload, measurement period and units.
- Actual new total cost: implementation, operation and maintenance at equal scope/period. Cite measured ledger results, state inclusions and include initial adaptation, ongoing maintenance, people, AI, machines, rework and external costs.
- Measured savings: before/after differences in time, labor, money or rework cost with sources. List unverified data separately as expected; actual benefit is `UNKNOWN`.
- Net savings and calculation: “original cost − actual new total cost” at equal scope, period and units. Present time, labor and money separately. Use minutes for labor, converting to money only at a Creator-confirmed rate. Do not add rework twice when included in categories.
- Value conclusion and evidence:
  - `VERIFIED`: reliable comparable data proves net cost savings while maintaining agreed quality.
  - `UNVERIFIED`: benefit expected, but reliable baseline or actual total-cost data is missing.
  - `NOT ACHIEVED`: reliable data shows expected savings were not achieved.

Visual quality, feature count, production completion or view count may be recorded separately. Cost-benefit conclusions require the cost evidence above.
- Record failure experience in existing `failures.json`: yes / no / pending
- `memory_id` if recorded:
- Root-cause state: confirmed / observed, cause unconfirmed / hypothesis

<a id="9-磁盘生命周期与清理"></a>
## 9. Disk lifecycle and cleanup

- Closeout cleanup actually executed: `PERFORMED` / `NOT PERFORMED`
- Cleanup authorization source:
- Cleanup scope:
- Deletion and retention manifest locations:

| Disk / volume | Free before project | Minimum free during execution | Free before cleanup | Free after cleanup | Actually deleted file count | Actually deleted bytes | Evidence |
|---|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | |

Fill actual deletion counts/bytes only for `PERFORMED`, from deletion records or per-file manifests, never inferred from free-space differences. Temporary files disappearing during execution is not closeout cleanup. Without cleanup, retain `NOT PERFORMED` and do not claim reclaimed space. Other volumes' free-space changes, such as the system drive, are observations only and cannot be attributed to this project without project-specific deletion evidence.
