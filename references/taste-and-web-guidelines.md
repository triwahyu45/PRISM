# Anti-Slop Taste Rules, Image-to-Code & Web Interface Guidelines

> Sub-module for `PRISM` uniting Taste Skill 2.5.1's 9 House Rules, Image-to-Code token extraction, and Vercel Web Interface accessibility/UX checks.

---

## 1. The 9 Anti-Slop House Rules (Non-Negotiable)

1. **No captions under images/renders**: Put credits on one clean footer line if required.
2. **Zero empty grounds**: Every visual slot renders real photography, real UI, or crisp vector art across `1440`, `1024`, `768`, and `390`.
3. **One section per screen**: Hero owns screen 1 at `1440x900` with no next heading peeking in; keep sections 1–2 screens tall.
4. **Equal left/right edges**: Align all content strictly to shared `.wrap` / grid tracks.
5. **Restrained hover micro-animations**: Linked cards lift `2px`, photos zoom `1.02–1.03`, crisp hero entrance — no cheesy 3D card tilt, auto-carousels, or timed tabs.
6. **Real visuals over fake icons**: Use real photography or authentic product UI; crisp vector icons (`lucide` / clean SVG) without blurry gradients.
7. **Tech effects for tech brands only**: Classify business kind (`software`, `gaming`, `tech`, `product`, `service`, `place`). Dark glassmorphism, shaders, and WebGL belong strictly to `software`/`gaming`/`tech`; physical places/services get real photography + flat clean grounds.
8. **Clean contact hygiene**: Use sanitized `.example` domains and non-sensitive placeholders for mock forms/footers.
9. **Break repetitive template defaults**: Avoid endless centered dark heroes or alternating text/image zigzags unless the layout genuinely calls for it.

---

## 2. Image-to-Code Token Extraction (Mockup -> Production Code)

- **Measure First, Code Second**: Inspect reference screenshots via `read_file` to extract layout zones, max-width, column count, spacing rhythm, hex palette (`bg`, `surface`, `ink`, `muted`, single `accent`), and type pairing/weights before writing markup.
- **No Cards-Inside-Cards-Inside-Cards**: Flatten nested rounded containers, fake telemetry pills, and decorative status dots.
- **Never Embed Whole Mockups**: Implement real interactive semantic HTML/React/Tailwind matching the extracted tokens (never drop a full UI screenshot as a static `<img>`).

---

## 3. Web Interface Guidelines & Playwright Live Check

Before shipping any web UI:
- **Accessibility & Interaction**: Semantic landmarks (`header`, `main`, `nav`, `footer`), visible `:focus-visible` rings, full keyboard navigation, `>= 4.5:1` body text contrast, `>= 44x44px` mobile tap targets, and `prefers-reduced-motion` support.
- **PowerShell/Windows Verification**: Serve locally and verify live rendered views across desktop (`1440x900`) and mobile (`375x812` / `390x844`) via Playwright CLI or Chrome DevTools MCP with zero console/network errors.

---

## 4. Gemini Frontend Design Discipline (`google-gemini/demolab`, Apache-2.0)

High-signal layout, color, and typography guardrails tailored for Gemini 4 Neon web builds:

1. **Escape Beige & Dark-Purple Reflexes**: Unless explicitly requested, never auto-default to warm beige + terracotta or dark slate + purple neon glow; derive palette and contrast from the subject's real materials and audience.
2. **Strict 3-Size Body Scale & Max 2 Font Families**:
   - Load at most **2 font families**; use `font-variant-numeric: tabular-nums` on the body font for prices, counters, and timers instead of adding a 3rd monospace font (except code/terminal tools).
   - Lock **at most 3 font sizes** across page body (`--text-heading`, `--text-body`, `--text-sm`), differentiating subheadings/buttons via weight and color. Hero `<h1>` and navbar wordmark are exempt, but **never place `< 13px` (`0.8125rem`) text above the fold**.
   - Keep body paragraphs and lists at one consistent scale (`<= 65ch`), tighten display tracking (`-0.02em` to `-0.05em`), and prefer **sentence case** UI labels over tracked-out `ALL CAPS` micro-labels.
3. **Skip Hero Banners When Immediacy Wins**: Dashboards, analytics consoles, docs, blogs, directories, utilities, and resumes open **directly into live content or workspace**—never push real controls below a `100vh` marketing banner.
4. **Abandon the `50/50` Split Hero Template**: When a hero is earned (brands, products, portfolios, launches), do not trap `<h1>` in a half-width left column with 3–4 stat boxes. Let oversized display type (`clamp(3.5rem, 7.5vw, 8rem)`, `<= 25` words supporting copy) or full-bleed imagery command the full viewport width.
5. **Compact Single-Line Nav & `y = 0` Bleed**: Keep desktop nav on one compact line with a visually stronger brand wordmark; bleed hero media to `y = 0` behind a borderless header and add clean surface separation only on scroll.
