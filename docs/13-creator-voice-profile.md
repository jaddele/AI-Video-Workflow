<a id="13创作者口播风格档案"></a>
# 13 | Creator narration style profile

> English (canonical) | [简体中文](zh-CN/13-creator-voice-profile.md)

<a id="目标与边界"></a>
## Goal and boundaries

Preserve the Creator's expression habits while adapting to topics and platforms. The style profile is an optional lightweight reference, not personality analysis, voice cloning or loading every old article into model context.

**Do not develop a dedicated style analyzer.** In this workflow, the Director can use authorized text-analysis tools to read explicitly supplied text, summarize expression patterns and produce a trial draft. The reusable result is a short, manually editable style profile that can be loaded later without repeatedly reading all source material.

<a id="三种使用方式"></a>
## Three usage options

The Creator chooses one at Brief stage:

1. **Style requirements only:** the Creator describes tone, pacing and prohibitions. The agent writes a short trial for confirmation; a profile need not be forced.
2. **Creator-provided writing samples:** the Creator uploads or identifies representative articles, essays, scripts or past narration. Analyze only specified material, without default scans of the whole library or conversation history.
3. **Authorized search of existing material:** the Creator explicitly specifies searchable folders, files or historical scope. List the intended material scope before analysis; “handle it yourself” does not authorize unbounded access to private data.

With neither usable samples nor explicit style requirements, do not invent the user's “usual style.” Calibrate with a few questions or two clearly different short trials.

<a id="样本选择"></a>
## Sample selection

- Prefer material written/owned by the Creator or explicitly authorized for use.
- Choose 2–5 representative works, preferably including contexts close to the target narration.
- Label which works reflect the current voice, earlier style or a topic-specific approach.
- Do not mistake source excerpts, other people's writing or AI text for the Creator's expression.
- Preserve substantial differences between samples and state their contexts instead of averaging them into one voice.

<a id="分析维度"></a>
## Analysis dimensions

Extract only observable expression patterns useful for writing:

| Dimension | Observations |
|---|---|
| Tone and distance | Warm, restrained, direct, formal, conversational; who is being addressed |
| Sentence rhythm | Long/short sentence ratio, pauses, repetition, short-sentence emphasis, speed of turns |
| Vocabulary habits | Frequent words, technical explanations, spoken connectors, avoided stock phrases |
| Narrative approach | Experience-first or conclusion-first; introducing problems, explaining causality, closing |
| Rhetorical habits | Use of metaphor, rhetorical questions, contrasts, silence, humor and emotion |
| Emotional intensity | Restraint, direct emotional expression, observing before expressing feelings |
| Interaction | Questions, information gaps, invitations to predict and natural transitions |
| Avoided tendencies | Disliked marketing language, over-sentimentality, empty aphorisms, forced memes |

Do not infer personality, mental illness, identity or other sensitive attributes from text alone. Describe observable writing behavior without personality labels.

<a id="生成与校准流程"></a>
## Creation and calibration process

1. **Confirm material scope:** record supplied/authorized files; do not read outside the scope.
2. **Extract stable features:** distinguish lasting habits, topic-specific vocabulary and one-off choices.
3. **Create a short profile:** use CREATOR_VOICE_PROFILE.md, aiming for about one page; keep actionable writing rules only.
4. **Write a trial:** use a topic familiar to the Creator and explain which style features the short narration uses.
5. **Creator calibration:** obtain specific feedback such as “like me / unlike me / too deliberate / too written / too conversational,” then revise.
6. **Save with a version:** mark approved only after Creator acceptance. Update from later feedback without repeating analysis every episode.

<a id="隐私与保存"></a>
## Privacy and storage

- Blank templates and general methods are public repository content.
- Completed personal profiles, original articles and private notes are private Creator data and must not enter the public repository.
- Recommended default local location is `.workflow-memory/creator-voice-profile.md`, excluded by `.gitignore`; the Creator may choose another private location.
- Keep original samples where the Creator stores them. Unless explicitly requested, do not copy them into the public repository, upload them to third parties or add them to the capability catalog.
- Public scripts contain only episode-essential content, without private samples or complete profiles attached.
- Do not access unauthorized material simply because it might help.

<a id="每期调用规则"></a>
## Per-episode usage rules

- Load a profile only when the Creator opts in.
- Read the approved short profile once per new project; do not reanalyze originals every conversation turn.
- Check conflicts with explicit project tone requirements; the Creator's latest episode instructions prevail.
- Style serves content; do not sacrifice factual accuracy, clear logic, audience understanding or platform compliance.
- Do not mechanically copy signature phrasing, repeat one metaphor or impose past emotional states on new topics.
- Adapt expression when topics change; personal style is not a rigid template.
- If a new draft sounds unlike the Creator, revise that script first instead of automatically rebuilding the entire profile.

<a id="验收"></a>
## Acceptance

- Were samples supplied or explicitly authorized by the Creator?
- Does the profile distinguish stable habits from incidental topic features?
- Does it retain actionable writing rules instead of generic personality descriptions?
- Did the Creator confirm the trial?
- Are completed profiles and original samples private?
- Do later projects load only the short profile instead of rereading all originals?
- Do explicit episode requirements and content quality always come first?
