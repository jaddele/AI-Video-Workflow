<a id="recording-and-subtitle-lock-record"></a>
# 录音与字幕锁定记录

> [English](../TIMELINE_LOCK.md) | 简体中文（完整译本；英文为唯一规范源）

- 本期项目：
- 当前有效 `lock_id`：

按设计包 `docs/10-voice-and-timeline.md` 执行。每次锁定追加一条记录，保留已有音频、字幕与历史锁定。路径以单期目录为基准。制作输入的 SHA-256 对应实际文件内容。

## L01

| 字段 | 记录 |
|---|---|
| 状态 | 待确认 / 已锁定 / 已被新版取代 |
| 脚本版本 | |
| 制作录音路径 / 版本 / SHA-256 | `voice/voice-v01.<扩展名>` |
| 原始精度时长（秒）/ `duration_ms` / 帧率 | |
| 剪映原始 SRT 路径及来源 | `voice/source-v01.srt` |
| 工作 SRT 路径 / 版本 / SHA-256 | `voice/transcript-v01.srt` |
| 首尾与关键锚点核对 | |
| 统一偏移值（毫秒）、字幕拆合或重叠说明 | |
| 取代的锁定及受影响镜头 / 候选 | |
| 创作者确认 / 日期 / 记录出处 | |
| 批准侧车 JSON / SHA-256 / 权威证据出处（如采用） | 参见 `timeline-engine/README.md` |
| 规范化 Cue 映射 / 原始及工作 SRT SHA-256 / 编辑复核 | |

| 原字幕序号或旧锁定 / cue_id | 新 cue_id | 变动原因与源时间范围 | 需复验的镜头或交付物 |
|---|---|---|---|
| | | | |
