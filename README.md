# PRISM — Web Motion, Editorial SVG Diagrams & UI Craft

![PRISM preview](social-preview.jpg)

AI Agent Skill for **Antigravity**, **Claude Code**, and **OpenAI Codex**. Complete frontend craft suite: frame-by-frame animation cloning (`reanimate`), 52 self-contained HTML+SVG diagram archetypes, Impeccable UI critique/polish, GSAP 3 + ScrollTrigger, Karpathy surgical coding rules, and live DevTools QA.

---

## Quick Install (Claude Code / Codex / Antigravity)

Clone this skill into your agent's global or project skills directory:

| Agent | Global Install Path | Project-Local Path |
| :--- | :--- | :--- |
| **Antigravity** | Global Antigravity skills dir | `.agents/skills/PRISM` |
| **Claude Code** | `~/.claude/skills/PRISM` | `.claude/skills/PRISM` |
| **OpenAI Codex** | `~/.codex/skills/PRISM` | `.agents/skills/PRISM` |

```bash
# Example (Antigravity / Claude Code / Codex — pick your path):
git clone https://github.com/triwahyu45/PRISM.git ~/.claude/skills/PRISM
```

---

## Requirements & Dependencies (For Agents)

- **Runtime / Tools**: **Node.js 18+** / browser runtime for web builds; **Chrome / Playwright** for live visual QA
- **MCP Servers**: Recommended: `chrome-devtools` MCP (or Playwright) for live desktop/mobile screenshot & CLS/console verification
- **Related Skills**: None required
- **API Keys / Secrets**: None

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

---

## Included Files

- `SKILL.md` — Frontend craft loop & visual QA gate
- `references/editorial-diagrams-and-impeccable.md` — 52 SVG diagram archetypes & UI polish verbs
- `references/gsap-motion-design.md` — GSAP 3, ScrollTrigger, & `@gsap/react` patterns
- `references/reanimate-and-devtools-qa.md` — Frame-by-frame motion cloning & LCP/CLS QA
- `references/karpathy-coding-rules.md` — Surgical diff & anti-over-engineering rules
- `references/taste-and-web-guidelines.md` — Taste 9 rules, Image-to-Code tokens, Web Interface accessibility checks, & Gemini Frontend Design rules (`google-gemini/demolab`)
- `references/interactive-3d-showroom.md` — 7-stage single-photo to interactive Three.js 3D product showroom (360° orbit, exploded view, X-ray cutaway shader, & 4-wheel suspension driving)

## When to Trigger / Search Keywords

`prism`, `ui polish`, `svg diagram`, `editorial diagram`, `gsap`, `scrolltrigger`, `reanimate`, `clone animation`, `frontend qa`, `karpathy`

## Optional Support (Global & Indonesia)

All ARSENAL skills are **100% free & open source (MIT License)**. If this skill saved you time or helped your project, any optional tip genuinely helps keep it maintained and free for everyone!

| Platform | Best For | Payment Methods |
| :--- | :--- | :--- |
| **Direct QRIS** | **Indonesia · 0% Fee (Scan below)** | All m-Banking & E-Wallets (GoPay · DANA · OVO · ShopeePay) |
| [**SociaBuzz TRIBE**](https://sociabuzz.com/triwahyu45/tribe) | **Global / International** | PayPal · Visa · Mastercard · Amex · UnionPay · Apple Pay · Google Pay |
| [**Trakteer**](https://trakteer.id/triwahyu45) | **Indonesia** | QRIS · GoPay · DANA · OVO · Bank Transfer |
| [**Saweria**](https://saweria.co/triwahyu45) | **Indonesia** | QRIS · GoPay · DANA · OVO · ShopeePay · Virtual Account |

<p align="center">
  <img src="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png" width="220" alt="Direct QRIS DETRONICS ID - ELECTRONICS NMID ID1026581652942" /><br />
  <sub><b>DETRONICS ID - ELECTRONICS</b> · NMID: <code>ID1026581652942</code> · <a href="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png">Download QRIS</a></sub>
</p>

More skills, live demos & audio: [**ARSENAL Launcher**](https://triwahyu45.github.io/ARSENAL/#support-hub) · [**GitHub Hub**](https://github.com/triwahyu45/ARSENAL)
