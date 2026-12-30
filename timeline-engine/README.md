# Timeline Engine

> English (canonical) | [简体中文](README.zh-CN.md)

Generate WAV, SRT, browser JavaScript and a Markdown lock report from locked audio/SRT over the same interval. This module contains no recording or subtitle assets.

<a id="依赖"></a>
## Dependencies

- Minimum Python 3.10, standard library only. The v0.2.0 [GitHub Actions run 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) passed Python 3.10/3.11/3.14 on Ubuntu 24.04 and Windows Server 2022; 3.12/3.13 are outside the matrix. Tests use synthetic data; real-media end-to-end production needs separate validation. See [installation and verification](../docs/21-install-and-verify.md).
- Installed `ffmpeg` and `ffprobe` on PATH. No Python package installation is needed. FFmpeg-supported audio formats can be inputs; use the first audio stream. Output is PCM 16-bit WAV retaining input channel count/sample rate.
- Pin FFmpeg version/build for byte-reproducible outputs and `--check`; decoding or WAV metadata may vary between versions.

<a id="使用"></a>
## Usage

1. Copy `config.example.json` to your configuration and set input paths, both SHA-256 hashes, sample rate, extraction range and four output paths. Relative `--config` paths resolve from the command's working directory; audio/SRT/output paths **inside** configuration resolve from the configuration's directory regardless of launch directory. Absolute paths are also supported. Example hashes are placeholders and cannot run unchanged. PowerShell `Get-FileHash <file-path> -Algorithm SHA256` computes hashes.
2. Run `python timeline_engine.py --config path/to/config.json`. Default behavior creates new outputs only and rejects generation if any output exists; explicitly requested overwrite uses `--force`. Input, configuration and output paths must all differ.
3. Run `python timeline_engine.py --config path/to/config.json --check`. It regenerates in the system temporary directory and compares bytes without creating/changing configuration, inputs or outputs. Missing/mismatched files exit nonzero. `--check` and `--force` are mutually exclusive.
4. Run `python -m unittest discover -s tests -v`. Tests synthesize audio/subtitles only in system temporary directories.

Top-level, source and clip configuration uses documented keys. Unknown keys fail with field location before media reads/output writes. v2-only clip keys belong only in v2. If old configurations contain previously ignored typos, confirm intent before correcting fields.

<a id="时间和字幕规则"></a>
## Time and subtitle rules

- `startMs` and `endMs` share audio/source-SRT milliseconds over `[startMs, endMs)`. Both boundaries must fall exactly on samples; source audio must be long enough; `sampleRate` must equal actual source sample rate. Audio trims by samples without resampling.
- SRT uses UTF-8, optionally BOM. Each block has a unique positive integer sequence, `HH:MM:SS,mmm --> HH:MM:SS,mmm` and at least one text line; blank lines separate blocks. Long hour counts and multiline subtitles are supported; style tags are plain text. Timing lines do not support position properties or WebVTT settings. The whole file must be sorted by start, valid and nonoverlapping. See [pre-lock normalization](#pre-lock-subtitle-normalization). Subtitles entirely outside the interval are ignored; any intersecting subtitle crossing either boundary fails, requiring extraction-range or source-subtitle adjustment. Select at least one complete subtitle. Output renumbers from 1, retaining source sequence in JavaScript/report.
- `markersMs` is a strictly time-increasing array of `{ "name": "...", "timeMs": 0 }`, relative to extraction start and within `[0, endMs - startMs)`, with unique names. It may be omitted/empty. Consumers iterate the array without relying on object-key order.
- JavaScript assigns `window.sampleTimeline` with `lockId`, `durationMs`, ordered `markersMs` and `cues`. Subtitles contain `sourceId`, `cueId`, `startMs`, `endMs`, `text`. The report records input/output hashes and sample interval, without source paths or subtitle text in the report.
- These are v1-compatible interfaces. Four outputs are individually staged/validated before publication; catchable write failures roll back that publication. Concurrent engine writes to the same paths are rejected. Separate legacy files are not one atomic transaction: forced termination may leave partial files, `.timeline-lock` or `*.timeline-*` staging backups. Confirm the process exited and check the original candidate before handling leftovers attributable to that failure. Use v2 below for formal candidates.

<a id="v2精确时间与完整候选"></a>
## v2: exact time and complete candidates

Retain `lockId` and hashed `source`, add `"schemaVersion": 2`, and replace these sections:

```json
{
  "clip": {"sampleRate": 44100, "startSample": 0, "subtitleBoundary": "strict"},
  "output": {"candidateDir": "output/candidate-v01"}
}
```

- `startSample` (inclusive) and `endSample` (exclusive) are source sample indices. Alternatively use `startMs` / `endMs`, independently mapping each boundary to `ceil(ms × sampleRate / 1000)`; adjacent clips share boundaries without gaps/duplication, with forward rounding error under one sample. Do not mix the two field groups. Omitted start means 0; omitted end decodes to EOF, preserving sub-millisecond tails. An explicit end beyond audio fails. `durationMs` rounds up exact local sample duration; do not infer sample count or full-video frame count from it.
- Default `strict` rejects subtitles crossing **actual sample boundaries**; explicit `clip` takes intersections. Empty working SRT, still hashed, and audio intervals without subtitles may produce empty subtitle files without changing sources. Overlaps anywhere in source SRT report conflicting sequence numbers.
- `timeline.json` and browser `window.sampleTimeline` retain `cueId` (local order), `sourceId` (source SRT sequence) and local `startMs`/`endMs`. v2 adds `sourceCueId` (source sequence 17 becomes `C0017`, referenced with `lockId`), `localIndex`, original `sourceStartMs`/`sourceEndMs`, `clipped` and `clip` sample interval. Exact local interval is source subtitle intersected with `[startSample, endSample) / sampleRate`, minus clip start. Compatible integer-millisecond endpoints each round up, error under 1 ms. Subtitles projected to zero width remain only in the timeline; SRT consecutively numbers actual emitted rows.
- `candidateDir/artifacts/` is the only complete downstream candidate, containing WAV, SRT, JS, report, `timeline.json`, and `manifest.json` with bytes/SHA-256 for five artifacts. The tool stages/validates on the same filesystem, reserves a never-used candidate directory and publishes complete artifacts by directory rename. `--check` validates the manifest and regenerates for comparison; v2 prohibits `--force`. On interruption, a directory without `artifacts/` or adjacent `.candidate-name.staging-*` is uncommitted output. Existing successful versions are unaffected; retry under a new candidate name. Handle failed-version leftovers only after confirming no process remains. This commit boundary does not guarantee power-loss durability.
- v1 paths, fields and valid historical configurations remain unchanged. Rollback/exclusive publication use local filesystem operations. v1 exclusive creation and default storyboard JSON publication require hard-link support, such as NTFS or common Linux local filesystems.

<a id="校验分镜与导出渲染区间"></a>
## Validate storyboard and export render intervals

First generate a complete v2 candidate starting at 0 with no explicit end, then run (omit `--output` to validate only):

```bash
python storyboard.py --storyboard project/storyboard.md --candidate output/candidate-v01 --lock-id L01 --fps 30 --output project/shots.json
```

`storyboard.md` is the sole editable shot source; only the existing `shot_id | start_ms | end_ms | cue_ids` main table is parsed. Use lock-approved `--lock-id` and `--fps`, supporting `30000/1001`. For machine cross-checking, additionally provide `--approval`, `--audio`, `--srt`; the candidate supplies exact sample duration/source subtitle intervals. Primary shots sequentially cover `[0, ceil(samples × 1000 / rate))`, listing all intersecting source Cue IDs; `—` means none. Each frame boundary is `ceil(ms × fps / 1000)`, capped at `ceil(samples × fps / rate)`, right-exclusive and rejecting zero-frame shots. `shots.json` is derived; explicitly use `--force` for regeneration/replacement.

<a id="校验已有的-shotsjson"></a>
### Validate existing shots.json

Downstream reads the shot table under the [shots.json structure](../resources/shots.schema.json). Use the [storyboard example](../examples/synthetic-timeline/storyboard-v2.md) for integration validation. Before consumption, replace `--output project/shots.json` above with `--check-output project/shots.json` to rederive from current Markdown, candidate, lock_id and approved frame rate. Differences exit nonzero without changing the file. Time/frame ranges are half-open; Cue IDs map to candidate sourceCueId.

Structural validation covers types/fields; CLI additionally checks candidate manifest, shot coverage, frame boundaries and Cue intersections. v2 declares `cue_id_namespace = sourceCueId` and includes candidate-manifest and approval-record SHA-256. Legacy calls without sidecars produce `approval_sha256: null`. The same Schema reads legacy v1 shots; read-only revalidation is possible when historical Cue order meets the current contract. Generate new v2 files when sidecar binding is required. Keep assets, descriptions, screen text, SFX and creative production notes in storyboard.md, retrieved by shot_id. Synthetic consumer tests verify reading/location; actual HyperFrames/GSAP integration still requires project acceptance.

<a id="锁定前字幕规范化"></a>
## Pre-lock subtitle normalization

Original SRT remains read-only. Resolve overlaps manually before locking and save a separate working SRT. Duration alignment may alter reading rhythm; splitting may alter segmentation/reveal timing; merging may alter speaker distinction/context; omission loses information. Editors review and justify these choices. For truly simultaneous dialogue, the Director first decides whether one line becomes a visual annotation. This single-track engine generates candidates from valid working SRT.

```text
python timeline-engine/subtitle_preflight.py --working voice/transcript-v02.srt --original voice/original.srt --map voice/cue-map-v02.json
```

Mapping JSON uses `schema_version: 1`, `original_sha256`, `working_sha256` and `cues`. Each original sequence appears exactly once in `cues`; row fields are `original_id` (positive integer), `working_ids` (time order) and `reason`. One-to-many means split; several originals mapping to one working ID means merge; an empty array means explicit deletion. Every working sequence needs provenance. Each mapping normally has positive-length time intersection with the original Cue; for fully shifted timing, record manual review with traceable `timing_evidence`. The tool checks intersections, references and actual hashes. Editors compare original text/audio to confirm split/merge/edit semantics and rhythm. A single-track file without editorial mapping can use only `--working` for syntax/overlap checks. Post-lock working-SRT changes need a new version and renewed approval.

<a id="timeline-lock-批准侧车"></a>
## Timeline Lock approval sidecar

Create separate JSON from project-authorized approval records; see [approval Schema](../resources/timeline-lock-approval.schema.json). `duration` is positive rational seconds; `fps` also uses `numerator`/`denominator`. Record per-channel PCM frames as `sample_count`, sample rate and channels. Optional `pcm_bit_depth` is source integer-PCM container depth, one of 8, 16, 24, 32. Dates use timezone-qualified ISO 8601. Source audio must be integer PCM WAV supported by the selected Python wave module. Existing v1 sidecars may omit depth; file format is still checked. Approver fields/evidence references come from an actually authorized process; CLI checks only structural, file and numeric consistency.

```text
python timeline-engine/timeline_lock.py --approval voice/approval.json --audio voice/source.wav --srt voice/work.srt --candidate output/candidate-v01 --fps 30000/1001
python timeline-engine/storyboard.py --storyboard storyboard.md --candidate output/candidate-v01 --lock-id L01 --fps 30000/1001 --approval voice/approval.json --audio voice/source.wav --srt voice/work.srt --output shots.json
```

Lock validation is read-only. It checks actual WAV length/sample structure, both source hashes, candidate manifest, actual clipped WAV, duration and Cue mapping. The candidate must be continuous 16-bit PCM, compared sample by sample with approved source extraction under the engine's current integer conversion rules. Replacing same-spec audio and recalculating the candidate manifest still fails. This covers mechanical consistency; sidecar/candidate form independent digests referenced by shots, without circular signatures. Storyboard export requires a full-length v2 candidate. Legacy engine v1/historical v2 candidates retain their reading paths; existing v2 can separately validate a sidecar without rewriting the candidate; legacy v1 keeps original CLI `--check`. Project-authoritative evidence establishes approval. Schema files support structural review; CLI uses standard-library field/cross-file checks without fetching JSON Schema online.

<a id="进程与兼容性"></a>
## Processes and compatibility

Media probing times out after 60 seconds; audio generation after 1800. Errors include external exit code/timeout and available stderr tail. Compare existing derived shots with `--check-output` first; use `--force` only after confirming replacement, otherwise choose a new path.

<a id="许可证"></a>
## License

Repository-owned code uses root [MIT License](../LICENSE), copyright holder Jared. FFmpeg/ffprobe are not bundled and retain their own licenses; see [third-party notices](../THIRD_PARTY_NOTICES.md).

## Production approval boundary


Use storyboard.py with --require-approval and all of --approval, --audio and
--srt for production. The approval record must come from the project's
authorized approval process. The verifier checks consistency and hashes,
and cannot authenticate the approver's identity. Synthetic examples can
omit approval and produce a null approval_sha256. Such exports cannot be
loaded by load_production_shots. Production consumers should use that
function with the authoritative inputs and consume its returned data.

Candidate validation captures file contents and identities, checks the
derived captions and report against the same generation functions, and
rechecks the paths before returning. Consumers must use the validated
snapshot or revalidate before use. Files can change after validation.
Directory checks cover the candidate root, artifacts and their direct
files. Windows reparse points and POSIX symlinks are rejected. Parent
directories outside the candidate root remain the caller's responsibility.
