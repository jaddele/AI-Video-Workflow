<a id="文件清单与来源"></a>
# File inventory and provenance

> English (canonical) | [简体中文](MANIFEST.zh-CN.md)

The table records tracked and non-ignored new files in the review candidate by path, including the documentation localization additions. Historical provenance is assigned to each file. Untracked runtime directories, dependencies, private memory and production assets are excluded from the public archive.

| File | Provenance and purpose |
| --- | --- |
| `.gitattributes` | Entry/ignore rules; excludes local private `.workflow-memory/`; pins LF only for the historical ledger Schema |
| `.github/workflows/python-tests.yml` | Authoritative CI for the authorized candidate, with pinned Actions and media tools. Six-cell configuration and actual runs are recorded separately |
| `.gitignore` | Entry/ignore rules; excludes local private `.workflow-memory/`; pins LF only for the historical ledger Schema; copied unchanged from standalone Timeline Engine |
| `AGENTS.md` | Public default mode, optional personal recovery, role split and production authorization boundaries; entry through `README.md` and `docs/02-production-workflow.md` |
| `FINAL_RELEASE_REPORT.md` | Organization, inspection and release-preparation record |
| `LICENSE` | Complete standard MIT License; Copyright (c) 2026 Jared |
| `MANIFEST.md` | Source delivery inventory, provenance and exclusions for this repository |
| `PRIVACY_LICENSE_REVIEW.md` | Organization, inspection and release-preparation record |
| `README.md` | Public workflow entry, development environment and usage boundaries |
| `RELEASE_READINESS.md` | Organization, inspection and release-preparation record |
| `REVIEW_MATRIX.md` | Local engineering evidence and boundaries for remote/production acceptance |
| `THIRD_PARTY_NOTICES.md` | Licensing boundaries for required external tools and linked-only candidates |
| `docs/01-product-charter.md` | Rewritten from design-pack v0.2 charter, removing personal preferences and implications of unimplemented capabilities |
| `docs/02-production-workflow.md` | Design-pack v0.2 production workflow; retains production stages/quality rules, references V0.2 independent review/roles, and adds stages, criteria and stop conditions for four P0 items |
| `docs/03-visual-language.md` | Rewritten from design-pack v0.2 visual language to support per-episode choices |
| `docs/04-resource-map.md` | Resource map, machine-readable catalog, upstream review evidence, low-token local-first discovery and GitHub caching |
| `docs/05-cost-and-permission.md` | Design-pack v0.2 cost/permission rules; uses V0.2 worktree episode ledger section; quota thresholds come from private project targets |
| `docs/06-engine-routing.md` | Tool selection, one-command local-first discovery, search caching and agent token/attention budget |
| `docs/07-repository-structure.md` | Rewritten from actual candidate structure and design-pack episode-directory principles |
| `docs/08-quality-gates.md` | Design-pack v0.2 quality rules; retains production stages/quality standards, references V0.2 independent review/roles, and adds stages, criteria and stop conditions for four P0 items |
| `docs/09-license-and-attribution.md` | Design-pack v0.2 license rules with private project names removed |
| `docs/10-voice-and-timeline.md` | Design-pack v0.2 audio/timeline rules, supplemented with current engine input limits |
| `docs/11-workflow-memory.md` | Local project/failure memory formats, retrieval, privacy and lifecycle rules |
| `docs/12-audience-interaction-design.md` | Short-video interaction/suspense based on information gaps, prediction, expectation reversal and narrative payoff |
| `docs/13-creator-voice-profile.md` | Optional Creator writing-sample analysis, calibration, reuse/privacy; Director uses existing text analysis without new analyzer/dependencies |
| `docs/14-audio-direction-and-sound-design.md` | Existing-asset BGM analysis, narrative music structure, SFX matching, mixing and licensing; lightweight tools and open-source candidate boundaries |
| `docs/15-handoff-integrity.md` | Cross-agent/directory inventory, ZIP structure, SHA-256 and locked-source verification; first pass reuses system tools without a new validator |
| `docs/16-production-preflight.md` | Adopts committed V0.2 preflight/forms, references production SHA-256 handoff rules, adds current gates and private-memory freshness |
| `docs/17-continuous-review-and-delivery.md` | Retains continuous review/delivery rules; checks applicable persistence, reviews cleanup separately, distinguishes public contribution from authorized private retrospective |
| `docs/18-knowledge-evolution-governance.md` | Public process and engineering rules |
| `docs/19-personal-memory-integration.md` | Public process and engineering rules |
| `docs/20-code-review-and-release-gates.md` | Code review, recommended branch protection and release gates |
| `docs/21-install-and-verify.md` | Three-platform Python/FFmpeg installation/verification, host Skill installation, discovery and activation |
| `docs/22-real-consumer-acceptance.md` | Real project consumer acceptance steps and evidence-level boundaries; no built-in renderer or claim of public production reproducibility |
| `docs/DIRECTOR_READ_FIRST.md` | Adopts V0.2 worktree role contract, adds fact-checking, manual listening, integrity responsibilities and cross-linked entries; detailed review follows quality rules |
| `docs/FUTURE_DEVELOPMENT_BACKLOG.md` | Public sanitized deferred directions, risks, metrics and reopening conditions; no claim of implemented capabilities and no private developer memory |
| `examples/synthetic-timeline/README.md` | Synthetic v1/v2 examples, output boundaries and read-only revalidation |
| `examples/synthetic-timeline/config-v2.reference.json` | Measured configuration/shots examples from an actual synthetic v2 example run |
| `examples/synthetic-timeline/generate.py` | Repository synthetic example generator. v1 source existed in E2-B reference commit; later remediation added v2 |
| `examples/synthetic-timeline/index.html` | Synthetic v1 interactive demo entry |
| `examples/synthetic-timeline/shots-v2.reference.json` | Measured configuration/shots examples from an actual synthetic v2 example run |
| `examples/synthetic-timeline/storyboard-v2.md` | Storyboard example for a synthetic v2 candidate |
| `resources/capability-catalog.json` | 20 projects; 9 include upstream review on 2026-12-17, 11 remain candidates; no third-party code/assets |
| `resources/capability-catalog.schema.json` | Machine-readable capability catalog JSON Schema added in this work |
| `resources/failure-memory.schema.json` | Local private project/failure memory JSON Schema; actual records stay outside the repository |
| `resources/personal-memory-integration.schema.json` | Public data/interface Schema |
| `resources/production-cost-ledger-v1.schema.json` | Historical compatibility Schema for `ledger_version` `1.0.0`, retaining original rules. See [version selection and migration](docs/05-cost-and-permission.md). |
| `resources/production-cost-ledger.schema.json` | Current Schema for new ledgers with `ledger_version` `2.0.0`. |
| `resources/project-memory.schema.json` | Local private project/failure memory JSON Schema; actual records stay outside the repository |
| `resources/shots.schema.json` | v1/v2 derived storyboard JSON contract |
| `resources/timeline-lock-approval.schema.json` | Timeline Lock approval sidecar structure |
| `skills/video-reverse-analysis/SKILL.md` | Original work under Director-approved C01–C12 and E2-B scope; standalone analysis, on-demand production invocation and common report; synthetic text examples |
| `skills/video-reverse-analysis/references/report-format.md` | Original work under Director-approved C01–C12 and E2-B scope; standalone analysis, on-demand production invocation and common report; synthetic text examples |
| `skills/video-workflow/SKILL.md` | Written/iterated for workflow and user requirements; local-first discovery/candidate review without third-party Skill copies; retains production tool/memory principles, V0.2 root resolution/gates and approved P0 integration |
| `templates/ASSET_MANIFEST.csv` | Design-pack v0.2 lock, tool and rights registration template |
| `templates/AUDIO_PLAN.md` | Per-episode music candidates, scheduling, SFX, mix, rights and listening records; based on production template/EP005 requirements, with preselection, post-lock Beat Map, listening and visual validation |
| `templates/CODE_RELEASE_SIGNOFF.md` | PR/merge CI, independent sign-off, joint acceptance and recommended-version evidence |
| `templates/CREATOR_VOICE_PROFILE.md` | Blank generic Creator narration profile; completed personal profiles stay locally private, never publicly committed |
| `templates/DEPENDENCY_MANIFEST.csv` | Design-pack v0.2 lock, tool and rights registration template |
| `templates/HANDOFF_MANIFEST.csv` | Cross-agent/directory file inventory recording necessity, purpose, lock_id, bytes and SHA-256 without self-reference |
| `templates/PREFLIGHT_REPORT.md` | Adopts committed V0.2 preflight/forms, references production SHA-256 handoff rules, adds current gates and private-memory freshness |
| `templates/RETROSPECTIVE.md` | Adopts V0.2 worktree retrospective; missing data is `UNKNOWN`; costs reference existing ledger |
| `templates/REVIEW.md` | Design-pack v0.2 topic, narration, art, storyboard/review template; adds actual phone-speaker listening and revision revalidation to production template |
| `templates/SCRIPT.md` | Design-pack v0.2 topic, narration, art, storyboard/review template; expands V0.2 pre-recording review into Retention Audit from production template |
| `templates/STORYBOARD.md` | Design-pack v0.2 topic, narration, art, storyboard/review template; adds key-node Visual Rhythm Map based on production template and V0.2 visual-scope approach |
| `templates/STYLE_GUIDE.md` | Design-pack v0.2 topic, narration, art, storyboard/review template |
| `templates/TIMELINE_LOCK.md` | Design-pack v0.2 lock, tool and rights registration template |
| `templates/TOOL_PLAN.md` | Design-pack v0.2 lock, tool and rights registration template |
| `templates/VIDEO_BRIEF.md` | Design-pack v0.2 topic, narration, art, storyboard/review template |
| `templates/personal-memory-integration.example.yaml` | Production/governance template; completed project records belong in project directories |
| `templates/production-cost-ledger.template.json` | Current `2.0.0` blank ledger, paired with `resources/production-cost-ledger.schema.json`. |
| `tests/test_capability_discovery.py` | Discoverer unit tests using mocked HTTP, temporary caches/private memory; no real networking |
| `tests/test_capability_search.py` | Search unit tests using temporary synthetic catalogs and repository catalog examples |
| `tests/test_ci_tests.py` | Regression blocking test discovery when FFmpeg/ffprobe is absent |
| `tests/test_personal_memory.py` | Public repository automated checks using synthetic/temporary fixtures |
| `tests/test_phase_f2_schema_contracts.py` | Static contracts for Schema identifiers and storyboard versions |
| `tests/test_video_reverse_analysis.py` | E2-B Skill/report structure and evidence-boundary checks using synthetic examples only; not real-video acceptance |
| `tests/test_workflow_memory.py` | Project/failure initialization, retrieval, confidence, archive and CLI tests using temporary directories |
| `timeline-engine/.gitignore` | Candidate implementation, rules or explanatory file |
| `timeline-engine/README.md` | v1/v2 engine use, generation/read-only checks, media-build and Python test evidence |
| `timeline-engine/artifacts.py` | R2 publication/path checks from c5cf80c997ee036ee5632e100d52516f607e4238; local cumulative candidate also includes F.3 approval inputs, snapshots, Manifest and link protection |
| `timeline-engine/config.example.json` | Copied unchanged from standalone Timeline Engine |
| `timeline-engine/storyboard.py` | R2 storyboard validation/export from c5cf80c997ee036ee5632e100d52516f607e4238; 57a2d76cb52f3e9d28165daf36c7615eba6af381 added approved lock ID; currently includes prior F.3 export/consumer validation |
| `timeline-engine/subtitle_preflight.py` | Read-only approval-sidecar, WAV, candidate and subtitle-mapping validation |
| `timeline-engine/tests/test_batch_20261228.py` | Configuration diagnostics, mixed timebase, v1 read-only validation, stale locks and two-process atomic storyboard publication regressions |
| `timeline-engine/tests/test_phase_f2_contracts.py` | Synthetic approval, audio, storyboard, subtitle-mapping and diagnostic regressions |
| `timeline-engine/tests/test_phase_f31.py` | Candidate snapshots, real filesystem links and strict Manifest validation |
| `timeline-engine/tests/test_phase_f32.py` | Candidate snapshots, real filesystem links and strict Manifest validation |
| `timeline-engine/tests/test_reliability.py` | R2 end-to-end/reliability regressions from c5cf80c997ee036ee5632e100d52516f607e4238; 57a2d76cb52f3e9d28165daf36c7615eba6af381 added storyboard lock checks; synthetic fixtures |
| `timeline-engine/tests/test_timeline_engine.py` | Public repository automated checks using synthetic/temporary fixtures |
| `timeline-engine/timeline_engine.py` | Early standalone engine; later cumulative R2 candidate added v2/atomic publication; current worktree retains F.3 derived-content checks and implemented configuration diagnostics |
| `timeline-engine/timeline_lock.py` | Read-only approval-sidecar, WAV, candidate and subtitle-mapping validation |
| `tools/capability_discovery.py` | Standard-library local-first discovery; defaults to public catalog/repository search; local project/failure summaries need explicit enablement; does not install/execute candidates |
| `tools/capability_search.py` | Standard-library offline keyword search; reads local catalog only, without network/install/execution |
| `tools/ci_tests.py` | Behavioral/static contract grouping, FFmpeg preflight and counts |
| `tools/personal_memory.py` | Candidate implementation, rules or explanatory file |
| `tools/workflow_memory.py` | Standard-library project/failure record cache; local initialization, retrieval, record, show and archive without networking |
| `AGENTS.zh-CN.md` | Complete Simplified Chinese reading localization of `AGENTS.md`; same rules and interfaces |
| `MANIFEST.zh-CN.md` | Complete Simplified Chinese reading localization of `MANIFEST.md`; same rules and interfaces |
| `README.zh-CN.md` | Complete Simplified Chinese reading localization of `README.md`; same rules and interfaces |
| `docs/DOCUMENTATION_INDEX.md` | Complete canonical/localized path correspondence |
| `docs/DOCUMENTATION_LANGUAGE_POLICY.md` | Canonical language, complete localization and synchronized review policy |
| `docs/HISTORICAL_MATERIALS.md` | Navigation and scope context for preserved evidence/notices |
| `docs/documentation-map.json` | Language pairs, reviewed LF-normalized content hashes and preserved exceptions |
| `docs/zh-CN/01-product-charter.md` | Complete Simplified Chinese reading localization of `docs/01-product-charter.md`; same rules and interfaces |
| `docs/zh-CN/02-production-workflow.md` | Complete Simplified Chinese reading localization of `docs/02-production-workflow.md`; same rules and interfaces |
| `docs/zh-CN/03-visual-language.md` | Complete Simplified Chinese reading localization of `docs/03-visual-language.md`; same rules and interfaces |
| `docs/zh-CN/04-resource-map.md` | Complete Simplified Chinese reading localization of `docs/04-resource-map.md`; same rules and interfaces |
| `docs/zh-CN/05-cost-and-permission.md` | Complete Simplified Chinese reading localization of `docs/05-cost-and-permission.md`; same rules and interfaces |
| `docs/zh-CN/06-engine-routing.md` | Complete Simplified Chinese reading localization of `docs/06-engine-routing.md`; same rules and interfaces |
| `docs/zh-CN/07-repository-structure.md` | Complete Simplified Chinese reading localization of `docs/07-repository-structure.md`; same rules and interfaces |
| `docs/zh-CN/08-quality-gates.md` | Complete Simplified Chinese reading localization of `docs/08-quality-gates.md`; same rules and interfaces |
| `docs/zh-CN/09-license-and-attribution.md` | Complete Simplified Chinese reading localization of `docs/09-license-and-attribution.md`; same rules and interfaces |
| `docs/zh-CN/10-voice-and-timeline.md` | Complete Simplified Chinese reading localization of `docs/10-voice-and-timeline.md`; same rules and interfaces |
| `docs/zh-CN/11-workflow-memory.md` | Complete Simplified Chinese reading localization of `docs/11-workflow-memory.md`; same rules and interfaces |
| `docs/zh-CN/12-audience-interaction-design.md` | Complete Simplified Chinese reading localization of `docs/12-audience-interaction-design.md`; same rules and interfaces |
| `docs/zh-CN/13-creator-voice-profile.md` | Complete Simplified Chinese reading localization of `docs/13-creator-voice-profile.md`; same rules and interfaces |
| `docs/zh-CN/14-audio-direction-and-sound-design.md` | Complete Simplified Chinese reading localization of `docs/14-audio-direction-and-sound-design.md`; same rules and interfaces |
| `docs/zh-CN/15-handoff-integrity.md` | Complete Simplified Chinese reading localization of `docs/15-handoff-integrity.md`; same rules and interfaces |
| `docs/zh-CN/16-production-preflight.md` | Complete Simplified Chinese reading localization of `docs/16-production-preflight.md`; same rules and interfaces |
| `docs/zh-CN/17-continuous-review-and-delivery.md` | Complete Simplified Chinese reading localization of `docs/17-continuous-review-and-delivery.md`; same rules and interfaces |
| `docs/zh-CN/18-knowledge-evolution-governance.md` | Complete Simplified Chinese reading localization of `docs/18-knowledge-evolution-governance.md`; same rules and interfaces |
| `docs/zh-CN/19-personal-memory-integration.md` | Complete Simplified Chinese reading localization of `docs/19-personal-memory-integration.md`; same rules and interfaces |
| `docs/zh-CN/20-code-review-and-release-gates.md` | Complete Simplified Chinese reading localization of `docs/20-code-review-and-release-gates.md`; same rules and interfaces |
| `docs/zh-CN/21-install-and-verify.md` | Complete Simplified Chinese reading localization of `docs/21-install-and-verify.md`; same rules and interfaces |
| `docs/zh-CN/22-real-consumer-acceptance.md` | Complete Simplified Chinese reading localization of `docs/22-real-consumer-acceptance.md`; same evidence levels and boundaries |
| `docs/zh-CN/DIRECTOR_READ_FIRST.md` | Complete Simplified Chinese reading localization of `docs/DIRECTOR_READ_FIRST.md`; same rules and interfaces |
| `docs/zh-CN/DOCUMENTATION_INDEX.md` | Complete Simplified Chinese reading localization of `docs/DOCUMENTATION_INDEX.md`; same rules and interfaces |
| `docs/zh-CN/DOCUMENTATION_LANGUAGE_POLICY.md` | Complete Simplified Chinese reading localization of `docs/DOCUMENTATION_LANGUAGE_POLICY.md`; same rules and interfaces |
| `docs/zh-CN/FUTURE_DEVELOPMENT_BACKLOG.md` | Complete Simplified Chinese reading localization of `docs/FUTURE_DEVELOPMENT_BACKLOG.md`; same rules and interfaces |
| `docs/zh-CN/HISTORICAL_MATERIALS.md` | Complete Simplified Chinese reading localization of `docs/HISTORICAL_MATERIALS.md`; same rules and interfaces |
| `examples/synthetic-timeline/zh-CN/README.md` | Complete Simplified Chinese reading localization of `examples/synthetic-timeline/README.md`; same rules and interfaces |
| `examples/synthetic-timeline/zh-CN/storyboard-v2.md` | Complete Simplified Chinese reading localization of `examples/synthetic-timeline/storyboard-v2.md`; same rules and interfaces |
| `skills/video-reverse-analysis/SKILL.zh-CN.md` | Complete Simplified Chinese reading localization of `skills/video-reverse-analysis/SKILL.md`; same rules and interfaces |
| `skills/video-reverse-analysis/references/zh-CN/report-format.md` | Complete Simplified Chinese reading localization of `skills/video-reverse-analysis/references/report-format.md`; same rules and interfaces |
| `skills/video-workflow/SKILL.zh-CN.md` | Complete Simplified Chinese reading localization of `skills/video-workflow/SKILL.md`; same rules and interfaces |
| `templates/zh-CN/AUDIO_PLAN.md` | Complete Simplified Chinese reading localization of `templates/AUDIO_PLAN.md`; same rules and interfaces |
| `templates/zh-CN/CODE_RELEASE_SIGNOFF.md` | Complete Simplified Chinese reading localization of `templates/CODE_RELEASE_SIGNOFF.md`; same rules and interfaces |
| `templates/zh-CN/CREATOR_VOICE_PROFILE.md` | Complete Simplified Chinese reading localization of `templates/CREATOR_VOICE_PROFILE.md`; same rules and interfaces |
| `templates/zh-CN/PREFLIGHT_REPORT.md` | Complete Simplified Chinese reading localization of `templates/PREFLIGHT_REPORT.md`; same rules and interfaces |
| `templates/zh-CN/RETROSPECTIVE.md` | Complete Simplified Chinese reading localization of `templates/RETROSPECTIVE.md`; same rules and interfaces |
| `templates/zh-CN/REVIEW.md` | Complete Simplified Chinese reading localization of `templates/REVIEW.md`; same rules and interfaces |
| `templates/zh-CN/SCRIPT.md` | Complete Simplified Chinese reading localization of `templates/SCRIPT.md`; same rules and interfaces |
| `templates/zh-CN/STORYBOARD.md` | Complete Simplified Chinese reading localization of `templates/STORYBOARD.md`; same rules and interfaces |
| `templates/zh-CN/STYLE_GUIDE.md` | Complete Simplified Chinese reading localization of `templates/STYLE_GUIDE.md`; same rules and interfaces |
| `templates/zh-CN/TIMELINE_LOCK.md` | Complete Simplified Chinese reading localization of `templates/TIMELINE_LOCK.md`; same rules and interfaces |
| `templates/zh-CN/TOOL_PLAN.md` | Complete Simplified Chinese reading localization of `templates/TOOL_PLAN.md`; same rules and interfaces |
| `templates/zh-CN/VIDEO_BRIEF.md` | Complete Simplified Chinese reading localization of `templates/VIDEO_BRIEF.md`; same rules and interfaces |
| `tests/test_documentation_localization.py` | Documentation regression checks and bilingual storyboard interface equivalence |
| `tests/test_video_reverse_analysis_english.py` | English equivalents of the retained Chinese Skill contract checks |
| `timeline-engine/README.zh-CN.md` | Complete Simplified Chinese reading localization of `timeline-engine/README.md`; same rules and interfaces |
| `tools/check_documentation.py` | Offline language coverage, pair digest, structure and local-link checker; no production behavior changes |

<a id="边界与历史来源"></a>
## Boundaries and historical provenance

The pre-EP005 patch follows production baseline 9536271bb60e928d2fe2cf79f2060556b408d757 and V0.2 candidate 3a913d4594608d8c99fad4745ac66c44a3535879. Only public standards/templates are registered, excluding private preflight evidence.

Exclude `examples/synthetic-timeline/generated/`, `.workflow-memory/`, browser caches, Python caches, external dependencies and real production assets. The capability catalog records only public metadata/links, without providing third-party software, assets or installation permission.
