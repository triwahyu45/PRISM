# Interactive Web 3D Product Showroom (Single-Photo to Driveable Three.js App)

Blueprint for turning a **single reference photo** of any physical product or vehicle into an agency-grade, interactive Three.js web showroom with **360° orbit inspection, exploded-view assembly breakdown, X-ray cutaway shader mode, and live terrain/suspension driving physics**—built 100% in local code (Three.js r186+ ESM, zero paid SaaS).

- **Cross-Skill Pairing**:
  - **`KURA`**: Always query `kura` MCP (`search_assets`) first for reusable wheel/chassis/prop ESM builders, and persist newly built modular parts via `save_asset`.
  - **`STUDIO`**: Pair with [`STUDIO/references/motion3d-19-styles.md`](../../STUDIO/references/motion3d-19-styles.md) (`PRECISION` / `BONGKAR` presets) if the interactive showroom also needs a deterministic 60fps MP4 promo render.

---

## 7-Stage Build Pipeline (Photo -> Client-Ready 3D Showroom)

Follow these 7 progressive stages (matching a clean modular commit/prompt cadence so each layer is verified before adding complexity):

1. **Stage 1 — Proportions & Silhouette Blueprint (From 1 Reference Photo)**
   - Extract exact aspect ratios (wheelbase, track width, ride height, cab-to-bed ratio, overhangs, wheel diameter) and material palette (clearcoat paint, matte rubber, brushed alloy, tinted glass, emissive LEDs) from the reference photo.
   - Establish a single-unit metric scale (`1 unit = 1 meter`) and lock `y = 0` at the ground contact plane.
2. **Stage 2 — Modular Hierarchical Assembly (`THREE.Group` Rig)**
   - Never merge everything into one monolithic mesh. Organize into named semantic groups so Exploded View and Suspension Physics work cleanly:
     - `rootGroup` -> `chassisGroup` (`frame`, `suspensionArms`, `drivetrain`) + `bodyGroup` (`cab`, `hood`, `doors`, `bed`, `bumpers`, `glass`, `lights`) + `wheelsGroup` (`FL`, `FR`, `RL`, `RR` with separate `steeringPivot` -> `spinHub` -> `tire` + `rim` + `brakeDisc`).
   - Use smooth PBR materials (`MeshPhysicalMaterial` with `clearcoat`, `roughness`, `metalness`) + studio PMREM environment (`RoomEnvironment` or CC0 HDRI via `KURA`) + soft contact shadow plane.
3. **Stage 3 — 360° Studio Orbit & Cinematic Camera Presets**
   - `OrbitControls` with damping (`enableDamping = true`, `dampingFactor = 0.05`), polar clamp (`maxPolarAngle = Math.PI * 0.485` so camera never clips underground), and smooth `minDistance`/`maxDistance`.
   - Camera preset buttons (`3/4 Hero`, `Front`, `Side Profile`, `Interior/Top`, `Wheel Close-up`) interpolated with eased slerp/lerp (never instant snaps).
4. **Stage 4 — Interactive Exploded View (Part-by-Part Breakdown)**
   - Store each semantic part's `homePos: Vector3` and `explodeOffset: Vector3` (radial + vertical separation, e.g., hood `+Y/+Z`, doors `±X`, wheels outward `±X`, bed `-Z`, roof `+Y`, drivetrain `-Y`).
   - Drive a single `explodeFactor` (`0.0 .. 1.0`) via smooth slider or toggle (`gsap` or critically damped lerp) + optional hover callout badges (`CSS2DRenderer` or projected screen-space HUD labels) that reveal part specs without overlapping.
5. **Stage 5 — X-Ray / Cutaway Inspection Mode**
   - Toggle cleanly between **Studio PBR** and **X-Ray Mode**:
     - Outer shell (`bodyGroup`, `glass`): switch to Fresnel/rim-lit translucent shader (`transparent: true`, `opacity: 0.14–0.22`, `depthWrite: false`, cyan/ice-blue Fresnel rim glow) + crisp `EdgesGeometry` wireframe overlay.
     - Inner mechanics (`frame`, `engine`, `suspension`, `battery`/`drivetrain`): keep solid or highlight in high-contrast accent (`#38bdf8` / `#f59e0b`) so internal engineering reads unmistakably through the shell.
   - Always cache original materials on init so toggling back to Studio PBR is 100% lossless.
6. **Stage 6 — Live Terrain & Real Suspension Driving Mode**
   - Switch from studio turntable to a **drivable procedural terrain** (e.g., snowy hills / desert dunes via deterministic simplex/FBM heightfield `getHeight(x, z)` + matching surface normal `getNormal(x, z)`).
   - **4-Wheel Spring-Damper Suspension**:
     - For each wheel, sample terrain height `h_i = getHeight(wx, wz)` and compute compression `comp_i = clamp(restLen - (wheelY - h_i), 0, maxTravel)`.
     - Apply spring + damper force (`F = k * comp - c * vel`) to drive body pitch, roll, and heave smoothly (`bodyGroup.position.y`, `rotation.x`, `rotation.z`) while each wheel hub tracks terrain height independently.
     - Support WASD / Arrow keys + mobile touch pedal/steer controls, front-wheel Ackermann steering pivot, velocity-locked wheel spin (`deltaAngle = speed * dt / wheelRadius`), and snow/dust particle kick-up + subtle tire tracks.
7. **Stage 7 — Showroom HUD & Client Polish (Anti-AI-Slop)**
   - Keep HUD ultra-clean, translucent matte (`backdrop-filter: blur(12px)`, `1px solid rgba(255,255,255,0.12)`), pinned to edges so **>= 80% of the viewport stays unobstructed** for the 3D hero.
   - Controls: Mode Switcher (`Studio` | `Explode` | `X-Ray` | `Drive`), Explode Slider, Paint Swatches (live clearcoat color swap), Camera Presets, and FPS/Telemetry readout in Drive mode.
   - Respect `window.devicePixelRatio` capped at `Math.min(dpr, 2)` for smooth 60fps on laptops and mobile.

---

## Mandatory Showroom QA Checklist (Before Delivery)

1. **Visual Multi-Mode Proof**: Capture desktop (`1440x900`) and mobile (`375x812`) screenshots via Playwright/DevTools in **all 4 modes** (`Studio`, `Explode @ 1.0`, `X-Ray`, `Drive`).
2. **Zero Console/WebGL Errors**: Confirm 0 JS exceptions, 0 shader compile warnings, and 0 missing textures.
3. **Physics & Geometry Sanity**: Confirm wheels sit flush on `y = 0` in Studio mode (no floating or sinking), exploded parts have zero mesh clipping/inversion, and X-Ray toggle restores original PBR materials cleanly.

---

## 8. Mechanical Teardown Simulator & Live-Gauge Cutaway Engine (`elvarofficial/teardown` Pattern)

> **Installed Runnable Kit**: The full `elvarofficial/teardown` skill (MIT — `sims/build.mjs`, `sims/capture.mjs`, `sfx/synth.py`, and `v8-*`/`cessna-*`/`strandbeest-*` examples) is installed locally as sibling skill **`teardown`** (`../teardown/SKILL.md`). Always load `teardown` and reuse its actual `sims/` + `sfx/` kit directly when building live-gauge 3D machine simulators.

Use this pattern whenever a user wants an **interactive working machine explainer** (V8 engine, landing gear, linkage/walking robot, gearbox, pump) packaged as a single offline HTML app (`~800 KB`) that also records 60fps video:

1. **Single-Source Pure-JS Kinematic Model (`kin.js`, Zero Three.js)**:
   - Model real dimensions in real units (mm, teeth, module, link lengths, firing order) driven by **one primary DoF** (e.g., crank angle, hydraulic stroke `0..1`, or wind/RPM).
   - Output **both** every 3D part pose (`position`/`rotation`) AND every live telemetry readout (RPM, pressure/PV indicator curve, valve timing, foot-contact chart) from the exact same math function so gauges never desync from the 3D motion.
2. **3-Mode Cutaway & Subsystem Inspector**:
   - Provide `Solid` | `Glass` (transparent housing/cylinder liners) | `Section` (clipping-plane cutaway) toggles alongside **Subsystem Picker buttons** (e.g., track a single cylinder through its 4-stroke cycle) and scrubbable phase/RPM sliders.
3. **Idle Auto-Tour with Virtual Cursor Handoff**:
   - When idle, run a scripted camera + subsystem tour with a smooth virtual cursor clicking controls; **immediately yield control** to the visitor on the first pointer drag or button click.
4. **Dual-Mode `shared/` + `live/` + `film/` Architecture**:
   - Keep the machine model in `<name>-shared/`, interactive visitor controls in `<name>-live/`, and deterministic `timeline.json` choreography in `<name>-film/` so the exact same code renders a 60fps Playwright+FFmpeg video synced to procedural/Foley SFX (`SONIC`).

---

## 9. Web / Three.js 10-Step Interactive Realism Ladder (Live Browser Editor, Zero Blender)

Browser-native twin of `ATELIER`'s 10-keyword Blender ladder (`../../atelier/references/bpy-studio-and-physics.md` §8): build any outdoor/architectural 3D scene inside a single interactive Three.js r186+ HTML page with **live toggles (`1..10`) and sliders** so users preview and tune every layer in real time on laptop or phone without installing Blender.

| Step | Keyword | Three.js / WebGL Live Implementation | Editable Live Controls |
| :--- | :--- | :--- | :--- |
| **1** | `NOISE DISPLACEMENT` | Subdivided `PlaneGeometry` displaced with seeded 2D fBm/simplex noise; conform walls/props to `getHeight(x, z)` | Terrain height, seed, slope scale |
| **2** | `PROCEDURAL MODELING` | Modular `THREE.Group` architectural builder (base, multi-tier walls, curved roofs, trim/ornaments) instead of raw boxes | Tier count, roof flare, trim toggle |
| **3** | `INSTANCED FOLIAGE` | Branching trunks + `THREE.InstancedMesh` leaf/blossom clusters across 2–4 palette colors + low bushes | Density, species mix, sway strength |
| **4** | `PBR MATERIALS` | Swap flat `MeshLambertMaterial` → `MeshPhysicalMaterial` / `MeshStandardMaterial` with canvas-generated roughness/bump maps & PMREM env | Roughness, metalness, patina tint |
| **5** | `SHADOW MAPPING` | `PCFSoftShadowMap` directional sun (`2048` desktop / `1024` mobile) + hemisphere fill for eaves/canopy contact depth | Sun azimuth/elevation, shadow bias |
| **6** | `WATER SHADER` | Flat plane → reflective rippled shader (`Reflector` or Fresnel + animated dual-normal wave bump, `opacity`/depth tint) | Wave speed, bump scale, tint |
| **7** | `VOLUMETRIC LIGHT` | `FogExp2` distance mist + additive soft-gradient light-shaft planes/cones angled from the sun (lightweight, mobile-safe) | Mist density, shaft opacity |
| **8** | `SKY LIGHTING` | Gradient sky dome shader (`day` → `lavender` → `peach-pink sunset`) + synced sun/hemisphere light bounce colors | Time-of-day slider / mood preset |
| **9** | `PARTICLE SYSTEMS` | `THREE.Points` or `InstancedMesh` drifting airborne petals/snow/dust + floating surface particles on water (`y = waterY + 0.01`) | Count, drift speed, wind |
| **10** | `BLOOM + COLOR GRADING` | `ACESFilmicToneMapping` + `EffectComposer` (`RenderPass` → subtle `UnrealBloomPass` → `OutputPass`/grade shader) | Bloom strength, exposure, saturation |

### 12 Precision Graphics Terms (Replace `"Make It Realistic"`)
Distilled from `@jdle.ai` (`DhVyJrrRDbo`) — swap vague realism words for these exact buildable terms in prompts and Three.js shaders (especially vehicles, rivers, canyons, and game-like demos):

1. **Procedural Noise** (*breaks up flat ground*): seeded fBm/simplex vertex or canvas albedo breakup.
2. **Normal Mapping** (*fakes every crack*): tangent-space `normalMap` for rock strata, asphalt, and seams without extra tris.
3. **Roughness Map** (*shiny here, dusty there*): split glossy paint/metal (`0.15–0.3`) vs matte dust/tires (`0.8–0.95`) via `roughnessMap`.
4. **Ambient Occlusion** (*shade where light can't reach*): `aoMap` or baked crevice darkening in wheel wells, under-chassis, and folds.
5. **Soft Shadows** (*no more floating objects*): `PCFSoftShadowMap` with tuned `shadow.radius`/`bias` and grounded contact darkness.
6. **Subsurface Scattering** (*sun leaks through thin material*): warm backlit transmission/wrap lighting on flags, leaves, sails, or cloth.
7. **Planar Reflection** (*mirror water*): Three.js `Reflector` (or mirrored render target) for rivers/wet floors reflecting vehicles, walls, and sky.
8. **Water Caustics** (*dancing light on riverbed*): animated Voronoi/projected caustic pattern over shallow submerged geometry.
9. **Fresnel Rim Light** (*sun drawn round every edge*): view-angle rim term (`pow(1.0 - max(dot(N, V), 0.0), p)`) highlighting silhouettes.
10. **Volumetric Fog** (*real distance*): `FogExp2` aerial perspective + soft directional haze separating foreground from distant cliffs.
11. **Emissive Bloom** (*paint/boost becomes fire*): selective HDR `emissiveIntensity > 1` exhaust/lights feeding `UnrealBloomPass`.
12. **Filmic Tone Mapping** (*saves the sky*): `THREE.ACESFilmicToneMapping` so blown-out sunset highlights recover into rich orange/pink/purple gradients.

### Web Performance & UX Rules
- **Toggleable Stage Ladder + Presets:** Wire each stage `1..10` to an independent toggle (plus `Flat Low-Poly` vs `Cinematic` quick presets and a compact collapsible drawer keeping `>= 80%` canvas unobstructed).
- **Mobile-Safe Defaults:** Cap `devicePixelRatio` at `Math.min(dpr, 2)`, lower shadow map/instancing/particle counts on touch screens, and provide a `WebGL context lost` fallback.
- **No-Blender Boundary:** Use this web ladder for **real-time interactive previews, sliders, and lightweight explainers**; hand off to `ATELIER` (Blender Cycles) only when true path-traced reflections or film-grade volumetric scattering are required.
