# Tactile 3D Maker Studio & Anti-Slop Playbook (`1440 / 1366 / 390` Tested)

Distilled from a multi-viewport Playwright + CSS/JS audit (`1440×900` Light/Dark, `1366×768` laptop, `390×844` mobile; `0` console errors, `0` failed requests, `0` horizontal overflow) of `mulisa.pages.dev`. Use this clean-room blueprint when building **handcrafted, interactive 3D storytelling sites or maker portfolios** with zero generic SaaS/AI slop.

---

## 1. Eight Anti-Slop Craft Patterns to Adopt

1. **Domain-Native UI Metaphors (Zero Generic Chrome):**
   - Replace boilerplate heroes, scrollbars, and uniform card grids with physical metaphors from the creator's craft:
     - Tilted selection-box hero highlight (`rotate(-2deg)`) with 4 corner handles and a monospace role tag.
     - Die-cut white-bordered sticker brand mark in the top-left header.
     - Overlapping rounded-top folder sections (`border-radius: 46px 46px 0 0; margin-top: -46px`, tightening to `30px` on mobile).
     - Persistent `0–250` frame timeline scrubber with a domain-matched playhead icon instead of a generic scrollbar.
     - Dotted schematic node-graph (`16` project cards) with edge port sockets connected by live SVG Bezier cables linking shared tech.
2. **Tactile Materiality & Colored Elevation (Never Muddy Black Shadows):**
   - Use deep tinted-ink typography (`#1d1426`-style plum/navy/umber ink, never sterile `#000`).
   - Tint elevation shadows toward the brand hue rather than pure black/gray.
   - Give primary pillow CTAs a top specular highlight + subtle bottom inner lip (`inset 0 1.5px 1px`, `inset 0 -2px 3px`) and a pressed sink state (`translate: 0 1px`).
3. **Real 3D-to-DOM & Dual-Theme Coupling:**
   - Tie 3D scene visuals directly to UI controls and theme state: e.g., switching to dark mode warms the desk lamp while flipping the 3D laptop CAD viewport into dark blueprint mode.
   - Pair interactive 3D hardware viewers with live shader-mode pills (`Warna / Polos / Garis / Tembus`) and numbered hotspots synced across the 3D model, part list, and real outdoor photos.
   - Model real back-face geometry on rotating 3D props (e.g., hollow undersides and `+` cross stems on keycaps — never flat billboard planes).
4. **Full Semantic Dual-Theme Tokens (Light + `html.dark` / `html.malam`):**
   - Mirror surface, recessed ground, frosted glass, ink, and gradient tokens (`--alas`, `--muka`, `--cekung`, `--kaca`, `--tinta`, `--lunak`, `--g-*`).
   - Preserve high-contrast dark ink on saturated yellow/pink/lime pill controls in **both** light and dark modes so buttons never wash out.
5. **Height-Aware & Tiny-Phone Responsive Engineering:**
   - Go beyond standard width breakpoints by adding:
     - **Short-laptop height queries:** `(width>=821px) and (height<=770px / 700px / 660px / 620px)`
     - **Short-mobile query:** `(width<=820px) and (height<=739px)`
     - **Tiny-phone queries:** `<=380px / 374px / 360px / 340px`
     - **`--v: 100svh`** (prevents mobile URL-bar height jumps) + fluid `clamp()` scales across display/body/padding (`60+` clamp usages).
     - **3D layout reflow:** re-arrange hero 3D formations per aspect ratio (e.g., `6×1` horizontal row on `1440px` → bold `3×2` grid on `390px`).
6. **Zero-CDN Performance & WebGL Resilience:**
   - Self-host variable `.woff2` fonts (1 display + 1 body + 1 monospace strictly for telemetry/code).
   - Serve compressed `.webp` photography and **`DRACO + Meshopt`** compressed `.glb` models.
   - Register `webglcontextlost` recovery handlers, keep WebAudio (`AudioContext({ latencyHint: 'interactive' })`) strictly opt-in/mutable, and enforce `prefers-reduced-motion: reduce` in **both CSS (`10ms` cap) and JS**.
7. **Accessible Infinite Scroll Loop & Deep-Link Gate Skip:**
   - Clone the hero greeting inside the footer loop curtain with **`inert = true` + `aria-hidden="true"`** so screen readers and keyboard Tab never see duplicate headings/links.
   - Automatically skip/remove any full-screen entry gate when visitors arrive via a deep-link hash (`#section`) or returning visit; allow both `wheel` and button click once assets finish loading.
8. **Component-Specific Mobile Reflow (Never Blindly Shrink Desktop):**
   - Floating sidebars → frosted bottom cards (`var(--kaca)`, `border-radius: 24px`).
   - Vertical shader pills → single horizontal pill row above the 3D viewport.
   - Draggable free-form polaroid desk → neat `2-column` CSS grid.
   - Multi-photo strips → horizontal swipe tracks (`68–72vw`).
   - Timeline scrubber → drop alternating minor ticks (`0, 50, 100, 150, 200, 250`).

---

## 2. Seven Real-World Pitfalls Caught Across `1440 / 1366 / 390` (Avoid These!)

1. **Fixed Bottom Scrubber + Floating FAB Collisions:** Reserve explicit bottom safe padding (`padding-bottom >= scrubberH + fabH + 24px`) and lift floating chat FABs cleanly above the playhead (`bottom: scrubberH + 24px`) so buttons never touch the playhead or clip card titles/pins on `1366×768` laptops or `390px` phones.
2. **3D Foreground/Background Text Occlusion:** Never float giant 3D letters/meshes through contact/bio lines or mobile prompt copy without a clear Z-band keepout or subtle backdrop scrim (prevents occluded words and figure-ground contrast drops on `390px`).
3. **Entry Gate Copy vs Hidden Header Controls:** If a splash gate (`z-index: 60`) hides the top navbar (`z-index: 30`), never write *"mute in the top-right corner"* unless a mute toggle is actually rendered inside the gate itself.
4. **Programmatic `.focus()` Ring on Entry Reveal:** Calling `btn.focus()` the instant a preloader unlocks draws a heavy `:focus-visible` halo on mouse/touch loads; defer focus cues to keyboard interaction or style `:focus-visible` subtly.
5. **Hiding Primary Nav Links on Mobile:** Never `display: none` key destinations (such as `CV`) at `<=820px` without providing a compact mobile menu/drawer or clearly surfaced hero duplicate.
6. **Empty Placeholder Headings (`<h2></h2>`) in Initial DOM:** Populate heading text or mark inactive scroll-step containers `aria-hidden="true"` / `inert` until active so screen-reader heading trees never expose blank headings.
7. **Horizontal Carousels + `loading="lazy"` & Tight Node Gutters:** Eagerly decode adjacent horizontal-scroll images (avoids `naturalWidth === 0` off-screen slides), and keep mobile 2-column node-graph gutters `>= 28–32px` (or switch to vertical connectors) so SVG Bezier cables never collapse into tight loops.
