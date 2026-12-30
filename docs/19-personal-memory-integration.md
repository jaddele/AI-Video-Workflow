<a id="19私人记忆远端接入"></a>
# 19 | Private memory remote integration

> English (canonical) | [简体中文](zh-CN/19-personal-memory-integration.md)

<a id="默认入口"></a>
## Default entry

Use [Portable Mode](../README.md) directly without personalized context. Do not locate repositories, read private material, create markers or require registration. Standalone analysis does not need this interface. Optional [local project/failure caches](11-workflow-memory.md) require separate authorization and cannot enable Personal Mode or prove remote synchronization.

<a id="私人仓库所有者"></a>
## Private repository owner

1. Outside the public project, explicitly authorize **one** private Git remote and readable revision in the host. Grant minimum task permissions; the host manages repository location, authentication, access policy and real records. Public code accepts no addresses or credentials.
2. Maintain `integrations/ai-video-workflow.yaml` only in that private repository, using the [fictional example](../templates/personal-memory-integration.example.yaml). Start with `enabled: false`. Once the owner-defined recovery entry and handler are ready, the owner explicitly enables it remotely. Disable with `false`; reverify on the next connection.
3. The minimum directory contract contains only the fixed manifest and its declared regular repository file. The private repository defines recovery procedure, stage maps, project entry points, preferences, evidence, logs, versions and maintenance.

<a id="v1-字段"></a>
## v1 fields

The [JSON Schema](../resources/personal-memory-integration.schema.json) uses Draft 2020-12. Duplicate-key and structural validation responsibilities:

- **YAML parser:** reject duplicate keys during parsing so a later `enabled: true` cannot overwrite an earlier `enabled: false`.
- **JSON Schema (Draft 2020-12):** validate required fields, types and rejection of extra keys for three objects; it does not provide generic duplicate-key detection.
- **Host:** if using a last-write-wins parser, explicitly reject duplicates before JSON Schema validation.

`default` is only an example hint; a manifest missing `enabled` is invalid.

| Key | Constraint |
|---|---|
| `schema_version` | Integer `1`. Stop on unknown versions; do not infer compatibility. |
| `integration.id` | `ai-video-workflow` |
| `integration.enabled` | Boolean; only `true` proceeds. String `"true"` is invalid. |
| `integration.public_workflow_repository` | Nonblank string identifying the public project only. Never a download, authentication or redirect target. |
| `integration.recovery_entrypoint` | Literal Git path from repository root using `/`. Reject empty segments, `.`, `..`, absolute paths, backslashes, drive letters, URLs, percent encoding, queries/fragments, leading `~`, whitespace and control characters. No decoding, expansion or local file access. |
| `integration.recovery_authority` | Identifier starting with a lowercase letter, allowing lowercase letters, digits, underscores and hyphens. Default handling is `this_private_repository`. The host may independently authorize other implementations, still limited to the same repository. Unknown identifiers never execute automatically even if structurally valid. |
| `storage.canonical_source` | `remote_git_repository` |
| `storage.local_working_copy` | `optional_cache_only` |

Structural/semantic changes require a new version and compatibility tests. Adding supported authorized identifiers does not require a v1 field-structure change.

To avoid installing a parser, the [reference implementation](../tools/personal_memory.py) reads only the template's YAML subset: one UTF-8 document (maximum 64 KiB), two-level block mappings, child keys indented two spaces, one key/value per line, blank lines and full-line comments allowed. Prefer JSON double-quoted strings; simple English identifiers may be unquoted. Use lowercase booleans and decimal integers. Inline comments, tags, aliases, merge keys, flow collections and multiple documents are unsupported. Reject integration when parsing fails. Local template validation does not establish remote enablement.

<a id="宿主调用"></a>
## Host invocation

From repository root, run `python -B -c "from tools.personal_memory import connect; print(connect())"`. The unauthorized default returns `PORTABLE / NO_OPT_IN`. Once explicitly authorized, the host must supply an available `Remote` connection; missing connection is not treated as disabled. Implement `Remote` within authorization and provide a trusted handler:

```python
from tools.personal_memory import connect

def prepare_task(connection, consent, private_handler, requires_personal):
    status = connect(connection, authorized=consent, recover=private_handler)
    return status, status.can_proceed(requires_personal=requires_personal)
```

- `resolve_commit()` returns a full lowercase Git commit ID for the authorized remote ref. `read_blob(commit, path)` reads the exact regular file at that commit and returns raw bytes. The host must reject symlinks, submodules, redirects and unauthorized reads. Return `None` only for confirmed absence; raise exceptions for timeout, denied access or inability to distinguish denial from absence. Never present a working copy as the remote or search alternative repositories.
- Read the fixed manifest first, then the entry point only after validation and enablement. The host preconfigures `authority`-to-handler mappings; do not dynamically import from the manifest or execute downloaded code. `private_handler(commit, entry_bytes)` recovers under private-repository rules, approved permissions and current revision, returning boolean `True` only after confirming evidence. Readable files do not prove recovery. Private rules cannot expand authorization.
- The Producer privately hands the Director actual version, necessary evidence, impact and blockers through an authorized channel. The host retains evidence within scope; the public interface returns only status/reason codes, never source text, raw exceptions, private paths or credentials. The Reviewer may independently verify; the Creator determines authorization and final acceptance.

<a id="状态与处置"></a>
## States and handling

| Situation | Personal Context | Work that may continue |
|---|---|---|
| No explicit authorization, including default call | `PORTABLE / NO_OPT_IN` | Do not call the connection or look for private material. |
| Authorized but no usable connection, or connection fails resolving commit/reading manifest | `BLOCKED / REMOTE_UNAVAILABLE` | Pause only private-context dependencies; public tasks continue. Do not inspect local cache or other repositories. |
| Authorized but revision cannot be verified | `BLOCKED / UNVERIFIED_REVISION` | Pause private dependencies; check the same source's commit. |
| Remote confirms no manifest, or manifest explicitly disabled | `PORTABLE / NO_MANIFEST` or `PORTABLE / DISABLED` | Run public tasks directly without reading the entry point. |
| Unsupported manifest format, type, path, version or authority identifier | `BLOCKED` | Return the error category for owner review; no cache fallback. |
| Unreadable entry, missing handler, recovery exception or no confirmation | `BLOCKED` | Do not claim successful recovery or require a full historical retelling. |
| Private handler explicitly confirms | `PERSONAL` | Authorized personal context may be used; production gates and operation permissions still apply. |

`can_proceed` checks only private dependencies. Independent tasks pass `requires_personal=False`; tasks needing private evidence must not invent it even in `PORTABLE`. The public repository provides connection interfaces, validation and state decisions, not a general authentication client, sync service or private recovery system.
