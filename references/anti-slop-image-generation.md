# Anti-Slop Image Generation & Consistency Sheets

Practical, model-agnostic prompting craft for generating **grounded, non-slop images** (product photos, editorial heroes, technical illustrations, character turnarounds, location plates, and video keyframes) — without plastic HDR skin, buzzword stuffing, or drifting identities.

---

## 1. The 7-Slot Optical Prompt Formula
Write prompts like a **cinematographer & prop stylist**, never like a tag cloud:

| Slot | What to Specify | Weak (Slop) | Strong (Grounded) |
| :--- | :--- | :--- | :--- |
| **1. Subject & Scale** | Exact object/person, real dimensions, age, clothing/parts | `a cool robot` | `a compact desktop 4-wheel swerve robot, 28 cm wide, anodized slate aluminum chassis` |
| **2. Action / State** | Natural physical pose, weight, or contact point | `standing epicly` | `resting on a brushed steel bench with the front-left module angled 35 degrees` |
| **3. Camera & Optics** | Height, angle, focal length (mm), aperture/DOF | `cinematic shot` | `50mm lens at table height, slight three-quarter angle, shallow depth of field (f/2.8)` |
| **4. Light Source & Shadow** | Named direction, softness, color temp, where shadows fall | `dramatic lighting` | `soft overcast window key from camera left, cool fill, deep neutral shadow under the wheel skirts` |
| **5. Two Real Surface Details** | Micro-imperfections, weave, machining marks, dust, grain | `ultra detailed` | `fine CNC toolpath rings on the bearing cap and faint matte PETG layer lines on the bracket` |
| **6. Framing & Empty Space** | Subject placement, safe margin, negative space for UI/type | `centered wallpaper` | `occupies the right two-thirds, leaving clean matte charcoal space on the left for typography` |
| **7. Palette & Exposure** | 2–3 restrained hues, natural contrast, filmic grain | `8k vibrant neon` | `muted graphite, raw aluminum, and one safety-orange cable clip; slightly underexposed with subtle shadow grain` |

---

## 2. Hard Anti-Slop Rules
- **Ban empty quality buzzwords:** drop `8k`, `4k`, `hyperrealistic`, `photorealistic`, `masterpiece`, `best quality`, `award-winning`, `trending on artstation`, `unreal engine 5`, `octane render`, `ultra detailed`, `insane detail`. They push models toward waxy plastic contrast and over-sharpened HDR halos.
- **No pink-elephant negatives inside the positive prompt:** avoid writing `"no crowd"`, `"no text"`, or `"without outlines"` in the main paragraph — models often paint the noun you just named. Describe positively instead (`quiet empty alley`, `clean unlabelled surface`, `smooth sculpted 3D PBR shading`). Place short hard exclusions strictly at the tail (`Avoid:` / `Negative:`).
- **One lighting story only:** never mix `"golden sunset"` with `"neon cyberpunk blue rim"` and `"bright studio softbox"` unless a specific practical fixture motivates it.
- **Restrain color:** 1 dominant neutral + 1 secondary tone + 1 accent (`<= 10%` frame area).
- **Keep real text minimal:** quote short exact words only on models built for typography (Nano Banana / Ideogram / FLUX); otherwise generate a **clean plate** and overlay crisp vector text in `PRISM` / `STUDIO` / Figma.

---

## 3. Consistency Turnaround & Location Sheets
Each reference image should answer **one** question:
- **Character / Creature / Product Triptych (`2.39:1` or `16:9`):**
  - Left `28%`: full front view at slight angle, neutral pose, grounded feet/base.
  - Center `28%`: exact side or rear profile at identical scale and lens height.
  - Right `44%`: sharp macro close-up of the key identifying detail (eyes/helmet/logo/joint).
  - Lock 2 asymmetrical marks explicitly (`left shoulder orange stripe`, `right cuff cloth wrap`) and state which side they appear on in front vs rear views.
- **Empty Location Plate:** generate the place **without** the hero subject first so framing, light direction, and horizon stay reusable across shots.
- **Separate Look from Blockout:** when working with 3D previs (`DIRECTOR` / `cpp-motion-guide`), keep rough greybox spheres **out** of the image prompt so the model renders living/organic geometry rather than painting textures onto a primitive.

---

## 4. Model-Agnostic Backend Routing
- **Free / Cloud Trial:** `FLUX.1-dev` / `FLUX.1-schnell` / `FLUX.2-klein` (e.g., via `build.nvidia.com` serverless NIM).
- **Best Prompt Adherence & Text:** Google **Nano Banana / Gemini Image** or **Ideogram**.
- **Consistent Keyframe Chains:** **Dreamina / Seedream** (`dreamina-canvas-cli`) or Nano Banana multi-ref.
- **Local Offline (`$0`):** ComfyUI / SDXL / FLUX quantized on >= 8–12 GB VRAM.

---

## 5. Automated Pre-Generation Lint (`scripts/img_prompt_lint.py`)
```bash
python -B scripts/img_prompt_lint.py --text "50mm table-height photo of..." --strict --json
python -B scripts/img_prompt_lint.py prompt.txt --strict
```
Flags AI-slop buzzwords, pink-elephant negatives inside positive prose, missing lens/lighting/material anchors, and excessive unpunctuated tag soup before you burn generation credits.
