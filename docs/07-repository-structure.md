<a id="仓库与单期目录"></a>
# Repository and episode directories

> English (canonical) | [简体中文](zh-CN/07-repository-structure.md)

The repository entry point, tools, documents, templates, Skills and synthetic examples are respectively at root `README.md`, `timeline-engine/`, `docs/`, `templates/`, `skills/` and `examples/`. Optional local project cache `.workflow-memory/` is excluded by `.gitignore` and is not public repository content. See the [file manifest](../MANIFEST.md) for provenance.

Create a separate working directory outside the repository for each episode. As needed, copy `templates/VIDEO_BRIEF.md`, `SCRIPT.md`, `STYLE_GUIDE.md`, `TIMELINE_LOCK.md`, `STORYBOARD.md`, `TOOL_PLAN.md`, `REVIEW.md` and the two manifest templates into editable files. Create asset, recording, engine and output directories as needed. Private recordings, subtitles, logs and finished videos belong in the episode directory; do not add them to the public repository without authorization. After explicit authorization, project/failure caches retain only necessary text summaries and default to `.workflow-memory/`. For sharing across repositories, point `AI_VIDEO_WORKFLOW_MEMORY_DIR` to an authorized external directory. This does not enable private remote integration or synchronization.

Version output candidates and distinguish samples, full previews, masters and release versions. Review records also identify the associated script, lock and candidate versions. Let the episode's scale determine the actual layout; no fixed engine directory is required.
