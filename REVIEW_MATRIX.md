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
