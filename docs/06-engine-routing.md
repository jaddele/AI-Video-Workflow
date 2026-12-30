<a id="工具选择与能力发现"></a>
# Tool selection and capability discovery

> English (canonical) | [简体中文](zh-CN/06-engine-routing.md)

Start with the episode's shot requirements and existing environment; prefer the simplest route that can do the work. Static visuals may need no animation engine; basic vector motion can use existing web or editing tools. Evaluate specialized tools for complex spatial, character or high-density scenes. This repository's Timeline Engine can handle the recording timeline if inputs meet its configuration and subtitle rules.

<a id="一条命令先本地后-github"></a>
## One command: local first, then GitHub

Use one routine entry point. Private memory is not read by default; retain `--offline` without network authorization:

```bash
python tools/capability_discovery.py "motion graphics" --offline
```

It follows this fixed order:

1. Only when private JSON summary search is explicitly enabled, read the authorized directory under the [memory rules](11-workflow-memory.md), returning a small number of summaries per category. Missing memory does not block public tool selection.
2. Search local `resources/capability-catalog.json`.
3. Return local catalog matches directly; by default, do not access the network.
4. With no match and network authorization, call GitHub Repository Search API once, returning at most five public repository summaries by default.
5. Cache compact metadata on the user's machine for seven days by default; request again only after expiry.
6. Fall back to existing cache on network failure. `--offline` never uses networking; `--refresh --always-discover` forces comparison with fresh results.

This design deliberately limits agent attention and token consumption:

- Use 2–5 capability keywords, at most eight; do not search with the full task description.
- Run one entry command per task; do not repeat the same keywords in browser/GitHub search.
- Return five results by default, at most ten; deeply read only the top 1–3 new candidates' README, LICENSE and necessary installation instructions.
- Reuse existing findings if a local record is `reviewed` and `reviewed_at` is within 90 days. Do not reread README/LICENSE unless the task needs uncovered details or upstream changes are substantial.
- The search interface retrieves only repository metadata: no per-repository detail requests, source scans or code downloads.
- Results are candidates, not recommendations, licensing conclusions or installation permission.
- Memory directories are local private data, Git-ignored by default; read matching summaries only instead of scanning entire files.

The older `tools/capability_search.py` remains an entirely offline searcher. For local matching with no network access, use it directly or add `--offline` to the discoverer.

Project memory can also record project-level mappings of “capability -> tool -> status -> experience.” See [project memory and failure experience](11-workflow-memory.md) for initialization, recording, search and archiving.

<a id="评估边界"></a>
## Assessment boundaries

Record selected tools' purpose, version, license, installation/runtime conditions, privacy, cost, preview and exit plan. Recheck candidate README, releases, LICENSE, dependencies and installation scripts for the actual task. Models, fonts, sample assets and hosted services may have separate terms. Never assume code without an explicit license is freely reusable.

The discoverer does not install dependencies, execute third-party scripts, download models, call paid APIs or automatically add GitHub results to the formal catalog. Human review and small-scale validation precede catalog status updates. See [cost and permission](05-cost-and-permission.md) for approval scope.
