<a id="code-candidate-sign-off-and-release-decision"></a>
# 代码候选签收与发布决定

> [English](../CODE_RELEASE_SIGNOFF.md) | 简体中文（完整译本；英文为唯一规范源）

- PR 编号、PR head SHA、base SHA：
- PR 正文、实际范围及后续变更：
- 审查范围、环境和证据统一标识：
- 初始状态：PENDING 的检查待执行。UNVERIFIED 的事项缺少可审计证据。

<a id="ci-evidence"></a>
## CI 证据

填写 GitHub Actions 实际检查名、运行链接、checked-out SHA 和结论。实际合并后 Push 的 SHA 单独记录。

| 矩阵 | PR head | PR 测试合并或 Merge Queue | 实际合并后 Push |
|---|---|---|---|
| Linux / Python 3.10 | PENDING | PENDING | PENDING |
| Linux / Python 3.11 | PENDING | PENDING | PENDING |
| Linux / Python 3.14 | PENDING | PENDING | PENDING |
| Windows / Python 3.10 | PENDING | PENDING | PENDING |
| Windows / Python 3.11 | PENDING | PENDING | PENDING |
| Windows / Python 3.14 | PENDING | PENDING | PENDING |

<a id="independent-reviewer-sign-off"></a>
## 独立 Reviewer 签收

- Reviewer、审查 SHA / 范围、独立于实现的核验方式：
- 可复现证据及未关闭事项：
- 签收日期与结论：UNVERIFIED

<a id="r1-clean-portable-acceptance"></a>
## R1 干净 Portable 验收

- 验收人、新克隆或公开导出 SHA、隔离范围、远程连接观察：
- Quick Start、能力发现、无私人上下文的生产准备：
- 证据及结论：UNVERIFIED

<a id="r1r2-joint-acceptance"></a>
## R1/R2 联合验收

- 验收人、候选 SHA、Portable 到 v2 候选与锁定核验：
- 合成及真实下游证据分别列示：
- 证据及结论：UNVERIFIED

<a id="recommended-version-decision"></a>
## 推荐版本决定

- 维护者、日期和依据：
- 当前状态（暂无推荐版本 / 推荐 Commit / 正式 Release）：
- 对应 SHA/Tag、实际合并后的公开测试链接、兼容范围和未验证风险：
- 下次复核条件：
