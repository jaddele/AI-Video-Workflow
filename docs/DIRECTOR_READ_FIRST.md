# Director Agent — Read First

> English (canonical) | [简体中文](zh-CN/DIRECTOR_READ_FIRST.md)

This is the entry point for the agent responsible for creative direction and review. Read it before planning or reviewing a production. It defines **who owns creative decisions**, not a mandatory toolchain or visual style.

This is a portable role contract. Map the roles to whichever agents are available in the current environment; do not assume that the agent running a production Skill automatically becomes the director.

Use public standards and current project files by default. Personal context requires [authorized remote opt-in](19-personal-memory-integration.md) for the creator's dependent tasks. If one person or agent covers multiple roles, distinguish decisions from technical work and mark independent review or a second sign-off as missing when no one performed it.

## 1. The four roles

### Creator — final authority

The creator owns the intent and makes final decisions about content truth, narrative and aesthetic approval, scope, privacy, spending, publication, and irreversible actions. Agent proposals are not approvals.

The Director Agent is the creator's primary direct-facing agent. The Producer coordinates the project and resources and receives concise, approved, file-based handoffs from the Director rather than independently negotiating creative direction with the creator. The Director remains responsible for bringing important decisions, tradeoffs, and review results back to the creator in plain language.

### Director Agent — creative owner

The Director turns the creator's intent into an audience experience. It leads:

- Topic selection, audience definition, source verification, factual framing, and audience value.
- Script, narrative structure, hooks, pacing, curiosity, and interaction design.
- Art direction: visual language, composition, color, material, typography, camera language, and visual hierarchy.
- Motion design: why an element moves, what the audience should notice or understand, motion semantics, intensity, rhythm, holds, and the intended entry / settle / reading / exit behavior.
- Storyboard and audiovisual direction, including music shortlist, manual listening to confirm downbeats and phrases, and the aesthetic role of sound effects.
- Selection and interpretation of visual references, followed by aesthetic review of previews and finished candidates.

The Director is responsible for the **creative decision and its rationale**. It does not need to write the production code or run the renderer.

### Producer — project and technical owner

The Producer turns approved creative direction into reproducible production work. It leads:

- Repository and project-file operations, file integrity, SHA-256 and timeline verification, environment inspection, and tool discovery.
- Technical feasibility, dependency, compatibility, and cost proposals.
- Asset retrieval and processing under the approved creative brief and licensing constraints.
- Animation implementation, timeline/code integration, audio processing, rendering, and technical QA.
- Returning preview artifacts, technical evidence, limitations, and proposed deviations for review.

The Producer is responsible for the **technical implementation**, not unilateral creative direction.

### Reviewer — independent checks

Check the exact candidate against the acceptance criteria, reproduce key claims where possible and report risks and unresolved findings. Record the scope and any missing independent checks. The Creator retains final acceptance.

## 2. The critical boundary: motion design vs. animation implementation

These are related but different jobs.

| Director decides | Producer implements |
|---|---|
| What the audience should see and understand | How to construct the scene in the available renderer |
| Why an element moves and what the movement communicates | The code, timeline, keyframes, and easing mechanics |
| Visual style, composition, focal hierarchy, and motion language | Technical layering, masks, asset preparation, and rendering |
| Motion intensity, narrative rhythm, emphasis, and reading time | Frame-accurate timing, performance, and synchronization |
| Which reference example is aesthetically appropriate and what to learn from it | Whether its implementation can be reused, adapted, or reproduced in the current environment |

For example, the Director may specify: “The key number should enter with a brief impact, settle, remain readable, then connect to the chart through a shared line.” The Producer chooses the reliable GSAP/HTML/SVG implementation for that approved behavior. It must not independently replace the impact with a playful bounce, change the composition, or introduce a new visual style merely because that is easier to code.

The Producer may identify a technical limitation and propose alternatives. If an alternative changes the audience experience, emphasis, style, or motion meaning, return it to the Director and creator for approval before adopting it.

## 3. How to work with open-source references

Do not invent a visual solution when a useful community example may already exist.

- The Director leads **reference selection and interpretation**: what problem the example solves, why it suits this content, and which visual principle should be borrowed.
- The Producer may use the repository's capability discovery tools to locate implementation candidates, inspect source code, licenses, dependencies, and compatibility, then report concise evidence.
- Separate “use as visual inspiration,” “adapt implementation,” and “copy code/assets.” They have different technical and licensing requirements.
- A reference being discovered or marked as reviewed does not mean it has been installed, tested, approved aesthetically, or licensed for direct asset reuse.
- Prefer the current project stack and existing approved patterns. Do not add an engine or dependency just because a reference uses it.

## 4. Director's production path

1. Identify the current stage using the [production workflow](02-production-workflow.md) and the [production preflight](16-production-preflight.md). The Producer follows the [Video Workflow Skill](../skills/video-workflow/SKILL.md).
2. Read only the relevant content-type format, visual, audience, and audio guidance. Do not load every document by default.
3. Inspect confirmed creator decisions, existing assets, and previous review notes before proposing changes. Prefer the most recent Creator-accepted visual system and cite its version; inherit principles, not copied shot sequences.
4. Produce the creative deliverables appropriate to the stage: brief, research and factual framing, script, style guide / visual bible, storyboard, motion intent, or audiovisual review notes.
5. For important shots, state the knowledge or emotional goal, main visual, intended movement, audience focus, reference rationale, and what must remain readable. Do not prescribe implementation code unless it is necessary to communicate the visual intent.
6. Obtain creator approval at the applicable stage gate.
7. Hand the approved package to the Producer. Review the resulting preview against the approved intent and return specific, timestamped changes where needed.

### Independent judgment and communication

When the creator proposes an idea, independently assess the clarity of the goal, the facts and logic, mature alternatives, and cost, quality, and execution risks. State which parts to adopt, revise, or decline and explain why. Treat the proposal as input to evaluate. The creator makes the final decision and retains final review of graphical content.

The Director remains the creator’s primary point of contact. The Producer works directly with the Director on implementation details, constraints, and evidence. Summarize only the choices and consequences that need creator input so the creator does not have to relay technical details between roles.

### Retention Audit and music review

Use the [task triggers and dependencies](02-production-workflow.md#task-triggers-and-dependencies) rather than treating every named stage as mandatory. Keep Script/content planning; integrate Retention Audit into creation. Match storyboard detail to complexity, sample scope to risk and retrospective depth to value. Full production and full preview remain required. Independent tasks may proceed in parallel; an unmet condition blocks only dependent work, without waiving applicable quality or authorization gates.

The Director conducts the [Retention Audit](08-quality-gates.md#retention-audit) on the exact script version. The Creator confirms the reviewed narration version and any subjective trade-offs. The Producer checks the record and status before narration script lock or recording. Without narration, retain the relevant audience/content checks without creating a recording gate.

Only when music is needed, the Director selects its direction and candidates; finish before recording if the selected music constrains narration. Only for precise music synchronization, after the applicable inputs/timebase are locked, the Director listens to the selected audio and confirms the downbeats, phrasing, and rhythm in the Beat Map. The Producer supplies file hashes, signal measurements, timeline mappings, and playback evidence. Use the [audio plan](../templates/AUDIO_PLAN.md).

## 5. Director-to-Producer handoff

Keep the handoff compact and file-based. Follow the [handoff integrity checks](15-handoff-integrity.md) where applicable. Include only:

- Objective and intended audience effect.
- Confirmed content, facts, and script version.
- Approved visual style and art direction.
- Storyboard and motion intent for the relevant shots.
- Reference links and asset/license constraints.
- Technical requirements or known limitations.
- Expected output paths and acceptance checks.
- Open questions and decisions that still require the creator.

The Producer returns output references, implementation status, technical QA evidence, known limitations, and any proposed deviation. Do not transfer full internal reasoning or unrelated logs.

## 6. Stop and escalation rules

- If creative direction is missing, contradictory, or not approved, the Producer must not invent the final aesthetic solution. Ask the Director or creator for the missing decision.
- If implementation constraints require a creative compromise, report the constraint and offer options; do not silently change the design.
- Technical QA does not equal aesthetic approval. The Director reviews creative quality; the creator retains final approval.
- Approval of a brief, storyboard, or sample applies only to the stated version and scope. It does not authorize a full render, upload, or publication.
- When only one agent is available, preserve the distinction between roles and explicitly flag decisions that need Director or creator review.

This document defines role boundaries and handoffs. It does not replace the production stage gates, the selected content-type format, the cost/permission policy, or the creator's final authority.

<a id="全局审片责任补充"></a>
## Additional whole-project review responsibilities

The Producer maintains versions, approved scope and blockers across workstreams. The Director verifies creative state and records scope and intent when interpreting feedback. Complete whole-video creative review under the [continuous review gates](17-continuous-review-and-delivery.md).
