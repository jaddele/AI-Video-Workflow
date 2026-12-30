<a id="18公共项目可选个人记忆与知识演进治理"></a>
# 18 | Public project, optional personal memory and knowledge evolution governance

> English (canonical) | [简体中文](zh-CN/18-knowledge-evolution-governance.md)

Status: public product and maintenance rules. They do not establish implementation or production acceptance, or promise a release/recommended version (see section 5.1).

<a id="1-产品定位两个独立系统不是新旧版本"></a>
## 1. Product positioning: two independent systems, not old/new versions

The public project and private memory repository have distinct responsibilities and independent versions. They are neither old/new or basic/upgraded editions nor complete mirrors of one repository.

- **Public Project / Public Production Entry** is the video-production entry point for all developers/users and authority for general workflow, mature methods, Skills, templates, engineering tools, data contracts, tests and public cases.
- **Personal Memory / Memory Vault** is an optional personalization layer for production preferences, creative logs, project history and private evidence. Maintainers may also keep retrospectives, failure records, development decisions and method candidates in authorized private repositories.
- The public project depends on no private repository, account, path or data; reliable independent production must be possible without private memory. Private memory must not become an upgraded edition or full copy of the public project.
- Authoritative public methods stay in the public project. Private memory may reference public release/tag/Commit/PR and store personal differences, retrospectives, provenance and evidence, without copying the full public code, Skills, templates or docs.
- Each has its own version axis: public release/tag and Git Commit versus private Commit/provenance records. Updating one does not automatically upgrade the other.

<a id="2-生产与研发的角色切换"></a>
## 2. Switching production and development roles

<a id="21-视频制作公共项目的使用者"></a>
### 2.1 Video production: public-project users

During production, Creator, Producer, Director and Reviewer first use the public project's currently recommended formal version. Each real episode also validates public workflow, Skills, templates, interfaces and quality gates.

- Default Portable Mode depends only on the public project, current inputs and necessary tools. Continue normal production without private memory, private access or opt-in.
- Personal Mode is optional: only after user-authorized connection and explicit [remote-manifest](19-personal-memory-integration.md) enablement, read relevant preferences, creative logs or specific history under private recovery rules, limited to current task needs.
- Personalization never overrides public contracts, current project files, version locks, authorization or actual validation.
- Successful private recovery must not be a default public-production prerequisite. Pause only tasks actually dependent on an enabled private decision/evidence item.

<a id="22-结项复盘公共项目的开发者"></a>
### 2.2 Closeout retrospective: public-project developers

After production, maintainers may select general methods from public evidence. Private retrospectives are performed only by explicitly integrated users/maintainers with approved writes. Portable users skip private steps and may still contribute.

1. **Private retention (when authorized):** keep necessary full retrospective, original evidence references, episode state and preferences.
2. **Extract candidates:** distinguish general methods, preferences, episode facts and unverified hypotheses.
3. **Compare public work:** inspect existing docs, Skills, code, tests, open PRs and current version; choose reuse, addition, merge/replacement, deferral or private retention. Do not migrate duplicates without new value.
4. **Sanitize and validate:** rewrite independently; check scope, counterexamples, privacy, licenses and evidence. The data owner reviews specific public content; never directly copy private originals/assets.
5. **Contribute and revalidate:** use a minimal PR for community review, then return to real production after merge.

Production is the user role; closeout extraction is the developer role. This is a role switch, not a repository upgrade.

<a id="3-两个系统都要维护公共更新不追求完美主义"></a>
## 3. Maintain both systems without public-update perfectionism

- Regularly maintain public workflow, Skills, tools, contracts, tests and documentation. Update once scope, minimum evidence and compatibility thresholds are clear; label unverified parts as candidates, limitations or known issues instead of postponing indefinitely for perfection.
- Users maintain private preferences/logs themselves; authorized integrated maintainers may maintain retrospectives, failures, provenance and development decisions. Deduplicate, correct stale status and remove duplicate drafts periodically while preserving necessary audit evidence.
- Lightly select public candidates at episode closeout; consolidate migration review before formal releases. Repeated serious failures or significant general improvements may merit earlier focused review. No mandatory scheduling service or public change every episode is required.

<a id="4-隐私与权威边界"></a>
## 4. Privacy and authority boundaries

- The public repository defines integration contracts/isolation only. The private repository owns enablement, entry points, stage read maps, recovery rules, record organization, provenance and versions. Do not default to scanning, locating, networking to or uploading private memory.
- Never put a specific user's Vault address, identity, account, private path/file/API into public code.
- Public methods, Skills, templates and engineering contracts follow the public repository; live episode state follows the project directory; personal preferences, private logs, retrospectives and evidence follow the user-authorized memory repository.
- Missing private memory does not block public production. Block only an explicitly enabled task portion actually dependent on private information.

<a id="5-版本管理与仓库整洁"></a>
## 5. Version management and repository hygiene

<a id="51-正式版本"></a>
### 5.1 Formal versions

- README lists the latest three formal versions and one recommended version; list all if fewer than three, never invent releases. Recommendation has only three states: (1) a formal Release exists; (2) no Release, but a publicly eligible, maintainer-accepted recommended Commit exists; (3) neither exists, explicitly state “no recommended version.”
- Production defaults to the current recommendation when available. Otherwise pin and honestly label a reviewed Commit for validation without calling it project-recommended. Never call an ordinary candidate branch a formal version.
- Prefer active maintenance of the latest recommendation and one or two predecessors only when compatibility requires it. Displaying three versions does not promise equal support for all three.
- Do not copy entire repository directories for every version or retain multiple parallel main development lines long-term.

<a id="52-历史与分支清理"></a>
### 5.2 History and branch cleanup

- Cleanup targets stale branches, duplicate files, old builds, temporary caches and superseded working copies, not traceable project history.
- Commits and tags anchor provenance, reproduction and rollback rather than duplicate whole repositories. **Do not blindly delete old tags or rewrite main merely to display the latest two or three versions.**
- Before branch deletion, check open PRs, ancestry, unique commits, referenced SHAs and worktrees. Merge, close or migrate valuable content before deleting confirmed-unneeded branches.
- Never delete a branch containing unique work, infer duplication from similar names or rewrite history without audit.
- Private memory must not mirror the public repository. Distinguish authoritative memory, historical evidence, pending drafts and duplicates. Bulk deletion or public disclosure of private content requires separate scope confirmation.

<a id="6-r1r2-工程验收要求"></a>
## 6. R1/R2 engineering acceptance

<a id="r1公共生产入口独立运行"></a>
### R1: independent public production entry

Check consistency across README, root AGENTS, workflow, Skill, preflight and memory docs. Portable Mode must not require private Vault access or block ordinary production when unavailable. Validate in a clean environment without Vault configuration/private access, covering public Skill discovery, project initialization and necessary synthetic/example production. Personal Mode reads authorized memory only when explicitly enabled.

<a id="r2工程接口可靠性"></a>
### R2: engineering interface reliability

Use actual source, defect reproduction, same-case regressions, legacy compatibility and downstream consumption validation. Test reports do not replace source review, CI or real-consumer validation.

<a id="联合验收"></a>
### Joint acceptance

Pin R1/R2 baselines/commits; check interface, documentation and configuration conflicts; run complete regression; validate v1 compatibility, v2 candidate integrity and failure recovery. Use a real storyboard example through `storyboard.md → shots.json → downstream reading`, checking shots, Cues, timebase and frame intervals. Ask the Creator promptly about ambiguous downstream contracts or shot semantics instead of prolonged unsupported inference.

<a id="7-成效判断"></a>
## 7. Evaluating results

Measure reusable capability, actual production cost, work quality and independent validation. Without a comparable baseline, report limits honestly instead of claiming efficiency gains. Document count, lines of code, tests, branches and commits are supporting information only.
