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

---

## 3. 12-Technique WebGL Game-Dev Realism Ladder (Character & Real-Location Scenes)

Complementary checklist for **interactive third-person/urban web games** (distilled from `@arieladhidevara` / *thejawara.com* breakdown — replace vague *"make it realistic"* prompts with the exact technique):

1. **Skeletal Animation:** skinned rig/joints drive body + clothing deformation (`SkinnedMesh` / `AnimationMixer`).
2. **Texture Mapping:** 2D albedo/diffuse image maps supply color, fabric weave, and surface pattern.
3. **Normal Mapping:** tangent-space normal maps fake surface relief under dynamic light without extra polygons.
4. **Sky Dome:** inverted panoramic sphere/dome surrounding the entire map for horizon & sky continuity.
5. **Camera Projection:** project reference photographs onto low-poly proxy boxes/facades to match real-world landmarks cheaply.
6. **Parallax:** layer near/mid/far props at distinct depths so foreground passes faster than background during camera motion.
7. **Alpha Cutout:** transparency texture with hard `alphaTest` threshold to shape crisp leaf/fence silhouettes without sorting artifacts.
8. **Sprite Animation:** cycle `3` lightweight sprite frames for distant crowds/spectators so backgrounds feel alive at near-zero draw cost.
9. **Light Baking:** precompute static bounce lighting once into a **`lightMap`**, keeping runtime GPU cost flat.
10. **Shadow Mapping:** dynamic shadow map tracking moving characters (`castShadow` / tight frustum).
11. **Planar Reflections:** mirrored render-target camera pass on flat/wet ground (`Reflector`).
12. **Depth of Field:** post-process focus lock on the hero character with soft background bokeh blur.

*Character pairing:* for the 10-step hero **character** realism ladder (`Wireframe Overlay → LBS → Two-Bone IK → UV Checker → Tangent-Space Normals → GGX Roughness → Facial Blendshapes → Three-Point Light → PCF Shadows → DoF`), load `KAGAMI`'s `parametric-photo-to-3d-character.md` §5.

---

## 4. Precision Prompt Vocabulary (Replace *"Make It Realistic"*)

Name **one exact pass/term per iteration** (keeps AI geometry & controls intact between steps — distilled from `@mrcontent.ai` creature/vehicle/scene demos):

- **Lighting (`1` per shot):** `Underlighting` (horror bounce from below) · `Rim light` (edge backlight) · `Split lighting` (50/50 side contrast) · `Volumetric light` (visible dust/shaft beams) · `Golden hour` (low warm sun) · `Soft light` · `Rembrandt` (cheek triangle) · `Silhouette` · `Low key` · `Practical light` (in-frame lamp/candle).
- **3D Surface Style (`1` style at a time — mixing two confuses):** `Knitted` · `Claymation` · `Low poly` · `Voxel` · `Origami` · `Cel shading` · `Needle felt` · `Inflatable` · `Stained glass` · `Wireframe`.
- **Camera Moves (`1` per clip):** `Dolly zoom` · `Orbit` · `Crane up` · `Whip pan` · `Rack focus` · `Push in` · `Pull out` · `Tracking shot` · `Dutch angle` · `Tilt up`.
- **Web Micro-FX (`≤2` per page):** `Magnetic button` · `Stacking cards` · `Number ticker` · `Text scramble` · `Shared element transition` · `Marquee` · `Parallax` · `Tilt card` · `Scroll reveal` · `Skeleton shimmer`.
- **Creature / Urban Game Upgrade Rule:** run `Procedural Geometry / Instancing` → `PBR Textures` (code-generated `normalMap` + `roughnessMap`) → `Atmospheric Scattering` → `Volumetric Clouds` / `Planar Reflections` → `GPU Particles` + `Emissive Bloom` → `Motion Blur` + `ACES Color Grading` **one step at a time** (*"keep gameplay unchanged"*).

---

## 5. 12 Engine-Agnostic 3D Game Rendering Passes (Unity / Godot / Unreal / Three.js)

Apply **one pass per iteration**, add an **on/off toggle** for each pass, and compare screenshots before proceeding (clean-room checklist inspired by stylized anime-field game look-dev):

1. **Camera-Stable Low-Sun Soft Shadows:** blur shadow edges and snap/stabilize texels so shadows never shimmer when the camera moves.
2. **Subtle Contact AO:** darken deep grass roots, corners, gaps, and plant bases without heavy black halos.
3. **3-Scale Ground Procedural Noise:** layer macro *patches*, mid *bumps*, and micro *grains*; break up straight path edges naturally.
4. **Half-Res Ripple Planar Reflection:** render a flipped camera at `0.5×` resolution onto water and distort with normal/ripple waves.
5. **Surface Roughness Map Discipline:** keep worn/wet stones glossy and gaps/soil matte across **every** material (prevents uniform plastic sheen).
6. **Tangent-Space Normal Mapping:** catch directional light across bumps and cracks on paving/walls with zero extra triangles.
7. **Selective Emissive Bloom:** restrict soft glow strictly to lamps and truly bright HDR sources (`threshold >= 0.85`).
8. **Depth-Fading Water Caustics:** project animated light-pattern caustics onto river beds, fading smoothly with water depth.
9. **Foliage Subsurface Scattering:** let sunlight glow warmly through back-lit leaves and grass blades.
10. **Hero Fresnel Rim Light:** add a thin warm edge rim light on the hero silhouette, strongest toward the sun side.
11. **Sky-Tinted Distance Volumetric Fog:** tint far atmospheric haze with the sky color while keeping the foreground crystal clear.
12. **ACES Filmic Tone Mapping:** roll off bright highlights cleanly and keep saturated anime/stylized hues rich instead of clipped.

---

## 6. 20-Stage Urban Interior & Weathering Ladder (`v1 → v20`)

Distilled from `@afterglowstudiodev` (`Dhql4xoRdbK`, 2027-01-01, NYC-style subway station escalation — *"20 versions. All code."*). Geometry stays **100% locked from `v9` onward** while each station layers one concrete visual pass, proving real procedural/code 3D (not generative AI video).

### 4-Phase Breakdown

1. **2D Retro Escalation (`v1–v5`)** — establishes composition and palette before entering 3D:
   - **`v1` Big Pixels:** coarse grayscale pixel grid hinting perspective lines.
   - **`v2` + Color:** flat solid palette (hero red, yellow safety strip, slate walls/floor, dark tunnel).
   - **`v3` + Train:** finer pixel blocks defining cab door, windows, destination bar, and receding car sides.
   - **`v4` + Pixel Art:** ordered **Bayer / checkerboard dithering** for shaded depth.
   - **`v5` + Station:** dithered architectural silhouette (ceiling beams, light strips, columns, opposite wall).
2. **3D Form, Micro-Geometry & Clean PBR (`v6–v12`)** — locks real-world proportions and metal response:
   - **`v6` + 3D:** flat-shaded/unlit polygon geometry with crisp perspective.
   - **`v7` + Light:** distance/tunnel falloff, soft shadows, emissive light strips, and headlights/sign glow.
   - **`v8` + Textures:** low-res procedural concrete ceiling, floor, tile wall, and car body maps.
   - **`v9` + Real Shapes:** major silhouette upgrade (corrugated siding, `CanvasTexture` signage/LED headers, wipers, storm door, I-beam columns, ribbed light housings).
   - **`v10` + Nuts & Bolts:** micro-geometry (rivets, window gaskets, anti-climber bumper ribs, tactile yellow strip bumps, column brackets).
   - **`v11` + Real Metal:** PBR `MeshPhysicalMaterial` metallic/roughness (brushed stainless siding + `PMREMGenerator` envMap, glossy painted trim).
   - **`v12` + Neon Lights:** HDR emissive fluorescent/neon tubes + selective `UnrealBloomPass` and deeper tunnel contrast.
3. **5-Layer Urban Weathering & Clutter (`v13–v17` — primary photorealism multiplier):**
   - **`v13` + Old Paint:** paint wear, chipping, and grime streaks on painted columns/beams/trim.
   - **`v14` + Rust:** corrosion and soot staining along girders, trackside walls, light fixtures, and front seams.
   - **`v15` + Old Concrete:** stained, cracked, pitted concrete slabs plus grounded props (e.g., wet-floor caution sign).
   - **`v16` + Pipes & Cables:** overhead conduit pipes, junction boxes, cable runs, and platform clutter/trash bin.
   - **`v17` + Puddles:** flat-floor planar **`Reflector`** masked by a procedural puddle roughness/alpha map for razor-sharp train, pillar, and light reflections.
4. **Imperfect Practicals, Camera & Climax (`v18–v20`):**
   - **`v18` + Bad Lights:** uneven, flickering, or burnt-out fluorescents paired with dim warm-amber emergency tubes.
   - **`v19` + Real Camera:** `ACESFilmicToneMapping`, subtle lens distortion/chromatic aberration, film grain, vignette, and DoF/motion blur.
   - **`v20` Last Stop:** max litter/grating/peeling ceiling detail + **dynamic blackout climax** (overheads drop to emergency amber while an express train's volumetric headlights sweep dynamic pillar shadows across wet floor reflections, then seamless cut back to `v1`).

### Showcase Transition & Performance Guardrail
- **Transition:** shrinking/receding glowing rectangular portal window holding the previous stage over the next with brief radial zoom blur (`v20 → v1` seamless loop).
- **Real-Time WebGL vs Offline Capture:** ~90–95% is genuinely achievable in live desktop Three.js WebGL2/WebGPU when static AO is baked, real-time shadow-casting lights are capped (`1–2` hero lights + emissive/baked bounce), and planar `Reflector` runs at `0.5×` resolution. For zero-compromise social videos (`v20` dense conduit shadows + multi-pass radial blur with zero shimmer), render frame-stepped via headless Three.js/Playwright or Blender `bpy` (`ATELIER`/`STUDIO`).
