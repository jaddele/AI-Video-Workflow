<a id="审片与阶段确认记录"></a>
# Review and stage confirmation record

> English (canonical) | [简体中文](zh-CN/REVIEW.md)

- Project:

Keep one review record for work actually performed: a sample only when risk-triggered, full preview always, final release when preparing publication. Fill applicable checks under `docs/08-quality-gates.md`; record unused voice, subtitles, BGM, Beat Map or SFX as inapplicable with a brief reason, without adding an enum or approval. Retain facts, rights, readability, continuity, required technical checks and Creator acceptance. Keep issue IDs stable and append revalidation evidence.

<a id="候选记录"></a>
## Candidate record

| Field | Record |
|---|---|
| Stage | Sample / full preview / final release version |
| Candidate version and output file | For example `output/sample-v01.mp4` |
| Review date / Reviewer and independent scope; state if not performed | |
| lock_id / script and storyboard versions | |
| Source range and first-frame source time | Samples/local previews; milliseconds |
| Actual aspect ratio / dimensions / fps / codec / subtitle method | |
| Source master / post-production version | Final release version |
| Applicable tool authorization record | |

| Check | Result (pass / issue / not applicable) | Evidence, timecode or issue ID |
|---|---|---|
| Content, facts, narrative, rhythm | | |
| Style, density, spatial depth, shot continuity | | |
| Phone safe areas, subtitle/label readability | | |
| Voice sync, subtitle segmentation, BGM, SFX | | |
| Freezes, flicker, unintended black frames, frame timing, encoding, complete playback | | |
| Local-preview/rerender mapping | | |
| Actual release file, cover, SRT, attribution and public scope | | |

## Mobile Audio Review

For audible content, listen to the actual full-preview candidate through built-in phone speakers and fill only checks for used tracks. For silent work, omit this listening table with the inapplicability reason in the existing record; do not fabricate PASS. No BGM/SFX or precise music synchronization means those corresponding items do not apply. Recheck affected active audio items after candidate changes.

- Candidate video version and file:
- Phone model / playback method (app/local player, volume, phone-speaker output):
- Listener / date / candidate listening interval:
- Cross-device comparison (device, output method, volume, same candidate segment):

| Actual phone-speaker check | Result (PASS / FAIL / UNVERIFIED) | Evidence, candidate timecode or issue ID |
|---|---|---|
| Voice intelligibility | UNVERIFIED | |
| BGM audibility | UNVERIFIED | |
| Downbeat perception | UNVERIFIED | |
| SFX texture and naturalness | UNVERIFIED | |
| Cross-device volume balance | UNVERIFIED | |

- Technical measurements/evidence (such as loudness, true peak, decode and sync):
- Desktop listening/evidence (device, timecode, observations, conclusion):
- Phone listening conclusion and required fixes:
- Creator conclusion/source (may reference same-version confirmation below):
- Audio revisions/revalidation (candidate, affected intervals and rechecked items):

For applicable listening checks, absent actual phone evidence remains `UNVERIFIED`; absent required cross-device evidence also remains `UNVERIFIED`. Inactive items do not block unrelated work.

<a id="问题与修订"></a>
## Issues and revisions

`start_ms` / `end_ms` use the declared source/project timebase; record `lock_id` when the selected path requires it. Fill only start for a point; use `—` for global issues. If 剪映 post-production adds a new timebase, also record release-file time in evidence.

| Issue ID | Candidate | shot_id | start_ms | end_ms | Problem and evidence | Priority | Revision and version | State |
|---|---|---|---:|---:|---|---|---|---|
| Q01 | | | | | | Required / optional | | Pending fix / revalidation / closed |

<a id="复验"></a>
## Revalidation

| Issue ID | Revalidated candidate | Date / checker | Range and evidence | Result (pass / fail / not revalidated) |
|---|---|---|---|---|
| | | | | |

Close required issues only after the corresponding candidate passes revalidation. Failure returns them to pending fix.

<a id="代码变更验收适用时"></a>
## Code change acceptance (if applicable)

See [code review and release gates](../docs/20-code-review-and-release-gates.md). Distinguish evidence by actual run.

| Check | Commit SHA / link | State (PASS / FAIL / PENDING / UNVERIFIED) |
|---|---|---|
| PR number / current state / body check | | |
| PR head CI | | |
| PR test-merge or Merge Queue CI | | |
| Actual post-merge main Push CI | | |
| Independent Reviewer / scope / evidence | | |
| R1 clean Portable acceptance | | |
| R1/R2 joint acceptance | | |

Record executor self-checks separately. Evidence for independent Reviewer conclusions identifies person and scope.

<a id="创作者结论"></a>
## Creator conclusion

| Stage and accepted candidate | Conclusion (pass / revise and review again / pause) | Date / Creator / confirmation source | Remaining issues | Confirmed next stage |
|---|---|---|---|---|
| | | | | |
