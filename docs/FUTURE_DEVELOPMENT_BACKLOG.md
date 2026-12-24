# Future Development Backlog

> Visibility: PUBLIC. This file is a sanitized product roadmap for repository contributors and users; it is not a private developer memory.
> Status: deferred / discovery only. Entries are candidate directions, not implementation commitments.
> Privacy rule: do not add the creator's personal identity, private preferences, full conversation summaries, private project details, credentials, or developer-only instructions here. Keep those in the local ignored `.workflow-memory/` directory.
> Priority rule: continue validating the current video-production workflow with real projects before adding infrastructure.

## FDB-001 — Agent-native human/agent collaboration

**Status:** Proposed; do not implement during the current EP002 production validation.

**Problem statement**

The repository should be easy for a creator to orient themselves in, while remaining precise and economical for agents to execute. Creators should not need to read every technical document. Agents should not need to repeatedly infer the workflow, search for tools, or choose among already-approved local tools.

This public entry describes only the product-level direction. The maintainer's detailed working principles, collaboration preferences, personal context, private project notes, and agent-specific operating instructions belong in local developer memory and must not be copied into public user-facing instructions.

**Candidate direction**

Develop a thin, portable collaboration layer for the currently used GPT + Codex pairing, without making either product a hard dependency.

- **Creator interface:** a short start-here path explaining required inputs, decision points, approvals, and where results appear.
- **Agent execution contract:** concise, machine-readable instructions for task routing, required inputs, outputs, tool selection, stop conditions, and handoff.
- **Default role split:** GPT commonly leads creative direction and review; Codex commonly leads repository work, local execution, rendering, and technical QA. These are defaults, not capability restrictions; either agent may perform work it can reliably do in its current environment.
- **Creator authority:** the human remains the authority for content truth, aesthetic approval, scope, privacy, spending, and publication.
- **Compact handoff:** agents exchange only the task, confirmed decisions, required inputs, constraints/permissions, output references, and unresolved questions—not full internal work logs.

**Tool reuse rule**

Prefer existing interfaces and standards before building adapters:

1. Reuse the repository's current Skills, CLI tools, capability catalog/discovery, workflow memory, and existing agent tool integrations.
2. Use MCP only when it solves a real cross-agent or cross-environment tool-access problem that cannot be handled more simply by an existing CLI or native integration.
3. Do not wrap every CLI in MCP, create a second tool registry that duplicates the capability catalog, or build a custom agent framework merely to coordinate two agents.
4. Any adapter must be thin and provide a concrete benefit: stable invocation, input/output validation, permission checks, or compatibility across environments.

**Candidate capability contract**

If real workflow tests demonstrate a need for a common registry, each capability record should describe:

- capability identifier and purpose;
- existing implementation/tool and supported invocation;
- required inputs and produced outputs;
- version/environment requirements;
- runtime availability check (installed does not automatically mean callable by this agent);
- permission class and cost/risk;
- timeout/resource limits where relevant;
- fallback or safe stop condition;
- evidence/status: candidate, used, or verified.

Do not hard-code GPT or Codex model names into the core workflow. Keep agent-specific configuration as replaceable profiles around portable task contracts.

**Risks and design constraints**

| Risk | Guardrail |
|---|---|
| Overengineering and extra latency/token use | Keep the adapter layer optional and thin; compare it against direct CLI/native tool use before retaining it. |
| Lock-in to today's GPT/Codex products | Define portable roles and task contracts; treat product-specific instructions as adapters. |
| Duplicated registries and stale tool metadata | Extend the existing capability catalog where possible; establish one source of truth. |
| Assuming an agent can call a tool because it is documented | Check actual runtime availability, permissions, and invocation schema before execution. |
| Excessive agent-to-agent context transfer | Use a compact, versioned handoff artifact; link to files instead of copying long logs. |
| Agent autonomy exceeding creator approval | Preserve the current cost/permission policy; discovery never grants installation, upload, paid use, overwrite, or publication authority. |
| Documentation optimized only for agents or only for humans | Maintain a short human entry point and concise agent-executable contracts, with detailed references loaded only when needed. |

**Validation plan — only after current production validation**

1. Run a creator onboarding/readability test: can a creator understand how to start and where approval is needed without reading the whole repository?
2. Run an agent retrieval test: can GPT and Codex independently locate the correct instructions and project state without broad repository scans?
3. Run a tool-routing test on recurring tasks (capability discovery, audio analysis, local rendering): measure unnecessary tool calls, repeated searches, setup time, and failures against the current direct workflow.
4. Run a handoff test: have one agent prepare a compact creative/production brief and the other execute it; measure missing decisions, repeated questions, and context transferred.
5. Retain an adapter or new format only if it measurably reduces time, token use, or errors without lowering creative/technical quality.

**Success measures**

- first-pass agent task completion and correct file/tool selection;
- redundant searches, document reads, and tool calls;
- setup and handoff time;
- human clarification/approval burden;
- token and execution cost where measurable;
- failure/rework rate;
- creator-reported usability;
- output quality remains at least as good as the baseline.

**Dependencies / sequencing**

- Do not interrupt EP002 or change its approved tool plan.
- First collect EP002 execution evidence and identify repeated friction.
- Reuse the current Skill, capability discovery, memory, and CLI interfaces as the baseline.
- Reassess existing standards and integrations (including Agent Skills and MCP) before proposing custom code.
- Start with documentation and a small invocation contract; implement code only when a measured gap remains.

**Not in scope yet**

- A new multi-agent orchestration framework.
- A universal adapter for every agent or tool.
- Mandatory MCP servers for local commands.
- Automatic cross-agent memory synchronization.
- Model-specific hard-coded behavior or assumptions.
- Autonomous permission escalation.

**Review trigger**

Reopen this item after EP002 sample validation, using actual Codex execution logs and creator feedback. Until then, keep it as a deferred design note.

## FDB-002 — Post-production retention and safe workspace cleanup

**Status:** Proposed; validate on completed production projects before automating deletion.

**Problem statement**

Each video project can accumulate large amounts of regenerable data: browser/render caches, temporary audio, frame captures, chunked renders, intermediate previews, and scratch files. If these remain indefinitely, project folders and disks grow without improving the final deliverable. At the same time, cleanup must not destroy final outputs, source materials, reproducibility evidence, or the production history.

**Candidate direction**

Add a post-production finalization and cleanup phase. Once the creator explicitly marks a project complete, the workflow should:

1. Inventory project files and classify them before deletion.
2. Verify that final deliverables exist, decode/play correctly, and match their expected technical specifications.
3. Preserve a compact but complete production record: decisions/approvals, tool and version information, input/output hashes where appropriate, timeline/configuration references, QA reports, attribution/licensing, execution milestones, failures/retries, and final artifact locations.
4. Generate a retention manifest listing what will be kept, what is eligible for cleanup, and why.
5. Remove only explicitly classified, reproducible caches and temporary intermediates after verification.
6. Report reclaimed disk space and the exact cleanup actions.

**Retention classes**

| Class | Examples | Default action |
|---|---|---|
| Final deliverables | Approved final video, final captions/subtitles, agreed audio stems, cover/artwork, delivery package | Keep |
| Production/audit record | Final brief and approved script/storyboard references, decision/approval record, tool/version record, QA reports, attribution, relevant execution log | Keep |
| Source and editable project | Original voice/audio, source media, project configuration, timeline/source code, reusable assets, licenses | Keep; not cache |
| Reproducible intermediates | Temporary WAVs, frame captures, chunked render files, intermediate previews, generated proxy files | Eligible only after final-output verification and only if reproducible |
| Runtime caches and scratch | Browser cache created for the project, temporary render cache, scratch directories, disposable temp files | Eligible for cleanup after process shutdown and path verification |
| Unknown or ambiguous files | Unclassified files, files with unclear provenance, unique generated assets | Keep and request review |

**Safety constraints**

- Cleanup is a separate, explicit finalization action; finishing a render does not itself authorize deletion.
- Never use broad wildcard deletion or infer that a file is disposable from its extension or name alone.
- Never delete original inputs, editable project sources, licenses, attribution records, final outputs, QA evidence, or the required production log.
- Do not delete an intermediate if the final output depends on it for future editing or if it cannot be regenerated from retained sources.
- Verify output integrity and retention manifest before deletion; use hashes and media probes where applicable.
- Prefer moving eligible files to a quarantine/trash location first when practical; permanently delete only under the approved cleanup policy.
- If classification or verification is uncertain, stop and retain the file.
- Cleanup must remain within the authorized project workspace; shared/global caches require separate review because they may serve other projects.
- Respect project-specific approval boundaries. A sample-render authorization does not authorize full-project cleanup.

**Validation plan**

1. Use a completed sample project to inventory actual cache/intermediate categories and measure their disk footprint.
2. Confirm which artifacts can be regenerated from retained source files and locked inputs.
3. Draft a retention manifest and have the creator review it before any deletion.
4. Perform a dry-run cleanup report; compare proposed deletions against the manifest.
5. Only after successful review, clean a narrowly scoped set of known disposable files.
6. Verify retained deliverables/logs and report reclaimed space.
7. Repeat across multiple projects before defining default automated cleanup behavior.

**Success measures**

- Disk space reclaimed per completed project.
- No loss of final deliverables, source/editable assets, licenses, or required logs.
- Ability to reconstruct the production history and identify tool/input versions.
- False-positive deletion rate: zero.
- Time required for finalization and cleanup.
- Percentage of disposable files classified automatically with high confidence.

**Not in scope yet**

- Automatic deletion during active production.
- Global cleanup of shared browser/tool caches.
- Deleting all files not explicitly marked as final.
- Keeping every verbose debug dump indefinitely.
- A new cache manager or database unless existing project tooling proves insufficient.

**Review trigger**

Reopen after a real project reaches creator-approved completion. Use actual disk usage and a dry-run retention report to define the first safe cleanup rules.


## FDB-003 — Evidence-based QA reuse and diagnostic classification

**Status:** Proposed; investigate after the handoff-integrity workflow is exercised on a real project.

**Evidence from EP002 retrospective**

The creator reported repeated verification of some artifacts, a HyperFrames strict-check false positive, and additional work caused by missing handoff files and a timeline-lock hash mismatch. The retrospective does not include the raw logs, exact warning text, affected file paths, or per-check timings. Treat the false-positive diagnosis and any proposed cache key as unverified until those records are inspected.

**Problem statement**

Repeated checks can waste time and agent tokens, while overly broad caching can reuse stale results. Strict validation may also conflate actionable errors with warnings or known compatibility limitations.

**Candidate direction**

- Define a check-result record with check name/version, exact input hashes, relevant tool/runtime versions, scope, timestamp, status, diagnostics, and output references.
- Reuse a prior PASS only when all declared inputs and check implementation/version are unchanged and the check is deterministic for those inputs.
- Never cache subjective creator approval, visual/audio review, remote service state, or checks with undeclared external dependencies.
- Separate error, warning, informational notice, and known limitation; do not suppress a warning merely because it was previously seen.
- Keep a clear invalidation rule when source files, configs, scripts, tool versions, or check scope change.
- Measure repeated checks, cache hits, invalidations, false reuse, elapsed time, and agent/tool calls before and after.

**Validation plan**

1. Collect EP002 raw QA reports/logs and identify the exact repeated checks and HyperFrames warning.
2. Determine whether the strict-check result was truly a false positive, a documented warning, or a test/configuration mismatch.
3. Inspect existing CI, Timeline Engine checks, and available upstream validation features before adding code.
4. Write deterministic synthetic fixtures for unchanged inputs, changed input hashes, changed tool versions, missing outputs, and warning/error cases.
5. Prototype documentation or a small result manifest first; do not add a general cache service unless evidence requires it.

**Guardrails**

- No reuse based only on filename, timestamp, or a manually asserted "unchanged" label.
- A cached PASS must be traceable to the exact inputs and checker version.
- Technical PASS never replaces creator review.
- If provenance is incomplete, rerun the check or mark it unverified.
- Do not suppress strict validation failures to make CI green.

**Success measures**

Fewer redundant checks and lower elapsed/token cost without stale PASS reuse, missed defects, or reduced final quality.
