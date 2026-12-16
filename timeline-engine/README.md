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
- 四个输出不是一次原子写入；写入过程中断、权限错误或并发操作可能留下部分输出。默认模式逐个以独占创建方式写入，避免覆盖同时出现的文件；`--force` 会覆盖，使用前请自行备份。

## 许可证

本仓库自有代码采用根目录的 [MIT License](../LICENSE)；版权持有人为 Jared。FFmpeg 和 ffprobe 不包含在仓库中，保留各自许可证，见 [第三方声明](../THIRD_PARTY_NOTICES.md)。
