<a id="视频逆向分析标准报告"></a>
# Video reverse analysis | Standard report

> English (canonical) | [简体中文](zh-CN/report-format.md)

Copy this structure into one `reverse-analysis.md` per source version. Attach long tables, full intelligible transcripts, keyframes and measurement reports using relative links; maintain conclusions here. Permissions govern storage/sharing; original videos, full transcripts, private prompts, personal information and unauthorized assets stay outside the public repository. Retain headings for unexecuted sections, stating reason and impact.

**Timeline:** always display source-relative time. Retain original PTS, timebase, track, source zero and conversion; separately map proxies to source. Convert PTS using the same track's timebase, then map to shared source zero, retaining track start offsets. Primary shots use half-open `[start, end)`; soft transitions, picture-in-picture and within-shot events are separate. For variable frame rate, use actual presentation time rather than deriving frame numbers from average frame rate. Millisecond display does not imply millisecond precision; state sampling resolution, boundary ranges or error.

**Evidence types:** `actual observation` / `tool extraction` / `objective measurement` / `technical inference` / `creative interpretation` / `UNKNOWN`. Each key conclusion cites an evidence ID traceable through source version → timecode/track → frame/attachment → extraction/measurement method → human verification status. Missing evidence means `UNKNOWN` with reason/impact; permission/prerequisite-blocked operations are `BLOCKED`.

<a id="1-任务和素材完整性"></a>
## 1. Task and source integrity

- Question, target context, mode (`QUICK` / `TARGETED` / `FULL`), executed/unexecuted steps and reasons:
- Source, version, bytes, SHA-256, allowed operations/authorization source, cost cap, report/derivative destinations:
- Container/tracks, codec, duration, display dimensions/rotation, color, frame-rate mode, PTS/timebase, source zero and proxy mapping:
- Tools/versions, actual decoded coverage/anomalies, evidence IDs:

<a id="2-实际观看覆盖"></a>
## 2. Actual viewing coverage

`WATCHED_FULL` means complete continuous normal-speed viewing of that version; `WATCHED_PARTIAL` means an actually watched continuous portion; `FRAME_SAMPLED` means sampled frames only; `TRANSCRIPT_ONLY` means transcript/text only; absent confirmed records use `UNKNOWN`. Record actual observers separately. Decoding, stills or one party's viewing cannot fill the other's coverage. With one analyst, mark the other party `UNKNOWN` and state that independent observation is absent.

| Role | Source version | Coverage status | Interval / speed / medium | Actually audible tracks / interruptions | Independent first-pass record and evidence IDs |
|---|---|---|---|---|---|
| Director | | | | | |
| Producer | | | | | |

<a id="3-视频整体结构"></a>
## 3. Overall video structure

Summarize content, audience question and structure; record each section as “source-relative interval | claim, example, reversal or conclusion | evidence ID.” Without full viewing, state coverage limits.

<a id="4-完整可辨识口播及时间码"></a>
## 4. Complete intelligible narration and timecodes

| Source-relative interval / track | Speaker if identifiable | Actual narration | Subtitle-track / burned-in differences, inaudibility or overlap | Name, number, negation verification and evidence IDs |
|---|---|---|---|---|
| | | | | |

<a id="5-屏幕文字和提示词清单"></a>
## 5. Screen text and prompt inventory

| Text ID | Category | Source-relative interval / frame / region | Visible text or unverified extraction / reconstruction | Raw OCR | Human verbatim correction and truncation / occlusion | `text_class` | `provenance` | `verification_status` | `execution_status` | Evidence ID, including execution evidence if any |
|---|---|---|---|---|---|---|---|---|---|---|
| | Screen text / caption / prompt | | | | | | | | | |

| `text_class` | Definition |
|---|---|
| `VERBATIM` | Human-checked and verbatim against a readable source; retain original language, punctuation, line breaks and visible boundaries. |
| `OCR_EXTRACTED` | Raw OCR not yet checked character by character by a human; retain tool version, frame, region and available confidence information. |
| `INFERRED` | Analyst reconstruction from effect/context; belongs only in §11's reconstruction subtable, never as the author's original text. |
| `UNKNOWN` | Insufficient, conflicting, unreadable or inaccessible evidence; state why. |

- `provenance`: `SCREEN_VISIBLE` / `OCR_TOOL` / `CREATOR_SUPPLIED` / `SOURCE_PROJECT_FILE` / `ANALYST_RECONSTRUCTION`. Associate each source with evidence when multiple exist; no confirmed source means `UNKNOWN`.
- `verification_status`: `HUMAN_VERIFIED` / `UNVERIFIED` / `CONFLICTING`.
- `execution_status`: `EXECUTION_VERIFIED` / `VISIBLE_ONLY` / `UNKNOWN`. Visibility does not prove execution; OCR is not human confirmation; inference is not original text. Verified text proving only screen visibility is `VISIBLE_ONLY`; unverified OCR/inference without execution evidence is `UNKNOWN`. Use `EXECUTION_VERIFIED` only when verified source projects, execution logs or author confirmation connect exact text to actual execution, citing that evidence.
- Keep raw OCR and human revisions in separate columns without overwriting originals. Mark gaps in cropped/occluded text; do not complete them.

<a id="6-完整镜头时间轴"></a>
## 6. Complete shot timeline

| `shot_id` | Source-relative `[start, end)` / boundary tolerance | Keyframes | Cut candidates and human judgement | Focus / audiovisual points | Evidence ID |
|---|---|---|---|---|---|
| | | | | | |

List coverage gaps, soft-transition overlaps and within-shot events. Tool-detected changes are candidates; humans distinguish cuts, dissolves, occlusion, flashes, picture-in-picture and within-shot changes.

<a id="7-视觉设计分析"></a>
## 7. Visual design analysis

Record composition, depth of field, spatial layers, focus, color/light, material, typography and reading holds by shot/interval. Separate “observation | role in understanding | evidence type and ID.”

<a id="8-动画运镜与转场"></a>
## 8. Animation, camera motion and transitions

For layers/transition intervals, fill “initial state | entry / movement / settling / hold / exit | direction, relative displacement, duration, occlusion, parallax | timecodes and evidence IDs.” Link indistinguishable implementations to §11.

<a id="9-音频结构和声画关系"></a>
## 9. Audio structure and audiovisual relationships

| Source-relative interval / track | Voice / BGM / SFX / silence / downbeat or phrase | Visual event / lead or lag | Separate-track or mix assessment, method / error | Evidence ID |
|---|---|---|---|---|
| | | | | |

<a id="10-叙事注意力和信息兑现"></a>
## 10. Narrative, attention and information payoff

List per section “promise or question | explanation/evidence | payoff or unfulfilled promise | guidance, reading load and competing focus | evidence type and ID.” Without audience data, attention/retention remain interpretation or hypotheses to validate.

<a id="11-技术路线与备选实现"></a>
## 11. Technical routes and alternative implementations

| Effect and basis | Minimum viable route | Alternative / counterevidence | Evidence needed to distinguish | Unknown model, parameters or stack | Evidence ID |
|---|---|---|---|---|---|
| | | | | | |

**List reconstructed prompts separately:**

| Text ID | Reconstruction / choices | `text_class` | `provenance` | `verification_status` | `execution_status` | Support, counterevidence and evidence IDs |
|---|---|---|---|---|---|---|
| | | `INFERRED` | `ANALYST_RECONSTRUCTION` | `UNVERIFIED` | `UNKNOWN` | |

<a id="12-原理提炼迁移和失效条件"></a>
## 12. Principles, transfer and failure conditions

| Problem | Observable phenomenon | Principle explanation | Implementation evidence ID | Applicability | Counterexample / failure condition | Target adaptation | Principle / code / asset and permissions |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

<a id="13-最低成本验证及实测结果"></a>
## 13. Minimum-cost validation and measurements

| Target / control | Pass/fail criteria / tolerance | Medium and cost cap | Version, inputs and operations | Execution state | Measurements, differences, cost and evidence IDs |
|---|---|---|---|---|---|
| | | | | Plan / executed / BLOCKED | |

<a id="14-unknown反例分歧和限制"></a>
## 14. UNKNOWN, counterexamples, disagreements and limits

| Conclusion / scope | Unknown, counterexample, disagreement or limit | Supporting / contrary evidence ID | Review result, impact and next step |
|---|---|---|---|
| | | | |

<a id="15-证据索引和双方签署"></a>
## 15. Evidence index and both parties' signatures

- Reviewer independent verification scope, risks and conclusion (if absent: not performed):

| Evidence ID | Conclusion ID / evidence type | Source version | Source-relative time / track | Original PTS, timebase, zero and conversion | Frame / attachment | Extraction / measurement method, tool version and error | Human verification status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- Producer technical signature (date, report version, verification scope, open items):
- Director creative signature (date, report version, interpretation/transfer conclusion, open items):
- Creator adoption/publication decision if applicable:

Without actual independent cross-review or a second signature, state not performed; another note by the same analyst cannot substitute for a second signature. Retain this section; missing items do not count as passing.

<a id="合成填写示例虚构未运行"></a>
### Synthetic filled example (fictional, not executed)

Assume `SYNTH-01` shows a card reading “蓝色方块” (“blue square”). The quoted Chinese source and OCR error below are intentionally verbatim synthetic evidence. The reconstruction means “a blue square centered, slowly entering the frame”; the OCR line intentionally contains a wrong final character. This table demonstrates recording rules, not actual viewing, OCR or execution. `E-S01` hypothetically refers to a region at `v:0`, PTS `50`, timebase `1/25`, source zero `0`, relative time `2 s`; `E-S02` hypothetically links raw OCR of the same frame. Neither is evidence collected from real media.

| Example | Text | `text_class` | `provenance` | `verification_status` | `execution_status` | Evidence ID |
|---|---|---|---|---|---|---|
| Assumed human-verified frame | 蓝色方块 | `VERBATIM` | `SCREEN_VISIBLE` | `HUMAN_VERIFIED` | `VISIBLE_ONLY` | `E-S01` |
| Assumed OCR error, original retained | 蓝色方决 | `OCR_EXTRACTED` | `OCR_TOOL` | `UNVERIFIED` | `UNKNOWN` | `E-S02` |
| Analyst's separate reproduction description | 蓝色方块居中，缓慢入画 | `INFERRED` | `ANALYST_RECONSTRUCTION` | `UNVERIFIED` | `UNKNOWN` | `E-S01`, supports only the visible square |
| Actual execution input unavailable | UNKNOWN | `UNKNOWN` | `UNKNOWN` | `UNVERIFIED` | `UNKNOWN` | — |
