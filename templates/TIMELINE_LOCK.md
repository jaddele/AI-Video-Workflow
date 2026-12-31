<a id="录音与字幕锁定记录"></a>
# Recording and subtitle lock record

> English (canonical) | [简体中文](zh-CN/TIMELINE_LOCK.md)

- Episode project:
- Current valid `lock_id`:

Follow design-pack `docs/10-voice-and-timeline.md`. Append a record per lock, preserving existing audio, subtitles and historical locks. Paths are relative to episode root. Production-input SHA-256 covers actual file contents.

## L01

| Field | Record |
|---|---|
| Status | Pending confirmation / locked / superseded |
| Script version | |
| Production recording path / version / SHA-256 | `voice/voice-v01.<extension>` |
| Original-precision duration (seconds) / `duration_ms` / frame rate | |
| Original 剪映 SRT path and provenance | `voice/source-v01.srt` |
| Working SRT path / version / SHA-256 | `voice/transcript-v01.srt` |
| Endpoints and key anchors checked | |
| Shared offset (milliseconds), subtitle splits/merges or overlap notes | |
| Superseded lock and affected shots / candidates | |
| Creator confirmation / date / record source | |
| Approval sidecar JSON / SHA-256 / authoritative evidence source if used | See `timeline-engine/README.md` |
| Normalized Cue mapping / original and working SRT SHA-256 / editorial review | |

| Original sequence or old lock / cue_id | New cue_id | Reason and source range | Shots/deliverables to revalidate |
|---|---|---|---|
| | | | |
