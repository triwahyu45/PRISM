#!/usr/bin/env python3
"""img_prompt_lint.py — Deterministic anti-slop image prompt linter.

Checks optical grounding (camera/lens, light/shadow, material detail, framing),
flags empty AI-slop buzzwords, and catches pink-elephant negatives in positive
prose before spending generation credits. Python 3.10+ stdlib only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SLOP_TERMS = [
    "8k",
    "4k",
    "hyperrealistic",
    "photorealistic",
    "ultra realistic",
    "ultrarealistic",
    "ultra detailed",
    "ultra-detailed",
    "insane detail",
    "masterpiece",
    "best quality",
    "high quality",
    "award-winning",
    "award winning",
    "trending on artstation",
    "artstation",
    "unreal engine",
    "octane render",
    "cgi masterpiece",
    "breathtaking",
    "stunning",
    "jaw-dropping",
    "epic lighting",
    "volumetric god rays",
]

CAMERA_RX = re.compile(
    r"\b(?:\d{2,3}\s?mm|f/\d(?:\.\d)?|wide[- ]angle|macro|close[- ]up|medium shot|three[- ]quarter|"
    r"eye[- ]level|low[- ]angle|high[- ]angle|overhead|top[- ]down|isometric|depth of field|dof|lens|framing)\b",
    re.I,
)
LIGHT_RX = re.compile(
    r"\b(?:light|lighting|lit|sunlight|daylight|overcast|window|softbox|key light|rim light|fill|"
    r"backlit|shadow|shadows|dusk|dawn|lamp|fluorescent|tungsten|exposure|underexposed|overexposed)\b",
    re.I,
)
MATERIAL_RX = re.compile(
    r"\b(?:matte|glossy|satin|brushed|anodized|aluminum|steel|brass|copper|wood|oak|walnut|concrete|"
    r"ceramic|glass|fabric|linen|cotton|weave|leather|rubber|petg|pla|grain|dust|scratches|wear|"
    r"chipped|paint|porcelain|stone|brick|plaster|skin pores|paper|ink|watercolor|fur|velvet)\b",
    re.I,
)
FRAME_RX = re.compile(
    r"\b(?:left|right|center|centre|foreground|background|third|thirds|margin|empty|negative space|"
    r"cropped|aspect|16:9|9:16|1:1|4:5|2\.39:1|triptych|full[- ]body|profile|portrait|landscape)\b",
    re.I,
)
NEG_SPLIT_RX = re.compile(r"(?im)^(?:negative(?:\s+prompt)?|avoid|exclusions?)\s*:")
PINK_ELEPHANT_RX = re.compile(
    r"\b(?:no\s+(?:text|words|watermark|crowd|people|outlines?|blur|noise|extra\s+fingers|logo)|"
    r"without\s+(?:people|crowd|text|outlines?|blur|watermark)|not\s+blurry)\b",
    re.I,
)


def lint_prompt(text: str) -> dict[str, Any]:
    raw = text.strip()
    if not raw:
        return {
            "score": 0,
            "verdict": "FAIL",
            "errors": ["empty-prompt"],
            "warnings": [],
            "slop_hits": [],
            "pink_elephants": [],
            "checks": {"camera": False, "light": False, "material": False, "framing": False},
        }

    parts = NEG_SPLIT_RX.split(raw, maxsplit=1)
    positive = parts[0]
    low_pos = positive.lower()

    slop_hits: list[str] = []
    for term in SLOP_TERMS:
        if re.search(rf"(?<!\w){re.escape(term)}(?!\w)", low_pos):
            slop_hits.append(term)

    pink_elephants = sorted({m.group(0).lower() for m in PINK_ELEPHANT_RX.finditer(positive)})

    checks = {
        "camera": bool(CAMERA_RX.search(positive)),
        "light": bool(LIGHT_RX.search(positive)),
        "material": bool(MATERIAL_RX.search(positive)),
        "framing": bool(FRAME_RX.search(positive)),
    }

    errors: list[str] = []
    warnings: list[str] = []
    score = 100

    if slop_hits:
        ded = min(50, 12 * len(slop_hits))
        score -= ded
        errors.append(f"slop-buzzwords ({len(slop_hits)}): {', '.join(slop_hits[:8])}")

    if pink_elephants:
        score -= min(25, 10 * len(pink_elephants))
        warnings.append(f"pink-elephant-negative-in-positive: {', '.join(pink_elephants[:5])}")

    missing = [k for k, ok in checks.items() if not ok]
    if missing:
        score -= 10 * len(missing)
        warnings.append(f"missing-optical-anchors: {', '.join(missing)}")

    words = re.findall(r"\S+", positive)
    if len(words) < 12:
        score -= 15
        warnings.append(f"prompt-too-short ({len(words)} words; aim for 25-120)")
    elif len(words) > 350:
        score -= 10
        warnings.append(f"prompt-very-long ({len(words)} words; risk of attention drift)")

    commas = positive.count(",")
    if len(words) > 0 and commas >= 8 and commas / max(1, len(positive.split("."))) > 7:
        score -= 10
        warnings.append("tag-soup-risk (prefer full natural sentences over comma-separated tags)")

    score = max(0, score)
    if errors or score < 55:
        verdict = "FAIL"
    elif warnings or score < 80:
        verdict = "REVIEW"
    else:
        verdict = "PASS"

    return {
        "score": score,
        "verdict": verdict,
        "word_count": len(words),
        "errors": errors,
        "warnings": warnings,
        "slop_hits": slop_hits,
        "pink_elephants": pink_elephants,
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit an image generation prompt for AI-slop and optical grounding.")
    ap.add_argument("path", nargs="?", default="", help="Optional path to prompt text/markdown file.")
    ap.add_argument("--text", default="", help="Inline prompt string to audit.")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on FAIL or any warning.")
    ap.add_argument("--json", action="store_true", help="Emit JSON report.")
    args = ap.parse_args(argv)

    if args.text:
        content = args.text
    elif args.path:
        p = Path(args.path)
        if not p.is_file():
            print(f"ERROR: file not found: {p}", file=sys.stderr)
            return 1
        content = p.read_text(encoding="utf-8-sig")
    else:
        ap.error("Provide a prompt file path or --text.")
        return 1

    res = lint_prompt(content)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Image Prompt Lint: {res['verdict']} ({res['score']}/100, {res.get('word_count', 0)} words)")
        print(f"  Anchors: " + ", ".join(f"{k}={'OK' if v else 'MISS'}" for k, v in res["checks"].items()))
        for e in res["errors"]:
            print(f"  [ERROR] {e}")
        for w in res["warnings"]:
            print(f"  [WARN]  {w}")

    if res["verdict"] == "FAIL":
        return 1
    if args.strict and res["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
