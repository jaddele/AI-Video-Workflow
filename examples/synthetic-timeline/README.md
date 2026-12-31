<a id="合成时间轴演示"></a>
# Synthetic timeline demo

> English (canonical) | [简体中文](zh-CN/README.md)

The example uses only script-generated 440 Hz test tone and two fictional English subtitles, with no recording or external assets. It demonstrates timeline generation, validation and visuals computed at arbitrary times; it does not generate video.

Run `python generate.py` in this directory. Minimum Python is 3.10; FFmpeg/ffprobe must be on PATH. See [installation and verification](../../docs/21-install-and-verify.md). The script creates `generated/`, generates inputs/four outputs and runs `--check`. It rejects an existing directory to avoid overwrite; use `python generate.py --output <new unused path>` instead. The browser page uses default `generated/`; after generation, open `index.html` and drag the slider in arbitrary order to observe subtitles/dot. The audio is a pure tone; check playback volume first.

The example does not read private samples. `generated/` is excluded by `.gitignore`. `generate.py` creates audio/subtitles locally; `index.html` graphics/code are repository-specific and depend on no third-party assets/code.

<a id="v2-候选与分镜"></a>
## v2 candidate and storyboard

From root, run `python examples/synthetic-timeline/generate.py --v2 --output examples/synthetic-timeline/generated`. It creates synthetic audio/subtitles, complete v2 candidate, storyboard-example copy and shots.json, then revalidates each output group. The old browser demo still uses the default v1 run.

To verify from an empty working directory, replace the repository path with your clone location. The output directory must not exist.

```
python <repo>/examples/synthetic-timeline/generate.py --v2 --output demo-v2
python <repo>/timeline-engine/timeline_engine.py --config demo-v2/config.json --check
python <repo>/timeline-engine/storyboard.py --storyboard demo-v2/storyboard.md --candidate demo-v2/candidate-v01 --lock-id synthetic-example --fps 30 --check-output demo-v2/shots.json
```

Expect two subtitles, two shots and 90 frames. Shot ranges `[0, 38)` and `[38, 90)` join over three seconds. The generator writes `config.json`, `storyboard.md`, `candidate-v01/artifacts/` and `shots.json`; audio is a locally generated test tone only. The [measured configuration example](config-v2.reference.json) and [measured shots example](shots-v2.reference.json) illustrate structure. Actual validation uses the candidate/storyboard from the same run; media-tool versions can affect binary digests.

For existing-output errors, choose a new directory. If media tools are missing, check both commands in the current terminal. For `--check`/`--check-output` failures, check candidate, lock ID, FPS and input hashes, using the same generation's files. Re-export edited storyboards before read-only checking.

## Test-only approved v2 path

The default `--v2` run remains unapproved: it writes no approval record and leaves `approval_sha256` null. To exercise the existing production consistency checks with a clearly synthetic fixture, use a new output directory:

```
python <repo>/examples/synthetic-timeline/generate.py --v2 --with-approval --output demo-v2-approved
python <repo>/timeline-engine/timeline_lock.py --approval demo-v2-approved/approval.json --audio demo-v2-approved/synthetic.wav --srt demo-v2-approved/synthetic.srt --candidate demo-v2-approved/candidate-v01 --fps 30
python <repo>/timeline-engine/storyboard.py --storyboard demo-v2-approved/storyboard.md --candidate demo-v2-approved/candidate-v01 --lock-id synthetic-example --fps 30 --require-approval --approval demo-v2-approved/approval.json --audio demo-v2-approved/synthetic.wav --srt demo-v2-approved/synthetic.srt --check-output demo-v2-approved/shots.json
```

`--with-approval` requires `--v2`; invalid combinations fail before creating outputs. The generator creates `approval.json` against the existing [approval Schema](../../resources/timeline-lock-approval.schema.json), explicitly labeling its approver and evidence as synthetic and using a fixed fixture timestamp. It runs Timeline Lock verification, exports and rechecks with `--require-approval`, calls `load_production_shots`, and directly consumes the returned shot intervals and Cue references. Expect `S01: [0, 38)` with `C0011`, `S02: [38, 90)` with `C0024`, and `SYNTHETIC_TESTED: loader consumed 2 shots; 90/90 frames; no rendering` in the output.

The fixture proves consistency and loader-return consumption only at synthetic evidence level 4 (L4). It is not a real approver, Creator authorization, identity authentication, renderer or real full-production evidence level 6 (L6). Real production still requires the project's authorized approval process. Approval/input mismatches are rejected by the existing verifier/loader; existing output directories are never overwritten. Use the same run's authoritative inputs, retain validated snapshots or revalidate before use, and never substitute this test fixture for project approval.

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
