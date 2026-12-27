# Procedural 3D Nature Realism Stack & Split-Wipe Showcase (Three.js)

Turn blocky zero-photo WebGL geometry into atmospheric jungle, cliff, and water scenes using **12 exact shader/geometry passes** — zero downloaded `.glb` models and zero photo textures.

*(Clean-room reference pairing with `KURA` for reusable ESM foliage/rock builders and `DIRECTOR` for split-wipe storytelling.)*

---

## 1. The 12-Pass Three.js Nature Ladder (`0 → 12`)

Name each exact pass when building or prompting procedural 3D environments instead of vague *"make it realistic"*:

| # | Pass | Three.js Implementation | Visible Upgrade |
| :-: | :--- | :--- | :--- |
| 1 | **Displacement Mapping** | Subdivided plane/cylinder + multi-octave fBM noise vertex offset | Flat walls crack into rocky cliffs |
| 2 | **Fractal Branching** | Recursive tapered cylinder/tube tree generator (`depth 3–4`, angle/radius decay) | Lollipop cones become organic trees |
| 3 | **Alpha Masking** | Curved quad leaf/frond cards + procedural `CanvasTexture` alpha + `alphaTest: 0.45` | Square cards cut cleanly into palm fronds & leaves |
| 4 | **Procedural Textures** | Seeded `CanvasTexture` color + roughness + bump maps (wood grain, thatch, stone, moss) | Plastic surfaces gain tactile organic detail |
| 5 | **Soft Shadows** | `DirectionalLight` (`castShadow`, tuned tight frustum + `PCFShadowMap` / soft radius) | Grounded rail, beam, and canopy shadows |
| 6 | **Ambient Occlusion** | Vertex-color cavity darkening (`y`/crevice factor) or lightweight `SAOPass`/`GTAOPass` | Eaves, roots, and rock crevices gain weight |
| 7 | **Subsurface Scattering** | Back-lit leaf shader term (`pow(max(dot(viewDir, -sunDir), 0.0), 3.0) * tint`) | Sunlight glows warmly through thin foliage |
| 8 | **Planar Reflection** | `Reflector` or mirrored half-res render target blended with Fresnel | Calm ponds mirror cliffs, hut, and sky |
| 9 | **Flow Map** | Scrolling dual-phase UV offset on ribbon geometry (`mix(uvA, uvB, phase)`) | Animated waterfalls & stream currents |
| 10 | **Particle System** | Lightweight `Points` / instanced billboard quads rising & fading near water base | Soft mist and spray clouds |
| 11 | **Volumetric God-Rays** | Additive low-opacity cone/plane light shafts aligned to sun vector | Morning rays cut cleanly between tree trunks |
| 12 | **Emissive + Bloom** | Warm `emissiveIntensity > 1` lantern cores + `UnrealBloomPass` (subtle threshold `0.85+`) | Practical warm accents without hazy wash |

---

## 2. Live Split-Wipe Showcase Pattern (`0/12` vs `12/12`)

For interactive web demos and `9:16` social captures, render **the exact same camera & scene** twice (or toggle material layers) behind a draggable/animated CSS `clip-path` wipe:
- **Left / final side:** full `12`-pass lit scene · **Right / naive side:** flat `0`-pass primitive blocks.
- **Top-left minimal progress card:** `PASS 04 / 12 · Procedural textures` + one short plain-language line saying what just changed.
- **Low-end mobile guardrail:** keep passes `8` (planar reflection) and `12` (bloom) automatically behind `Auto / High` quality caps so budget phones stay smooth at `1.0×` DPR (disable `Reflector` and vertex-bake AO on `Low`).
