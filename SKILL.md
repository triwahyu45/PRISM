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
---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering any UI, animation, or diagram:
1. Capture live rendered screenshots at desktop and mobile (`375x812`) via Chrome DevTools or Playwright, and inspect them visually.
2. Confirm zero console/network errors, zero layout shift (CLS), and clean SVG/typography alignment; fix and re-check before reporting done.

## Feedback & Learning (Opt-In)
- Only when `~/.config/arsenal/feedback.json` exists with `"enabled": true`, offer to report verified bugs or generalizable learnings via `python -B ~/.config/arsenal/report_feedback.py --skill PRISM --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]`.
- Zero silent telemetry: always redact secrets/paths, show preview, and obtain explicit user approval before submitting or creating a PR.
