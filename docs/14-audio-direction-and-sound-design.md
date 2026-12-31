<a id="14配乐分析与音效设计"></a>
# 14 | Audio direction and sound design

> English (canonical) | [简体中文](zh-CN/14-audio-direction-and-sound-design.md)

<a id="目标"></a>
## Goal

Use this guide only for sound actually selected in the Brief. No BGM means no music search/preselection; no precise music synchronization means no formal Beat Map. Narration-only work needs its voice checks, not invented music/SFX. No audio means no sound plan, stems, loudness measurement or listening gate. Rights and applicable listening/technical acceptance remain mandatory for used sound.

Let the agent handle most preparatory music/SFX work: analyze narration and candidate music, assess rhythm and emotion, propose music structure, match SFX to key visual actions and generate an initial mix. The Creator primarily reviews overall listening experience and direction instead of finding every track, beat and volume adjustment.

**Sound serves narrative and visuals.** Not every sentence needs SFX, every cut a beat, or every moment audible music. Viewers must hear narration clearly and perceive rhythm, emotion and action when needed.

<a id="工作边界"></a>
## Work boundaries

- Default to existing music and SFX assets, without AI generation of music or SFX.
- Search explicitly supplied local libraries and authorized sources first; do not scan the whole disk by default.
- For editing-software subscription libraries, use proactively exported assets or explicitly authorized files. Do not scrape, bypass or automate access to restricted accounts. Membership does not establish cross-platform, commercial or advertising permission for every asset.
- Present **one preferred and one alternative plan**, rather than making the Creator filter dozens of tracks.
- Verify copyright, commercial-use, regional and attribution restrictions first. Mark unclear applicability pending; do not treat such material as publishable.
- Music generation, paid APIs, large models and cloud processing are outside the default workflow. When necessary, explain purpose, fees and alternatives and obtain authorization first.

<a id="一输入与输出"></a>
## I. Inputs and outputs

<a id="输入"></a>
### Inputs

- Approved narration version/timebase when narration is used; locked WAV/SRT only when the selected subtitle, synchronization or formal handoff requires them. Otherwise use the declared project timebase and actual sound inputs.
- Current script/storyboard, especially opening hook, data reveals, visual actions, transitions and ending.
- Creator-supplied/authorized BGM/SFX directories or designated public asset sources.
- Target platform, purpose, region, commercial publication status and attribution requirements.

<a id="输出"></a>
### Outputs

Retain only needed outputs in existing project records; the following are optional locations, not required separate files. Keep stems only for tracks actually used:

- `audio-plan.md`: music analysis, preferred/alternative choices, section arrangement, SFX events, mixing plan and license status.
- `sound-design/analysis/`: reviewable media information, waveform/rhythm analysis and machine reports.
- `sound-design/stems/`: separate tracks such as voice, bgm, sfx and mix.
- `sound-design/credits.md`: sources, authors, licenses, attribution text and verification status.

For short projects, combine analysis/events in one document; do not create files merely to complete a directory structure.

<a id="二分析口播与叙事节奏"></a>
## II. Analyze narration and narrative rhythm

When narration is active, use locked voice and SRT as authority for needed observations below. Without narration, derive narrative nodes from the storyboard/project timebase and omit voice measurements:

- Total duration, sample rate, channels, peaks, loudness and obvious silence intervals.
- Narration sections, inter-sentence pauses, speech-rate changes and places needing space.
- Key narrative nodes: hook, problem, information gap, explanation, reversal, data reveal, ending.
- Visual events needing sound emphasis: camera passes, falling objects, button presses, page turns, numbers locking into place.

Prefer locked subtitles, storyboard and timeline. Do not rerun speech recognition for the same timing information. Consider additional alignment tools only for word-level alignment or clearly inaccurate existing subtitles.

<a id="三分析候选-bgm"></a>
## III. Analyze candidate BGM

For a selected music task, measure only features needed for the decision with existing/approved tools. BPM/beat/phrase measurement and a confirmed formal Beat Map are required only when precise music-linked synchronization is intended. Background-only music still needs rights, masking, mix and listening checks. Available analysis features are:

| Analysis | Purpose |
|---|---|
| Duration, format, sample rate, channels | Assess fit for video length and processing |
| Integrated loudness, true peak, dynamic range | Estimate mixing headroom and loudness variation |
| BPM, beat timestamps, pickup/downbeats | Find rhythm anchors without forcing every visual onto a beat |
| Variation, section boundaries, energy curve | Find usable opening, buildup, climax, calm and closing intervals |
| Vocal/melodic density, spectral features | Assess narration masking or distraction |
| Emotion/style labels | Filtering clues, still subject to listening review |

Automatic analysis is supporting evidence, not an aesthetic conclusion. BPM may be doubled/halved incorrectly, boundaries may drift and emotional tags may be wrong. Supply key timestamps and audition ranges; model labels alone do not prove a track fits the video.

<a id="候选评分"></a>
### Candidate assessment

Judge against this episode's narrative, not a context-free “best sounding” ranking:

- Can the opening establish needed energy/attention within the first seconds?
- Does it leave spectral/loudness room for voice?
- Does the middle support explanation without constant urgency?
- Are there suitable landing points for data reveals or visual climaxes?
- Can the latter part relax, resonate or close?
- Can it loop, trim and fade without jarring musical breaks?
- Are rights, attribution, commercial use and platform scope clear?

Deliver one preferred and one alternative choice with rationale and risks. If none fit, propose additional search directions.

<a id="四自动提出配乐结构"></a>
## IV. Propose music structure automatically

Generate an initial schedule from script/storyboard instead of laying an entire BGM track under everything:

1. **Opening:** choose a distinctive onset, beat or brief music entrance for the hook without masking the first spoken sentence.
2. **Information setup:** reduce density/volume to leave room for concepts and key information.
3. **Progression:** when needed, use beats, low frequencies or crescendos to support camera movement and narrative progress.
4. **Key reveal:** briefly withdraw music, leave silence or synchronize a rhythm point to a visual landing; not every reveal needs a heavy beat.
5. **Middle/later sections:** shift to calmer, steadier backing as content requires, without endlessly stacking energy for stimulation.
6. **Ending:** close naturally without abruptly cutting music before narration finishes.

If one track covers the narrative, prefer trimming, volume automation and fades over adding another track without a reason.

<a id="五音效设计按事件而不是按句子"></a>
## V. Design SFX by event, not sentence

Assign SFX only to clear visual actions, narrative turns or information emphasis. Common categories:

- **Action:** clicks, falls, page turns, slides, mechanical starts, collisions.
- **Transition:** brief whooshes, suction, spatial passes or environment changes.
- **Emphasis:** low-frequency impacts, subtle notifications, short rises or a single sound after silence.
- **Ambience:** room tone, machinery, rain and similar layers only when they establish a setting.

Explain what every effect reinforces. Avoid continuous whooshes, meaningless clicks, notifications for every subtitle and sounds out of sync with action.

The SFX event table records at least:

- `cue_id` and source time;
- corresponding shot/narration event;
- effect type and narrative purpose;
- selected asset and provenance;
- start/end, fades and relative level;
- license/attribution status;
- whether Creator listening review is needed.

The agent performs the first matching/placement pass automatically. Ask the Creator only about clear sound-style disagreements or unclear asset rights.

<a id="六混音与交付"></a>
## VI. Mixing and delivery

- Retain separate voice, BGM and SFX tracks and output a combined audition mix.
- Prioritize intelligibility; duck BGM during speech and allow moderate recovery during silence.
- Use automation, fades and necessary limiting for peaks without requiring the Creator to adjust every segment manually.
- Do not treat one LUFS value as universal across platforms. Measure integrated loudness, true peak and dynamic range against platform, content and delivery needs.
- SFX must not mask keywords, numbers or important narration; key action sounds align with visuals.
- Deliver separate tracks, mix bus, asset manifest and traceable schedule. A later single-effect change should allow local replacement/remixing.

<a id="七工具路线先轻后重"></a>
## VII. Tool route: lightweight first

The repository adds no mandatory audio dependency. Default route:

1. **FFprobe / FFmpeg:** media information, waveform/silence checks, loudness/peak measurement, trimming, fades, ducking, mixing and stem export.
2. **librosa (optional):** only when beats, onset, spectra or audio features are needed. It is a mature low-level library, not a judge of narrative music fit.
3. **All-In-One (optional research candidate):** evaluate when section labels, downbeats and structural boundaries are needed. It depends on PyTorch, NATTEN, Demucs and others, has high installation cost and currently slower upstream maintenance; not a default dependency.
4. **foley (optional research candidate):** targets narrative-context retrieval, indexing, filtering and sequencing of effects, closely matching workflow SFX needs. It is early-stage, has many optional dependencies/models and includes paid/generation backends. Do not integrate into formal production before minimal isolated validation. During testing, disable generation and paid backends by default and assess only local asset retrieval and timeline output.
5. **Freesound API (optional asset source):** searches sounds/metadata but requires an API key. Verify licenses and commercial use per asset; API accessibility does not imply unrestricted use.

Do not install all of these at once. Add a tool only when FFmpeg's basic analysis cannot resolve a specific need.

<a id="八许可与来源"></a>
## VIII. Licensing and provenance

For every BGM track and SFX, record:

- Asset name, author/uploader, source page and file source;
- License name and that asset's license page;
- Commercial use, adaptation, attribution, regional and platform limits;
- Download/acquisition date and license verification status;
- Attribution text required for publication.

An open-source tool does not make the sounds it finds open source. Music, SFX, models, datasets and software code may have different licenses. Unverified assets must not enter the final release version.

<a id="九验收"></a>
## IX. Acceptance

- Does BGM support the hook and narrative energy curve instead of maintaining one intensity?
- Is voice always clear, with key numbers/information unmasked?
- Do downbeats, beats and transition effects serve content without dominating?
- Do effects match actual actions without excessive layering?
- Does music vary appropriately around reveals, silence and ending?
- Can voice, BGM and SFX be edited/remixed independently?
- Have loudness, true peak, audiovisual sync and phone listening been checked?
- Are all assets' sources, licenses and attribution traceable?

<a id="母版与兼容播放版"></a>
## Master and compatibility playback version

Keep locked lossless audio and the master. If the target player cannot handle ALAC, separately convert the audio to AAC while copying the video stream. Check encoding, complete decoding, duration, peaks and video-stream hash; record lossy conversion and real-device listening status. See [specialized checks](17-continuous-review-and-delivery.md).
