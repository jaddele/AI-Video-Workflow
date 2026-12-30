<a id="code-review-and-release-gates"></a>
# 代码审查与发布门

> [English](../20-code-review-and-release-gates.md) | 简体中文（完整译本；英文为唯一规范源）

在同一条候选分支维护变更。旧分支用作历史证据，后续修复通过当前 PR 链接到明确的基线。PR 标题与正文以当前状态为准，注明基线、当前 head SHA、实际变更、适用测试、限制和待决项。每次更新 head 或合并状态后重新核对。历史审计保留当时的观察日期。

<a id="traceable-acceptance"></a>
## 可追溯验收

1. 记录 PR 编号、head SHA 和基线 SHA。为每个矩阵组合保存 PR head 的 Timeline 与 Workflow 检查链接。PR 测试合并提交的运行记录单列。
2. 记录独立 Reviewer、审查范围、审查的 SHA、证据链接、结论和未关闭事项。设计或执行者的自查记录在技术验证区。没有独立审查时标 UNVERIFIED。
3. 单独记录 R1 干净环境验收：新克隆、无可用私人资料、Portable 默认途径、可复现操作及 Reviewer 证据。
4. 单独记录 R1/R2 联合验收：同一候选 SHA、干净克隆、Portable 和 v2 候选脚本、输入锁定及下游耗用证据。
5. 合并后记录实际进入 main 的提交 SHA 与 Push CI 链接。与此前测试合并 SHA 不同时，以实际 main 提交的结果作为发布依据。失败时暂停发布。
6. [代码发布签收模板](../../templates/zh-CN/CODE_RELEASE_SIGNOFF.md) 记录六格 CI、独立 Reviewer、R1/R2 分项签收和推荐版本决定。需要关联创作候选时，在 [审查模板](../../templates/zh-CN/REVIEW.md) 引用。只有实际完成且证据能指向同一 SHA 时记录 PASS；等待 CI 为 PENDING，缺少可验证证据为 UNVERIFIED。

<a id="recommended-github-protection"></a>
## 建议的 GitHub 保护

维护者先在候选 PR 确认六个矩阵检查实际显示的名称，再要求 PR、至少一名独立审查者、会话解决、旧批准在 head 变化时重新核对，以及全部矩阵检查通过。保护 main 免于强推或删除。若使用 Merge Queue，工作流同样接受 merge_group。实际远端设置按维护者授权验证。将维护者可用的 bypass 名单保持为空，避免绕过必要审查；实施前按实际 GitHub 套餐和管理权限核对。

<a id="test-groups"></a>
## 测试分组

[CI 入口](../../tools/ci_tests.py) 分别运行 Timeline 和 Workflow。行为测试执行程序或模拟输入输出；静态契约测试核对 Schema、角色及文档声明。每次运行打印两类数量及合计。PR 事件先验证 GitHub 测试合并 SHA，再单独验证原始 head SHA。Push 覆盖实际进入分支的提交，记录运行链接供发布验收。
