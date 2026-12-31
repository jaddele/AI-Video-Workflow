# Storyboard

- Storyboard version:
- `lock_id`:
- Recording duration `duration_ms` / frame rate:

Use detail proportional to complexity: a simple sequence can remain concise; complex motion needs the relevant states, focus, timing and transitions. Without narration/audio, declare project duration/timebase, leave unused voice-lock fields unfilled and explain why; do not manufacture WAV/SRT. This lightweight manual use does not claim formal export acceptance. Selecting the existing formal export/loader still requires its complete lock, WAV/SRT, approval and candidate inputs.

The first bullet list after the title is machine-readable metadata and declares the lock ID exactly once. See `voice/timeline-lock.md`. Body sections may reference it freely. Keep the main shot table continuous and preserve its four machine fields. Integer millisecond intervals cover `[0, duration_ms)`. `cue_ids` references `sourceCueId` derived from working-SRT sequence numbers, such as 17 → `C0017`, ordered by source time. This Markdown retains assets, shot descriptions, screen text, sound and other production notes by `shot_id`. Repeat a subtitle reference across shots it spans. For no subtitles, use `—` and explain silence/no narration in rhythm notes. State source ranges for intended black screens, stills and transitions. Remove placeholder rows before submission.

| shot_id | start_ms | end_ms | cue_ids | Narration / visual purpose | Asset ID / spatial layer | Camera / animation / transition | Screen text | SFX / BGM | Key landing / silence / state |
|---|---:|---:|---|---|---|---|---|---|---|
| S01 | | | | | | | | | Draft |

## Visual Rhythm Map

One row per important visual node, covering meaningful within-section changes. State the rhythm basis through narrative timing/reading holds, intentional silence, or formal Beat Map event IDs only when precise music synchronization is active.

| Section / shot_id / project timecode | Initial visual state | Final visual state | Audience focus | Key text and reading hold | Music event ID or intentional silence | Transition intent | Visual scope |
|---|---|---|---|---|---|---|---|
| | | | | | | | Full frame / background / local / element / foreground |

Choose full-frame high-contrast backgrounds, within-section color shifts, circular reveal masks, shape masks, foreground occlusion, continuous spatial shots or typographic rhythm as content needs. Judge information reveal, viewing rhythm and readability.

<a id="连续性检查"></a>
## Continuity checks
- Which elements continue into the next shot?
- Does camera motion have a clear direction?
- Are hard cuts unnecessary?
- Can shots merge to reduce cost?
- Does a new lock change subtitle IDs, spoken landing points or later cuts? Which shots/candidates need revalidation?

> English (canonical) | [简体中文](zh-CN/STORYBOARD.md)
