<a id="22真实项目消费者接入与生产证据验收"></a>
# 22 | Real project consumer integration and production evidence acceptance

> English (canonical) | [简体中文](zh-CN/22-real-consumer-acceptance.md)

This guide supplements the shots.json downstream consumer contract in [production workflow and stage gates](02-production-workflow.md) and the synthetic consumer example in [Timeline Engine](../timeline-engine/README.md). It explains how to collect evidence after integrating a real project and how to describe the scope of validation. **It provides no renderer and does not treat one project's local production result as validation of the public repository's general production capability.**

<a id="1-区分证据等级"></a>
## 1. Distinguish evidence levels

| Level | Label | What it establishes |
|---|---|---|
| 1 | DOCUMENTED | A design, explanation, plan or decision record exists. |
| 2 | STATIC_VERIFIED | Files, configuration, approval records, contracts and byte bindings have been checked statically. |
| 3 | UNIT_TESTED | Unit, Schema, contract or CI tests have actually run. |
| 4 | SYNTHETIC_TESTED | Synthetic material exercises interfaces, data mappings or failure branches end to end. |
| 5 | REAL_INPUT_CONSUMED | A formal consumer has read a real project's approved inputs, with evidence of runtime behavior. |
| 6 | FULL_PRODUCTION_VERIFIED | Real approval, formal consumption, full-length output and media technical acceptance are traceable. |

Evidence levels describe the scope established, not a quality score. Documentation, static inspection, unit tests or synthetic tests do not automatically become real project production validation.

<a id="2-最小真实项目验收路径"></a>
## 2. Minimum real project acceptance path

1. **Fix the approved inputs.** Identify the project-approved Timeline Lock, source PCM WAV, working SRT, complete candidate directory, main storyboard table, `lock_id` and exact rational frame rate. Use `storyboard.py --require-approval` to generate v2 `shots.json` bound to the approval.
2. **Load through the formal consumer.** At the production project entry point, call `load_production_shots` with this handoff's `shots.json`, storyboard, candidate, approval record, WAV, SRT, `lock_id` and frame rate. Pass the returned `shots` and their `cue_ids` directly to the scheduler; resolve the referenced Cues from the same validated candidate version under the existing consumer contract. Do not bypass the loader by rereading unvalidated JSON after validation.
3. **Prove actual downstream consumption.** Record the run identifier, input file digests, approval digest, half-open shot frame intervals, schedule and actual output coverage. Record the first actual output frame for key Cues and visual events. Claims that every Cue, focus or anchor is covered require the corresponding complete mapping evidence.
4. **Bind the real output.** Record output SHA-256, resolution, frame rate, frame count and duration. As the project requires, retain audio sample rate, channel count, PCM sample-frame count/sample clock, and subtitle text/timecode round-trip results. Input digests, runtime traces and output digests must be traceable to one another.
5. **Complete media acceptance.** Inspect media stream parameters with `ffprobe` and strictly decode the full-length file through EOF. Decode integrity, continuous playback, audiovisual synchronization and real-device playback are distinct evidence. Record each method and scope separately; one does not replace another.
6. **Recheck only the affected scope.** When inputs, schedule and output are unchanged, cite existing passed QA and digests at closeout. Reuse also requires the same check implementation, relevant environment and scope; a historical PASS does not validate a different commit or candidate. When inputs or the deliverable change, or evidence establishes a new risk, rerun only affected checks. Repeated full-video test counts are not a quality metric.

<a id="3-状态声明边界"></a>
## 3. Boundaries for status claims

- **SYNTHETIC_TESTED** establishes only interfaces or behavior with synthetic material, not real project consumer integration.
- **REAL_INPUT_CONSUMED** requires the real project's approved inputs to be read by the formal consumer, with traceable runtime behavior. Merely placing real files in a directory does not qualify.
- **FULL_PRODUCTION_VERIFIED** additionally requires formal output covering the complete project duration and applicable media technical acceptance.
- **PUBLIC REPRODUCIBILITY** is a separate claim. Public reproduction of general production capability may be claimed only when external users can obtain the required public code, inputs/fixtures and instructions and reproduce the corresponding result. Success in one private local project establishes integration only for that project and environment.

<a id="4-阻断条件"></a>
## 4. Blocking conditions

If approval records are missing, input digests mismatch, the loader rejects the handoff, shot intervals contain gaps or overlaps, key Cues/events are not actually scheduled, output identity cannot be bound, or full-length decoding fails, stop production dependent on that handoff and investigate. Screenshots, static JSON and synthetic tests cannot replace missing runtime evidence.

<a id="5-相关规范"></a>
## 5. Related standards

- [shots.json downstream consumer contract](02-production-workflow.md#shotsjson-downstream-consumer-contract)
- [Timeline Engine export, validation and consumer interface](../timeline-engine/README.md)
- [Quality gates and media checks](08-quality-gates.md)
- [Continuous review and delivery checks](17-continuous-review-and-delivery.md)
