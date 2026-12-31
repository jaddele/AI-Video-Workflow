<a id="09--licenses-and-third-party-asset-boundaries"></a>
# 09｜许可证与第三方素材边界

> [English](../09-license-and-attribution.md) | 简体中文（完整译本；英文为唯一规范源）

<a id="basic-principles"></a>
## 基本原则
“GitHub 上能看到”不等于“可以复制进自己的开源仓库”。每个项目分别核对：
- 仓库代码许可证
- Skill/提示词/文档版权
- 示例图片、视频和渲染结果许可
- 字体、音乐、音效许可
- 模型权重与服务条款
- npm/Python 依赖许可证

<a id="episode-records"></a>
## 单期记录

| 文件 | 一行记录什么 | 至少填写 |
|---|---|---|
| `asset-manifest.csv` | 一份实际采用的资产或一组具有同一来源与条款的文件，含配音、矢量图、实拍、字体、BGM、音效和外部示例片段。`asset_id` 用于分镜引用。 | 相对路径、素材类别、来源、创作者或权利方、来源版本或取得日期、许可证及证据、变更与限制、署名原文、可用范围、核对日期及核对人。 |
| `dependency-manifest.csv` | 一项实际采用的工具、运行库、插件、外部 Skill、模型或权重。代码与权重许可不同则分行。 | 名称与类型、精确版本或 commit、官方来源、对应条款及证据、本地使用或随项目再分发、所需 NOTICE/署名、适用范围、核对人及日期。发布时用锁文件核对再分发范围内的间接依赖。 |

从 [素材清单模板](../../templates/ASSET_MANIFEST.csv) 和 [依赖清单模板](../../templates/DEPENDENCY_MANIFEST.csv) 复制为单期文件，使用 UTF-8 CSV，含逗号的字段用双引号包裹。来源保留实际页面或仓库地址，`license_evidence` 写明版本对应的许可证链接、授权记录或可复查的本地证据位置。对原创内容注明创作者与本期获准用途，对外部作品记录实际授权范围，无需公开私有授权原件。

- `usage_scope` 可写 `local-only`、`publish-video`、`public-repo`，分别对应本地制作、视频传播和把实际文件纳入公开仓库。若授权覆盖多项可并列填写。`commercial_use_checked` 记 `yes`、`no` 或 `pending`，并备注是否获准及限制。`verification_status` 使用 `pending`、`verified` 或 `excluded`。待核对和已排除的项目先从对应发布候选中移出。
- 视频成片与仓库发行分别核对使用范围。第三方声明汇总实际随仓库分发的项目名称、版本、许可证、来源及版权声明，附该许可要求的 LICENSE 或 NOTICE。成片字幕、简介或片尾所需的署名文本按素材条款执行。
- 私人项目及其素材、截图、日志和交付视频应留在独立私有位置；公开示例使用专门制作且确认可公开的输入。
- 本仓库自有内容已由创作者选定 MIT；[LICENSE](../../LICENSE) 的版权持有人为 Jared。

<a id="special-cases-in-current-resources"></a>
## 当前资源中的特殊情况

### FY Code Animation
`LICENSE.md` 是自定义免费使用/分享说明，不是标准 MIT/Apache；明确要求不得将其原创整理内容重新包装成付费课程、付费 Skills 或收费资料出售。不要复制其源码、配方或文档进本仓库。仅记录链接和功能摘要；复用具体内容前先取得明确授权并保留来源。

### Drawn by Code
主代码仓库采用 MIT，但许可证明确说明字体、音效和示例渲染不都包含在 MIT 授权内。不要直接复制示例 MP4/GIF、字体或音效。

### Papermotion
仓库采用 MIT，但 README 明确提示实验性、由 AI Agent 编写、API 可能变化。采用时固定 commit，做代码审查和隔离测试。

### HyperFrames / BrewReel / video-shotcraft
仓库许可证分别为 Apache-2.0。复制或修改代码时保留许可证与 NOTICE（如有）；若仅作为外部依赖，仍应记录版本和许可。

### WhisperX
仓库许可证为 BSD 2-Clause。模型权重、说话人分离模型和依赖可能有独立许可。

<a id="public-release-checklist"></a>
## 公开发布检查
- [x] 创作者已确认本项目采用 MIT；版权持有人为 Jared；最终公开范围仍需确认。
- [ ] 每个第三方项目记录官方仓库、固定版本/commit、许可证。
- [ ] 没有复制未经许可的 Skill、源码、图片、音频、视频。
- [ ] 字体、音乐、音效、素材和模型有来源记录。
- [ ] 根目录 [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) 与实际发布范围一致，所需第三方许可证文本、NOTICE 和视频署名齐全。
- [ ] 仓库无 API Key、Cookie、auth 文件、私人录音和个人日志。
- [ ] README 不暗示第三方项目为本项目官方合作伙伴。
- [ ] 许可不明确的资源先排除，不凭“开源”二字推断可商用。
