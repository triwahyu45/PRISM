# Anatomy — Interactive Isometric SVG + Hybrid WebGL Technical Illustrations (`wheresryan22/anatomy`)

> **Installed Runnable Kit**: The full `wheresryan22/anatomy` skill (MIT — `kit/lathe.mjs`, `kit/tube.mjs`, `kit/turn.mjs`, `kit/audit.mjs`, and 8 working `examples/`) is installed locally as sibling skill **`anatomy`** (`../anatomy/SKILL.md`). Always load `anatomy` and run its actual `kit/` + `node build.mjs --audit` directly instead of rewriting the isometric engine from scratch.

Craft blueprint for building **interactive, Linear-style isometric SVG figures** of physical machines, instruments, and technical systems (record players, dial gauges, computers, arcade cabinets, rocket engines, optics rigs) with **optional isometric-registered WebGL shaders**, **dual dark/light themes**, **A4 PDF printouts**, and **automated geometric verification (`--audit`)**.

---

## 1. When to Pick Anatomy Isometric SVG vs Three.js Showroom / Teardown
- **Pick Anatomy Isometric SVG** (`build.mjs` -> standalone HTML or React/Next.js): When the explainer needs **razor-sharp editorial/Linear-style vector precision**, small mechanical details (knurled knobs, coil springs, tick rulers, screw dots, cables), embeddable lightweight blog/docs cards, or crisp **A4 PDF poster/handout** export.
- **Pick Three.js Showroom / Teardown** (`interactive-3d-showroom.md`): When the user needs free 360° perspective camera orbit, PBR clearcoat materials, or drivable terrain physics.
- *(Avoid for charts, humans, or geographic maps — use `editorial-diagrams-and-impeccable.md` instead.)*

---

## 2. Core Isometric SVG + Hybrid WebGL Architecture
1. **3D-to-Isometric Solid Primitives (`parts.mjs`, `lathe`, `tube`)**:
   - Author every component in real 3D coordinates (`mm` / metric units) and project to isometric SVG paths:
     - **Turned / round parts**: `lathe` profiles (cylinders, nozzles, knobs, shafts).
     - **Pipes, wires, & harnesses**: `tube` sweeps along smooth 3D paths.
     - **Cutaway housings & boards**: Concave prisms along any axis + camera angle chosen so internal mechanisms stay unobstructed.
   - **Four-Tone Shading**: Assign 4 deterministic tonal steps across top/left/right/shadow faces for crisp machined depth without muddy gradients.
2. **Exact Painter's Order & Live Exploded Re-Sorting**:
   - Sort every solid mathematically in isometric depth order; re-sort **per-frame** during staggered spring exploded views (`apart`), and reserve explicit depth slots for live moving elements (rolling coins, traveling signal pulses, oscillating needles).
3. **Hybrid WebGL Shader Sandwich (Same Isometric Perspective)**:
   - For optical/fluid/combustion effects (plume, shockwaves, steam, water caustics, lamp light/shadows), register WebGL `<canvas>` layers directly to the isometric plane coordinates and sandwich them **between the back-SVG and front-SVG layers**.
4. **Single-Source Physics Model (`model.mjs`) & Framed Card UI**:
   - One pure JS math module drives **both** moving SVG parts (rebuilt dynamically from the same geometry module as the static build) AND live telemetry readouts inside a clean framed card (title, interaction hint, live numeric readout, interactive buttons/knobs/scrubbers, plus `--light` / dark theme toggle).

---

## 3. Mandatory Automated Geometric `--audit` Gate
Before shipping any multi-part isometric SVG figure, run an automated geometric check (`--audit`) across **rest state, exploded state, and sampled animation frames** verifying all 5 invariants:
1. **Zero Intersections**: No solid passes through another solid.
2. **Grounded Mounts**: Every pipe, shaft, and bracket end terminates on a real physical mount (zero floating parts).
3. **Clean Tube Bends**: No bend pinches, self-folds, or collides with another cable/line.
4. **Smooth Lathe Profiles**: Curved profile slopes stay monotonic/smooth without kinks or wobble.
5. **Valid Painter's Order**: Every 2D screen-space overlap renders strictly in back-to-front 3D depth order.
- Pair with live Playwright/DevTools desktop & mobile screenshots (both dark and `--light` themes) before delivery.
