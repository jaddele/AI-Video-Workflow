<a id="代码候选签收与发布决定"></a>
# Code candidate sign-off and release decision

> English (canonical) | [简体中文](zh-CN/CODE_RELEASE_SIGNOFF.md)

- PR number, PR head SHA, base SHA:
- PR body, actual scope and subsequent changes:
- Shared identifier for review scope, environment and evidence:
- Initial state: PENDING checks await execution. UNVERIFIED items lack auditable evidence.

<a id="ci-证据"></a>
## CI evidence

Record actual GitHub Actions check names, run links, checked-out SHA and conclusion. Record actual post-merge Push SHA separately.

| Matrix | PR head | PR test merge or Merge Queue | Actual post-merge Push |
|---|---|---|---|
| Linux / Python 3.10 | PENDING | PENDING | PENDING |
| Linux / Python 3.11 | PENDING | PENDING | PENDING |
| Linux / Python 3.14 | PENDING | PENDING | PENDING |
| Windows / Python 3.10 | PENDING | PENDING | PENDING |
| Windows / Python 3.11 | PENDING | PENDING | PENDING |
| Windows / Python 3.14 | PENDING | PENDING | PENDING |

<a id="独立-reviewer-签收"></a>
## Independent Reviewer sign-off

- Reviewer, reviewed SHA / scope, verification independent of implementation:
- Reproducible evidence and open items:
- Date and conclusion: UNVERIFIED

<a id="r1-干净-portable-验收"></a>
## R1 clean Portable acceptance

- Acceptor, fresh clone/public export SHA, isolation scope, remote connection observations:
- Quick Start, capability discovery, production preparation without private context:
- Evidence and conclusion: UNVERIFIED

<a id="r1r2-联合验收"></a>
## R1/R2 joint acceptance

- Acceptor, candidate SHA, Portable through v2 candidate and lock verification:
- List synthetic and real downstream evidence separately:
- Evidence and conclusion: UNVERIFIED

<a id="推荐版本决定"></a>
## Recommended version decision

- Maintainer, date and basis:
- Current state (no recommended version / recommended Commit / formal Release):
- SHA/Tag, actual post-merge public test links, compatibility scope and unverified risks:
- Next review conditions:
