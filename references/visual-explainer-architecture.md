# Interactive Visual Explainer Architecture (2-Engine Split, Color Lock, Evidence V2 & Dual Blind QA)

Distilled engineering architecture for turning one-line technical or mechanical prompts into verified, self-contained interactive visual lessons (pairs with the local `visualize` v4.0 runtime kit).

---

## 1. Strict 2-Engine Split (Physical vs Abstract)

Never force physical machines into flat 2D boxes or force abstract CS/math into gratuitous 3D props:
- **Engine A (Physical KeyShot CAD):** Use Three.js `WebGLRenderer` with **4× MSAA + `GTAOPass`**, telephoto framing (`fov: 26`, `cameraMode: "telephoto"`), auto-beveled plates, **sculpted primitives** (`loftedShell`, `airfoilWing`, `curvedRim`, `tunedStrings` — never stacked-box proxies), procedural PBR finishes, `InstancedMesh` hardware kits, and volumetric GLSL shaders (`airVolume`, `jetPlume`, `combustorRing`, `mistCone`, `flowRibbon`) for **every** physical machine, vehicle, instrument, organ, or astronomical system.
  - **Physical Grounding (`VERIFIED_ARCHITECTURE`):** Before writing code, verify real asymmetric layout, flow/load paths, and 3–5 canonical real-world dimensions in a header comment.
- **Engine C (Braun / Rams Conceptual Studio):** Use clean diagrammatic primitives (`strip`, `track`, `arcLink`, `stageNode`, `flowPipe`, plus `removeMissing` diff transitions) for **every** abstract algorithm, distributed system, protocol, or math concept.

---

## 2. Color Lock & Cinema-Minimal Chrome Budgets

- **Monochrome Structural Tokens:** Build chassis/structural parts using 4 neutral tokens (`clayLight`, `clayMid`, `clayDark`, `graphite`) plus locked natural material tones (`wood`, `bronze`, `felt`, `rubber`, `copper`, `tissue`).
- **Reserved Saturated Accents:** Reserve `orange`, `cobalt`, `ember`, `teal`, and `gold` **strictly** for active `focus[]` highlights and invisible forces (heat, pressure, lift, current).
- **Light / Dark Surface Polarity:** Warm gallery paper (`#f6f5f0`) in Light mode; luminous matte-ivory ceramic tiles on obsidian (`#111317`) in Dark mode.
- **Hard Visual Budgets:**
  - Keep **`>= 85%`** of the viewport completely unobstructed canvas.
  - Limit annotations to **`<= 2` callouts per step** (`<= 1` outer-margin callout in conceptual Engine C).

---

## 3. Single-Source-of-Truth `simModel` & Dual Presentation Modes

- **Pure Tested Simulation (`simModel(params, variant, t?)`):** One pure function drives 3D/2D animation, live telemetry readouts, and interactive `tryOut` prediction/practice challenges, backed by `node --test` unit tests.
- **Interactive vs Guided Studio in One HTML:**
  - **Interactive mode** opens with controls immediately ready (first slider change visibly updates both the model and a labeled readout — no splash title screen).
  - **Studio mode** steps through **5–7 causal steps** (with optional offline TTS voiceover), preserving experiment state when toggling between Interactive and Studio.

---

## 4. Evidence V2 & Dual Disjoint Blind Verifiers (Never Self-Review)

1. **Evidence V2 Grounding:** Pin primary-source excerpts in `<folder>/.sources/<id>.txt`, hash/map claims to narration and callouts, and encode independent reference cases + nearby wrong answers in tests before coding the model.
2. **Dual Fresh-Context Blind Verifiers (Parallel, `max_rounds = 2`):**
   - **Verifier 1 (Physics, Concept & Evidence Auditor):** Audits `model.mjs`, `evidence`, reference cases, and physical layout fidelity against real-world constraints.
   - **Verifier 2 (Image-Only Visual Design Director):** Inspects **only** the 4 fresh rendered PNGs (`step0-light.png`, `step0-dark.png`, `mid-focus.png`, `final-step.png`) with zero code bias to catch clipping, clutter, contrast, or framing defects.
