# Browser Game Shell, Mobile PWA Armor & Byte-Accurate Loader

Clean-room production patterns for shipping responsive, low-end-safe **2D pixel-art or WebGL multiplayer browser games** (instant play, crisp mobile landscape/portrait handling, zero-blank loaders, and hardened game CSP).

*(Inspired by shipped indie browser arena engineering patterns; all guidance and snippets below are original and reusable.)*

---

## 1. Byte-Accurate Boot Loader (Zero Fake Spinners)

When shipping split ES module chunks, inject a tiny build-time byte-size manifest into `index.html` so the boot screen shows **real progress** (plus safe recovery for flaky mobile networks or old WebViews):

```html
<script>
  window.__GAME_PACK__ = { "/b/game.js": 265000, "/b/ui.js": 42000 };
</script>
```

- **Feature-gate legacy browsers upfront:** check `"noModule" in document.createElement("script")` and `HTMLScriptElement.supports?.("importmap")` (when unbundled); show a plain centered message instead of a blank screen.
- **One-shot self-heal retry:** on module load error while `navigator.onLine !== false`, guard with a `sessionStorage` flag so flaky mobile DNS/cache triggers **at most 1 automatic reload**, then shows an honest `"Part of the game did not arrive"` + manual Reload button.
- **CSS-missing guard:** if a required root CSS custom property (e.g. `--bg-deep`) is empty at boot, abort silent startup and show a clean reload prompt.
- **Respect `prefers-reduced-motion: reduce`** even on the animated loading canvas/sprite.

---

## 2. Mobile Browser, Keyboard & Fullscreen Edge-Case Armor

Real phones break naive fullscreen `<canvas>` layouts in subtle ways. Apply these 5 rules by default:

1. **Prevent Android soft keyboard from crushing the canvas:**
   ```html
   <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover, interactive-widget=overlays-content">
   ```
2. **Dark-theme compatibility (Chrome + Samsung Internet):**
   - Put `<meta name="color-scheme" content="dark">` in `<head>` (Samsung Internet ignores `only dark` in meta) and keep `color-scheme: only dark;` in CSS for Chrome anti-auto-inversion.
3. **Landscape PWA standalone shell (`manifest.json` + iOS meta):**
   ```json
   {
     "name": "Your Game",
     "short_name": "Game",
     "start_url": "/",
     "display": "fullscreen",
     "orientation": "landscape",
     "background_color": "#0d0812",
     "theme_color": "#0d0812"
   }
   ```
   Pair with `apple-mobile-web-app-capable="yes"`, `mobile-web-app-capable="yes"`, and `apple-mobile-web-app-status-bar-style="black-translucent"`.
4. **Fullscreen button isolation & iOS fallback:**
   - Place the mobile Fullscreen button **outside** the touch-controls overlay container so tapping it does not double-fire first-touch auto-fullscreen handlers.
   - Safari iOS lacks standard Fullscreen API for web pages — show a concise *"Add to Home Screen"* modal instead of a dead button.
5. **Ergonomic safe-area touch controls:**
   - Offset every edge button with `env(safe-area-inset-top/right/bottom/left)`.
   - Expose position/scale as CSS custom properties (`--btn-x`, `--btn-y`, `--btn-size`) so players can customize thumb placement without rebuilding CSS.

---

## 3. Crisp Pixel-Art Framing & Instant-Play Entry Card

- **Always set `image-rendering: pixelated;`** on pixel-art sprites, HUD badges, and game canvases (never let the browser blur low-res pixels).
- **Live blurred world entry:** render the real village/arena `<canvas>` dimmed/blurred behind the compact entry/login modal so the game feels alive within the first second.
- **Zero-friction guest CTA:** place **`Play as guest`** directly beneath sign-in with one honest warning line (*"Save progress before leaving"*), keeping desktop 2-column (art + mode cards left, auth/guest right) and collapsing secondary mode copy on narrow portrait phones (`<= 600px`) so **no scrolling is required**.
- **Ornate pixel UI cohesion:** pair a deep dark palette (e.g. plum-obsidian `#0d0812` + warm parchment text `#f5eee2` + gold accent corner brackets) instead of generic rounded neon glassmorphism.

---

## 4. Hardened CSP for Embeddable Browser Games (itch.io-Ready)

Hash-pin any tiny inline bootstrap scripts instead of enabling `'unsafe-inline'` for `script-src`:

```text
default-src 'self';
script-src 'self' 'sha256-<hash>';
img-src 'self' data: blob:;
media-src 'self' data: blob:;
connect-src 'self' wss://your-game.example;
worker-src 'self' blob:;
object-src 'none';
base-uri 'self';
frame-ancestors 'self' https://itch.io https://*.itch.io https://*.itch.zone;
form-action 'self';
```

Keep code split into small lazy-loaded chunks (target `< 1 MB` JS + compact compressed sprite sheets/PNGs on initial entry) so phones and weak laptops reach playable canvas fast with zero console errors.
