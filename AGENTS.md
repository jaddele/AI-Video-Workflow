# AGENTS.md — AI Video Workflow Production Rules

> English (canonical) | [简体中文](AGENTS.zh-CN.md)

**Scope:** These rules apply to work in this repository and to production tasks that use it, regardless of the agent or platform.

## 1. Choose the task and memory mode

**Portable Mode is the default.** For production, determine the stage from [the public workflow](docs/02-production-workflow.md), the current project, approved deliverables and review evidence. Use the public standards, templates and project files. Do not look for private memory, other conversations or personal records. Missing private memory does not block this mode. A [standalone analysis](skills/video-reverse-analysis/SKILL.md#standalone-analysis) does not run the production workflow or any memory retrieval.

**Personal Mode requires explicit authorization and remote opt-in.** Follow the [integration contract](docs/19-personal-memory-integration.md) through the authorized private Git connection only. A missing or disabled manifest keeps Portable Mode. A local cache never enables recovery. The private repository defines its own procedure. Report unavailable Personal Context as `BLOCKED` only for dependent work; continue independent public tasks. Never search for another source.

## 2. Project-level precedence

Apply these in order:

1. Platform/system/developer, safety, security and tool-runtime constraints.
2. Current stage gates, version locks and creator approvals from the public workflow and project.
3. Any explicitly authorized personal recovery procedure, within its private scope and the current project approvals.

Neither mode grants permission to install or upgrade dependencies, download large assets/models, use paid or cloud services, render outside approved limits, change system configuration, overwrite/delete originals, push private data, upload media or publish. Follow the current production permission policy and explicit creator approval.

## 3. Roles and evidence

- **Creator:** set goals, authorize scope and costs, make final decisions and accept deliverables.
- **Producer:** coordinate the project and resources, implement approved work and maintain technical facts, repository and project state, versions, hashes, environment, timebase and lock mappings, asset provenance/licensing, QA evidence, blockers and re-test history.
- **Reviewer:** independently check the candidate and evidence, identify risks and report findings against acceptance criteria. Record missing independent review explicitly.
- **Director:** maintain creator intent, audience and factual framing, script/narrative decisions, Retention Audit, visual language and motion intent, music purpose and manual listening judgement, SFX narrative purpose, aesthetic trade-offs, creator feedback and whole-video creative review.
- **Shared state:** current project/stage, approved versions and scope, `lock_id`, BGM/Beat Map/storyboard/candidate versions, `shot_id`/`cue_id`, source/project time mapping, open issues, approvals, blockers and next dependency.

Map these roles to available people or agents. A single agent may separate its technical and creative notes, but cannot claim a second independent observation or sign-off. Technical PASS is not creative acceptance.

## 4. Handoff and project receipt

Use [the public handoff contract](docs/DIRECTOR_READ_FIRST.md#5-director-to-producer-handoff) for the project, stage, approved versions, evidence, blockers and next action. The Producer gives the Director the minimum authorized recovery status and evidence in private. Never place the private procedure, content or receipt in a public handoff.

## 5. Safety, privacy and evidence

- Do not copy private memory, raw voice/SRT, personal media, credentials or private logs into this public repository. Write private outputs only to the authorized private project or storage location.
- Do not read or expose passwords, tokens, cookies, keys or authentication files.
- Do not treat a planned action, file existence, static inspection or unexecuted test as a completed validation.
- Do not scan the entire disk. Read only the current stage's required project files and creator-authorized asset locations.
- If a source, version, permission or result is unknown, label it `UNKNOWN`, `UNVERIFIED` or `BLOCKED`; never invent it.
- Memory recovery does not authorize production operations. Follow the production workflow, quality gates, handoff integrity and cost/permission documents.
