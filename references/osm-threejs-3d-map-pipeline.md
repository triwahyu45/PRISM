# OpenStreetMap -> Three.js 3D City & Transit Map Pipeline

Clean-room workflow for turning real **OpenStreetMap (OSM)** footprints, roads, and railways into lightweight, interactive, sunlit **Three.js** 3D district maps in the browser — zero Blender sculpting and zero multi-MB GLB downloads.

*(Use this guide for interactive web maps and browser-captured 3D map videos. For offline Blender Cycles/EEVEE cities filled with Overture Maps, see `ATELIER` `references/real-city-osm-overture-pipeline.md`.)*

---

## 1. Data Extraction & Local Meter Projection

1. **Fetch real OSM geometry via Overpass API** (cache the trimmed JSON locally — never hammer public Overpass on every page load):
   ```text
   [out:json][timeout:25];
   (
     way["building"](S,W,N,E);
     way["highway"](S,W,N,E);
     way["railway"~"rail|platform"](S,W,N,E);
     way["natural"="water"](S,W,N,E);
     way["leisure"="park"](S,W,N,E);
   );
   out body; >; out skel qt;
   ```
2. **Project `(lat, lon)` to local meters `(x, z)` centered on the map origin** to prevent float32 vertex jitter:
   ```js
   const R = 6378137;
   const cosLat = Math.cos((originLat * Math.PI) / 180);
   function project(lat, lon) {
     const x = ((lon - originLon) * Math.PI / 180) * R * cosLat;
     const z = -((lat - originLat) * Math.PI / 180) * R;
     return [x, z];
   }
   ```
3. **Always credit open data on-screen:** `© OpenStreetMap contributors` (ODbL) in a high-contrast compact pill.

---

## 2. Height, Facade & Regional Roof Style Resolver

Convert OSM tags into varied, authentic district silhouettes instead of identical grey boxes:

| Priority | OSM Rule | Extrusion Height |
| :--- | :--- | :--- |
| 1 | Explicit `height` tag (parse meters) | `max(3.0, parsedHeight)` |
| 2 | `building:levels` | `levels * 3.3 + 0.8` |
| 3 | Footprint area / type fallback | `house`: `4.2–7.5 m` · `commercial`/`retail`: `7.0–16.0 m` · `apartments`: `12.0–28.0 m` |

- **Regional roof & facade pairing (e.g., Southeast Asia / Indonesia):**
  - Small/residential footprints: warm cream/off-white plaster walls, procedural canvas window-grid texture (`nearest`/anisotropic, repeated by wall meter scale), **pitched terracotta hip/gable roofs**.
  - Larger commercial/civic footprints: crisp concrete parapets, shaded glazed storefronts, low-poly rooftop HVAC boxes.
- **Batching for low-end laptops & phones:** merge static walls and roofs by material (`mergeGeometries` or `InstancedMesh` for repeated structures) so a dense neighborhood renders in **~10–30 draw calls**.

---

## 3. Y-Elevation Layer Stack (Zero Z-Fighting)

Keep every planar ground layer separated by explicit meter offsets (never rely on `polygonOffset` alone):

| Layer | Y (m) | Notes |
| :--- | :---: | :--- |
| Base ground plane | `0.00` | Warm dusty-earth/sage ground |
| Parks & water basins | `0.02` | Flat matte polygons |
| Railway ballast bed | `0.04` | Gravel-tinted ribbon along rail spline |
| Asphalt road corridors | `0.06` | Width derived from `highway` class / `lanes` |
| Dashed lane markings / crossings | `0.08` | CanvasTexture or merged thin strips |
| Railway sleepers / ties | `0.09` | Single `InstancedMesh` oriented along spline tangent |
| Steel rails | `0.11` | Twin extruded narrow strips (`1.067 m` Cape or `1.435 m` standard gauge) |
| Sidewalks & station platforms | `0.16–0.90` | Raised concrete deck + column grid + corrugated canopy roof |

---

## 4. Living Transit Layer & Staging

- **Rail & road traffic:** build `CatmullRomCurve3` splines from OSM `way` nodes; animate commuter train cars (red/silver livery, slight cab taper) and `InstancedMesh` vehicles (cars, vans, yellow/blue buses) along `curve.getPointAt(u)` and `curve.getTangentAt(u)`.
- **POI landmarks:** elevate key stations/monuments above box massing with structural canopies, nameplates, and one restrained screen-projected pin badge (e.g. station name).
- **Golden-hour hazy daylight:**
  - Low-angle warm `DirectionalLight` (soft shadow map sized `1024–2048` covering only the hero corridor).
  - Cool-sky / warm-ground `HemisphereLight` so shadow faces read clean instead of black.
  - Horizon-matched `FogExp2` (`#dfd8cb`–`#e7e1d5`) so the city dissolves naturally into the sky with zero visible map-edge cutoff.

---

## 5. Progressive 4-Stage Build Reveal (Interactive & Video-Ready)

Expose one single `setStage(1..4)` controller so the same scene serves interactive exploration **and** compelling step-by-step Reel/demo storytelling:

1. **Wireframe (`1`):** flat blue-white OSM footprints with dark indigo `EdgesGeometry` blueprint outlines.
2. **Massing (`2`):** smooth vertical extrusion to resolved building heights (neutral clay/cream).
3. **Transit (`3`):** roads, lane markings, ballast, instanced sleepers, steel rails, and hero station canopies snap in.
4. **Full Lit (`4`):** terracotta roofs, plaster window grids, instanced trees/palms, moving trains/traffic, golden-hour shadows, and warm atmospheric haze.

---

## 6. Low-End, Mobile & Offline Safety

- **Zero blank preview:** include a built-in **Canvas 2D isometric fallback** that renders immediately if WebGL is unavailable, context is lost, or external CDN imports fail/time out.
- **Adaptive resolution:** cap `renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5))` (`1.0` on low-power GPUs/narrow mobile viewports).
- **Responsive controls:** unified pointer drag-to-orbit, wheel/pinch zoom, keyboard shortcuts (`1–4` stages, `Space` play/pause, `R` reset), and compact touch-safe HUD chips.
- **Starter template:** [`templates/osm_3d_map_starter.html`](../templates/osm_3d_map_starter.html) (offline sample transit district + 4-stage reveal + live traffic + Canvas 2D fallback).
