<a id="配乐与音效方案"></a>
# Music and sound effects plan

> English (canonical) | [简体中文](zh-CN/AUDIO_PLAN.md)

Use only for sound actually needed. Omit this plan entirely for silent work, or record why its unused sections do not apply in the existing project record. Voice version/timebase fields require narration; WAV/SRT lock fields apply only when the chosen path needs them. A requires music, B/C require precise music synchronization, and D applies only to planned sound/visual events. No extra approval is needed merely to omit unused sections. Retain rights, active audio quality and applicable Creator approval.

- Project / version:
- Narration version/timebase; WAV/SRT lock if used:
- Target platform and use:
- Target duration:
- Plan status: draft / pending review / confirmed / superseded
- Analysis tools and versions:

<a id="叙事声音需求"></a>
## Narrative sound requirements

- Opening hook:
- Narrative nodes needing emphasis:
- Sections needing silence or reduced music:
- Emotional direction for middle/later sections:
- Ending approach:
- Sound design exclusions:

<a id="a-录音前音乐预选"></a>
## A. Pre-recording music selection

Select before dependent work; complete before recording only if music constrains narration.

- Director-defined music style, emotional structure and narrative use:
- Creator-confirmed candidate scope and authorization source (audition only / formal production permitted):

| Candidate track / version | Source / copyright / license and scope | Expected emotion and sections | Conclusion and rationale |
|---|---|---|---|
| | | | Preferred / alternative / rejected |

<a id="b-录音后正式-beat-map"></a>
## B. Post-recording formal Beat Map

Fill only for precise music synchronization, after the selected music version and applicable project timebase/inputs are locked. With narration, first complete WAV/SRT Timeline Lock under the [timeline rules](../docs/10-voice-and-timeline.md). Background music without precise synchronization needs no Beat Map. Retain music-source to project-time mapping for active events.

- `lock_id` / WAV and working-SRT lock record:
- Music file version and actual SHA-256:
- Beat Map version and evidence path:
- BPM, measurement method/evidence (mark unmeasured without measurements; record listening basis separately):
- Director-confirmed Beat Map version / date / conclusion (pending / confirmed / recheck required):

| Music event ID | Music source time / project time | Downbeat, phrase or emotional change | Signal detection and confidence basis |
|---|---|---|---|
| | | | |

<a id="c-director-人工听辨"></a>
## C. Director manual listening

| Music event ID / listening interval | Actually heard downbeats, phrases and rhythm | Detection differences, corrections or unconfirmed items | Listener / date |
|---|---|---|---|
| | | | |

The Director confirms section B after actual listening; algorithm results assist location. Until a triggered formal Beat Map is confirmed, pause only its dependent motion; independent authorized work may continue. Recheck relevant events before further detail after music version, source/project mapping or `lock_id` changes.

<a id="d-视觉执行验证"></a>
## D. Visual implementation validation

| Music event ID / project timecode | Spoken keyword / screen text | Shot action / background change | SFX cue or silence | Candidate version, frame or actual playback timecode / result |
|---|---|---|---|---|
| | | | | |

Plan mappings before production; add execution evidence after candidate generation. Reference existing `shot_id`, `cue_id` and SFX events. Unmeasured landing points remain unverified.

<a id="bgm-时间安排"></a>
## BGM schedule

| Source time range | Music source time | Narrative section | Treatment (enter / trim / duck / silence / fade out) | Relative level or automation |
|---|---|---|---|---|
| | | | | |

<a id="sfx-事件表"></a>
## SFX event table

| cue_id | Source time | shot_id / narration event | Effect type and purpose | Asset / source | Duration and fades | Relative level | License status |
|---|---:|---|---|---|---|---|---|
| SFX001 | | | | | | | |

<a id="混音与导出"></a>
## Mixing and export

- Voice processing:
- BGM ducking / volume automation:
- SFX hierarchy:
- Integrated loudness / true-peak check:
- Output sample rate / channels:
- stems: voice / bgm / sfx / mix
- Reuse or local remix method:

<a id="素材权利清单"></a>
## Asset rights inventory

| Asset | Author / source page | License | Commercial use / region / platform | Attribution text | Verification status |
|---|---|---|---|---|---|
| | | | | | Pending / verified / unavailable |

<a id="qa-与创作者审听"></a>
## QA and Creator listening review

- Voice intelligibility:
- BGM rhythm and emotion:
- Restrained, synchronized SFX:
- Key landing points and silence:
- Actual phone-speaker listening and Creator conclusion: reference same-version [review record](REVIEW.md#mobile-audio-review).
- Technical checks:
- Creator feedback:
- Revision and revalidation records:
