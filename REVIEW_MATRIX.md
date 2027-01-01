# Current remediation review matrix

The six original source files have been recovered and reconciled. The detailed matrix covers all 64 findings: 53 from the external review and 11 from its separately numbered onboarding audit. The strategic review has its own three-target assessment. The counts below summarize the original detailed findings. The scope table records the current published evidence and remaining gates.

| PASS | PARTIAL | OPEN | UNVERIFIED | BLOCKED | DEFERRED |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 33 | 7 | 6 | 1 | 2 |

| Scope | State | Evidence and remaining gate |
| --- | --- | --- |
| P0 public bootstrap | PASS | The published default branch starts in Portable Mode and the isolated synthetic Quick Start passed. Personal Mode requires explicit authorization. Local caches do not authorize access. |
| P1 Storyboard to shots.json | PASS (published CLI) | v0.2.0 includes the Storyboard CLI on the public default branch. Regression and isolated CLI evidence cover timeline coverage, source Cue mapping and exact rational frame projection. The public real-voice production case remains open. |
| P2 public reproducible production case | OPEN | The synthetic example and private EP002 sample establish narrower scopes. A publicly reproducible real-voice production case remains open. |
| Local reliability and Windows filesystem | PARTIAL | See the [local test snapshot](#local-test-snapshot) for counts on the integrated code. Native Windows junction, hard-link publication and rollback tests ran. Scenarios requiring file or directory symlinks still have coverage gaps. |
| Public delivery and hosted CI | PASS (release and matrix) | [v0.2.0](https://github.com/jaddele/AI-Video-Workflow/releases/tag/v0.2.0) is published at 36f0474db20396773c93b3e973891d7194e8e5e2. The [main push run 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) passed all six jobs on Ubuntu 24.04 and Windows Server 2022 with Python 3.10, 3.11 and 3.14. |
| Historical privacy remediation | UNVERIFIED | Support ticket #5215550 has no verified purge confirmation for historic PR refs and caches. Current-source scans address only their stated scope. |
| EP002 private production acceptance | PARTIAL | The isolated sample has real consumer evidence. B2/C2 and full-length JSON production consumption remain unverified. |

The release-readiness and release reports remain dated snapshots. The independent review bundle carries the full findings, source register and verifiable receipts.

## Local test snapshot

Run on 2026-12-29 (UTC+08:00) against the third-review integration on Windows 11 (build 26300) with Python 3.14.7 and FFmpeg/ffprobe 9.0.2. Use the command output on the current checkout for fresh counts. `Ran … tests` counts methods. The fully passed column excludes all methods with any skip.

| Command | Test methods | Fully passed | Methods with skips | Skip records | Failures / errors |
| --- | ---: | ---: | ---: | ---: | ---: |
| `python -B tools/ci_tests.py workflow` | 86 (66 behavioral, 2 schema contract, 18 documentation) | 86 | 0 | 0 | 0 / 0 |
| `python -B tools/ci_tests.py timeline` | 110 (15 behavioral, 95 integration) | 98 | 12 | 20 | 0 / 0 |

The Timeline skip summary includes 10 whole-method skips and 10 skipped subtests within two additional methods. Nineteen records reported `WinError 1314` while creating a symlink. The remaining record reported that the Windows file symlink fixture could not be created. Both commands exited with code 0. See [Windows installation and verification](docs/21-install-and-verify.md#windows) for rerun conditions.

## Independent PR Head Verification — 2027-01-01

This is a separate, later verification of PR #15 head `bfe8cf10988f0a081646f8b7a912c95c9f36cd2d`. The 2026-12-29 local test snapshot above is retained as history; its 86/110 counts are not the current head's counts. The external reviewer reported independently rerunning the commands and synthetic examples on a public head snapshot. The maintainer also ran local checks; these are separate observations.

| Check | Result on the stated head | Evidence boundary |
| --- | --- | --- |
| `python -B tools/check_documentation.py` | 48 bilingual pairs, 101 Markdown files, 6 preserved exceptions, 721 local links, 0 errors | Offline structure, digest and link checks; not a semantic translation review. |
| `python -B -m unittest discover -s tests` | 100 tests passed, 0 failures | Workflow and Schema contract suite. |
| `python -B tools/ci_tests.py timeline` | 114 methods total: 94 passed, 20 skipped, 0 failures | Windows symlink/reparse-point privilege limits caused the skips. SKIP is not PASS. |
| Synthetic v1, v2, v2 `--with-approval` | All three completed; `load_production_shots()` consumed 2 synthetic shots and 90/90 frames | No video rendering, real Creator identity binding, or real project consumer claim. |

[GitHub Actions run 53080510548](https://github.com/jaddele/AI-Video-Workflow/actions/runs/53080510548) showed success for six jobs on the original PR head above and merge candidate `27c81ced866bdd8bac91b4a59ea62ba89ef8a91a`. The workflow source has distinct event-SHA tests and an exact PR-head checkout, SHA check and repeat tests. The independent reviewer could not read individual job logs, so the reviewer's CI observation is limited to the run page and workflow source. This section does not claim that reviewer read those logs. A later documentation patch requires its own new CI run and head SHA evidence.
