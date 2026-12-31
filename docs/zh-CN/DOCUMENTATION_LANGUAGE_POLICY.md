<a id="documentation-language-policy"></a>
# 文档语言政策

> [English](../DOCUMENTATION_LANGUAGE_POLICY.md) | 简体中文（完整译本；英文为唯一规范源）

<a id="1-authority-and-scope"></a>
## 1. 权威与范围

English 是**唯一规范源语言**。简体中文（`zh-CN`）是完整本地化版本。两者描述相同的能力、权限、角色、阶段门、验收条件与限制。翻译不授予额外权力。发现差异时以英文规范源为准；依赖有争议指令前报告并修正两种文本，不编造缺失含义。

本政策覆盖所有维护中的 Markdown，包括根入口、Agent 指令、Skills 及参考、docs、模板、示例和引擎文档。[文档对应表](DOCUMENTATION_INDEX.md)列出每份规范源、译本及证据／声明例外。[机器可读登记表](../documentation-map.json)记录相同范围及已审阅内容的摘要。

<a id="2-paths-and-entry-points"></a>
## 2. 路径与入口

| 规范源 | 完整中文译本 |
|---|---|
| 根目录 `NAME.md` | 根目录 `NAME.zh-CN.md` |
| `docs/<path>.md` | `docs/zh-CN/<path>.md` |
| `templates/<path>.md` | `templates/zh-CN/<path>.md` |
| `skills/<skill>/SKILL.md` | `skills/<skill>/SKILL.zh-CN.md` |
| `skills/<skill>/references/<path>.md` | `skills/<skill>/references/zh-CN/<path>.md` |
| `examples/<example>/<path>.md` | `examples/<example>/zh-CN/<path>.md` |
| `timeline-engine/README.md` | `timeline-engine/README.zh-CN.md` |

原路径保留为规范源。不得仅为本地化移动或删除原文。`AGENTS.md` 与 `SKILL.md` 仍是机器入口；中文对应文件是阅读译本，不是独立执行政策或新增 Skill 注册。保留 Skill frontmatter 的机器标识；阅读译本可本地化描述。安装时复制完整 Skill 目录，确保参考可用；制作 docs／templates 仍遵循原有仓库根路径规则。

每对文档添加双向语言链接。分镜文件的导航放在机器读取的开头元数据之后，绝不插在首个元数据列表之前。存在维护中的同语言目标时优先链接该目标。代码、Schema、CSV／JSON／YAML、媒体和例外证据链接原件，不虚构译本。按实际文件位置解析相对链接。标题翻译时用显式标识保留已有外部引用锚点，新链接采用英文规范锚点。命令内仓库相对路径仍相对文档规定的运行目录，不相对译本目录。

<a id="3-complete-translation-and-identifiers"></a>
## 3. 完整翻译与技术标识

翻译全部自然语言：标题、正文、表格、警告、检查项、编号步骤、模板标签及示例。保留章节顺序／编号、所有条件、例外、禁止要求和证据限制。仅标题或摘要翻译不算完整。维护文档内不随意混杂英文与中文正文。

代码、命令选项、路径、变量、API、机器键、JSON／CSV／Schema 结构、产品／项目／工具名称，以及必须原样保留的引用／日志，在作为标识或原始证据时保持不变；翻译周围说明。非机器接口的示例解释文字可以翻译；原始引用证据保留并加说明。旧锚点中的中文、正式产品名剪映及明确标注的合成 OCR 引用是有意保留，不是英文正文漏译。

不翻译机器状态值：`UNKNOWN`、`UNVERIFIED`、`BLOCKED`、`PASS`、`FAIL`、`PENDING`、`REVISE`、`VERIFIED`、`RECONSTRUCTED`、`INFERRED`、`NOT ACHIEVED`、`WATCHED_FULL`、`WATCHED_PARTIAL`、`FRAME_SAMPLED`、`TRANSCRIPT_ONLY` 及其他契约枚举。尤其：`UNKNOWN` 表示知识／证据不足；`UNVERIFIED` 表示尚未核验；`BLOCKED` 表示必需依赖／权限阻止相关工作。它们均不等于 PASS，也不能悄悄互换。保留 Portable Mode／Personal Mode 和 Creator／Director／Producer／Reviewer 的角色身份；中文说明不改变其职责。

不翻译分镜机器键 `lock_id`、`shot_id`、`start_ms`、`end_ms`、`cue_ids`，不改变解析结构。英文规范模板使用现有解析器已支持的 `lock_id` 拼写；中文可保留原解析器支持的旧标签。CSV、JSON、YAML 和 Schema 接口跨语言共用，不建立不同语言的替代 Schema。

<a id="4-synchronized-change-procedure"></a>
## 4. 同步修改流程

1. 在对应表／登记表定位文档对。先改英文规范源，确定受影响规则、链接、示例及下游引用。
2. 同一次变更更新完整中文对应部分。中文反馈先确定英文规则含义，再同步译文。不借翻译修正悄悄改变制作规则。
3. 对比章节、表格、数值限额、命令接口、角色、停止／权限条件及证据状态。报告语义不确定项并保留原意；继续独立工作。
4. 运行 `python -B tools/check_documentation.py`、`python -B tools/ci_tests.py workflow` 和 `python -B tools/ci_tests.py timeline`。缺工具时遵守原有环境／权限政策。不删除断言或弱化预期以取得 PASS。文本契约测试须验证等价英文和中文规则；测试迁移须说明理由。
5. 两种文本审阅后，将 `docs/documentation-map.json` 中 `canonical_sha256`、`translation_sha256` 更新为UTF-8 内容按 Git LF 规范化（检出 CRLF 转 LF）后的 SHA-256 摘要。检查器不会自动接受漂移。只有经明确审阅的范围变化才增减登记项；新增维护 Markdown 必须有完整译本和索引。证据例外需要分类与理由，不能用来逃避翻译。
6. PR 写明同步文件对、检查、语义审查范围、未解决项和实际审查者身份。自查不是独立审查。缺译本、本地链接失效或未审阅摘要不符会阻止文档验收；不授予制作权限，也不阻止无关已授权工作。

<a id="5-historical-and-third-party-materials"></a>
## 5. 历史与第三方材料

已完成历史发布报告、独立审查证据、整改快照、第三方原文、许可证／版权声明及其字节内容保持不变。不追溯翻译或改写成当前政策。[历史材料导读](HISTORICAL_MATERIALS.md)提供双语导航、日期、原语言说明及当前规范链接。含历史示例的当前文档仍须完整本地化；一段历史说明不能豁免整份现行指南。

基线盘点没有内置第三方 Markdown。未来加入的第三方原件须登记来源与许可范围，不强制翻译，也不据此推定权利。`LICENSE` 与 `THIRD_PARTY_NOTICES.md` 保留法律声明原文。当前仓库行为由当前源码／测试证明，不由历史证据决定。

<a id="6-drift-prevention-and-verification-limits"></a>
## 6. 防止漂移及验证限制

检查器核验完整覆盖、唯一对应、审阅摘要、语言链接、本地目标／锚点、语言路由边界、章节／表格结构及已登记例外。离线运行，不改写文件、不访问私人记忆，并按同一跨检出表示核对历史原件摘要。已有工作流测试保留中文断言并增加等价英文契约；两种语言均调用现有分镜解析器验证，不改生产代码。

结构／标识自动检查不能证明翻译质量或语义完全一致。须对照源文审查权限、模式、四角色、阶段门、锁定／时间基准、批准、UNKNOWN／UNVERIFIED／BLOCKED 处置及证据限制。明确保留歧义，不为行文流畅削弱规则。外链可访问性及真实生产／创意验收与本地链接检查分开。
