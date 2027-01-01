# AI Video Workflow

> English (canonical) | [简体中文](README.zh-CN.md)

A video-production workflow for creators and collaborators, from topics, scripts, art direction and timelines through storyboards, samples and review. The Creator decides content and visual direction; the workflow is not tied to an agent platform.

This repository provides production standards, templates and timeline preprocessing tools for validated WAV, subtitles and storyboard data. Complete video rendering requires a separately configured downstream production environment.


Documentation maintenance: [language policy](docs/DOCUMENTATION_LANGUAGE_POLICY.md) · [complete bilingual index](docs/DOCUMENTATION_INDEX.md) · [historical originals guide](docs/HISTORICAL_MATERIALS.md).


<a id="正式版本"></a>
## Formal versions

[**v0.2.0**](https://github.com/jaddele/AI-Video-Workflow/releases/tag/v0.2.0) is the latest formal Release and the only recommended version.

The [historical v0.1.0 Tag](https://github.com/jaddele/AI-Video-Workflow/tree/v0.1.0) remains available for reference.

<a id="快速开始"></a>
## Quick start

<a id="1-单人-lite-路径portable-mode默认"></a>
### 1. Solo Lite route (Portable Mode, default)

**Brief → Script → Timeline Lock → v2 Candidate → Storyboard → shots.json**

1. Use [Brief](templates/VIDEO_BRIEF.md) and [Script](templates/SCRIPT.md) to establish goals, audience, script and intended recording version. Complete applicable content review and confirmation before recording.
2. Preserve original recording/SRT; record approved frame rate, input hashes and [Timeline Lock](templates/TIMELINE_LOCK.md). Generate a candidate from locked inputs with [Timeline Engine v2](timeline-engine/README.md#v2-exact-time-and-complete-candidates).
3. Write the [Storyboard](templates/STORYBOARD.md) against locked duration, then use the [storyboard export command](timeline-engine/README.md#validate-storyboard-and-export-render-intervals) to generate/validate shots.json. Recheck affected locks, candidates and storyboard after revisions.
4. One person can complete these steps. Enable corresponding full-workflow records below when actual collaboration, paid tools or independent acceptance requires them.

Follow [installation and verification](docs/21-install-and-verify.md) to prepare Python 3.10 or newer, FFmpeg and ffprobe on PATH. Verify all three commands, then run the synthetic example from repository root.

```text
python --version
ffmpeg -version
ffprobe -version
python examples/synthetic-timeline/generate.py --v2 --output examples/synthetic-timeline/generated
```

The command creates a new directory, v2 candidate and shots.json, and revalidates outputs. Choose a new unused output path for reruns. Manual workflows can use these docs and CLI directly. For Skills, choose the host under [installation, discovery and activation](docs/21-install-and-verify.md#skill-installation-discovery-and-activation), then locate production standards from repository root.

<a id="2-独立使用-video-reverse-analysis-skill"></a>
### 2. Standalone Video Reverse Analysis Skill

Copy the entire [Video Reverse Analysis Skill](skills/video-reverse-analysis) directory, including `references/`, into an authorized location. Load it through the platform's supported mechanism or provide its `SKILL.md` path directly. Supply authorized video, analysis question, allowed operations and report directory. The Skill reads its [report format](skills/video-reverse-analysis/references/report-format.md) from its own directory; no production repository, private memory or production preflight is required.

<a id="3-使用完整制作工作流portable-mode默认"></a>
### 3. Full production workflow (Portable Mode, default)

1. Read root [AGENTS.md](AGENTS.md). Use public standards, templates and current project files; do not look for private memory, other conversations or personal data. Missing private memory is not a blocker. The Creator determines goals, authorization and final acceptance; the Producer organizes the project, coordinates resources, implements engineering and retains technical evidence; the Director owns topics, narrative, factual presentation, visuals and sound; the Reviewer independently verifies risks and acceptance evidence. Record absent independent review honestly.
2. The Director enters through [Director Read First](docs/DIRECTOR_READ_FIRST.md) and identifies the current stage under [production workflow and gates](docs/02-production-workflow.md). Before production or stage handoff, fill the [preflight record](templates/PREFLIGHT_REPORT.md) under [production preflight](docs/16-production-preflight.md). Copy [templates](templates) into a separate episode working directory as needed.
3. The Producer loads [Video Workflow Skill](skills/video-workflow/SKILL.md) through the current platform's supported method or direct path. When episode production needs reverse analysis, use [Integrated Production](skills/video-reverse-analysis/SKILL.md#integrated-production) within existing gates.
4. Use [Timeline Engine](timeline-engine/README.md) to turn locked audio/SRT into audio segments, subtitles, JavaScript and reports. Requires Python 3.10 or newer plus local FFmpeg/ffprobe; the engine uses the Python standard library. Existing outputs are rejected by default; explicitly authorized overwrite uses `--force`. `--config` is relative to the launch directory; paths inside configuration are relative to its own directory.
5. The [capability discoverer](tools/capability_discovery.py) defaults to the public catalog and public search cache: `python tools/capability_discovery.py "motion graphics" --offline`. Remove `--offline` after network authorization; only a catalog miss searches public GitHub candidates. It does not read private memory.
6. Use the [synthetic demo](examples/synthetic-timeline/README.md) to verify generation and nonsequential seek. It demonstrates timeline interaction, not a finished-video renderer.
7. Manage actual tools/assets under [cost and permission](docs/05-cost-and-permission.md) and [license and attribution](docs/09-license-and-attribution.md).

<a id="4-可选的私人记忆扩展personal-mode"></a>
### 4. Optional private memory extension (Personal Mode)

For personalized context, authorize your own private Git remote in the host and maintain its manifest under the [integration contract](docs/19-personal-memory-integration.md). Missing/disabled manifest retains Portable Mode. Remote unavailability blocks only work actually dependent on private context. Local cache does not enable recovery. See [governance](docs/18-knowledge-evolution-governance.md) for public contributions/version maintenance.

Other entry points: [public future roadmap](docs/FUTURE_DEVELOPMENT_BACKLOG.md) · [audio direction and sound design](docs/14-audio-direction-and-sound-design.md) · [audio plan](templates/AUDIO_PLAN.md) · [Creator voice profile](docs/13-creator-voice-profile.md) · [profile template](templates/CREATOR_VOICE_PROFILE.md) · [resource map](docs/04-resource-map.md) · [project/failure memory](docs/11-workflow-memory.md) · [audience interaction and suspense](docs/12-audience-interaction-design.md) · [quality gates](docs/08-quality-gates.md) · [real project consumer acceptance](docs/22-real-consumer-acceptance.md) · [handoff integrity](docs/15-handoff-integrity.md) · [handoff manifest](templates/HANDOFF_MANIFEST.csv) · [file provenance](MANIFEST.md) · [historical evidence and notices guide](docs/HISTORICAL_MATERIALS.md).

Maintainers follow [code review and release gates](docs/20-code-review-and-release-gates.md), recording separate PR-head, test-merge and actual main-Push evidence.

<a id="本地验证与-ci"></a>
## Local validation and CI

From repository root, run `python -B tools/ci_tests.py workflow` and `python -B tools/ci_tests.py timeline`. The latter preflights FFmpeg/ffprobe. [Installation and verification](docs/21-install-and-verify.md) covers media tools on three platforms and the effect of missing tools. See [example instructions](examples/synthetic-timeline/README.md#v2-candidate-and-storyboard) for step-by-step synthetic revalidation.

The public v2 example uses a 440 Hz synthetic tone, two fictional subtitles and two shots (90 frames) to validate timeline-candidate and storyboard generation/checking. Some Skill checks are text assertions only: `video_reverse_analysis` checks do not execute video reverse analysis. Workflow results cover only suite checks.

[Python tests](.github/workflows/python-tests.yml) is the authoritative CI entry. It distinguishes behavioral, integration, Schema-contract and documentation checks. Minimum Python is 3.10. The v0.2.0 commit 36f0474db20396773c93b3e973891d7194e8e5e2 [main Push run 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) passed all six hosted jobs: Python 3.10, 3.11 and 3.14 on Ubuntu 24.04/Windows Server 2022. Python 3.12/3.13 are outside that matrix.

<a id="当前边界"></a>
## Current boundaries

Timeline Engine tests use synthetic data. Public end-to-end production validation on real narration and long media remains outstanding. Existing samples use historical configuration/JavaScript interfaces; compatibility with the new engine needs separate validation. This repository contains no private samples or third-party project code/assets and provides no Asset Manager or Motion Engine.

<a id="许可证"></a>
## License

The Creator selected [MIT License](LICENSE) for repository-owned content, with `Copyright (c) 2026 Jared`. Python, FFmpeg/ffprobe and linked candidate tools retain their own licenses; see [third-party notices](THIRD_PARTY_NOTICES.md). Nine catalog projects have upstream README/license review; eleven remain candidates. Review does not mean testing in this workflow.

Browser visual acceptance and official Skill validation still lack public evidence. See the [historical evidence guide](docs/HISTORICAL_MATERIALS.md) for earlier validation scope.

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
