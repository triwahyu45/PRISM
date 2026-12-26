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
- **Frustum & Distance Culling:** Skip shadow casting and complex updates for distant or behind-camera pooled objects.
- **Single-File Git Versioning:** Keep game code in modular ES files tracked in Git (commit every verified mechanic/visual milestone; never pile up `game_v2_final.js` copies).

---

## 6. Landing Shell & Hyper-Local Polish
- **Diegetic Menu UI:** Treat the start menu like the world itself (e.g., highway signboard navigation, LED ticker counter, tactile stat bars comparing vehicle agility/acceleration/top speed).
- **Zero-Friction Start:** Auto-detect locale (EN/ID), put the fullscreen toggle beside the canvas, and keep essential controls visible before play.

## Universal Low-End, Caching & Multi-Input Playbook

1. **Quality budget.** Offer **Auto / Low / High**; start Auto conservatively on narrow/coarse-pointer screens or when `navigator.deviceMemory` reports 4 GB or less. Treat that optional hint as advisory, not a compatibility requirement. Cap effective DPR with `Math.min(devicePixelRatio || 1, cap)` (`1.0` Low, `1.25` typical mobile Auto, `1.5` High). Reduce pooled building, lamp, and traffic counts in Low; skip MSAA and expensive shadow maps in Low and prefer blob/contact shadows. In Auto, if average visible frame time exceeds ~28 ms for ~1 s, lower render scale one step toward `1.0` without resizing the CSS canvas; use a longer stable period before increasing it again. On `visibilitychange`, pause simulation/rendering while hidden and reset the frame clock before resuming. Protect HUD/controls with `env(safe-area-inset-*, 0px)` for each edge on notch devices (`viewport-fit=cover`).
2. **Small first, HD on demand.** Render a lightweight image placeholder (LQIP) or CSS/SVG preview with reserved dimensions. Use `<picture>` with compressed AVIF/WebP sources, width-descriptor `srcset` and truthful `sizes`, plus an `<img>` fallback; let the browser match effective resolution and DPR. Set `loading="lazy"` below the fold, not on the hero/LCP image. Fetch the HD image or heavy 3D only on explicit interaction. Where supported (HTTPS or localhost), use a Service Worker and Cache API to pre-cache the minimal public shell and fingerprinted static assets. Version and retire old caches; do not cache authenticated or personalized responses, mutable secrets, or sensitive URLs. The first visit must still work without a Service Worker or a warm cache.
3. **No blank canvas.** Draw the lightweight Canvas 2D renderer on first paint and keep shared simulation/input state renderer-independent. Attempt the optional CDN import with a ~1.8 s deadline; promote to 3D only after WebGL initialization and a successful first frame. Keep 2D active on load error, timeout, or `!gl`; ignore late imports after timeout. On `webglcontextlost`, stop 3D draws and immediately switch to the same-state 2D renderer. Use separate canvases: one canvas cannot switch from a created WebGL context to a 2D context. Keep the core 2D scene and its assets local, with no CDN dependency.
4. **Unified input.** Read keyboard (`ArrowLeft`/`Right`, `A`/`D`, `W`/`S`, `Space`), pointers, and gamepad into one `{ steer, throttle, brake, pausePressed }` frame state. Use `touch-action: none` on the game surface and controls only. Track active pointers by `pointerId`, capture them on press, and release on `pointerup`, `pointercancel`, or lost capture; this allows simultaneous steer/throttle and canvas swipe steering. Poll `navigator.getGamepads?.()` once per frame: deadzone and rescale `axes[0]` (e.g. `0.15`), map D-pad left/right `14`/`15`, throttle `7` (or `0`), brake `6` (or `1`), and edge-trigger pause via `9` (standard mapping). Merge inputs without letting idle devices overwrite active controls; clear stale state on disconnect, blur, or visibility loss.
5. **Verify in Playwright.** Run desktop, mobile/touch, and cold-cache mobile with all external requests blocked. Assert a painted scene, working controls and pause, and zero uncaught page errors or layout shifts; allow only the intentionally blocked requests in the fallback run. Exercise no-WebGL and context-loss transitions separately where applicable, and inspect screenshots for readable overlays and safe-area clearance.

### Added Patterns From Verified Offline + Live Multi-Season Audit (`frsim.com`: CRESCENDO / REEFSCAPE / REBUILT)

Measured on the same integrated GPU (**Intel Iris Xe**, WebGL2, zero `.glb`/`.hdr`/`.ktx2` across all 3 seasons):

| Generation | Draw Calls | Triangles | Physics Runtime | `Auto` DPR | Observed FPS |
| :--- | :---: | :---: | :--- | :---: | :---: |
| **CRESCENDO (2024)** | `268` | `143k` | Main-thread JS (`~2.1 MB`) | `1.25×` | `50–52` |
| **REEFSCAPE (2025)** | `329` | `92.5k` | Main-thread JS (`~2.1 MB`) | `1.50×` | `37–48` |
| **REBUILT (2026)** | **`78–90`** | **`139k–169k`** | **Worker `zstd` WASM** (`1.5–3.4 ms`) | **`1.00×`** | **`50–53`** |

**Key lesson:** `REBUILT` renders **more** triangles than `REEFSCAPE` (`169k` vs `92.5k`) yet runs faster — **cutting draw calls (`~−73%` via batching/instancing), clamping `Auto` DPR to `1.00`, and moving physics to a Web Worker WASM engine** beat stripping geometry!

- **Choice-first shell & deferred gameplay chunks:** Keep the landing picker lightweight (`Play` / mode selection) and lazy-load heavy match/3D bundles only after the user chooses a mode; measure real cold-route network bytes rather than disk export totals.
- **Offload simulation to a Web Worker + compressed WASM:** Keep heavy match physics/simulation off the main render thread (e.g., `zstd`-compressed `.wasm` inside a dedicated worker, zero `.glb` assets needed for stylized low-poly arenas) so integrated GPUs and tablets keep smooth frame pacing (`0.0 ms` behind on Iris Xe).
- **Aggressive `Auto` DPR clamping & low-poly budget:** `Graphics: Auto` dropping to `Low` + capping internal `dpr = 1.00` (on a `1.925×` screen) cuts fill-rate cost by **~3.7×** while staying crisp; pair with procedural extruded geometry and just a handful of small decal PNGs (zero `.glb`/`.hdr`/`.ktx2` sprite bloat).
- **3-stage lazy asset loading + build-hashed Service Worker:** (1) shell JS/CSS/single variable font, (2) arena decals & match horn cues on arena entry, (3) mechanical SFX only after match start — yielding `0 B` repeat transfer via immutable hashed Cache Storage shared across sub-apps.
- **Built-in `.` profiler & player comfort options:** Ship a lightweight hotkey stats overlay (`FPS`, `frame ms`, `step ms`, `draws`, `tris`, `dpr`), toggleable **"Fade what's in the way"** camera occlusion, optional particle/background toggles, `Camera follow` (`Smooth / Tight / Locked`), `Third / First / Fixed` cameras, and lightweight **ghost replay** racing.
- **WebGL2 context hygiene & `r186+` deprecations:** Pass `stencil: false, preserveDrawingBuffer: false` (`alpha: false` when opaque), avoid unmounting multiple preview WebGL2 canvases without explicit `.dispose()` (prevents tablet `Context Lost`), use `PCFShadowMap` (not removed `PCFSoftShadowMap`), and use `rAF` timestamps / `performance.now()` (not deprecated `THREE.Clock`). Note: `CRESCENDO`/`REEFSCAPE` used main-thread `Rapier3D` (`~2.1 MB` inlined JS) before `REBUILT` moved match simulation into a `zstd` worker `.wasm`.
- **Stylized daylight readability over heavy post-processing:** Clean low-poly silhouettes, a bright overcast daylight rig, one directional sun shadow, and crisp decals/logos read sharply with far less GPU cost than multi-pass bloom or heavy PBR textures.
- **Controller-ready menus & adaptive input chrome:** Support dominant-axis analog stick + D-pad menu navigation alongside keyboard and visible tap buttons; hide touch controls automatically on non-touch desktops (`pointer: fine` / `!hasTouchEvents`) so the match viewport stays uncluttered.
- **Sustained low-FPS monitoring & graceful WebGL recovery:** Require multiple consecutive low-FPS samples against the active FPS cap (e.g., `25` in 30-FPS mode vs `30` in 60-FPS mode) before lowering quality, and handle `webglcontextlost` gracefully so scene transitions recover cleanly instead of leaving a dead canvas.
- **Deduplicated Web Audio cues & transport fallback:** Deduplicate `decodeAudioData()` fetches by URL and trigger semantic state cues with per-cue gains; register Service Workers non-blockingly (`updateViaCache: "none"`) and pair live `WebTransport` multiplayer with a `WebSocket` fallback.
