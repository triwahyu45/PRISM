# Procedural Zero-GLB 3D Browser Game & City Architecture (Three.js)

Reusable, **100% Code-First** blueprint for building fast, richly detailed **3D browser games and interactive city/world experiences** that run smoothly even on mid-range mobile phones — **with zero `.glb`/`.wasm`/Unity downloads**.

*(Inspired by architectural analysis of high-FPS procedural Indonesian web traffic games; all patterns below are clean, original, engine-agnostic principles.)*

---

## 1. Zero-GLB Procedural World Stack
- **Single-Bundle Three.js + Pure Code Geometry:** Build vehicles, buildings, road segments, flyovers, streetlamps, trees, and signage straight from grouped primitives + custom `BufferGeometry` builders. No 3D model network stalls, zero decoder bloat.
- **Modular Segment Recycling (Infinite Corridor):** Divide the world into reusable longitudinal chunks along `-Z` (`lane` width + curb + sidewalk + props + distant skyline). Recycle chunks behind the camera to the horizon ahead for fixed memory forever.
- **Instanced Everything (`InstancedMesh`):** Batch repeated props (trees, streetlamps, utility poles, railings, traffic cars, windows, road dashes) into `InstancedMesh` pools so hundreds of objects cost **1 draw call each**.
- **Embedded Micro-Textures (`DataTexture` / tiny WebP atlases):** Generate noise/asphalt/stripe maps via `DataTexture` or pack signage/decals into compact WebP sheets — avoid dozens of tiny HTTP image requests.

---

## 2. Cinematic Look Without Heavy GPU Cost
- **Tone Mapping & Fog Stack:**
  - `renderer.toneMapping = THREE.ACESFilmicToneMapping` + balanced exposure (`1.0–1.25`).
  - `THREE.FogExp2` matched to the horizon sky gradient so chunk pop-in disappears naturally behind atmospheric haze.
- **3-Piece Lighting Rig:** `HemisphereLight` (sky/ground bounce) + 1 angled `DirectionalLight` (warm sun key, constrained shadow frustum around the player only) + procedural `PMREMGenerator` environment map (fake skybox reflections on glass/paint with zero HDR file download).
- **Custom GLSL `ShaderMaterial` / `onBeforeCompile`:** Use cheap fragment shaders for gradient sky domes, scrolling road marks, glowing brake/headlight halos, and heat/speed streaks instead of expensive multi-pass bloom pipelines.

---

## 3. Game Feel ("Juice") & Camera Craft
- **Dual Camera Modes:** Smooth chase camera (spring-damped follow + subtle lateral lag) + first-person cockpit/handlebar camera sharing the exact same world coordinates.
- **Speed & Steering Feedback:**
  - Dynamic **FOV widening** (`+6°` to `+14°`) tied smoothly to velocity.
  - Camera **roll lean** on lane weaves + subtle vertical bob over road bumps.
  - **Near-miss reward cue** (micro hit-stop / chime / score popup / slight whoosh) when passing within tight lateral clearance of traffic.
  - **Impact shake** decaying exponentially on collisions.
- **Fixed-Timestep Clamping:** Clamp `dt = Math.min(rawDt, 0.05)` so tab switches or mobile stalls never teleport vehicles through geometry.

---

## 4. Packed Audio Sprite Architecture (Web Audio API)
Instead of loading 30 separate `.mp3` files:
- Pack SFX into **2–3 compact audio sprite files** (core SFX, secondary/collision SFX, ambient music loop) and decode once via `AudioContext.decodeAudioData()`.
- Play sounds instantly by slicing `(offset, duration)` with `BufferSourceNode`.
- Synthesize/modulate continuous engine RPM using `playbackRate` or a lightweight `OscillatorNode` + `BiquadFilterNode` + `GainNode` tied directly to player speed.

---

## 5. Performance Guardrails for Mobile Web
- **Adaptive Pixel Ratio:** Cap `renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5))` on mobile (or drop dynamically to `1.0` if frame time > `22ms`).
- **Frustum & Distance Culling:** Skip shadow casting and complex updates for distant or behind-camera pooled objects.
- **Single-File Git Versioning:** Keep game code in modular ES files tracked in Git (commit every verified mechanic/visual milestone; never pile up `game_v2_final.js` copies).

---

## 6. Landing Shell & Hyper-Local Polish
- **Diegetic Menu UI:** Treat the start menu like the world itself (e.g., highway signboard navigation, LED ticker counter, tactile stat bars comparing vehicle agility/acceleration/top speed).
- **Zero-Friction Start:** Auto-detect locale (EN/ID), support both keyboard arrows/Space and large on-screen mobile touch controls, and provide fullscreen toggle directly beside the canvas.
