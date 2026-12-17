# Interactive 3D Web Build-Lab Architecture (Three.js + SVG Schematics + Live Sim)

Reusable vanilla ES-module architecture (zero bundler, zero framework bloat) for building interactive 3D engineering/hardware learning labs: **Explore → Assemble → Wire → Schematics → Code → Live PID/IK Simulators**.

---

## 1. Zero-Bundler Module Topology & Global Test Bridge
- Load Three.js + addons (`OrbitControls`, `EffectComposer`, `RenderPass`, `OutlinePass`, `OutputPass`, `RoomEnvironment`, `RoundedBoxGeometry`) via `<script type="importmap">`.
- Decouple 3D scene from UI using null-safe bridges:
  - `window.lab` (exposed by `scene.js`, fires `lab-ready`): `view()`, `focusPart()`, `setBuilt()`, `setExplode()`, `moveJoint()`, **`stats()`**, **`projectPart(id)`** (screen-space coordinates for automated Playwright QA!).
  - `window.LABUI` (`partClicked`, `hover`, `interacted`) + `window.LABX` extension bus (`call`, `setTab`, `setModel`, `showPart`, `toast`).
- Responsive 3-column CSS Grid (`210px rail | 1fr 3D stage | 390px inspector`); collapses `<900px` to flex column with sticky horizontal tab rail and widened mobile FOV (`50°` vs desktop `36°`).

---

## 2. Procedural 3D Hardware Kit & Part-Registry Pattern (`kit.js`)
Build crisp mechanical/electronic assemblies without multi-MB GLBs:
- **Geometry Cache & PBR Factory:** `G(key, fn)` memoizes `RoundedBoxGeometry`/`CylinderGeometry`/`TorusGeometry`; `M(hex, {r, m, e, ei, map, t})` standardizes PBR materials; `canvasTex()`/`textTex()`/`decal()` generate silkscreen labels, perforated grilles, and woven carbon textures procedurally with `polygonOffsetFactor: -2` (zero Z-fighting).
- **InstancedMesh Hardware Primitives:** Batch repeated pins/teeth/fasteners in 1 draw call via `InstancedMesh` (`bolt`, `hexbolt`, `standoff`, `pinsRow`, `femaleRow`, `chip` QFP/DIP with solder legs + pin-1 dot + silkscreen, `smd`, `ecap`, `ledSMD`, `terminal`, `gear`, `holesRow`). Route 3D cables with `CatmullRomCurve3` + `TubeGeometry` (`ribbon()` for parallel harnesses).
- **Part Registry (`makeModel(id)`):**
  - Register every logical component with `part(pid, group, explodeDir, anchor)` (tags `userData.part = pid`, stores rest `home` & `dir`).
  - `finalize()` traverses once: clones per-part materials (caching original `userData.e0`/`ei0`), collects `meshes[]` & `mats[]`, and computes local bounding-box center `lc` + diagonal `size` (skipping `decal`/`noPick`).
  - **Free payoff:** Exploded view, raycast picking, hover/select highlight, 3D-to-2D projected HTML labels, and camera `focusPart()` all work automatically for any model.

---

## 3. Explode Floor-Guard, Fly-In Assembly & Visual Highlight
- **Explode + Floor Guard:** Ease `explode` exponentially toward `explodeT`; position each part at `home + dir * (explode + flyIn² * 2.2)`. Call `liftModel()` using visible world `Box3` so exploded/assembled parts **never clip below `y = 0`**.
- **Step-Driven Assembly (`setBuilt(n)`):** Show union of steps `1..n`, set `flyIn[id] = 1` on newly revealed parts, decay at `1.3/s` for crisp snap-in motion.
- **Highlight & Picking Hygiene:**
  - Drag-vs-click discrimination: trigger click ONLY if `pointerup` is `< 6px` from `pointerdown`.
  - Combine per-part emissive boost (`selected: 0.42`, `hover: 0.22`) with `OutlinePass` (`#ff5b1f`), plus 650 ms green/red `flash(id, ok)` for quiz/game feedback.
- **Performance Guardrails:** Clamp `dt <= 0.05s`, cap `devicePixelRatio <= 2`, pause `requestAnimationFrame` when canvas is off-screen (`IntersectionObserver`) or when a 2D schematic overlay is open (`body.schem-open`), and set `preserveDrawingBuffer: true` for clean screenshot verification.

---

## 4. Interactive 2D SVG Schematics, Wiring & Live Physics Labs
- **Reusable SVG Graph Kit:** `node()`, `edge()` (cubic Bezier `M x1 y1 C x1+90 y1, x2-90 y2, x2 y2`), and `hoverWire(nodesMap, edgesMap)` dim unrelated paths while animating active current/signal flow (`stroke-dasharray`).
- **Rule-Checked Circuits (Upgrade Beyond Exact-Match):**
  - Include real-time **Electrical Rule Checking (ERC)**: detect H-bridge shoot-through (`S1 && S3 || S2 && S4` → red short-circuit animation), missing common GND, duplicate pin assignment, and `5 V` into `3.3 V` pin violations.
- **Bidirectional Sim-to-3D Coupling:**
  - Live 2-link SVG IK (law of cosines, draggable target, red out-of-reach indicator) pushes computed shoulder/elbow angles straight back into the 3D arm joints.
  - Live PID plant (`J·a = u + disturbance - b·v`, `dt = 4 ms`, anti-windup clamp + output saturation) renders step-response curves with numeric KPIs (**overshoot %**, **2% settling time**, **steady-state error**).

---

## 5. Safe No-`eval` Async Mini-Language Pattern
Drive 3D simulations from user code without `eval()` or `new Function()`:
- Strip `//` comments, parse `repeat(n){ ... }` blocks via a simple stack, match `cmd(args)` with line-numbered syntax errors.
- Clamp all numeric arguments to safe joint/time bounds and check `stopFlag` before every instruction.
- Make 3D actuators (`moveJoint`, `drive`, `turn`) return `Promise`s that resolve on `requestAnimationFrame` when target pose/duration completes — enabling clean `await`-based sequential choreography.
