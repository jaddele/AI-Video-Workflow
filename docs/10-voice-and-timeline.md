<a id="10真人配音与时间轴"></a>
# 10 | Human voice and timeline

> English (canonical) | [简体中文](zh-CN/10-voice-and-timeline.md)

Always identify the approved narration version and timebase when narration is active. Apply the detailed WAV/SRT lock steps below only when the selected subtitle, precise synchronization or formal handoff path requires them; narration alone does not require an SRT. With no narration/audio, declare the project duration and timebase in the Brief/storyboard; do not manufacture voice WAV/SRT, a voice lock or Cue evidence. Existing formal `load_production_shots` remains unchanged: choosing it requires all approved WAV/SRT, candidate, storyboard, frame-rate and approval checks. For active narration, SRT exported from 剪映 is the default interchange format. Locked narration determines duration/listening experience; SRT supplies traceable anchors and `storyboard.md` maintains shots. Normalize existing time labels to the millisecond timebase below before using them.

> Timeline Engine does not support overlapping subtitles. v1 rejects subtitles crossing extraction boundaries; v2 permits explicitly selected clipping and links storyboards through source Cue IDs. See [tool documentation](../timeline-engine/README.md) for configuration and candidate validation.

<a id="1-锁定输入"></a>
## 1. Lock inputs

1. Store recording and original SRT in the episode's `voice/`. Use `voice/voice-vNN.<extension>` for recordings and `voice/source-vNN.srt` for original subtitles. Preserve existing versions separately. Keep original subtitle sequence numbers and timestamps for comparison.
2. Export or prepare production-ready `voice/transcript-vNN.srt`. Confirm it matches the same recording; check typos, time origin, start/end and key anchors. Use UTF-8, sort by start time and retain unique positive integer sequence numbers in the working copy. Only engine output SRT is consecutively renumbered. Correct reversed intervals, ranges beyond the recording and unparseable timecodes. Normalize any overlap in the single-track working SRT before Timeline Lock; keep original SRT read-only.
3. Measure and retain recording duration at its original precision. Convert to milliseconds and round up to obtain storyboard endpoint `duration_ms`. Time zero is the locked audio file's start. If the 剪映 project has a leading offset, correct it consistently in working SRT first and record the offset. If an intro/outro is needed, define reserved silence on the recording timeline before locking.
4. Record audio, working SRT, script version, SHA-256 of both production inputs, recording duration, frame rate and approver in episode copy `voice/timeline-lock.md` of the [lock template](../templates/TIMELINE_LOCK.md). Use `L01`, `L02`, etc. for `lock_id`; increment recording and SRT versions independently. A given lock ID always identifies the same input set.

<a id="2-镜头区间与字幕对应"></a>
## 2. Shot intervals and subtitle mapping

- Use stable `shot_id` values such as `S01`, `S02`. Retain IDs when moving existing shots; issue new IDs for split, replaced or added shots. `start_ms` and `end_ms` are nonnegative integer milliseconds, including the start and excluding the end: `[start_ms, end_ms)`. Require `0 ≤ start_ms < end_ms ≤ duration_ms`.
- Time-ordered primary shots cover `[0, duration_ms)`, counting each cut once. Note overlapping dissolves/occlusion transitions as motion intervals within primary shots; layers may overlap. Silence/empty visual space must belong to a shot. State exact ranges and intent for stills, black screens, breathing pauses and narration-free space. With no matching subtitle, use `—` for `cue_ids` and note “audio without subtitles / no narration / intended still,” as applicable.
- `cue_id` comes from locked working SRT sequence numbers: sequence `17` is `C0017` (`sourceCueId`) in the storyboard. For each shot, list all intersecting Cues in working-SRT source time order. Candidate `cueId` is local numbering; output SRT 1..N is visible subtitle numbering. A subtitle spanning shots repeats the same `cue_id` in each while retaining its original interval. Identify a subtitle by lock ID plus subtitle ID, such as `L01/C0002`.
- State each key action's millisecond landing point and corresponding narration. Frame rate follows `brief.md` and the lock record; MVP uses constant 30 fps. Sample frames from the shared time zero: frame `i` occurs at `i × 1000 / fps` milliseconds. For integer renderer ranges, use `ceil(start_ms × fps / 1000)` through `ceil(end_ms × fps / 1000)`, excluding the right endpoint. Calculate total frames as `ceil(original-precision duration in seconds × fps)` and clip shot frame ranges to that bound so millisecond rounding cannot create an extra frame. Extend or merge a shot with no displayable frame within that range.
- When exporting a segment, record source start/end, lock ID and the segment's first-frame time on the source timeline in `review.md`. Review issues use source milliseconds, with local timecodes when needed. Use [storyboard validation](../timeline-engine/README.md#validate-storyboard-and-export-render-intervals) on `storyboard.md` against the complete v2 candidate, generating `shots.json` as needed. Edit only the storyboard main table and regenerate after changes.

For example, `L01` audio lasts 6200 ms; working SRT Cue 1 covers 400–2400 ms and Cue 2 covers 2450–4550 ms. The second subtitle spans two consecutive shots below; the ending is an explicitly planned visual hold.

| shot_id | start_ms | end_ms | cue_ids | Rhythm notes |
|---|---:|---:|---|---|
| S01 | 0 | 3200 | C0001, C0002 | Establish scene at 0–400 ms; advance at 1800 ms |
| S02 | 3200 | 6200 | C0002 | Hold after the landing point at 4550–6200 ms |

<a id="3-修改配音字幕或帧率"></a>
## 3. Change voice, subtitles or frame rate

| Change | Handling | Where to revalidate |
|---|---|---|
| Rerecord, cut, shift or retime narration | Save a new recording; check/re-export working SRT and create a new lock. Measure actual affected ranges; when duration changes, recheck later cuts, subtitles and SFX. | Recording lock, affected storyboard and sample/full preview. Re-export candidates containing the old track. |
| Correct text only, unchanged subtitle start/end | Keep recording version, save new working SRT and associate it with a new lock. Check text, segmentation and synchronized on-screen text; confirm subtitle ID mapping. | Affected subtitle exports and visual readability; recheck rerendered shots when embedded subtitles change. |
| Change subtitle timing, split/merge/order or frame rate | Save changed inputs and a new lock; state old/new ID mapping or frame-rate differences. Update storyboard references, affected keyframes and delivered subtitles. | Recheck changed anchors and every affected cut; verify output specifications. |

Voice gain/EQ changes made only during mixing, without narration timing changes, may retain the original lock. Record the new mix separately in review and revalidate it. Preserve old records on every relock; identify affected previous acceptances in `review.md` and return new candidates to the corresponding stage for confirmation.
