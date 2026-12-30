<a id="连续审片转场与音频交付检查"></a>
# Continuous review, transitions and audio delivery checks

> English (canonical) | [简体中文](zh-CN/17-continuous-review-and-delivery.md)

<a id="全片转场专项"></a>
## Whole-video transition review

Before expansion, the Director reviews representative consecutive shots covering opening, explanation, evidence and ending. The Producer records each transition's surrounding shots, type, narrative purpose and background/foreground changes by project frame. Flag timecodes where adjacent shots repeat one template and let the Director decide adjustments. Record continuous 1× full-video review separately from static contact sheets; do not pass visual rhythm without continuous review. One accepted sample does not establish whole-video acceptance.

<a id="交付与兼容性"></a>
## Delivery and compatibility

Preserve locked audio and lossless master. For a compatibility version, create a separate file by copying video and converting audio; record encoding, duration, hashes and video-stream equality. Fully decode and remeasure audio peaks, endings and sync. Record phone-scaled inspection separately from real-device playback; missing device evidence means UNVERIFIED. Publication requires separate Creator authorization.

<a id="预览回调与离线交付帧"></a>
### Preview callbacks and offline delivery frames

Preserve real-time preview playback events, offline-render frame-index lists and complete delivered-file decoding results separately. For missing preview callbacks, record locations/environment and check offline delivery against expected frame rate, frame count and indices; do not count callback omissions directly as missing file frames. After complete decoding/timestamp checks pass, still play the actual delivered file continuously once and record pauses, stutter and player-reported dropped frames. Keep all three results separate for technical QA and full-video review.

<a id="职责与证据"></a>
## Responsibilities and evidence

The Director decides visual narrative and transition intent; the Producer implements and supplies frame numbers, timecodes and technical QA. The Creator decides whether to accept imperfections or rework. Preserve versions, locked files and review evidence. Cleanup covers only explicitly authorized files individually confirmed safe.

<a id="创作者反馈与全片节奏门禁"></a>
## Creator feedback and whole-video rhythm gates

Record feedback's original intent, shot/whole-video scope, strength, purpose and exceptions. Ask the Director to clarify ambiguity; do not expand it into an absolute prohibition. Narrative determines transitions; avoid mechanical rotation.

Before expansion, the Director checks effective first frame, clear topic, narration addressing the core problem and a clear visual subject. Maintain a shot-by-shot rhythm table with purpose, focus, dwell, motion, transitions and audiovisual relationships. Check reading time and shot overlap; flag competing audio/visual attention by timecode and submit adjustments.

At each boundary, record transition type, motivation, consecutive repetitions and local concentrations. Even after representative consecutive shots pass, the Director must review the complete candidate uninterrupted at 1×, recording version, timecodes, conclusion and required fixes. Sign technical and creative QA separately.

## Knowledge persistence

1. The Producer records approved deliverables, versions, acceptance evidence and open issues in authorized locations. New projects start from current Director guidance and linked standards. Confidential material stays only in explicitly authorized private locations.
2. Verify specified remote branch, commit and content hashes only when public publication is separately approved. Portable users have no private-retrospective or private-remote verification duty; remote verification is not a default closeout condition.
3. Only users/maintainers enabled under the [integration contract](19-personal-memory-integration.md) and separately authorized for those operations perform agreed private retrospectives, backup and readback verification. Local cache does not prove backup. Record failures as unresolved, never N/A.
4. After all applicable persistence checks complete, or inapplicable items and their N/A reasons are explicit, review local cleanup candidates separately. Protect originals, unique results, uncommitted work and evidence; all cleanup needs separate authorization.

<a id="生产验证复盘与公共方法回馈"></a>
## Production validation, retrospectives and public contribution

Validate methods with the recommended version when one exists; otherwise pin the reviewed Commit and label it honestly. At closeout, select general lessons, prefer existing capabilities and consolidate review before publication. Authorized maintainers may derive candidates from private retrospectives; never directly transfer private content or sync automatically. See [knowledge evolution governance](18-knowledge-evolution-governance.md) for deduplication, sanitization, validation, contribution and release conditions.
