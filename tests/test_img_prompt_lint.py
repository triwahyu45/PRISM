"""Offline unit tests for PRISM img_prompt_lint.py."""
from __future__ import annotations

from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "img_prompt_lint.py"
spec = importlib.util.spec_from_file_location("img_prompt_lint", SCRIPT)
assert spec and spec.loader
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ImgPromptLintTests(unittest.TestCase):
    def test_clean_optical_prompt_passes_strict(self) -> None:
        prompt = (
            "A 16:9 photograph of a compact brushed aluminum robotics module resting on a matte slate workbench, "
            "shot with a 50mm lens at table height from a slight three-quarter angle (f/2.8). "
            "Soft overcast window light enters from the left, casting a deep neutral shadow to the right. "
            "Fine CNC toolpath marks catch the rim, with subtle grain on the matte PETG bracket. "
            "Keep the left third empty for clean layout space."
        )
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = mod.main(["--text", prompt, "--strict", "--json"])
        self.assertEqual(code, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual(data["verdict"], "PASS")
        self.assertEqual(data["score"], 100)
        self.assertTrue(all(data["checks"].values()))

    def test_slop_buzzwords_fail(self) -> None:
        prompt = "A hyperrealistic 8k masterpiece robot trending on artstation, unreal engine, ultra detailed, epic lighting"
        res = mod.lint_prompt(prompt)
        self.assertEqual(res["verdict"], "FAIL")
        self.assertIn("8k", res["slop_hits"])
        self.assertIn("masterpiece", res["slop_hits"])
        self.assertIn("hyperrealistic", res["slop_hits"])

    def test_pink_elephant_in_positive_warned_but_allowed_in_avoid(self) -> None:
        bad = "A 50mm portrait of a ceramic mug on oak wood by a window with soft daylight on the left, no text, no watermark, without people."
        res_bad = mod.lint_prompt(bad)
        self.assertTrue(len(res_bad["pink_elephants"]) >= 2)

        good = (
            "A 50mm portrait photograph of a matte ceramic mug on warm oak wood by a window with soft daylight, "
            "occupying the right two-thirds with clean empty background space.\n"
            "Avoid: text, watermarks, extra props."
        )
        res_good = mod.lint_prompt(good)
        self.assertEqual(res_good["pink_elephants"], [])
        self.assertEqual(res_good["verdict"], "PASS")

    def test_missing_anchors_lower_score(self) -> None:
        res = mod.lint_prompt("A cat sitting nicely somewhere nice today.")
        self.assertEqual(res["verdict"], "FAIL")
        self.assertFalse(res["checks"]["camera"])
        self.assertFalse(res["checks"]["light"])


if __name__ == "__main__":
    unittest.main()
