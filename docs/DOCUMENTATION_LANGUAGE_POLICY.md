# Documentation language policy

> English (canonical) | [简体中文](zh-CN/DOCUMENTATION_LANGUAGE_POLICY.md)

## 1. Authority and scope

English is the **only canonical source language**. Simplified Chinese (`zh-CN`) is the complete localization. Both describe identical capabilities, permissions, roles, gates, acceptance criteria and limitations. Translation grants no additional authority. If a discrepancy is found, the English source governs; report and correct both texts before relying on the disputed instruction. Do not invent missing meaning.

This policy covers every maintained Markdown file, including root entries, Agent instructions, Skills and references, docs, templates, examples and engine documentation. [The documentation index](DOCUMENTATION_INDEX.md) pairs every maintained source and translation and lists evidence/notice exceptions. [The machine-readable registry](documentation-map.json) records the same scope and reviewed content digests.

## 2. Paths and entry points

| Source | Complete Chinese counterpart |
|---|---|
| Root `NAME.md` | Root `NAME.zh-CN.md` |
| `docs/<path>.md` | `docs/zh-CN/<path>.md` |
| `templates/<path>.md` | `templates/zh-CN/<path>.md` |
| `skills/<skill>/SKILL.md` | `skills/<skill>/SKILL.zh-CN.md` |
| `skills/<skill>/references/<path>.md` | `skills/<skill>/references/zh-CN/<path>.md` |
| `examples/<example>/<path>.md` | `examples/<example>/zh-CN/<path>.md` |
| `timeline-engine/README.md` | `timeline-engine/README.zh-CN.md` |

Original paths remain canonical. Never move/delete an existing source merely to localize it. `AGENTS.md` and `SKILL.md` remain the machine entry points. Their Chinese counterparts are reading translations, not separate executable policies or additional Skill registrations. Keep Skill machine frontmatter identifiers intact; descriptions may be localized in reading copies. Install complete Skill directories so references remain available; follow the existing root-resolution rules for production docs/templates.

Add reciprocal language links to every maintained pair. Put navigation after machine-readable opening metadata in storyboard files; never insert it before the first metadata list. Link to the same-language maintained target when available. Link to original code, Schema, CSV/JSON/YAML, media and exempt evidence without inventing translated files. Resolve relative links from each actual file location. Preserve old externally referenced heading anchors as explicit identifiers when translating headings, and use canonical English anchors in new links. Repository-relative paths inside commands remain relative to the documented invocation directory, not the translation directory.

## 3. Complete translation and identifiers

Translate all natural-language content: headings, paragraphs, tables, warnings, checklist items, numbered steps, template labels and examples. Preserve section order/numbering, every condition, exception, negative requirement and evidence limitation. A title-only or summary-only translation is incomplete. Do not mix unrelated English/Chinese prose within a maintained document.

Keep code, command options, paths, variables, API names, machine keys, JSON/CSV/Schema structures, product/project/tool names and exact required quotations/logs unchanged where they are identifiers or original evidence. Translate surrounding explanations. Explanatory sample text may be translated when it is not a machine interface; quoted source evidence stays verbatim and receives an explanation. Chinese text in legacy anchor IDs, official product name 剪映 and the explicitly quoted synthetic OCR example is intentional, not untranslated English prose.

Never translate machine status values: `UNKNOWN`, `UNVERIFIED`, `BLOCKED`, `PASS`, `FAIL`, `PENDING`, `REVISE`, `VERIFIED`, `RECONSTRUCTED`, `INFERRED`, `NOT ACHIEVED`, `WATCHED_FULL`, `WATCHED_PARTIAL`, `FRAME_SAMPLED`, `TRANSCRIPT_ONLY`, and other contract enums. In particular, `UNKNOWN` means insufficient knowledge/evidence; `UNVERIFIED` means not verified; `BLOCKED` means a required dependency/permission prevents the dependent work. None is PASS, and none may silently substitute for another. Preserve Portable Mode / Personal Mode and Creator / Director / Producer / Reviewer role identities; translated descriptions do not change their responsibilities.

Do not translate storyboard machine keys `lock_id`, `shot_id`, `start_ms`, `end_ms`, `cue_ids` or alter parsing structure. The canonical storyboard template uses the already-supported `lock_id` spelling. Chinese legacy spellings accepted by the existing parser may remain. CSV, JSON, YAML and Schema interfaces are shared across languages, not duplicated as alternate schemas.

## 4. Synchronized change procedure

1. Locate the pair in the index/registry. Edit the English source first and identify affected rules, links, examples and downstream references.
2. Update the entire affected Chinese counterpart in the same change. For Chinese-origin feedback, first establish the intended English rule; then synchronize the translation. Do not silently change a production rule as a translation fix.
3. Compare sections, tables, numerical limits, command interfaces, role assignments, stop/permission conditions and evidence states. Record unresolved ambiguity in the change report using the original meaning; continue independent work.
4. Run `python -B tools/check_documentation.py`, `python -B tools/ci_tests.py workflow` and `python -B tools/ci_tests.py timeline`. Respect the existing environment/permission policy for missing tools. Do not remove assertions or weaken expectations to obtain PASS. Text-contract tests must validate equivalent English and Chinese requirements; test migration must be explained.
5. After reviewing both texts, update their `canonical_sha256` and `translation_sha256` in `docs/documentation-map.json` to SHA-256 digests of UTF-8 content with checkout CRLF normalized to Git LF. The checker deliberately does not auto-accept drift. Add/remove registry entries only to reflect an explicitly reviewed scope change; new maintained Markdown needs a complete pair and index entry. Exempt evidence requires classification and justification, not an escape from translation.
6. Include synchronized file pairs, checks, semantic-review scope, unresolved issues and actual reviewer identity in the PR. Self-review is not independent review. A missing translation, broken local link or unreviewed digest mismatch blocks documentation acceptance; it does not grant production permissions or block unrelated authorized work.

## 5. Historical and third-party materials

Preserve completed historical release reports, independent review evidence, remediation snapshots, third-party originals, license/copyright notices and their byte content. Do not retroactively translate or rewrite them into current policy. [Historical materials](HISTORICAL_MATERIALS.md) provides bilingual navigation, dates, original-language context and current-rule links. Existing current documents containing dated examples remain maintained documents and require full localization; a historical paragraph does not exempt an entire current guide.

No third-party Markdown is vendored in the baseline inventory. Future third-party originals must be registered with provenance and permission scope; translation is not required, and no rights are inferred. `LICENSE` and `THIRD_PARTY_NOTICES.md` remain original legal notices. Current repository behavior is established by current sources/tests, not historical evidence.

## 6. Drift prevention and verification limits

The checker verifies complete file coverage, unique pairs, reviewed digests, language links, local destinations/anchors, language-routing boundaries, section/table structure and registered exceptions. It is offline and does not rewrite files or access private memory. Historical evidence hashes are checked using the same checkout-independent representation. Existing workflow tests retain Chinese assertions and add equivalent English contracts; the storyboard parser is exercised against both languages without changing production code.

Automated structure/token checks cannot prove translation quality or semantic identity. Review permission boundaries, modes, four roles, stage gates, lock/timebase rules, approvals, UNKNOWN/UNVERIFIED/BLOCKED handling and evidence limitations against the source. Keep ambiguity explicit; do not weaken a rule to make the translation sound natural. External URL reachability and real production/creative acceptance are separate from local-link validation.
