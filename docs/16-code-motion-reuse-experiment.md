# 代码动效复用实验｜sy-style-100

Status: static review only; not tested in this workflow. 2026-12-20.
Upstream: https://github.com/xiaoxiong20xx-code/sy-style-100 (formerly sy-styles-20).
Pinned revision: `987786f9972697cf75f988755ff6032794af0e32`. Review the pin, not moving main.
Base integration: existing capability catalog, Timeline Engine and current scene renderer. No mandatory dependency or new engine.

## Source inventory and routing

| Candidate | Source at pinned revision | Reuse decision |
|---|---|---|
| Continuous zoom / layered parallax | [03-flat](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/styles/03-flat/index.html) | Extract portal clipping, coordinate transforms and layer depth; re-layout for target aspect ratio. |
| UI depth / screen entry | [16-pagecam](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/styles/16-pagecam/index.html) | Adapt CSS perspective and per-layer Z transforms inside the existing renderer. |
| Engineering decomposition | [20-blueprint](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/styles/20-blueprint/index.html) | Reference projected labels and exploded assembly; prefer lightweight SVG/DOM first; consider raymarch only if justified. |
| Deterministic scene contract | [core.js](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/lib/core.js) | Existing engine owns time. Adapt selected scenes to absolute local time; test non-sequential seek. Do not add a second timeline. |
| Motion blur / held frames | [render.js](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/render.js) | Evaluate per-scene sampling and repeated-frame optimization only after baseline performance measurement. |
| Action-linked SFX | [audio/synth.py](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/audio/synth.py) | Evaluate independent short effects and event metadata. Do not replace music selection or mixing pipeline by default. |

The upstream core is fixed at 1920×1080; scene layouts and portal coordinates assume landscape. Portrait layouts require art direction, not cropping or uniform scaling. Upstream package requires Playwright; setup downloads Chromium; Python requirements are numpy and scipy. Use existing browser/rendering environment first. No dependency installation, large downloads, or paid services without applicable authorization.

## Pre-voice isolated experiment

Not a production storyboard, voice lock, final timeline or production render. Use synthetic local time (e.g. 5 seconds), generic shapes and no real claims. Director specifies the intended visual concept; executor chooses implementation within the approved scope.

1. Compare existing CSS/SVG/GSAP implementation (A) with extracted upstream technique (B): continuous portal zoom with parallax, and UI depth. Reuse only the necessary source; do not import a complete foreign engine.
2. If needed, compare a third lightweight exploded diagram with the upstream blueprint approach. Prefer static keyframes first.
3. Record source path, commit, exact copied/adapted portions, asset provenance, dependencies, render wall time, peak disk use, and visual limitations. Verify target aspect ratio, readable labels, occlusion and safe area.
4. Verify same-time repeated capture and non-sequential seek (e.g. 0, 4, 1, 4, 0); compare same-environment pixel hashes or document renderer tolerance. Check for stale caches and unrelated output changes.
5. Test only short authorized samples, not full upstream reels. Provide start/middle/end stills and normal-speed preview where authorized. Director/creator review clarity, contrast, continuity, motion and sound; technical PASS alone is not visual approval.
6. Retain only proven candidates; record rejected ones and why. Update existing catalog review status only with evidence. No production timing until real audio and corresponding SRT are locked.

## License and attribution

[MIT license](https://github.com/xiaoxiong20xx-code/sy-style-100/blob/987786f9972697cf75f988755ff6032794af0e32/LICENSE), copyright (c) 2026 肖雄 XIAOXIONG, inspected at the pin. Preserve copyright and permission notice in copies/substantial portions and record provenance in third-party notices when copying code. Review individual fonts/assets/dependencies separately. This document links upstream and summarizes it; no upstream source or branded assets are vendored. Do not treat simulated UI as real evidence. Do not impose the upstream fixed 10 s, 16:9, 120 BPM, branding or sound policy on other projects.

## Integration rule

Discover via the existing catalog before implementing from scratch; compare reuse, adaptation and existing local capability. Prefer the smallest viable implementation and keep experiments reversible. Production audio, subtitles, timeline, main branch and existing unrelated working-tree changes must remain untouched. 
