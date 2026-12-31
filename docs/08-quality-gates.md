<a id="08质量验收标准"></a>
# 08 | Quality acceptance standards

> English (canonical) | [简体中文](zh-CN/08-quality-gates.md)

<a id="阶段通过条件"></a>
## Stage acceptance conditions

Apply the [task triggers](02-production-workflow.md#task-triggers-and-dependencies) to every check below. A sample is required only for identified risk; full production and full preview remain required. Check narration, subtitles, music, Beat Map, SFX and release only when used. Briefly record inapplicability in the existing review; never invent inputs or report an unrun check as PASS. Factual accuracy, rights, readability, visual continuity and applicable technical/Creator acceptance remain required.

| Stage | Required checks | Evidence to record |
|---|---|---|
| Sample | Representative shots follow the style guide; rhythm, narration landing points, subtitles and technical labels are readable. Confirm shots, fonts and effects are reproducible with the low-cost local route. | Candidate file/version, lock ID, source time range, preview specifications, key-node frames or timecodes, Creator conclusion. |
| Full preview | Cover the entire duration. Check facts, shot continuity, complete subtitles and audio tracks, black-screen and pause markers. Sample key frames for unintended stills, flicker, occlusion and audiovisual landing points. | Full candidate version, script/storyboard versions, key issues and revalidation records, Creator confirmation. |
| Final release version | Check complete playback and decoding, aspect ratio, duration, frame rate, encoding, mixing and audiovisual sync in the actual file to publish. Recheck subtitles, cover, attribution and publication permissions. If 剪映 or other post-production changes timecodes, check actual exported subtitles and landing points. | Release candidate, source master and post-production versions, output specifications/media checks, phone review, asset/dependency manifests, final Creator confirmation. |

Reuse the review template by candidate in `review.md`. Each required fix needs its location, revised version, revalidation candidate and result. New issues or failed revalidation of required fixes yield “Revise and review again” or “Pause.” Record why a check is not applicable. These stages correspond to the [production workflow](02-production-workflow.md).

## Retention Audit

Build Retention Audit into content creation/revision; do not require a separate round or extra agent by default. For narration, before lock and recording the Director reviews the intended recording version and records date, original-sentence/paragraph evidence, changes and rechecks in the [script template](../templates/SCRIPT.md#retention-audit). The Creator confirms the same version and subjective trade-offs. Without narration, apply the content checks to the outline/screen text without a recording gate.

- The opening gives a reason to keep watching. Supply necessary context promptly when the hook depends on background.
- The middle contains identifiable new discoveries. Explain abstract knowledge with concrete examples, comparisons, actions or observable results.
- Check what the audience knows and expects before and after each important node, and how understanding changes. Flag passages where continuous explanation may lose viewers.
- Section transitions establish expectations that can be fulfilled. Suspense has clues and payoff. The ending delivers this episode's value and extends it when appropriate.
- Check the facts, numbers, applicability boundaries and safety information supporting the narrative.

For narration lock, proceed only with same-version `PASS`, Creator confirmation and all required fixes closed. For missing records, version mismatch, `REVISE`, pending confirmation or open required fixes, the Producer stops narration lock and recording preparation. Creator-approved subjective trade-offs may be recorded; factual and safety issues must be fixed and rechecked before proceeding. Verify recording/SRT Timeline Lock separately after recording under [human voice and timeline](10-voice-and-timeline.md).

## Music & Beat Map

When music is used, select its direction, candidates, emotional structure and rights in the [audio plan](../templates/AUDIO_PLAN.md); complete this before recording only when that music constrains narration. A formal Beat Map is needed only for precise music-linked rhythm/synchronization, after the selected music and applicable inputs/timebase are locked. The Producer supplies measurements or verifiable timecoded evidence; the Director listens to the same version and confirms downbeats, phrases and rhythm. Until confirmation, pause only motion dependent on that map; independent authorized work continues. Without BGM or precise synchronization, no Beat Map is required. Changes to music, mapping or applicable `lock_id` invalidate only affected evidence/events.

## Visual Rhythm Map

At detail proportional to complexity, in the [storyboard](../templates/STORYBOARD.md#visual-rhythm-map), the Director records important shots/ranges, initial/end states, audience focus, text/reading holds, beats/silence, transition intent and scope. The Producer implements this and supplies candidate timecode/frame evidence. Use narrative timing and reading holds when no Beat Map is active. Missing intent at key nodes or conflict with an active confirmed Beat Map pauses formal implementation of those shots. Judge information reveal, viewing rhythm and readability.

## Mobile Audio Review

For audible content, at full preview listen to the actual candidate through phone speakers and record only active voice, BGM, downbeat, SFX and cross-device items in the [review record](../templates/REVIEW.md#mobile-audio-review). Missing required listening evidence remains `UNVERIFIED` and pauses its corresponding acceptance. A silent project, absent music or absent SFX does not create those listening obligations; note inapplicability, not PASS. Record technical measurements, desktop listening, phone listening and Creator conclusions separately. Recheck affected items after audio changes.

<a id="a-内容与叙事"></a>
## A. Content and narrative
- Does the opening give a specific conflict, question or curiosity point within 3–5 seconds?
- Is the audience clear? Can non-specialists understand the core concept?
- Are facts, numbers and project capabilities sourced?
- Are measurements, estimates, inferences and opinions distinguished?
- Are experimental results kept from becoming exaggerated general conclusions?
- Is there room for viewers to understand visuals and comment?
- Is there a specific information gap or suspense worth resolving? If absent, is it genuinely unsuitable rather than overlooked?
- Is necessary setup provided before temporarily withholding a piece of information, with sufficient spoken or visual clues?
- Are established expectations paid off at an appropriate point? If the ending carries into the next episode, does this one still deliver complete value?
- Does interaction ask viewers to predict, complete or judge instead of merely making generic comments? Does it avoid empty teasing and misleading claims?

<a id="b-视觉与镜头"></a>
## B. Visuals and shots
- Does the work follow this episode's `style-guide.md`?
- Are illustrated characters, lines, colors and materials consistent?
- Does it avoid defaulting to realistic AI images?
- Is 2D/2.5D depth clear and parallax natural?
- Do camera moves have clear starting points, paths and landing points?
- Do transitions have visual logic instead of random showmanship?
- Have text, subtitles, technical labels and intentional frame breaks been checked against target-platform safe areas? Are phone viewing results and unverified client behavior recorded?
- Does visual density vary between sparse and dense?

<a id="c-动画与性能"></a>
## C. Animation and performance
- Does repeated rendering at the same time produce the same image?
- Are there unintended dropped frames, jumps, flicker, freezes or black frames? Record millisecond timecodes, shot IDs and evidence; compare detections with expected black, static and silent intervals in the storyboard.
- Are there unnecessary real-time blurs, excessive particles or expensive filters?
- Can individual sections be rerendered without rebuilding the whole video for one shot change?
- Do shots, fonts and positions agree between preview and final output?

<a id="d-音频与时间轴"></a>
## D. Audio and timeline
- For active narration, do visuals use its approved version and timebase? When the selected path needs a lock/subtitles, record `lock_id`, verify `shot_id`/`cue_id` mapping, and recheck affected subtitles, shots and tracks.
- Are subtitles free of typos, timing errors and poor segmentation?
- Does BGM mask the voice?
- Do SFX reinforce actions instead of continually distracting?
- Are editable separate voice, BGM and SFX tracks and asset provenance records retained?
- Has BGM rhythm/section/energy analysis informed episode narrative scheduling instead of using one intensity throughout?
- Do SFX correspond only to meaningful visual actions or narrative emphasis without excessive layering?
- Is there one preferred and one alternative music plan, avoiding returning a large selection burden to the Creator?
- Have the specific asset license, commercial use and attribution for every music track and sound effect been checked?

<a id="e-技术输出"></a>
## E. Technical output
- Duration, resolution, frame rate and encoding meet platform requirements.
- No unintended black/still frames, out-of-bounds visuals or audio clipping.
- Files play normally with audiovisual synchronization.
- Output filenames, cover, subtitles and project archive are complete.

Automated QA cannot replace Creator review. The Creator must ultimately confirm factual presentation, visual aesthetics, music rhythm, cover/title and release version.

<a id="全片转场与播放兼容性专项"></a>
## Whole-video transitions and playback compatibility

Record transition type, repeated intervals and narrative purpose at each boundary. Refer repeated flash-out/flash-in transitions or ink effects in the same corner to the Director. Record continuous dynamic review separately from static contact sheets. Compatibility exports require independent decoding, video-stream and audio-endpoint checks, and separate real-device playback evidence. See [specialized checks](17-continuous-review-and-delivery.md).

<a id="创意-qa-独立记录"></a>
## Separate creative QA record

Record opening, visual rhythm map, transition clustering and continuous 1× review results. Keep technical and creative conclusions and open items separate. Without continuous review evidence, creative rhythm remains UNVERIFIED. See [specialized gates](17-continuous-review-and-delivery.md).
