# Agentic Browser 3D Apps: WebMCP, `index.md` Discovery & Auto-Camera

Clean-room architecture patterns for building **self-hosted, AI-controllable, studio-grade 3D web apps** (interactive instruments, simulators, explainers, and MIDI/CAD visualizers) with zero external CDN dependencies and local 4K video export.

*(Inspired by modern local-first WebGL + WebMCP apps such as OpenPiano; all patterns below are original and reusable. Pairs with `SONIC` for realistic multi-velocity instrument audio.)*

---

## 1. AI-Discoverable Web App Metadata (`index.md` + `llms.txt`)

Make web apps readable by both humans and AI agents with zero scraping friction:

```html
<meta name="is-agentic-site-type" content="app" />
<link rel="alternate" type="text/markdown" href="/index.md" title="App Overview (Markdown)" />
<link rel="sitemap" type="application/xml" href="/sitemap.xml" />
```

Serve a concise `/index.md` (with YAML frontmatter: `title`, `description`, `canonical`, `site_type`, `updated`) and `/llms.txt` listing the app's real URLs, capabilities, local-only privacy guarantees, and structured tool schemas.

---

## 2. Zero-CDN Local-First CSP + Local MCP WebSocket Bridge

Keep third-party trackers and external CDNs out while permitting **opt-in local agent control** (`ws://127.0.0.1:*` / `ws://localhost:*`):

```text
default-src 'self';
script-src 'self';
style-src 'self' 'unsafe-inline';
img-src 'self' data: blob:;
font-src 'self';
media-src 'self' blob:;
worker-src 'self' blob:;
connect-src 'self' ws://127.0.0.1:* ws://localhost:*;
object-src 'none';
base-uri 'self';
frame-ancestors 'none';
```

- **Expose small, typed WebMCP / MCP tools** for live control (e.g., `play_notes`, `play_chord`, `play_music`, `find_pieces`, `configure_player`) instead of asking agents to click fragile UI coordinates.
- **Keep user files 100% local:** parse dropped `.mid` / `.glb` / `.csv` files strictly in browser memory with zero upload endpoints.

---

## 3. Worker-Offloaded Planning & Phrase-Driven Auto-Camera Director

1. **Audio-clock sync:** drive every 3D moving part (keys, hammers, pistons, hands, cursors) directly from the **audio playback clock** (`AudioContext.currentTime`), never raw accumulated `dt` frame deltas.
2. **Offload heavy planning to a Web Worker:** run dynamic-programming fingering, inverse kinematics (IK), or path planning off the main thread so WebGL stays silky-smooth.
3. **Auto-camera director:** switch between calibrated studio angles (wide establishing, macro treble/detail, side profile, overhead, POV) automatically using **musical/scene phrasing, active spatial range, and rests/pauses** — never jarring random cuts mid-phrase.
4. **Mobile portrait framing:** on narrow phones (`<= 600px`), lock the wide 3D stage neatly into the upper-middle band with clean dark breathing room above/below and large circular touch transport controls beneath.

---

## 4. Local-Only WebCodecs Video Export & High-Realism Audio Pairing

- **In-browser export:** render deterministic frames at `24/30/60 fps` (`720p`/`1080p`/`4K`) via **WebCodecs** (`H.264/AAC` MP4 or `VP9/Opus` WebM) with optional accumulated shutter motion blur — zero backend GPU cost.
- **Audio craft note:** for concert-grade browser piano playback, load multi-velocity-layer lossless recordings (e.g. CC-licensed Salamander variants / FLAC samples) with per-key tuning, release resonance, and mechanical pedal/key noise; see `SONIC` for SF2/FluidSynth offline rendering alternatives.
