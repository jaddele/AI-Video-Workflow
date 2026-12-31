<a id="12观众互动与悬念设计"></a>
# 12 | Audience interaction and suspense design

> English (canonical) | [简体中文](zh-CN/12-audience-interaction-design.md)

This document defines how short videos invite viewers to think, predict, complete and anticipate while watching. “Interaction” does not necessarily mean likes or comments: **letting viewers mentally complete the half-sentence you deliberately left unfinished is interaction too.**

The goal is a valuable information gap that makes viewers want to continue, not deliberate vagueness or suspense used to conceal thin content.

<a id="一心理机制让观众意识到自己还缺一块信息"></a>
## I. Psychological mechanisms: make the missing information apparent

<a id="1-信息缺口与好奇心"></a>
### 1. Information gaps and curiosity

George Loewenstein's information-gap theory describes curiosity arising when people recognize a specific gap between what they know and what they want to know, motivating a search for missing information.

Implications for short-video scripts:

- Provide enough background for viewers to locate the problem.
- Identify a specific, understandable gap that appears possible to resolve.
- Temporarily withhold part of the key cause, outcome or turn.
- Reveal clues gradually so viewers form a hypothesis.
- Reveal the answer at an appropriate time, fulfilling the expectation.

The point is not to tell viewers nothing, but to make the missing piece clear.

<a id="2-预测与反馈"></a>
### 2. Prediction and feedback

Ask viewers to predict a result before showing it. They then test their judgement rather than only receive information.

For example: “Do you think the motor will keep turning now?” Then show the result and explain why. The question needs sufficient clues and the answer needs an explanation; do not pause merely to delay.

<a id="3-预期反转"></a>
### 3. Reversing expectations

Establish a reasonable expectation, then show a true but counterintuitive result to renew attention.

For example: “You might think a lit screen means power is fine across the board. But a motor that won't turn could point to a different power path.”

The reversal must rest on facts and context. Do not deliberately create a false belief just to correct it.

<a id="4-自我代入"></a>
### 4. Personal involvement

Reframe an abstract issue as a situation viewers can imagine experiencing:

- “If you were troubleshooting now, what would you check first?”
- “Have you installed something successfully, only to find the project still won't run?”
- “With just one controller board, how would you assign these tasks?”

Specific questions are easier to answer mentally. A generic “What do you think?” rarely creates effective participation.

These are psychological references for script design, not formulas guaranteeing completion or comments. An overly large gap or delayed payoff can instead exhaust patience.

<a id="二核心结构铺垫留缺口给线索回收"></a>
## II. Core structure: setup—gap—clues—payoff

Prefer this narrative chain:

1. **Setup:** give a scene, observation or familiar fact that enables understanding.
2. **Gap:** hold something back temporarily and identify what is worth asking.
3. **Clues:** narrow the answer through visuals, experiments, comparisons or an unfinished sentence.
4. **Payoff:** reveal the cause, result or key judgement, fulfilling the opening promise.
5. **Further hook (optional):** after delivering the episode's core value, pose a natural extension for the next episode or discussion.

A 1–3 minute video usually needs only one main information gap. A smaller extension may remain at the end; do not open too many mysteries at once.

<a id="三可用的悬念与互动手法"></a>
## III. Available suspense and interaction techniques

<a id="1-半句话说到关键处先停一下"></a>
### 1. An unfinished sentence: pause at the key point

Give half the conclusion and leave the real reason for later.

- “But the real difficulty isn't whether it can run…”
- “It looks like the motor is at fault. What we should check first is…”
- “Skip this step, and even correct code may later…”

Follow the pause promptly with a clue or the next visual; do not stretch duration with delivery alone.

<a id="2-先给现象不立即解释原因"></a>
### 2. Show the observation before explaining its cause

Show a result or failure first and let viewers look for causality.

- “The screen is lit, but the motor won't turn. Where is the problem more likely to be?”
- “ROS 2 is installed, so why does the workspace still fail to build?”
- “Why does the same controller board sometimes work and sometimes show a corrupted display?”

<a id="3-先给结论暂缓关键解释"></a>
### 3. State the conclusion and delay its key explanation

Give a counterintuitive conclusion, then explain why it holds.

- “One board can run multiple tasks, but that doesn't mean one board replaces every module.”
- “The biggest time cost in this video may be deciding every shot again, not rendering.”

<a id="4-给选择让观众先站队"></a>
### 4. Offer a choice before revealing trade-offs

Offer two genuinely feasible options and let viewers choose first.

- “Would you check driver power or controller output first?”
- “Would you schedule the tasks on one board or split them across two?”

Do not deliberately make one option foolish or disguise a complex engineering decision as having one absolute answer.

<a id="5-结尾留尾巴"></a>
### 5. Leave an ending hook

After solving this episode's problem, open the next layer:

- “Single-board multitasking handles scheduling. But how should several modules share a camera, motors and communication interfaces? That's the next step.”
- “The ROS 2 workspace now builds, but connecting the nodes brings another class of problems.”

The hook should naturally extend this episode instead of abruptly switching to an unrelated subject.

<a id="四写进脚本的设计字段"></a>
## IV. Design fields for the script

Not every field is mandatory each episode, but when using suspense or interaction, make at least these elements explicit:

- **Core question/information gap:** what will viewers most want to know?
- **Setup information:** what must they know to understand the gap?
- **Temporarily withheld information:** what is deliberately not fully explained yet?
- **Mental action:** prediction, completion, judgement, choice or personal involvement?
- **Exact narration:** how is the question or unfinished sentence phrased naturally?
- **Visual clue:** what visual, experiment, comparison or text reinforces the gap?
- **Reveal location:** which shot or time pays it off?
- **Ending hook (optional):** what extension remains after this episode delivers?
- **Comment prompt (optional):** what specific answer is requested?

Interaction may occur entirely in the viewer's mind. Invite comments explicitly only when they can yield real feedback, shared experience or a future topic.

<a id="五技术科普示例"></a>
## V. Technical education examples

<a id="示例-afreertos-与单板方案"></a>
### Example A | FreeRTOS and a single-board design

- **Setup:** “Could FreeRTOS assign the tasks so we only need one board?”
- **Gap:** “Yes, but there's an easily overlooked distinction…”
- **Clue:** visually separate CPU scheduling, GPIO, memory and peripheral resources into layers.
- **Payoff:** “FreeRTOS helps an MCU schedule multiple tasks, but it doesn't create computing power, pins or memory, or automatically resolve real-time requirements and resource conflicts.”
- **Ending hook:** “The real question is whether these tasks belong within the same resource boundary, not merely whether one board can be used.”

<a id="示例-bros-2-工作空间"></a>
### Example B | ROS 2 workspace

- **Setup:** “ROS 2 is installed and the workspace exists. Why does building fail?”
- **Gap:** “The first suspicion is often bad code, but sometimes the process hasn't even reached compilation.”
- **Clue:** show workspace, dependencies and build as successive stages.
- **Payoff:** explain the ordering relationship between dependency resolution and rosdep initialization.
- **Ending hook:** “Installing dependencies makes building possible. How nodes communicate next is where ROS 2 becomes really interesting.”

<a id="示例-c视频制作流程"></a>
### Example C | Video production workflow

- **Setup:** “We worked from last night into today; one video took more than half a day.”
- **Gap:** “But the biggest time cost may not be the animation rendering you expect.”
- **Clue:** quickly show script changes, asset choices, shot rework and rendering time.
- **Payoff:** identify repeated decisions, missing reusable components or rework as the actual bottleneck, supported by project records.
- **Ending hook:** “Next time, before changing to a more powerful tool, let's see which decisions shouldn't need repeating.”

<a id="六使用边界悬念要兑现不要吊胃口"></a>
## VI. Boundaries: suspense needs payoff

- Do not hide the episode's core answer for suspense. If an answer carries to the next episode, this one still needs a complete, useful result.
- Do not create a false impression and force a “twist” to attract attention.
- Do not pile up unresolved open questions.
- Do not replace specific information with empty promises such as “the final secret” or “watch to the end.”
- Never deliberately omit necessary safety information, operational steps or key risks.
- Not every video needs to be a mystery; questions, pacing and information density serve the knowledge itself.
- If the topic has no natural information gap, explain it directly without manufactured suspense.

<a id="七审片检查"></a>
## VII. Review checklist

- Does the opening identify the problem viewers face?
- Is the gap specific, understandable and worth resolving?
- Are there enough clues to attempt prediction or completion?
- Are established expectations fulfilled at an appropriate point?
- Does the ending hook extend naturally instead of cutting off the core answer?
- Does interaction occur during understanding, beyond “tell me in the comments”?
- Does the video avoid misleading claims, empty suspense and unnecessary delay?

<a id="参考"></a>
## References

- George Loewenstein, “The Psychology of Curiosity: A Review and Reinterpretation,” *Psychological Bulletin*, 1994, 116(1), 75–98. The article presents the information-gap perspective: curiosity may arise from awareness of a gap in knowledge or understanding. This is a theoretical framework, not a guarantee of short-video completion rate.\
  https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf
