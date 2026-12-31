<a id="代码审查与发布门"></a>
# Code review and release gates

> English (canonical) | [简体中文](zh-CN/20-code-review-and-release-gates.md)

Maintain changes on one candidate branch. Older branches serve as historical evidence; later fixes link through the current PR to an explicit baseline. PR title/body reflect current state, identifying baseline, current head SHA, actual changes, relevant tests, limits and pending items. Recheck after every head or merge-state change. Historical audits retain their observation dates.

<a id="可追溯验收"></a>
## Traceable acceptance

1. Record PR number, head SHA and baseline SHA. Save PR-head Timeline/Workflow check links for each matrix combination. Record test-merge runs separately.
2. Record independent Reviewer, scope, reviewed SHA, evidence links, conclusion and open issues. Put designer/executor self-checks in technical validation. Missing independent review is UNVERIFIED.
3. Separately record R1 clean-environment acceptance: fresh clone, no available private data, default Portable route, reproducible steps and Reviewer evidence.
4. Separately record R1/R2 joint acceptance: same candidate SHA, clean clone, Portable and v2 candidate scripts, input lock and downstream consumption evidence.
5. After merge, record actual main commit SHA and Push CI link. If different from the prior test-merge SHA, actual main results govern release. Pause release on failure.
6. The [code release sign-off template](../templates/CODE_RELEASE_SIGNOFF.md) records six-cell CI, independent Reviewer, separate R1/R2 sign-offs and recommendation decision. Reference it from the [review template](../templates/REVIEW.md) when linking a creative candidate. Record PASS only for completed work with evidence pointing to the same SHA; waiting for CI is PENDING, missing verifiable evidence is UNVERIFIED.

<a id="建议的-github-保护"></a>
## Recommended GitHub protection

First verify actual names of the six matrix checks in a candidate PR, then require PRs, at least one independent reviewer, resolved conversations, rechecking old approvals after head changes and all matrix checks passing. Protect main from force-push/deletion. For Merge Queue, the workflow also accepts `merge_group`. Verify actual remote settings under maintainer authorization. Keep maintainer bypass lists empty to avoid bypassing required review; check actual GitHub plan/admin permissions before implementation.

<a id="测试分组"></a>
## Test groups

The [CI entry point](../tools/ci_tests.py) runs Timeline and Workflow separately. Behavioral tests execute programs or simulated I/O; static contract tests check Schema, roles and documentation claims. Each run prints category counts and total. PR events validate GitHub's test-merge SHA, then original head SHA separately. Push covers the actual branch commit; record run links for release acceptance.
