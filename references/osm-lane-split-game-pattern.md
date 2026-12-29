# Real-City Browser Lane-Splitting Game Pattern (`OSM` + `Photo-3D` + `IDM` Traffic)

Clean-room WebGL/Three.js architecture for building zero-install real-world urban driving/motorbike lane-splitting games directly in the browser (pairs with `KURA` props, `ATELIER` OSM pipeline, and `TITAN` traffic/control math).

---

## 1. 4-Layer Corridor Stack
1. **Map-Derived Road Spline (`OSM`):** trace a real `5–10 km` arterial corridor from OpenStreetMap (keep mandatory `Map data © OpenStreetMap contributors, ODbL 1.0` credit!). Build lanes, dividers, overpasses, and elevation along a single parametric curve.
2. **Photo-Cutout Depth-Projected Scenery:** capture straight-on street photos (asphalt, storefronts/ruko, trees, evening sky), mask cutouts, pair with a lightweight depth map, and project onto simple corridor planes so flat greyboxes jump straight into recognizable local streets without hand-modeling every facade.
3. **1-Photo Mirrored Vehicle Meshes + Instancing/LOD:** project **1 angled vehicle photo** onto a low-poly half-hull and **mirror it** across the centerline to save half the art effort. Fill traffic with `THREE.InstancedMesh` + distance LODs + per-instance color tint variation so crowded roads hold 60 FPS on laptops.
4. **Intelligent Driver Model (`IDM`) Traffic AI:** drive every car/truck/bus with the standard Treiber–Hennecke–Helbing (2000) car-following law so jams and stop-and-go waves emerge naturally instead of robotic constant speeds:

$$a = a_{\max}\left[1 - \left(\frac{v}{v_0}\right)^\delta - \left(\frac{s^*(v,\Delta v)}{s}\right)^2\right], \qquad s^*(v,\Delta v) = s_0 + \max\!\left(0,\; vT + \frac{v\,\Delta v}{2\sqrt{a_{\max}b}}\right)$$

- $v_0$: desired free-road speed (m/s) · $s_0$: minimum bumper gap (m, e.g. `2.0 m`) · $T$: safe time headway (s, e.g. `1.2–1.6 s`) · $a_{\max}$: max accel · $b$: comfortable decel · $\Delta v = v - v_{\text{lead}}$ · $\delta = 4$.
- Produces realistic open-road cruising, smooth braking, and **propagating jam waves** (*gelombang macet*).

---

## 2. Lane-Splitting Gameplay Feel & HUD
- **Lateral Clearance Detection:** compute exact signed distance between player handlebar/hitbox and adjacent vehicle bounds (e.g. tight pass `<= 0.30 m` triggers *near-miss*!).
- **Combo Multiplier Loop:** grant points per clean overtake; chain passes within a tight decay window (e.g. `~1.9 s`) to climb `x1 → x5` multiplier with crisp HUD flash & SFX hit.
- **Route Progress Bar:** pin a minimal top scrubber showing landmark stops along the real corridor (`Start → Midpoints → Finish`) + elapsed timer.
- **Multiple Playable Vehicles:** share the same corridor + IDM traffic; swap only player hitbox width, turn rate, accel/brake curve, and camera height (e.g. scooter vs sport bike vs heavy utility truck).

*Starter cross-link:* reuse `templates/osm_3d_map_starter.html` (map reveal/traffic corridor) and `templates/procedural_3d_runner_starter.html` (`InstancedMesh` + `FogExp2` + lean/FOV) inside `PRISM`.
