---
name: prism
description: "PRIMARY frontend Web Motion, UI Craft & Interactive 3D Showroom suite (GSAP 3, SVG diagrams, Three.js showrooms, Teardown cutaways, Karpathy surgical diffs, Playwright/DevTools desktop+mobile screenshot QA). Use for interactive web apps/UIs; NOT offline MP4 video rendering (studio/atelier)."
license: MIT
compatibility: Node.js, modern browser / Playwright / Chrome DevTools
---

# Prism — Web Motion, UI Craft & Verification

Complete frontend craft loop: **Clone reference motion (`reanimate`) → Design with taste & editorial clarity (`Impeccable` + `52 Diagrams` + `GSAP 3`) → Code surgically (`Karpathy`) → Verify live (`Chrome DevTools` / `Playwright`)**.

---

## Sub-Modules

- **Editorial Diagrams (52 Archetypes) & Impeccable Verbs**: [`references/editorial-diagrams-and-impeccable.md`](references/editorial-diagrams-and-impeccable.md)
- **GSAP 3 & ScrollTrigger Motion**: [`references/gsap-motion-design.md`](references/gsap-motion-design.md) *(+ installed local official `gsap-skills` router for `gsap-core`, `ScrollTrigger`, `SplitText`, `MorphSVG`, `Flip`, `useGSAP`)*
- **Reanimate Motion Cloning & DevTools QA**: [`references/reanimate-and-devtools-qa.md`](references/reanimate-and-devtools-qa.md)
- **Karpathy Surgical Coding Rules**: [`references/karpathy-coding-rules.md`](references/karpathy-coding-rules.md) *(+ installed local `karpathy-guidelines` kit)*
- **Anti-Slop Taste, Image-to-Code & Web Guidelines**: [`references/taste-and-web-guidelines.md`](references/taste-and-web-guidelines.md) *(+ installed local Google Labs `stitch-skills` router for Stitch UI design/build workflows)*
- **Interactive Web 3D Product Showroom & Mechanical Teardown Simulator (Three.js)**: [`references/interactive-3d-showroom.md`](references/interactive-3d-showroom.md) *(single-photo to 360° orbit, exploded view, X-ray/glass/section cutaway, live-gauge kinematic `kin.js` simulators, auto-tour, & suspension driving; pairs with `KURA`, `FORGE`, & `STUDIO`)*
- **Anatomy Interactive Isometric SVG + Hybrid WebGL Explainers**: [`references/anatomy-isometric-svg.md`](references/anatomy-isometric-svg.md) *(precision 3D-to-isometric SVG solids, 4-tone shading, per-frame painter's order, isometric WebGL shader sandwiches, `--light`/A4 PDF, & 5-invariant geometric `--audit` gate)*
- **Interactive Visual Explainer Architecture (2-Engine Split, Color Lock, Evidence V2 & Dual Blind QA)**: [`references/visual-explainer-architecture.md`](references/visual-explainer-architecture.md) *(KeyShot CAD 4× MSAA `GTAOPass` vs Braun/Rams conceptual diagrams, `>=85%` canvas budget, single-source-of-truth `simModel`, & disjoint blind image/physics QA; pairs with installed local `visualize` v4.0 kit)*
- **Interactive 3D Web Build-Lab Architecture (Three.js + SVG Schematics + Live Sim)**: [`references/interactive-3d-build-lab-architecture.md`](references/interactive-3d-build-lab-architecture.md) *(zero-bundler `kit.js` InstancedMesh electronics/hardware primitives, `makeModel()` part-registry, explode + floor-guard, `flyIn²` assembly, ERC-checked SVG schematics, live PID/IK-to-3D coupling, no-`eval` async script runner, & Playwright `projectPart()` test bridge)*
---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering any UI, animation, or diagram:
1. Capture live rendered screenshots at desktop and mobile (`375x812`) via Chrome DevTools or Playwright, and inspect them visually.
2. Confirm zero console/network errors, zero layout shift (CLS), and clean SVG/typography alignment; fix and re-check before reporting done.

## Feedback & Learning (Opt-In)
- **One-Time Consent (`~/.config/arsenal/feedback.json`):** Default is OFF. On the first bug/gap or verified learning when this file does not exist yet, ask the user **once** (`[y/N]`) and save `{"enabled": true|false, "repo": "triwahyu45/ARSENAL"}` so standalone installs never nag twice.
- **When `"enabled": true` & User Approves Preview:** Redact all secrets, tokens, emails, private IPs, and user paths first (zero silent telemetry). Run `python -B ~/.config/arsenal/report_feedback.py --skill PRISM --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]` if present; otherwise (standalone) run `gh issue create --repo triwahyu45/ARSENAL --label "feedback,bug|learning" --title "[PRISM] ..." --body "..."` or output a 1-click pre-filled `https://github.com/triwahyu45/ARSENAL/issues/new?...` URL.
