<a id="09许可证与第三方素材边界"></a>
# 09 | Licenses and third-party asset boundaries

> English (canonical) | [简体中文](zh-CN/09-license-and-attribution.md)

<a id="基本原则"></a>
## Basic principles
“Visible on GitHub” does not mean “may be copied into your open-source repository.” Check each project's:
- Repository code license
- Skill/prompt/documentation copyright
- Sample image, video and rendered-output licenses
- Font, music and SFX licenses
- Model-weight and service terms
- npm/Python dependency licenses

<a id="单期记录"></a>
## Episode records

| File | What one row records | Minimum fields |
|---|---|---|
| `asset-manifest.csv` | One adopted asset or group sharing provenance and terms, including voice, vector art, live action, fonts, BGM, SFX and external sample clips. `asset_id` is used by the storyboard. | Relative path, asset category, source, creator/rightsholder, source version/acquisition date, license/evidence, changes/restrictions, verbatim attribution, usage scope, check date and checker. |
| `dependency-manifest.csv` | One adopted tool, runtime, plugin, external Skill, model or weight set. Separate code and weights if their licenses differ. | Name/type, exact version or commit, official source, applicable terms/evidence, local use or project redistribution, required NOTICE/attribution, scope, checker/date. At release, use lockfiles to check transitive dependencies within redistribution scope. |

Copy the [asset manifest](../templates/ASSET_MANIFEST.csv) and [dependency manifest](../templates/DEPENDENCY_MANIFEST.csv) templates into episode files. Use UTF-8 CSV and double-quote fields containing commas. Preserve actual source page/repository URLs; `license_evidence` identifies the version-specific license link, authorization record or reviewable local evidence location. For original work, identify its creator and authorized episode use; for external work, record actual permission scope without publicly exposing private authorization originals.

- `usage_scope` may be `local-only`, `publish-video` or `public-repo`, meaning local production, video distribution or inclusion of actual files in the public repository. List multiple scopes when authorized. `commercial_use_checked` is `yes`, `no` or `pending`, with permission/restriction notes. `verification_status` is `pending`, `verified` or `excluded`. Remove pending and excluded items from the corresponding release candidate first.
- Verify scope separately for finished-video and repository releases. Third-party notices summarize names, versions, licenses, sources and copyright notices of items actually distributed with the repository, with required LICENSE or NOTICE files. Follow asset terms for attribution in subtitles, descriptions or credits.
- Private projects and their assets, screenshots, logs and delivered videos remain in separate private locations. Public examples use purpose-made inputs confirmed for public use.
- The Creator selected MIT for repository-owned content; the copyright holder in [LICENSE](../LICENSE) is Jared.

<a id="当前资源中的特殊情况"></a>
## Special cases in current resources

### FY Code Animation
`LICENSE.md` is a custom free-use/sharing statement, not standard MIT/Apache. It explicitly prohibits repackaging its original compiled content as paid courses, paid Skills or paid materials. Do not copy its source code, recipes or documents into this repository. Record links and capability summaries only; obtain explicit authorization and preserve provenance before reusing specific content.

### Drawn by Code
The main code repository uses MIT, but its license explicitly states that fonts, SFX and example renders are not all covered by MIT. Do not directly copy sample MP4/GIF files, fonts or SFX.

### Papermotion
The repository uses MIT, but its README explicitly describes it as experimental, written by AI agents, with an API that may change. Pin a commit and perform code review and isolated testing before adoption.

### HyperFrames / BrewReel / video-shotcraft
Each repository uses Apache-2.0. Preserve licenses and NOTICE files, if present, when copying or modifying code; record version and license even when using them only as external dependencies.

### WhisperX
The repository uses BSD 2-Clause. Model weights, diarization models and dependencies may have separate licenses.

<a id="公开发布检查"></a>
## Public release checklist
- [x] The Creator confirmed MIT for this project and Jared as copyright holder; final public scope still needs confirmation.
- [ ] Record official repository, pinned version/commit and license for every third-party project.
- [ ] No unauthorized Skills, source code, images, audio or video have been copied.
- [ ] Fonts, music, SFX, assets and models have provenance records.
- [ ] Root [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) matches actual release scope; required third-party license texts, NOTICE files and video attribution are complete.
- [ ] The repository contains no API Keys, Cookies, auth files, private recordings or personal logs.
- [ ] README does not imply third-party projects are official partners.
- [ ] Exclude resources with unclear licenses first; do not infer commercial permission from “open source.”
