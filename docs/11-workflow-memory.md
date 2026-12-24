# 11｜项目记忆与失败经验

## 目标

把跨阶段仍然有用的项目决定、已验证能力和故障经验保存为可检索的短记录，避免 Agent 每次从零阅读文档、重复比较工具或再次踩坑。

记忆是检索提示，不是自动执行授权，也不能替代当前版本检查。只返回与当前关键词匹配的少量记录，不把整份记忆文件塞进上下文。

## 隐私与存储位置

默认存储在仓库根目录的 `.workflow-memory/`：

- `projects.json`：项目背景、稳定决定、约束、已验证做法。
- `failures.json`：故障症状、原因、解决方法和预防措施。

该目录已加入根 `.gitignore`，不会随本仓库提交或推送。它是本机私有工作数据，不是云端同步或备份服务。需要在多个仓库间共享本机记忆时，可设置环境变量 `AI_VIDEO_WORKFLOW_MEMORY_DIR` 指向仓库外的私有目录，或使用 `--memory-dir` 指定位置。

首次使用：

```bash
python tools/workflow_memory.py init
```

不初始化也可以运行能力发现器；缺失的记忆文件会被当作空库，不影响其他检索。

**不要存储**密码、API Token、Cookie、密钥、个人身份号码、私人录音/视频、完整聊天记录或未经授权的第三方素材。记忆只保存必要的摘要、决定、标签和来源说明。不要把本机私有记忆复制到公开仓库。

## 一次检索，包含记忆

日常仍然只需要运行一个入口：

```bash
python tools/capability_discovery.py "spatial motion graphics"
```

该命令现在同时检索：

1. 私有项目记忆，默认最多 2 条。
2. 私有失败记忆，默认最多 2 条。
3. 公开能力目录；有合适本地资源时不访问 GitHub。
4. 本地目录无匹配时，才按既有规则查询 GitHub 并使用 7 天缓存。

记忆检索是本地关键词匹配，要求查询词全部命中；不是语义搜索。Agent 只阅读命中的摘要，不得为了“了解上下文”而默认读取两个完整 JSON 文件。需要完整记录时，再用 ID 定点查看：

```bash
python tools/workflow_memory.py show <memory-id>
```

可用 `--memory-limit 0` 关闭记忆结果，或用 `--memory-dir` 指向其他私有目录。

## 记录项目记忆

只保存对后续工作有持续价值的项目事实，例如：已确认的视觉方向、输出限制、工具选择、被创作者批准的流程决定、已验证的复用方法。能力条目使用“能力 -> 工具 -> 状态 -> 经验”格式，区分候选、已使用和已验证。

```bash
python tools/workflow_memory.py record-project --project "EP001" --title "Approved visual direction" --summary "用一到两句话说明稳定背景和结论。" --tag "motion graphics" --tag "visual direction" --capability "2D/2.5D parallax -> Motion Canvas -> verified: 记录使用结果" --decision "记录已确认的决定。" --known-good "记录已验证可复用的做法。" --constraint "记录仍然有效的限制。" --source "项目 Brief 或审片记录的路径/名称" --confidence confirmed
```

其中 `--capability` 使用“能力 -> 工具 -> 状态 -> 经验”格式；`candidate` 表示候选，`used` 表示已使用，`verified` 表示已在目标项目验证。不要把候选写成已验证。

示例使用单行命令，可直接在 PowerShell 或 CMD 执行。重复的决定不应多次保存，先搜索现有记录。更新项目决定或追加能力时使用 `update-project <memory-id>`，例如：

```bash
python tools/workflow_memory.py update-project <memory-id> --capability "audio timeline -> Timeline Engine -> verified: 已在项目中通过"
```

## 记录失败经验

失败记录必须区分“看到了什么”和“确认了什么”：

- `hypothesis`：原因只是猜测，状态通常为 `open`。
- `observed`：故障现象可复现，但原因或修复尚未完全验证。
- `confirmed`：原因与解决方法已经验证。

`status=resolved` 必须同时使用 `confidence=confirmed`；否则应保持 `status=open`，避免把临时缓解误记成已解决。

```bash
python tools/workflow_memory.py record-failure --project "EP001" --title "Preview render stalls" --symptom "描述可以复现的具体表现。" --cause "记录已验证原因；尚未确认时明确写成假设。" --resolution "记录实际验证过的解决方法；未解决时写明尚未解决。" --prevention "记录下一次如何提前识别或避免。" --tag "preview" --tag "render" --source "复现记录、测试报告或问题单" --confidence confirmed --status resolved --severity medium
```

不要把“重试后暂时正常”写成已确认根因。未解决问题可以先以 `hypothesis` + `open` 保存。验证后用 `update-failure` 更新根因、修复和状态：

```bash
python tools/workflow_memory.py update-failure <memory-id> --cause "已复现并确认的根因" --resolution "已验证的修复步骤" --confidence confirmed --status resolved --last-confirmed 2026-12-17
```

## 生命周期

| 字段 | 用法 |
|---|---|
| 项目记忆 `active` | 当前项目仍适用，默认参与检索 |
| 项目记忆 `archived` | 项目结束或结论不再适用，不参与默认检索 |
| 失败记忆 `open` | 问题尚未解决，需避免重复排查 |
| 失败记忆 `resolved` | 有已验证解决方法，可复用 |
| 失败记忆 `obsolete` | 环境或版本变化后不再适用，不参与默认检索 |

按 ID 归档：

```bash
python tools/workflow_memory.py archive <memory-id>
```

每条记录包含来源和更新时间。版本、工具、项目约束发生变化时，先核对旧记录是否仍有效；不要把过时结论继续当作事实。

## Agent 的记忆纪律

1. 每项任务只调用一次能力发现入口；不要额外扫描记忆目录。
2. 最多使用命中的少量记录；无匹配就继续正常流程，不做全库阅读。
3. 先遵循当前用户指令；旧记忆不能覆盖本轮明确的新决定。
4. 只有稳定决定、可复用经验和已验证故障值得记录；过程性琐事不写入。
5. 来源不清、因果未证实或效果未经验证时，明确标注置信度，不升级为事实。
6. 记录保持短小，优先用一条记录描述一个决定或一个故障。
7. 个人偏好、敏感信息或可能影响未来选择的长期记忆，除非用户已明确授权保存，否则先询问。
8. 记忆不授权安装依赖、执行第三方代码、下载模型、付费调用、覆盖素材或发布。

## 文件与接口

- 机器可读格式：`resources/project-memory.schema.json`、`resources/failure-memory.schema.json`。
- 本地实现：`tools/workflow_memory.py`。
- 自动检索：`tools/capability_discovery.py`。
- 自动化测试：`tests/test_workflow_memory.py` 和 `tests/test_capability_discovery.py`。
