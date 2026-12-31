<a id="production-preflight-record"></a>
# 制作前预检记录

> [English](../PREFLIGHT_REPORT.md) | 简体中文（完整译本；英文为唯一规范源）

- 项目 / 阶段 / 候选版本：
- 日期 / 制片（Producer）：
- 单期工作目录：
- 仓库根目录：

<a id="1-git-and-workspace"></a>
## 1. Git 与工作区

| 项目 | 实际值 / 证据 |
|---|---|
| 分支 / HEAD | |
| 工作区状态（含未跟踪文件） | |
| 当前阶段与目标输出 | |
| 私有记忆新鲜度（仅限已授权且依赖私人记忆的任务） | Portable Mode 填「不适用」；Personal Context 为 BLOCKED 时列明依赖项；Personal Mode 核对当前项目状态、日期、lock_id 或未锁定、权威来源及版本、过时快照及替代证据。详细引用只留在授权的私人记录 |

<a id="2-director-deliverables-and-creator-confirmation"></a>
## 2. 导演交付与创作者确认

| 交付物 | 版本 / 路径 | 确认状态 / 出处 |
|---|---|---|
| Brief / 事实来源 | | |
| Script | | |
| Style Guide | | |
| Storyboard / Motion Intent | | |
| Audio / Asset Direction（如适用） | | |
| 本阶段验收标准与范围 | | |
| 当前阶段适用的 P0 门禁及证据 | | |

<a id="3-skill-states"></a>
## 3. Skill 状态

| 状态 | 结果（YES / NO / UNVERIFIED） | 证据 |
|---|---|---|
| FILE_EXISTS | | |
| DISCOVERED | | |
| LOADED | | |
| ACTIVATED | | |
| 安装副本与源文件哈希一致（如适用） | | |

<a id="4-tool-environment"></a>
## 4. 工具环境

| 工具 | 本阶段必需？ | 准确路径 / 解析方式 | 版本 / 检查证据 | 状态 |
|---|---|---|---|---|
| | | | | PASS / BLOCKED / UNVERIFIED |

说明：PATH 未找到不等于工具不存在。记录已检查的已知位置，不扫描整块磁盘。

<a id="5-inputs-and-lock"></a>
## 5. 输入与锁定

| 输入 | 版本 / lock_id | 实际大小 / SHA-256 | 时长 / 帧率 / 其他参数 | 状态 |
|---|---|---|---|---|
| 原始录音 | | | | |
| 工作 SRT | | | | |
| timeline-lock.md | | | | |
| 其他必要输入 | | | | |

<a id="6-assets-handoff-and-rights"></a>
## 6. 资产、交接与权利

- 资产来源和用途已区分（正式画面 / 风格参考 / 待批准候选）：
- 计划使用素材的许可与署名已核验：
- 多文件交接清单 / ZIP 版本 / SHA-256（如适用）：
- HANDOFF 状态（VERIFIED / BLOCKED / 不适用）：

<a id="7-authorization-resources-and-outputs"></a>
## 7. 授权、资源和输出

| 项目 | 已批准范围 / 上限 / 实际值 |
|---|---|
| 允许执行的阶段和操作 | |
| 安装 / 下载 / 联网 / 上传 / 付费 | |
| 输出规格与唯一输出路径 | |
| 预计耗时 / 磁盘 / 费用上限 | |
| 回退与失败处理 | |

<a id="8-conclusion"></a>
## 8. 结论

- 总体状态：PASS / BLOCKED / UNVERIFIED
- 必需阻塞项：
- 尚未验证但不阻断当前阶段的项目：
- 下一步（仅在授权范围内）：
- 需要创作者决定的事项：
