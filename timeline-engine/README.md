# Timeline Engine

将已锁定的音频和 SRT 按同一时间区间生成 WAV、SRT、浏览器 JavaScript 和 Markdown 锁定报告。模块不包含任何录音或字幕素材。

## 依赖

- 最低支持 Python 3.10，使用标准库。v0.2.0 的 [GitHub Actions 运行 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) 在 Ubuntu 24.04 和 Windows Server 2022 上分别通过 Python 3.10、3.11、3.14 的测试。Python 3.12、3.13 不在该矩阵中。测试使用合成数据，真实素材端到端生产验证需另行完成。见[安装与复验](../docs/21-install-and-verify.md)。
- 已安装并在 PATH 中可调用的 `ffmpeg` 和 `ffprobe`。不需要安装 Python 包。FFmpeg 支持的音频格式可作为输入，取第一条音频流；输出为 PCM 16-bit WAV，保留输入的声道和采样率。
- 为获得可逐字节复现的输出和 `--check` 结果，请固定 FFmpeg 版本及构建；不同版本的解码或 WAV 元数据可能不同。

## 使用

1. 复制 `config.example.json` 为自己的配置文件，填写输入路径、两个文件的 SHA-256、采样率、截取范围及四个输出路径。`--config` 参数中的相对路径以启动命令的当前工作目录为基准；配置文件**内部**的音频、SRT 和输出相对路径均以配置文件所在目录为基准，与启动目录无关。也可使用绝对路径。配置示例中的哈希为占位符，不能直接运行。可用 PowerShell 的 `Get-FileHash <文件路径> -Algorithm SHA256` 计算哈希。
2. 运行 `python timeline_engine.py --config path/to/config.json`。默认只创建新输出：任何一个输出已存在时会拒绝生成；明确需要覆盖时使用 `--force`。输入、配置及各输出路径必须互不相同。
3. 运行 `python timeline_engine.py --config path/to/config.json --check`。工具在系统临时目录重新生成并逐字节比较；不会创建或改写配置、输入或输出。缺失或不匹配时以非零状态退出。`--check` 与 `--force` 不可同时使用。
4. 运行测试：`python -m unittest discover -s tests -v`。测试只在系统临时目录合成音频和字幕。

配置的顶层、source 和 clip 使用已文档化的键名。未知键会在读取媒体和写产物前报错，包含字段位置。v2 专属 clip 键仅在 v2 使用。旧配置若包含曾被忽略的拼写错误，先核对原意再改正字段。

## 时间和字幕规则

- `startMs` 和 `endMs` 是音频及源 SRT 共用的毫秒时间，区间为 `[startMs, endMs)`；两个边界必须恰好落在采样点上，源音频必须足够长，`sampleRate` 必须等于源音频实际采样率。音频按采样点裁剪，不做重采样。
- SRT 使用 UTF-8（可带 BOM），每个块由唯一正整数序号、`HH:MM:SS,mmm --> HH:MM:SS,mmm` 和至少一行文本组成，块间空行。支持长小时数及多行字幕，将样式标签当作普通文本。时间行不支持位置属性或 WebVTT 设置。整个文件须按起始时间排序，时间有效且无重叠。详见[锁定前字幕规范化](#锁定前字幕规范化)。完全位于区间外的字幕忽略；任何与区间相交但跨越任一边界的字幕会报错，须调整截取范围或源字幕。至少要选中一条完整字幕。输出重新从 1 编号，并在 JavaScript 和报告保留源序号。
- `markersMs` 是按时间严格递增的数组，每项 `{ "name": "...", "timeMs": 0 }`，时间相对截取起点，范围 `[0, endMs - startMs)`，名称唯一。可省略或设为空数组。消费者应遍历数组，不依赖对象键顺序。
- JavaScript 赋值给 `window.sampleTimeline`，包含 `lockId`、`durationMs`、有序 `markersMs` 和 `cues`；字幕含 `sourceId`、`cueId`、`startMs`、`endMs`、`text`。报告记录输入和产物哈希与采样区间。输出不会包含源文件路径或字幕正文在报告中。
- 以上为 v1 兼容接口。四个输出先分别暂存、校验，再发布；可捕获的写入错误会回滚本次发布。同一路径的并发引擎写入会拒绝。旧接口的独立文件不构成原子事务：进程被强制终止可能留下部分文件、`.timeline-lock` 锁或 `*.timeline-*` 暂存备份。先确认进程已退出并核对原候选，再处理明确属于失败执行的残留；正式候选用下列 v2 接口。

## v2：精确时间与完整候选

沿用现有配置的 `lockId` 和带哈希的 `source`，加上 `"schemaVersion": 2`，并替换以下两节：

```json
{
  "clip": {"sampleRate": 44100, "startSample": 0, "subtitleBoundary": "strict"},
  "output": {"candidateDir": "output/candidate-v01"}
}
```

- `startSample`（包含）和 `endSample`（排除）是源音频采样编号。也可改用 `startMs` / `endMs`，每个边界独立取 `ceil(ms × sampleRate / 1000)`，相邻片段共用边界，不丢不重；向后误差小于一个采样。不可混用两组字段。省略起点表示 0，省略终点解码到 EOF，保留不足一毫秒的音频尾部。显式终点超出音频则失败。`durationMs` 是局部精确采样时长换算后的向上取整值，不能反推采样数或整片帧数。
- `strict` 默认拒绝跨**实际采样边界**的字幕；显式选择 `clip` 才取相交部分。空工作 SRT（仍需哈希）及有音频但无字幕的区间均可生成空字幕文件；不改源文件。整个源 SRT 的重叠字幕会报出冲突序号。
- `timeline.json` 和浏览器 `window.sampleTimeline` 保留原有 `cueId`（局部顺序）、`sourceId`（源 SRT 序号）及局部 `startMs`/`endMs`；v2 新增 `sourceCueId`（例如源第 17 条为 `C0017`，与 `lockId` 组成引用）、`localIndex`、原始 `sourceStartMs`/`sourceEndMs`、`clipped` 和 `clip` 的采样区间。精确局部区间为源字幕与 `[startSample, endSample) / sampleRate` 的交集减去片段起点。兼容的整数毫秒字幕端点各向上取整，误差小于 1 ms；投影后零宽的字幕只保留在时间轴，输出 SRT 对实际可输出行重新连续编号。
- `candidateDir/artifacts/` 是唯一供下游消费的完整候选，含 WAV、SRT、JS、报告、`timeline.json` 和记录五个产物大小及 SHA-256 的 `manifest.json`。工具在同一文件系统暂存并校验，预留从未使用的候选目录，再以目录改名公开完整产物。`--check` 验证清单并重新生成比较；v2 禁止 `--force`。中断时，无 `artifacts/` 的目录或旁边的 `.候选名.staging-*` 是未提交产物：已有成功版本不受影响，可使用新候选名重试。确认没有运行中的进程后，才处置失败版本的专属残留。这里的提交边界不保证断电持久性。
- v1 的输出路径、字段和正常历史配置不变。回滚与独占发布使用本地文件系统操作；v1 的独占创建及分镜 JSON 的默认发布需要文件系统支持硬链接（如 NTFS 或常见 Linux 本地文件系统）。

## 校验分镜与导出渲染区间

先生成起点为 0、未指定终点的完整 v2 候选，然后运行（省略 `--output` 只校验）：

```bash
python storyboard.py --storyboard project/storyboard.md --candidate output/candidate-v01 --lock-id L01 --fps 30 --output project/shots.json
```

`storyboard.md` 是镜头数据的唯一编辑源；只解析现有 `shot_id | start_ms | end_ms | cue_ids` 主镜头表。使用锁定记录批准的 `--lock-id` 与 `--fps`（支持 `30000/1001`）。需要机器交叉核验时另外传入 `--approval`、`--audio`、`--srt`，候选提供确切采样时长及源字幕区间。主镜头按序覆盖 `[0, ceil(samples × 1000 / rate))`，每个镜头填写全部相交的源 Cue ID；用 `—` 标记无字幕。每个帧边界取 `ceil(ms × fps / 1000)` 并限制在 `ceil(samples × fps / rate)` 内，右端不含且不接受零帧镜头。`shots.json` 是派生文件；需要重新生成并替换时显式加 `--force`。

### 校验已有的 shots.json

下游按 [shots.json 结构](../resources/shots.schema.json) 读取镜头表。以 [分镜样例](../examples/synthetic-timeline/storyboard-v2.md) 验证接入。使用前将上一节命令中的 `--output project/shots.json` 换成 `--check-output project/shots.json`，以当前 Markdown、候选、lock_id 和批准帧率重新推导。它会在差异时退出非零，保留文件不变。时间段和帧区间使用左闭右开，Cue ID 对应候选的 sourceCueId。

结构校验覆盖类型和字段，CLI 另核对候选清单、镜头覆盖、帧边界和 Cue 交集。v2 导出声明 `cue_id_namespace = sourceCueId`，包含候选清单 SHA-256 和批准记录 SHA-256。未提供侧车的旧方式会生成 `approval_sha256: null`。旧 v1 shots 可用同一 Schema 读取，历史 Cue 顺序符合当前契约时也可执行只读复验。要求绑定侧车时生成新 v2 文件。资产、镜头描述、屏幕文字、音效及其他创意制作备注保留在 storyboard.md，按 shot_id 查阅。合成消费者测试验证读取和定位，实际 HyperFrames 或 GSAP 工程接入仍需项目验收。

## 锁定前字幕规范化

原始 SRT 保持只读。人工在锁定前处理重叠并保存独立的工作 SRT。对齐时长可以改变阅读节奏；拆分会改变断句或信息出现时间；合并会改变说话者区分或上下文；略去会损失信息。这些取舍由编辑复核并写明理由。对话确需同时出现时先由导演决定是否将一条变为画面注释。本单轨引擎从合法的工作 SRT 生成候选。

```text
python timeline-engine/subtitle_preflight.py --working voice/transcript-v02.srt --original voice/original.srt --map voice/cue-map-v02.json
```

映射 JSON 使用 `schema_version: 1`，`original_sha256`、`working_sha256` 和 `cues`。每个原始序号在 `cues` 中恰好出现一次，行字段为 `original_id`（正整数）、`working_ids`（按时间排序）和 `reason`。一对多表示拆分，多条原始映射到同一工作 ID 表示合并，空数组表示明确删除。所有工作序号必须有来源。每个映射通常与原 Cue 有正长度的时间交集；完全移位时，用可追溯的 `timing_evidence` 记录人工复核。工具校验交集、引用和实际哈希。拆分、合并及删改的语义与节奏由编辑比对原文和音轨确认。无编辑映射的单轨文件可仅用 `--working` 查语法和重叠。锁定后更改工作 SRT 时保存新版并重新审批。

## Timeline Lock 批准侧车

根据项目中已授权的批准记录制作独立 JSON，字段详见 [批准 Schema](../resources/timeline-lock-approval.schema.json)。`duration` 以秒为单位采用正有理数，`fps` 同样使用 `numerator` 和 `denominator`。记录每声道的 PCM 帧数 `sample_count`、采样率与声道数。可另记录 `pcm_bit_depth`（源文件的整数 PCM 容器位深，从 8、16、24、32 选择）。日期使用带时区的 ISO 8601 格式。源音频需为所用 Python wave 支持的整数 PCM WAV。已有 v1 批准侧车可省略位深声明，验证时仍检查文件格式。批准人字段和证据引用由真实有权批准的流程提供，CLI 仅核对结构、文件和数值一致性。

```text
python timeline-engine/timeline_lock.py --approval voice/approval.json --audio voice/source.wav --srt voice/work.srt --candidate output/candidate-v01 --fps 30000/1001
python timeline-engine/storyboard.py --storyboard storyboard.md --candidate output/candidate-v01 --lock-id L01 --fps 30000/1001 --approval voice/approval.json --audio voice/source.wav --srt voice/work.srt --output shots.json
```

锁定校验只读。它核对 WAV 实读长度和采样结构、两项源哈希、候选清单、实际切段 WAV、时长及 Cue 映射。候选必须是连续的 16-bit PCM，逐样本按引擎当前整数转换规则比对已批准源切段。对重算候选清单后替换同规格音频的情况也会报错。该校验覆盖机械一致性，批准侧车与候选各自形成摘要并由 shots 引用，无循环签名。分镜导出需要全长 v2 候选。旧引擎 v1 和历史 v2 候选仍沿用原读法；既有 v2 可以在不写回候选的情况下另外核对侧车，旧 v1 沿用原 CLI 的 `--check`。批准由项目权威证据认定。Schema 文件用于结构审查；CLI 用标准库执行字段和跨文件核验，无需联网载入 JSON Schema。

## 进程与兼容性

媒体探测超时 60 秒，音频生成超时 1800 秒。错误包含外部工具退出码或超时，以及可用的 stderr 尾部。已有派生分镜先用 `--check-output` 比对，确认可替换时使用 `--force`，否则选择新路径。

## 许可证

本仓库自有代码采用根目录的 [MIT License](../LICENSE)；版权持有人为 Jared。FFmpeg 和 ffprobe 不包含在仓库中，保留各自许可证，见 [第三方声明](../THIRD_PARTY_NOTICES.md)。

## Production approval boundary

Use storyboard.py with --require-approval and all of --approval, --audio and
--srt for production. The approval record must come from the project's
authorized approval process. The verifier checks consistency and hashes,
and cannot authenticate the approver's identity. Synthetic examples can
omit approval and produce a null approval_sha256. Such exports cannot be
loaded by load_production_shots. Production consumers should use that
function with the authoritative inputs and consume its returned data.

Candidate validation captures file contents and identities, checks the
derived captions and report against the same generation functions, and
rechecks the paths before returning. Consumers must use the validated
snapshot or revalidate before use. Files can change after validation.
Directory checks cover the candidate root, artifacts and their direct
files. Windows reparse points and POSIX symlinks are rejected. Parent
directories outside the candidate root remain the caller's responsibility.
