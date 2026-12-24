# Timeline Engine

将已锁定的音频和 SRT 按同一时间区间生成 WAV、SRT、浏览器 JavaScript 和 Markdown 锁定报告。模块不包含任何录音或字幕素材。

## 依赖

- Python 3.10 或更高版本，仅使用标准库。
- 已安装并在 PATH 中可调用的 `ffmpeg` 和 `ffprobe`。不需要安装 Python 包。FFmpeg 支持的音频格式可作为输入，取第一条音频流；输出为 PCM 16-bit WAV，保留输入的声道和采样率。
- 为获得可逐字节复现的输出和 `--check` 结果，请固定 FFmpeg 版本及构建；不同版本的解码或 WAV 元数据可能不同。

## 使用

1. 复制 `config.example.json` 为自己的配置文件，填写输入路径、两个文件的 SHA-256、采样率、截取范围及四个输出路径。`--config` 参数中的相对路径以启动命令的当前工作目录为基准；配置文件**内部**的音频、SRT 和输出相对路径均以配置文件所在目录为基准，与启动目录无关。也可使用绝对路径。配置示例中的哈希为占位符，不能直接运行。可用 PowerShell 的 `Get-FileHash <文件路径> -Algorithm SHA256` 计算哈希。
2. 运行 `python timeline_engine.py --config path/to/config.json`。默认只创建新输出：任何一个输出已存在时会拒绝生成；明确需要覆盖时使用 `--force`。输入、配置及各输出路径必须互不相同。
3. 运行 `python timeline_engine.py --config path/to/config.json --check`。工具在系统临时目录重新生成并逐字节比较；不会创建或改写配置、输入或输出。缺失或不匹配时以非零状态退出。`--check` 与 `--force` 不可同时使用。
4. 运行测试：`python -m unittest discover -s tests -v`。测试只在系统临时目录合成音频和字幕。

## 时间和字幕规则

- `startMs` 和 `endMs` 是音频及源 SRT 共用的毫秒时间，区间为 `[startMs, endMs)`；两个边界必须恰好落在采样点上，源音频必须足够长，`sampleRate` 必须等于源音频实际采样率。音频按采样点裁剪，不做重采样。
- SRT 使用 UTF-8（可带 BOM），字幕序号是唯一正整数，无需连续。整个文件必须按时间排列、时间有效且无重叠。完全位于区间外的字幕忽略；任何与区间相交但跨越任一边界的字幕会报错，须调整截取范围或源字幕。至少要选中一条完整字幕。输出重新从 1 编号，并在 JavaScript 和报告保留源序号。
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

`storyboard.md` 是镜头数据的唯一编辑源；只解析现有 `shot_id | start_ms | end_ms | cue_ids` 主镜头表。使用锁定记录批准的 `--lock-id` 与 `--fps`（支持 `30000/1001`），候选提供确切采样时长及源字幕区间。主镜头按序覆盖 `[0, ceil(samples × 1000 / rate))`，每个镜头填写全部相交的源 Cue ID；用 `—` 标记无字幕。每个帧边界取 `ceil(ms × fps / 1000)` 并限制在 `ceil(samples × fps / rate)` 内，右端不含且不接受零帧镜头。`shots.json` 是派生文件；需要重新生成并替换时显式加 `--force`。

## 许可证

本仓库自有代码采用根目录的 [MIT License](../LICENSE)；版权持有人为 Jared。FFmpeg 和 ffprobe 不包含在仓库中，保留各自许可证，见 [第三方声明](../THIRD_PARTY_NOTICES.md)。
