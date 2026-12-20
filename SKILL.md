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
- **Design Resource Shelf (Oversight Supply, Shipframe & Fontshare)**: [`references/design-resource-shelf.md`](references/design-resource-shelf.md) *(use as inspiration and workflow tools; follow each asset's license and never assume paid code is reusable)*
- **Interactive Web 3D Product Showroom & Mechanical Teardown Simulator (Three.js)**: [`references/interactive-3d-showroom.md`](references/interactive-3d-showroom.md) *(single-photo to 360° orbit, exploded view, X-ray/glass/section cutaway, live-gauge kinematic `kin.js` simulators, auto-tour, & suspension driving; pairs with `KURA`, `FORGE`, & `STUDIO`)*
- **Anatomy Interactive Isometric SVG + Hybrid WebGL Explainers**: [`references/anatomy-isometric-svg.md`](references/anatomy-isometric-svg.md) *(precision 3D-to-isometric SVG solids, 4-tone shading, per-frame painter's order, isometric WebGL shader sandwiches, `--light`/A4 PDF, & 5-invariant geometric `--audit` gate)*
- **Interactive Visual Explainer Architecture (2-Engine Split, Color Lock, Evidence V2 & Dual Blind QA)**: [`references/visual-explainer-architecture.md`](references/visual-explainer-architecture.md) *(KeyShot CAD 4× MSAA `GTAOPass` vs Braun/Rams conceptual diagrams, `>=85%` canvas budget, single-source-of-truth `simModel`, & disjoint blind image/physics QA; pairs with installed local `visualize` v4.0 kit)*
- **Interactive 3D Web Build-Lab Architecture (Three.js + SVG Schematics + Live Sim)**: [`references/interactive-3d-build-lab-architecture.md`](references/interactive-3d-build-lab-architecture.md) *(zero-bundler `kit.js` InstancedMesh electronics/hardware primitives, `makeModel()` part-registry, explode + floor-guard, `flyIn²` assembly, ERC-checked SVG schematics, live PID/IK-to-3D coupling, no-`eval` async script runner, & Playwright `projectPart()` test bridge)*
---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering any UI, animation, or diagram:
1. Capture live rendered screenshots at desktop and mobile (`375x812`) via Chrome DevTools or Playwright, and inspect them visually.
2. Confirm zero console/network errors, zero layout shift (CLS), and clean SVG/typography alignment; fix and re-check before reporting done.

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

