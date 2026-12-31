<a id="15交接包完整性与锁定来源校验"></a>
# 15 | Handoff package integrity and locked-source verification

> English (canonical) | [简体中文](zh-CN/15-handoff-integrity.md)

<a id="目的"></a>
## Purpose

Prevent missing required files, accidental content replacement and mismatches between lock records and actual inputs when handing project material between Directors, Producers, Reviewers, Creators or work environments.

Use existing repository files, SHA-256 and system ZIP tools. **No new dependency or dedicated validator is currently required.** Consider small automation only when repeated projects show the manual process remains error-prone.

<a id="三种校验不可混为一谈"></a>
## Three distinct checks

| Check | Question answered | Typical method |
|---|---|---|
| File inventory | Are all expected files present, with no unregistered extras? | Compare HANDOFF_MANIFEST.csv |
| File content | Are extracted files byte-identical to the registered handoff content? | Per-file byte count and SHA-256 |
| Archive structure | Is the ZIP intact and fully readable? | Existing `7z t`, `unzip -t` or Python standard-library `zipfile.testzip()` |

ZIP CRC/structure checks do not replace the SHA-256 content manifest. SHA-256 does not establish content correctness or safety. Each check serves a different purpose.

<a id="交接清单"></a>
## Handoff manifest

Copy `templates/HANDOFF_MANIFEST.csv` into the episode directory with the fixed filename `HANDOFF_MANIFEST.csv`.

Each row describes one regular file in the package:

- `path`: relative to package root, using `/`; absolute paths, drive letters, empty paths and `..` segments are prohibited.
- `required`: `true` or `false`. A missing required file fails handoff; explicitly record missing optional files.
- `role`: this file's purpose in the handoff.
- `lock_id`: relevant timeline lock ID; blank if not applicable.
- `size_bytes`: actual bytes, not rounded KB/MB.
- `sha256`: lowercase 64-digit hexadecimal SHA-256 of file contents.
- `notes`: optional notes without private credentials or unrelated personal information.

Do not list the manifest itself, avoiding self-reference. Include it with the package. The sender must provide final ZIP byte count and SHA-256 in a receipt outside the ZIP for receiver preflight comparison. Manifest hashes validate individual internal files.

<a id="交接前检查"></a>
## Sender checks

1. Define handoff scope, recipient, purpose and current valid `lock_id`.
2. List task-required files individually, not just “the whole folder.”
3. Confirm every required file exists within the handoff root.
4. Calculate each file's bytes and SHA-256 and write the manifest. Hash the actual final files to be packaged; do not copy old log values.
5. Verify locked sources: actual audio/working-SRT SHA-256 must match `voice/timeline-lock.md` and Timeline Engine configuration. Artifacts sharing a `lock_id` must explicitly map to those inputs.
6. After creating the ZIP, check structure with existing tools and record the ZIP's own bytes and SHA-256.
7. Deliver manifest, archive and receipt together. A handoff message may serve as receipt; identify ZIP filename, bytes, SHA-256, manifest version, lock ID and delivery scope.

<a id="接收方检查"></a>
## Receiver checks

1. Compute the received ZIP's SHA-256 first.
2. Compare it with the sender's receipt. A missing receipt, missing ZIP SHA-256 or mismatch fails preflight.
3. List ZIP members and inspect paths/structure. Member paths must remain within package root. Absolute paths, drive-letter paths, traversal such as `..`, duplicate paths or members resolving to the same destination fail preflight.
4. Compare manifest against members and confirm each required file is a regular file. Record missing optional files. Report unregistered files and confirm scope first.
5. Extract into a new empty directory only after all preflight checks pass. Any preflight failure means HANDOFF BLOCKED: report the reason; do not extract or overwrite an existing directory.
6. After extraction, verify every file's bytes, SHA-256 and applicable `lock_id`. Recompute locked-input hashes and cross-check lock records and Timeline Engine configuration.
7. Mark HANDOFF VERIFIED only after both preflight and post-extraction checks pass. On failure, mark HANDOFF BLOCKED, report affected files and expected/actual values, and stop dependent production.

<a id="哈希不一致的排查顺序"></a>
## Hash mismatch investigation order

1. Confirm the same path, version and lock ID are being compared.
2. Check whether files were re-exported, edited, transcoded or line-ending-converted after manifest generation.
3. Confirm the hash covers the intended source, working copy, extracted file or render artifact.
4. Check for confusing ZIP hashes with internal file hashes or file size with hash evidence.
5. Recompute from actual files; never manually change expected hashes to “remove” differences.
6. If the source changed, create a new version/lock and regenerate affected outputs; preserve old records for traceability.

<a id="失败处理"></a>
## Failure handling

- Missing required file, hash mismatch, damaged ZIP or inconsistent locked input: block handoff.
- Missing optional file: may proceed, but document it in the handoff report.
- Unlisted file: classify and confirm inclusion first.
- Unknown provenance/purpose: preserve and request clarification; do not delete.
- Repackaging after failure creates new manifest/package versions without overwriting earlier delivery records.

<a id="当前实现边界"></a>
## Current implementation boundary

This standard defines process and evidence formats; it does not claim an automated manifest generator or validator exists. Initially use system ZIP/SHA-256 tools and manual inventory comparison. Evaluate automation only after collecting multiple real handoff failures. If developed, first demonstrate existing tools are insufficient and use synthetic fixtures for missing files, altered contents, extra files, traversal, duplicate paths and ZIP damage.
