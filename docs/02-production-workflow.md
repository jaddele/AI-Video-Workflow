<a id="02生产流程与阶段门"></a>
# 02 | Production workflow and stage gates

> English (canonical) | [简体中文](zh-CN/02-production-workflow.md)

For applicable work, deliver inspectable files before asking the Creator to confirm the specific version; reuse existing records instead of opening every stage. Multiple deliverables may be confirmed in one response if each stage and version is identified separately.

Follow the root [AGENTS.md](../AGENTS.md). Portable Mode is the default: determine the stage from public standards and current project files; do not look for private memory. Only when the Creator authorizes a private remote for a personal task dependent on private memory and that repository's manifest explicitly enables it may [Personal Mode](19-personal-memory-integration.md) delegate recovery to the private repository. Recovery failure blocks only work dependent on that memory. It does not replace or relax the stage confirmations, locks or operation authorizations in this document.

Roles follow [Director Read First](DIRECTOR_READ_FIRST.md). Use [production preflight](16-production-preflight.md) to check the current stage's inputs, permissions and required evidence. The Reviewer independently checks the agreed scope and records risks and acceptance conclusions; record honestly when review has not occurred. The Creator retains final decision authority.

## Task triggers and dependencies

The source decision calls this workflow “13 stages”, while its list contains more named items. Preserve that historical wording and the existing stage labels below; this table does not redefine or renumber them. Select work from the Brief and actual dependencies, not from a requirement to complete every row. State omitted work and its reason briefly in the existing project record; no separate skipped-stage report or extra approval is required.

| Work | Trigger and dependency |
|---|---|
| Brief | Always required; establish audience, objective, delivery, limits and applicable work. |
| Research | Trigger for facts, disputed claims or sources that need investigation; its unresolved findings block only dependent claims/work. Factual accuracy remains required. |
| Script | Retain the content/script step. Narration requires a versioned recording script; otherwise use a concise content/text outline at the needed detail. |
| Retention Audit | Built into content creation and revision; check audience understanding, promise and payoff without a separate review round or extra agent by default. Narration lock still requires the same-version review and closure below. |
| Art Direction | Always establish visual direction. Prefer the most recent visual system explicitly accepted by the Creator, citing its version; inherit principles rather than mechanically copying shots. Changes need the applicable approval. |
| Music preselection | Only when music is needed. Select rights and direction before dependent work; finish before recording when the selected music constrains narration. No BGM means no music-preselection dependency. |
| Voice | Only when narration is used; recording depends on the approved script and applicable recording gates. No narration means no manufactured voice WAV/SRT or voice lock. |
| Beat Map | Only when music participates in precise rhythm or synchronization; depends on the selected music version and the timebase/locked inputs actually used. Its confirmation blocks only motion/events tied to that map. |
| Storyboard | Required at detail proportional to complexity: a simple shot sequence may suffice; complex motion needs states, focus, transitions and timing. Depend on locked narration/Beat Map only when those tasks are active. |
| Tool Routing | Combine with existing project planning; reuse the verified stack. Replan only changed capabilities, dependencies, costs or limits. |
| Assets & Audio | Trigger only for required assets, sound or processing, after the relevant direction and rights are known. |
| Sample | Trigger for uncertain technology/visual language, integration risk or costly rework; choose a representative scope. Known low-risk work may go directly to full production within its approved scope. |
| Full Production | Always required for the agreed full duration; depends on approved direction and the inputs actually used, plus a sample only when triggered. |
| Full Preview | Always required; review the whole duration, continuity, facts, visuals, text and any audible content. A sample never replaces it. |
| Render | Only for the final delivery specification; depends on accepted full preview, applicable technical checks and rendering authorization. |
| Final Release | Trigger when actually preparing publication; check the release candidate and obtain separate publication authorization. |
| Retrospective | A short default review in the existing record: outcome, important problem, reusable lesson and unknowns. Deeper time/cost/ROI analysis triggers only for a concrete decision and adequate evidence; do not require Creator timing. |

Independent work may proceed in parallel: research, approved visual references, rights checks and existing-tool preparation may overlap when they do not depend on an unresolved decision. Narration timing waits for its locked recording; music-synchronized events wait for the relevant confirmed Beat Map. A failure blocks only its dependent tasks. Do not concurrently edit the same file or locked input.

Skipping work does not waive factual correctness, rights, readability, applicable technical validation, whole-video review or Creator authority. Audio/device listening applies to audible content; silence does not require invented listening evidence. Narration always needs its approved version and timebase; it does not by itself require SRT. Existing Timeline Lock, hashes, manifests, subtitle normalization and deep-consumer checks apply when the selected path needs them. Choosing the formal production loader still requires every approval/input check in the consumer contract below; optional workflow tasks never weaken that API.

The following delivery details apply only to triggered work.

| Stage | Work | Primary owner | Deliverables | Required when requesting confirmation |
|---|---|---|---|---|
| 0 Brief | Topic, audience, platform, duration, goals | Director + Creator | `brief.md` | Direction, aspect ratio, target outputs and budget are clear |
| 1 Research | Fact-checking, sources, disputed points | Director | Fact-check table in `script.md`; separate `research.md` for complex topics | Core facts have sources; disputed and unverified items are labeled |
| 2 Script | Narration structure, hook, pacing, interaction points | Director + Creator | `script.md` | The intended recording script has a version and includes built-in audience review |
| 2A Retention Audit | Review the script from the target audience's perspective within creation | Director reviews; Creator confirms | Review record in `script.md` | Only same-version PASS, Creator confirmation and closure of required fixes allow narration lock and recording |
| 3 Art Direction | Style, composition, color, materials, shot language | Director + Creator | `style-guide.md` | Style, readability at the target aspect ratio and shot requirements are clear |
| 3A Music preselection | Confirm music style, candidates, emotional structure and authorization scope | Director + Creator | Pre-recording selection in `audio-plan.md` | Complete before recording when selected music constrains narration |
| 4 Voice | Narration version/timebase; export and correct SRT when needed by subtitles or the selected handoff | Creator + Producer | `voice/`, `voice/timeline-lock.md` | Audio, timebase, SRT and lock record agree |
| 4A Formal Beat Map | After WAV/SRT Timeline Lock, analyze selected music and manually listen for downbeats and phrases | Producer verifies and measures; Director listens and confirms | Beat Map and event table in `audio-plan.md` | Pause only motion tied to the triggered Beat Map until confirmation; authorized rough storyboards and preparation not tied to timecodes may continue |
| 5 Storyboard | Build storyboard at the needed detail, using locked audio and Beat Map only when active | Director designs; Producer maps timecodes and checks feasibility | `storyboard.md`; production handoff follows the [shots.json consumer contract](#shotsjson-downstream-consumer-contract) | Cover the locked duration; important visual nodes include state changes, audience focus, reading holds, transitions and beats or silence |
| 6 Tool Routing | Choose the minimum viable tools and scope | Producer proposes; Director reviews | `tool-plan.md`, `dependency-manifest.csv` | Engines, dependencies, fees, preview limits and alternatives are clear; applicable approvals are recorded |
| 7 Assets & Audio | Prepare illustrations, charts, screen recordings, live action, BGM, SFX and fonts; develop sound against locked voice | Director sets direction; Producer processes; Creator listens | `assets/`, `asset-manifest.csv`, `audio-plan.md` | Traceable provenance and licenses; reviewable music structure, SFX events and stems plan |
| 8A Sample | Implement and review a representative segment | Producer implements; Director reviews; Creator confirms | `engine/`, `output/sample-vNN.mp4`, `review.md` | When a sample is triggered, pass its gate before dependent full-video expansion |
| 8B Full production | Expand scenes, animation, shots and audiovisual synchronization | Producer | `engine/`, full-length preview candidate | Entire duration is reviewable; hand over to stage 9 |
| 9 Full preview | Check narrative, key visuals, subtitles and audiovisual presentation | Director and Creator review; Producer supplies technical evidence | `output/preview-vNN.mp4`, `review.md` | Applicable Mobile Audio Review complete, required fixes closed and final-render authorization recorded |
| 10 Render | Render, transcode and mix at final specifications | Producer | `output/master-vNN.mp4` | Master passes technical checks and may enter post-production |
| 11 Final release version | Post-production in tools such as 剪映, subtitles, cover and final checks | Creator + Director + Producer | `output/release-vNN.mp4`, matching SRT if needed, cover, `review.md` | If final-candidate audio changes, recheck affected listening items. Confirm publication separately |
| 12 Retrospective | Default to a short outcome/problem/lesson review; analyze time and cost only when useful and evidenced | Director + Producer | [Retrospective](../templates/RETROSPECTIVE.md), [private episode cost ledger](05-cost-and-permission.md#episode-production-cost-ledger) | Archive applicable review/authorization; cite an existing ledger only when relevant |

At closeout, verify agreed storage locations under [knowledge persistence](17-continuous-review-and-delivery.md#knowledge-persistence); public production does not require a private remote.

<a id="shotsjson-下游消费契约"></a>
## shots.json downstream consumer contract

For evidence collection after real project integration, full-length output acceptance and evidence levels, see [real project consumer integration and production evidence acceptance](22-real-consumer-acceptance.md). This section defines the data contract; that guide supplements actual consumption and deliverable evidence boundaries.

A project without narration/audio may use a lightweight storyboard with its declared project duration and timebase; it need not manufacture WAV/SRT or invoke the formal loader. If the formal loader is selected, all existing requirements below remain mandatory.

When the project chooses the existing audio-backed shots.json production handoff, use [`storyboard.py`](../timeline-engine/storyboard.py) to compile the main `storyboard.md` table and a complete v2 candidate spanning sample frame 0 through the end of the audio into derived `shots.json`. Supply the same-version storyboard, candidate directory, project-confirmed `lock_id` and frame rate. Production export must use `--require-approval` together with `--approval` (the project's formally approved Timeline Lock JSON), `--audio` (locked source PCM WAV) and `--srt` (locked working SRT). See [Timeline Engine](../timeline-engine/README.md#validate-existing-shotsjson) for arguments and revalidation commands.

**Top-level fields**

| Field | Downstream use |
|---|---|
| `schemaVersion` | Select reading rules. The current compiler emits v2; historical files may be v1. |
| `lock_id`, `source_hashes` | `lock_id` associates the storyboard and candidate with the timeline lock; production validation also checks the approval record. Candidate `source_hashes` contains `audioSha256` for the source WAV and `srtSha256` for the working SRT. |
| `sample_rate`, `sample_count` | Candidate sample frames per second and samples per channel. `sample_count` is not multiplied by the channel count; exact seconds are `sample_count / sample_rate`. |
| `fps`, `duration_ms`, `total_frames` | `fps` uses positive integer `numerator` and `denominator` for a rational frame rate, representing `30000/1001` exactly. Millisecond coverage is `ceil(sample_count * 1000 / sample_rate)`; displayed frames for the full video are `ceil(sample_count * fps / sample_rate)`. |
| `shots` | Shots in main-table time order, used to locate frames and associate subtitles and production notes. |
| `cue_id_namespace`, `candidate_manifest_sha256`, `approval_sha256` | All three are required in v2. `cue_id_namespace` is fixed to `sourceCueId`; the two digests cover the file bytes of candidate `artifacts/manifest.json` and approval JSON respectively. Without approval inputs, `approval_sha256` is `null`. |

**Shot boundaries and Cues**

- `shot_id`, `start_ms`, `end_ms` and `cue_ids` come from the main table. Shot IDs are unique within the table. Millisecond ranges are half-open `[start_ms, end_ms)`, covering `[0, duration_ms)` seamlessly in table order without overlap.
- The compiler derives `start_frame` and `end_frame`. Each millisecond boundary `t` projects to `min(total_frames, ceil(t * fps / 1000))`; every shot has at least one frame. These half-open ranges continuously cover `[0, total_frames)`. Production uses compiled frame boundaries and `total_frames` directly.
- Resolve `cue_ids` against `cues[].sourceCueId` in candidate `artifacts/timeline.json`. Working SRT sequence numbers are left-padded to at least four digits and prefixed with `C`; sequence 11 becomes `C0011`. The candidate's local `cueId` uses a different namespace. Using `sourceStartMs` and `sourceEndMs`, the compiler selects every source Cue with a positive-length intersection with the shot, clipping the shot's right edge to the exact audio duration. The list follows source time order; a Cue may span shots. With no intersection, put `—` in the main table; export produces an empty array. Subtitle display intervals use the corresponding candidate Cue's local `startMs` and `endMs`.

**Reading, validation and integration**

1. The [shots.json Schema](../resources/shots.schema.json) validates fields, types and version structure and supports v1 and v2. v1 lacks the three v2 binding fields. Without approval inputs, the CLI projects the current recompiled result to v1 before comparison; a legacy file must match exactly, including Cue order, to pass read-only `--check-output` validation. Production consumption requires v2 with an approval digest.
2. In a downstream Python adapter, call `load_production_shots(path, board, candidate, lock_id, fps, approval=approval, audio=audio, srt=srt)`. Add the repository's `timeline-engine/` to the module search path and import the function from `storyboard`. Select arguments from the project-confirmed handoff record; use `Path` for files/directories and exact `Fraction` for frame rate, such as `Fraction("30000/1001")`. `path` is the export to consume; `board`, `candidate`, `approval`, `audio` and `srt` identify that handoff's storyboard, complete candidate, approval JSON, source WAV and working SRT.
3. The loader requires v2 and a non-null approval digest, recompiles against those authoritative inputs, and strictly compares the entire parsed JSON, including fields, values, types and array order. Cross-file checks include candidate manifest and file digests, lock ID, source WAV/SRT digests, sampling specifications, exact duration, frame rate, candidate/source PCM equality, working SRT Cue mapping and candidate derived artifacts. The project's approval process establishes the approver's identity and authority.
4. On missing inputs, read failures or validation errors, stop production dependent on that handoff and investigate the difference; re-export or revalidate after confirming authoritative inputs. On success, consume the function's returned data directly instead of rereading unvalidated `shots.json`. Use validated versions of the associated candidate and media, and revalidate when files change.
5. The adapter sets the project timebase from returned `fps` and `total_frames`, places shots in `shots` order at `start_frame`, and uses `end_frame - start_frame` as duration. Use `shot_id` to retrieve storyboard descriptions, assets, screen text and SFX arrangements; associate subtitles by source Cue ID. A downstream project may adapt Remotion, HyperFrames or GSAP. This repository supplies storyboard compilation and loading validation, but has no built-in renderer or official production consumer. Actual integration requires project acceptance.

The [synthetic example](../examples/synthetic-timeline/README.md#v2-candidate-and-storyboard) generates and revalidates a v2 candidate and storyboard export from three seconds of 440 Hz test tone and two subtitles. At 30 fps, its two shots cover `[0, 38)` and `[38, 90)`. Its `approval_sha256` is `null`; validation covers only the synthetic candidate, shot export and read-only revalidation. Production approval and actual rendering require project evidence.

<a id="交接完整性门跨-agent目录或设备传递时适用"></a>
## Handoff integrity gate (across agents, directories or devices)

When a handoff includes multiple files, an archive, locked audio/subtitles or a project that can resume production, follow [handoff package integrity and locked-source verification](15-handoff-integrity.md). Generate HANDOFF_MANIFEST.csv before handoff. The receiver may mark HANDOFF VERIFIED only after checking ZIP structure, required files, file sizes, SHA-256 and `lock_id` in a new directory. A missing required file, hash mismatch or inconsistent locked source means HANDOFF BLOCKED; stop subsequent production dependent on the package. For a simple single-file handoff, state its version and hash in the handoff note; do not add a ZIP merely for formality.

Optional Creator narration style calibration and private profiles follow [Creator voice profiles](13-creator-voice-profile.md) and the [profile template](../templates/CREATOR_VOICE_PROFILE.md). Never commit original samples or completed profiles to the public repository.

Music candidate analysis, BGM scheduling, SFX event tables, mixing and license records follow [audio direction and sound design](14-audio-direction-and-sound-design.md) and the [audio plan template](../templates/AUDIO_PLAN.md).

See [repository and episode directories](07-repository-structure.md) for filenames and template mapping; [human voice and timeline](10-voice-and-timeline.md) for audio/SRT versions, timecodes and revision rules; and [audience interaction and suspense](12-audience-interaction-design.md) for script information gaps, suspense, mental participation and ending hooks.

<a id="三个审片确认点"></a>
## Three review confirmation points

| Confirmation point | Evidence | What may proceed after passing |
|---|---|---|
| Sample | When risk triggers a sample, use a representative 5–10 second segment against the active project timebase and locked narration if present. Record source time range, aspect ratio, preview specifications and candidate version. The Creator confirms shot language, visual style, subtitle readability and key narration landing points. | Expand the full video under the confirmed tool plan and produce a full preview. |
| Full preview | A low-cost full-length candidate. Review facts, narrative continuity, audiovisual presentation and subtitles throughout, important visuals and open issues. For audible content, record actual phone listening under [Mobile Audio Review](08-quality-gates.md#mobile-audio-review). | Start master rendering only when existing authorization covers final specifications, duration and cost. |
| Final release version | Recheck encoding, frame rate, dimensions, audiovisual presentation, subtitles, cover and asset rights in the master or actual release file exported from 剪映. Provide version relationships between sources and deliverables. | Archive the accepted release version. For upload or publication, separately confirm platform, scope and operation. |

For each review, record stage, candidate file, lock ID, Reviewer and independent verification scope, evidence, required fixes, revalidation results and Creator conclusion in `review.md`. Use “Pass / Revise and review again / Pause” as conclusions. Submit for acceptance only after all required fixes are closed. Changes create a new candidate version and require rechecking affected items and related upstream/downstream work; the current delivery candidate needs a new confirmation record. See [quality gates](08-quality-gates.md) for acceptance items and [cost and permission](05-cost-and-permission.md) for tool and cost authorization.

<a id="关键规则"></a>
## Key rules

- **Build Retention Audit into script creation; complete applicable narration gates before recording.** Preselect music before recording only when it constrains narration. Use locked WAV/SRT for active narration and a confirmed Beat Map only for precise music-linked motion. A short video may submit one low-cost preview as both sample and full preview, but both sets of acceptance items still need separate confirmation.
- **Check audience interaction at the script stage.** By default, look for a prediction, judgement, choice or specific comment question naturally connected to the knowledge content, and design its reveal/feedback. Omit it when unsuitable; do not add interaction for its own sake. Newly added standards do not automatically reopen a completed, confirmed script.
- **Reuse the local environment first.** Check composition, shots, rhythm and performance in a low-cost preview. Propose new tools in `tool-plan.md` with purpose, alternatives, cost, license and rollback method.

<a id="连续镜头审查补充"></a>
## Additional continuous-shot review

When a sample is triggered, before dependent full-video expansion the Director reviews representative consecutive shots and records transition intent and repetition. After full production, review continuously at 1× and record timecodes. Follow [continuous review and delivery checks](17-continuous-review-and-delivery.md).

<a id="全局项目状态"></a>
## Global project state

The Producer coordinates resources and maintains the project state table; the Director checks creative decisions and approved scope. Record current versions, owners, approval scope, blockers and next steps for content, visuals, audio, technology and delivery. At each handoff, check all workstreams and dependencies so a local task does not crowd out others. See [continuous review rules](17-continuous-review-and-delivery.md) for the specific gates.
