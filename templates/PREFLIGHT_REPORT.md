<a id="制作前预检记录"></a>
# Production preflight record

> English (canonical) | [简体中文](zh-CN/PREFLIGHT_REPORT.md)

- Project / stage / candidate version:
- Date / Producer:
- Episode working directory:
- Repository root:

<a id="1-git-与工作区"></a>
## 1. Git and workspace

| Item | Actual value / evidence |
|---|---|
| Branch / HEAD | |
| Workspace state, including untracked files | |
| Current stage and target output | |
| Private-memory freshness (authorized tasks dependent on private memory only) | Portable Mode: not applicable. If Personal Context is BLOCKED, list dependencies. In Personal Mode check current project state, date, lock_id or unlocked state, authoritative sources/versions, stale snapshots and replacement evidence. Detailed references remain only in authorized private records |

<a id="2-导演交付与创作者确认"></a>
## 2. Director deliverables and Creator confirmation

| Deliverable | Version / path | Confirmation status / source |
|---|---|---|
| Brief / factual sources | | |
| Script | | |
| Style Guide | | |
| Storyboard / Motion Intent | | |
| Audio / Asset Direction if applicable | | |
| Stage acceptance criteria and scope | | |
| Applicable current-stage P0 gates and evidence | | |

<a id="3-skill-状态"></a>
## 3. Skill states

| State | Result (YES / NO / UNVERIFIED) | Evidence |
|---|---|---|
| FILE_EXISTS | | |
| DISCOVERED | | |
| LOADED | | |
| ACTIVATED | | |
| Installed/source file hashes match if applicable | | |

<a id="4-工具环境"></a>
## 4. Tool environment

| Tool | Required this stage? | Exact path / resolution method | Version / check evidence | State |
|---|---|---|---|---|
| | | | | PASS / BLOCKED / UNVERIFIED |

PATH failure does not mean tool absence. Record checked known locations; do not scan whole disks.

<a id="5-输入与锁定"></a>
## 5. Inputs and lock

| Input | Version / lock_id | Actual bytes / SHA-256 | Duration / frame rate / other parameters | State |
|---|---|---|---|---|
| Original recording | | | | |
| Working SRT | | | | |
| timeline-lock.md | | | | |
| Other required inputs | | | | |

<a id="6-资产交接与权利"></a>
## 6. Assets, handoff and rights

- Asset provenance/purpose distinguished (production visuals / style reference / pending candidate):
- Planned asset licenses and attribution verified:
- Multi-file manifest / ZIP version / SHA-256 if applicable:
- HANDOFF status (VERIFIED / BLOCKED / not applicable):

<a id="7-授权资源和输出"></a>
## 7. Authorization, resources and outputs

| Item | Approved scope / cap / actual value |
|---|---|
| Permitted stages and operations | |
| Installation / downloads / networking / uploads / paid use | |
| Output specifications and unique output path | |
| Estimated time / disk / cost caps | |
| Fallback and failure handling | |

<a id="8-结论"></a>
## 8. Conclusion

- Overall status: PASS / BLOCKED / UNVERIFIED
- Required blockers:
- Unverified items not blocking the current stage:
- Next steps within authorization only:
- Creator decisions needed:
