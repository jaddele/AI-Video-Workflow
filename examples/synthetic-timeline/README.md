# 合成时间轴演示

示例只使用脚本生成的 440 Hz 测试音和两条虚构英文字幕，不包含录音或外部素材。它展示时间轴生成、校验和按任意时间计算画面，不生成视频。

在本目录运行 `python generate.py`。需要 Python 3.10+ 和 PATH 中的 FFmpeg、ffprobe；脚本会创建 `generated/`，生成输入和四种输出并执行 `--check`。为避免覆盖，目录已存在时脚本会报错；可改用 `python generate.py --output <新的空路径>`。浏览器交互页面使用默认的 `generated/` 路径，生成后打开 `index.html`，按任意顺序拖动滑块观察字幕与圆点。测试音为纯音，播放前注意音量。

此示例不读取私人样片。`generated/` 被 `.gitignore` 排除；演示音频和字幕均由 `generate.py` 现场生成，`index.html` 中的图形和代码是本仓库专用内容，不依赖第三方素材或代码。
