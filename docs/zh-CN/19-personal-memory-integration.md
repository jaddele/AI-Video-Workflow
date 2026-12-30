<a id="19--private-memory-remote-integration"></a>
# 19｜私人记忆远端接入

> [English](../19-personal-memory-integration.md) | 简体中文（完整译本；英文为唯一规范源）

<a id="default-entry"></a>
## 默认入口

不需要个性化上下文时直接使用 [Portable Mode](../../README.zh-CN.md)。不查找仓库、读取私人资料、创建标记或要求注册。独立分析也不需要此接口。可选的[本地项目与失败缓存](11-workflow-memory.md)只在另行授权时使用，不能开启 Personal Mode 或证明远端已同步。

<a id="private-repository-owner"></a>
## 私人仓库所有者

1. 在公共项目之外，向宿主明确授权**一个**私有 Git 远端及允许读取的版本。按任务给出最小权限；仓库定位、认证、访问策略和真实记录由宿主管理。公共代码不接受地址或凭据。
2. 仅在该私人仓库内维护 `integrations/ai-video-workflow.yaml`，参照[虚构示例](../../templates/personal-memory-integration.example.yaml)填写。先保持 `enabled: false`。准备好自己定义的恢复入口和处理器后，由所有者在远端明确启用。禁用时改回 `false`，下一次接入重新核验。
3. 最低目录契约仅包含固定清单，以及清单声明的仓库内普通文件。具体恢复流程、阶段地图、项目接入点、偏好、证据、日志、版本和维护方式全部由私人仓库决定。

<a id="v1-fields"></a>
## v1 字段

[JSON Schema](../../resources/personal-memory-integration.schema.json) 使用 Draft 2020-12。重复键与结构校验的责任划分如下：

- **YAML 解析器**：在解析阶段拒绝重复键，防止先写的 `enabled: false` 被后写的 `enabled: true` 覆盖。
- **JSON Schema（Draft 2020-12）**：负责三个对象的必填字段、数据类型与拒绝额外键等结构验证，不承担通用重复键校验。
- **宿主**：若使用“后写覆盖前写”的解析器，必须在进入 JSON Schema 校验前主动拒绝重复键。

`default` 只是示例提示；缺少 `enabled` 的清单无效。

| 键 | 约束 |
|---|---|
| `schema_version` | 整数 `1`。未知版本停止接入，不推测兼容性。 |
| `integration.id` | `ai-video-workflow` |
| `integration.enabled` | 布尔值，只有 `true` 可以继续。字符串 `"true"` 无效。 |
| `integration.public_workflow_repository` | 非空白字符串，仅标识公共项目。禁止作为下载地址、认证或跳转目标。 |
| `integration.recovery_entrypoint` | 从仓库根起算的字面 Git 路径，使用 `/`；拒绝空段、`.`、`..`、绝对路径、反斜杠、盘符、URL、百分号编码、查询或片段、起始 `~`、空白和控制字符。不做解码、路径展开或本地文件访问。 |
| `integration.recovery_authority` | 小写字母开头的标识符，允许小写字母、数字、下划线和连字符。默认处理 `this_private_repository`。宿主可独立授权其他标识的实现，权限仍限同一仓库。未知标识即使结构有效也不会自动执行。 |
| `storage.canonical_source` | `remote_git_repository` |
| `storage.local_working_copy` | `optional_cache_only` |

更改结构或语义需发布新版本并配套兼容性测试。新增可支持的授权标识不需要修改 v1 字段结构。

为免安装解析器，[参考实现](../../tools/personal_memory.py)只读取模板使用的 YAML 子集：单个 UTF-8 文档（最多 64 KiB），两层块映射，子键缩进两个空格，每行一个键值，可有空行和整行注释。字符串建议用 JSON 双引号，简单英文标识符可不加引号；布尔值用小写，整数用十进制。行内注释、标签、别名、合并键、流式集合和多文档不在此实现支持范围。无法解析时拒绝接入。不要把本地验证模板当成远端启用。

<a id="host-invocation"></a>
## 宿主调用

从公共仓库根目录可运行 `python -B -c "from tools.personal_memory import connect; print(connect())"`。默认未授权，返回 `PORTABLE / NO_OPT_IN`。一旦明确授权，宿主须提供可用的 `Remote` 连接；连接缺失不会被当作未启用。宿主在授权范围内实现 `Remote` 协议并提供可信处理器：

```python
from tools.personal_memory import connect

def prepare_task(connection, consent, private_handler, requires_personal):
    status = connect(connection, authorized=consent, recover=private_handler)
    return status, status.can_proceed(requires_personal=requires_personal)
```

- `resolve_commit()` 按已授权的远端引用返回完整小写 Git 提交 ID。`read_blob(commit, path)` 对同一提交精确读取普通文件，返回原始字节。宿主必须拒绝符号链接、子模块、重定向和越权读取。只在确认文件不存在时返回 `None`；超时、权限不足、无法区分无权与不存在等均抛出异常。不得用工作副本冒充远端或搜索替代仓库。
- 先读取固定清单，再根据通过校验且已启用的清单读取入口。宿主预先配置 `authority` 与处理器的对应关系；不得从清单动态导入程序或执行下载的代码。`private_handler(commit, entry_bytes)` 按该私人仓库规则、获批权限和当前版本执行恢复，确认证据后才返回布尔 `True`。文件可读不代表恢复完成。私人规则不得自行扩大授权。
- Producer 在授权私有渠道向 Director 交接实际版本、必要证据、影响范围及阻塞。宿主负责保留授权范围内的证据；公共接口仅返回状态与原因代码，禁止输出原文、原始异常、私人路径或凭据。Reviewer 可独立复核，Creator 决定授权和最终验收。

<a id="states-and-handling"></a>
## 状态与处置

| 情形 | Personal Context | 可继续的工作 |
|---|---|---|
| 未明确授权（包括默认调用） | `PORTABLE / NO_OPT_IN` | 不调用连接，不查找私人资料。 |
| 已授权但没有可用连接，或解析提交、读取清单时连接失败 | `BLOCKED / REMOTE_UNAVAILABLE` | 仅暂停依赖私人上下文的部分，公共任务继续；不查本地缓存或其他仓库。 |
| 已授权但提交无法核验 | `BLOCKED / UNVERIFIED_REVISION` | 暂停私人依赖，核对同一来源的提交。 |
| 远端确认没有清单，或清单明确禁用 | `PORTABLE / NO_MANIFEST` 或 `PORTABLE / DISABLED` | 公共任务直接运行，不读入口。 |
| 清单格式、类型、路径、版本或授权标识不受支持 | `BLOCKED` | 明确返回错误类别，交所有者核对；不回退到缓存。 |
| 入口不可读、缺处理器、恢复异常或未确认 | `BLOCKED` | 不声称恢复成功，不要求重述全部历史。 |
| 私人处理器明确确认 | `PERSONAL` | 可使用获准的个人上下文，仍须遵守生产阶段门和操作授权。 |

`can_proceed` 只判断私人依赖是否满足。独立任务传 `requires_personal=False`；确需私人证据的任务在 `PORTABLE` 下也不能虚构证据。公共仓库提供连接接口、校验和状态判定；不包含通用认证客户端、同步服务或私人恢复系统。
