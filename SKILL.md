---
name: prism
description: "PRIMARY frontend Web Motion, UI Craft, Anti-Slop Image Generation & Interactive 3D Showroom suite (GSAP 3, SVG diagrams, Three.js showrooms, Teardown cutaways, optical image prompting, Karpathy surgical diffs, Playwright/DevTools desktop+mobile QA). Use when building interactive web apps, UIs, WebGL showrooms/games, or non-slop image prompts. NOT for offline MP4 video rendering (studio/atelier)."
license: MIT
compatibility: Node.js, modern browser / Playwright / Chrome DevTools
---

# Prism — Web Motion, UI Craft & Verification

Complete frontend craft loop: **Clone reference motion (`reanimate`) → Design with taste & editorial clarity (`Impeccable` + `52 Diagrams` + `GSAP 3`) → Code surgically (`Karpathy`) → Verify live (`Chrome DevTools` / `Playwright`)**.

---

## Sub-Modules

- **Golden Starters**: [`templates/showroom_3d_starter.html`](templates/showroom_3d_starter.html) (Three.js ESM dark graphite orbit showroom starter) · [`templates/procedural_3d_runner_starter.html`](templates/procedural_3d_runner_starter.html) (zero-GLB infinite road/city corridor + `InstancedMesh` + `FogExp2` + lean/FOV starter) · [`templates/osm_3d_map_starter.html`](templates/osm_3d_map_starter.html) (OpenStreetMap-style 3D transit district map with 4-stage reveal, live trains/traffic, & Canvas 2D fallback) · Low-token preset engine [`scripts/apply_preset.py`](scripts/apply_preset.py) + [`assets/presets/catalog.json`](assets/presets/catalog.json) (`hero-card@1`).
- **Real-City Lane-Splitting Game Pattern (`OSM` + `Photo-3D` + `IDM` Traffic)**: [`references/osm-lane-split-game-pattern.md`](references/osm-lane-split-game-pattern.md) *(corridor spline, depth-projected photo cutouts, 1-photo mirrored vehicles, IDM car-following jam waves, near-miss combo HUD)*
- **Editorial Diagrams (52 Archetypes) & Impeccable Verbs**: [`references/editorial-diagrams-and-impeccable.md`](references/editorial-diagrams-and-impeccable.md)
- **GSAP 3 & ScrollTrigger Motion**: [`references/gsap-motion-design.md`](references/gsap-motion-design.md) *(+ installed local official `gsap-skills` router for `gsap-core`, `ScrollTrigger`, `SplitText`, `MorphSVG`, `Flip`, `useGSAP`)*
- **Reanimate Motion Cloning & DevTools QA**: [`references/reanimate-and-devtools-qa.md`](references/reanimate-and-devtools-qa.md)
- **Karpathy Surgical Coding Rules**: [`references/karpathy-coding-rules.md`](references/karpathy-coding-rules.md) *(+ installed local `karpathy-guidelines` kit)*
- **Anti-Slop Taste, Image-to-Code & Web Guidelines**: [`references/taste-and-web-guidelines.md`](references/taste-and-web-guidelines.md) *(+ installed local Google Labs `stitch-skills` router for Stitch UI design/build workflows)*
- **Tactile 3D Maker Studio & Anti-Slop Playbook (`1440 / 1366 / 390` Tested)**: [`references/tactile-3d-anti-slop-playbook.md`](references/tactile-3d-anti-slop-playbook.md) *(domain-native UI metaphors, 3D-to-DOM + dual-theme coupling, height-aware laptop/mobile breakpoints, `inert` infinite scroll loops, DRACO/Meshopt + `webglcontextlost`, & 7 real FAB/3D-occlusion pitfalls)*
- **Design Resource Shelf (Oversight Supply, Shipframe & Fontshare)**: [`references/design-resource-shelf.md`](references/design-resource-shelf.md) *(use as inspiration and workflow tools; follow each asset's license and never assume paid code is reusable)*
- **Interactive Web 3D Product Showroom, Mechanical Teardown & 10-Step Realism Ladder (Three.js)**: [`references/interactive-3d-showroom.md`](references/interactive-3d-showroom.md) *(single-photo to 360° orbit, exploded view, X-ray/glass/section cutaway, live-gauge `kin.js` simulators, and browser-editable 10-step realism ladder with zero Blender; pairs with `KURA`, `FORGE`, `ATELIER`, & `STUDIO`)*
- **Anatomy Interactive Isometric SVG + Hybrid WebGL Explainers**: [`references/anatomy-isometric-svg.md`](references/anatomy-isometric-svg.md) *(precision 3D-to-isometric SVG solids, 4-tone shading, per-frame painter's order, isometric WebGL shader sandwiches, `--light`/A4 PDF, & 5-invariant geometric `--audit` gate)*
- **Interactive Visual Explainer Architecture (2-Engine Split, Color Lock, Evidence V2 & Dual Blind QA)**: [`references/visual-explainer-architecture.md`](references/visual-explainer-architecture.md) *(KeyShot CAD 4× MSAA `GTAOPass` vs Braun/Rams conceptual diagrams, `>=85%` canvas budget, single-source-of-truth `simModel`, & disjoint blind image/physics QA; pairs with installed local `visualize` v4.0 kit)*
- **Interactive 3D Web Build-Lab Architecture (Three.js + SVG Schematics + Live Sim)**: [`references/interactive-3d-build-lab-architecture.md`](references/interactive-3d-build-lab-architecture.md) *(zero-bundler `kit.js` InstancedMesh electronics/hardware primitives, `makeModel()` part-registry, explode + floor-guard, `flyIn²` assembly, ERC-checked SVG schematics, live PID/IK-to-3D coupling, no-`eval` async script runner, & Playwright `projectPart()` test bridge)*
- **Procedural Zero-GLB 3D Browser Game & City Architecture (Three.js)**: [`references/procedural-3d-browser-game-architecture.md`](references/procedural-3d-browser-game-architecture.md) *(infinite recycled road/city chunks, `InstancedMesh` batching, custom GLSL/`onBeforeCompile` + `ACESFilmic` + `PMREM` + `FogExp2`, packed WebAudio SFX sprites + RPM pitch modulation, chase/FPV camera lean+FOV juice, & mobile DPR/culling guardrails)*
- **OpenStreetMap → Three.js 3D City & Transit Maps**: [`references/osm-threejs-3d-map-pipeline.md`](references/osm-threejs-3d-map-pipeline.md) *(Overpass API local-meter projection, height/terracotta-roof resolver, Y-elevation stack, moving trains/traffic, 4-stage build reveal, & Canvas 2D fallback; pairs with `ATELIER` Blender OSM+Overture cities)*
- **Browser Game Shell, Mobile PWA Armor & Byte-Accurate Loader**: [`references/browser-game-shell-and-pwa-playbook.md`](references/browser-game-shell-and-pwa-playbook.md) *(build-time `__PACK__` byte loader + one-shot retry, Android keyboard `interactive-widget=overlays-content`, Samsung Internet dark-mode fix, iOS Home Screen modal, `safe-area-inset` touch vars, crisp `pixelated` UI, guest onboarding, & itch.io-ready hash-pinned CSP)*
- **Agentic Browser 3D Apps (WebMCP, `index.md` & Auto-Camera)**: [`references/browser-3d-mcp-and-agentic-web.md`](references/browser-3d-mcp-and-agentic-web.md) *(`index.md`/`llms.txt` discovery, zero-CDN CSP with `ws://localhost:*` WebMCP bridge, audio-clock sync, Web Worker DP/IK planning, phrase-driven auto-camera, & local WebCodecs 4K export; pairs with `SONIC`)*
- **Procedural 3D Nature Realism Stack & Split-Wipe (Three.js)**: [`references/procedural-3d-nature-and-wipe.md`](references/procedural-3d-nature-and-wipe.md) *(12 zero-photo passes, `0/12 → 12/12` split-wipe demos, & **20-stage urban interior & weathering ladder `v1 → v20`** for procedural Three.js/Blender scenes; pairs with `KURA`)*
- **Anti-Slop Image Generation & Consistency Sheets**: [`references/anti-slop-image-generation.md`](references/anti-slop-image-generation.md) + [`scripts/img_prompt_lint.py`](scripts/img_prompt_lint.py) *(7-slot optical prompt formula, zero-buzzword slop ban list, positive-framing rule, character/product triptych turnarounds, & model-agnostic routing for FLUX / Nano Banana / Dreamina / local)*
- **Paradox Live Street Visual & Palettes**: [`references/paradox-street-visual.md`](references/paradox-street-visual.md) *(K-Means HEX/HSL palettes, contrast/saturation targets, 50/50 split & medallion readability rules across 4 moods)*
---

## Universal Low-End, Mobile & Multi-Input Law

- **Design for low-end first:** Every site and web game must work on weak laptops, laggy tablets, and budget phones, not just the dev laptop. Treat visual fidelity as an upgrade.
- **Load progressively:** Cache the public shell and versioned assets safely; serve compressed WebP/AVIF via `srcset`/`sizes` matched to viewport and DPR. Lazy-load below-the-fold media; offer click-to-HD or on-demand 3D instead of forcing multi-MB assets upfront.
- **Never ship a blank preview:** Keep a built-in CSS, SVG, or Canvas 2D fallback visible and useful in offline/WebViews, when a CDN fails, or when WebGL is unavailable or lost.
- **Unify game inputs:** Support keyboard, touchscreen (multi-touch and swipe), and the Gamepad API through one input layer by default.
- **Taste Over Default Realism:** Distinctive cohesive art direction and responsive game feel beat generic AI realism — stylized blocks, pixel art, clean cel shading, or bold low-poly are first-class choices.
- **Require Playwright checks:** Test desktop, mobile, and offline/CDN-blocked fallback. Verify the essential flow works, not just that the shell loads. Use the [low-end and multi-input playbook](references/procedural-3d-browser-game-architecture.md#universal-low-end-caching--multi-input-playbook).

## Quick Workflow

1. Pick one cohesive visual direction & start from a Golden Starter (`showroom_3d_starter.html` or `procedural_3d_runner_starter.html`).
2. Build progressive, low-end-safe UI/3D with an offline/Canvas 2D fallback and unified keyboard/touch/gamepad inputs.
3. Run static markup & prompt checks (`ui_audit.py --strict --json`, `img_prompt_lint.py --strict --json`).
4. Capture and visually inspect Playwright desktop, mobile, and offline/CDN-blocked screenshots before delivery.

## Top Pitfalls

- Optimizing only for a fast dev laptop and shipping blank screens when a CDN fails or WebGL context is lost.
- Defaulting to muddy generic realism instead of crisp palette restraint, clear silhouettes, and responsive motion.
- Delivering UI without inspecting real desktop and mobile screenshots (missing overflow, contrast, or overlap bugs).
- Adding heavy multi-MB upfront textures/GLBs instead of procedural geometry, compressed WebP/AVIF, and click-to-HD loading.

## Example Prompt → Output

- **Prompt:** "Build a responsive Three.js product preview page that still works offline and audit its HTML."
- **Output:** Single-file app built from `templates/showroom_3d_starter.html` with fallback canvas + `ui_audit.py --strict --json` passing + desktop/mobile/offline screenshots verified.

## Mandatory Self-Audit & Revise-Before-Delivery Gate

- **Code-First Zero-Limit Visuals (Hard Default):** ALWAYS generate social previews, posters, icons, diagrams, mockups, UI artwork, and visual assets **using local code first** (HTML/CSS/SVG + headless Playwright, Canvas2D, Three.js WebGL, or Blender `bpy`) — zero quota, no HTTP 429 limits, deterministic edits, and single-file Git history. Only invoke external AI image generators when the user explicitly requests generative AI imagery (e.g. photoreal human/anime keyframes).

Before delivering any UI, animation, or diagram:
1. Capture live rendered screenshots at desktop and mobile (`375x812`) via Chrome DevTools or Playwright, and inspect them visually.
2. Confirm zero console/network errors, zero layout shift (CLS), and clean SVG/typography alignment; fix and re-check before reporting done.
3. Check static markup with [ui_audit.py](scripts/ui_audit.py): `python -B scripts/ui_audit.py index.html --strict --json`.
4. Before generating images, lint prompts with [img_prompt_lint.py](scripts/img_prompt_lint.py): `python -B scripts/img_prompt_lint.py --text "..." --strict --json`.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. aesthetic direction (`Editorial / Dark Tech / Street / Minimal`), framework (`HTML / React / Three.js`), and breakpoints) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: PRISM` (or `Skill: PRISM (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary/secret `.gitignore` (`node_modules/`, `dist/`, Playwright screenshots, `.env*`) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified UI/motion/3D iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill PRISM --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).