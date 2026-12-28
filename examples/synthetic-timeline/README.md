# 合成时间轴演示

示例只使用脚本生成的 440 Hz 测试音和两条虚构英文字幕，不包含录音或外部素材。它展示时间轴生成、校验和按任意时间计算画面，不生成视频。

在本目录运行 `python generate.py`。最低支持 Python 3.10，需要 PATH 中的 FFmpeg 与 ffprobe，参见[安装与复验](../../docs/21-install-and-verify.md)。脚本会创建 `generated/`，生成输入和四种输出并执行 `--check`。为避免覆盖，目录已存在时脚本会报错；可改用 `python generate.py --output <新的空路径>`。浏览器交互页面使用默认的 `generated/` 路径，生成后打开 `index.html`，按任意顺序拖动滑块观察字幕与圆点。测试音为纯音，播放前注意音量。

此示例不读取私人样片。`generated/` 被 `.gitignore` 排除；演示音频和字幕均由 `generate.py` 现场生成，`index.html` 中的图形和代码是本仓库专用内容，不依赖第三方素材或代码。

## v2 候选与分镜

在仓库根运行 `python examples/synthetic-timeline/generate.py --v2 --output examples/synthetic-timeline/generated`。程序生成合成音频和字幕、完整 v2 候选、分镜样例副本和 shots.json，并复验每组产物。旧浏览器 demo 仍使用默认 v1 运行。

从空的工作目录验证，可将命令中项目路径改为本机克隆位置。输出目录必须尚未存在。

```
python <repo>/examples/synthetic-timeline/generate.py --v2 --output demo-v2
python <repo>/timeline-engine/timeline_engine.py --config demo-v2/config.json --check
python <repo>/timeline-engine/storyboard.py --storyboard demo-v2/storyboard.md --candidate demo-v2/candidate-v01 --lock-id synthetic-example --fps 30 --check-output demo-v2/shots.json
```

预期为两个字幕、两个镜头、90 帧。两个镜头以 [0, 38) 和 [38, 90) 的帧区间衔接，时间轴全长 3 秒。生成器写出 `config.json`、`storyboard.md`、`candidate-v01/artifacts/` 和 `shots.json`，音频仅为本地产生的合成测试音。[配置实测样例](config-v2.reference.json) 与 [分镜实测样例](shots-v2.reference.json) 可用于理解结构。实际校验以同一次生成所得候选与分镜为准，媒体工具版本可影响二进制摘要。

如果提示已有输出，换一个新目录。媒体工具缺失时检查两个命令是否均可从当前终端使用。`--check` 或 `--check-output` 失败时核对候选、锁定编号、FPS 及输入哈希，使用同一次生成的文件组。修改后的分镜应重新导出，再做只读校验。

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
