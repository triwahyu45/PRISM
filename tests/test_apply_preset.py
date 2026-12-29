#!/usr/bin/env python3
"""Tests for PRISM standalone preset engine (scripts/apply_preset.py)."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = SKILL_ROOT / "scripts" / "apply_preset.py"


def run_cli(*args: str, script: Path = SCRIPT) -> tuple[int, dict]:
    r = subprocess.run([sys.executable, "-B", str(script), *args], capture_output=True, text=True)
    return r.returncode, json.loads(r.stdout.strip().splitlines()[-1])


class TestPrismPreset(unittest.TestCase):
    def test_list_show_and_validation(self) -> None:
        rc, d = run_cli("--list")
        self.assertEqual(rc, 0)
        self.assertTrue(any(p["id"] == "hero-card@1" for p in d["presets"]))
        with tempfile.TemporaryDirectory() as td:
            rc_bad, db = run_cli("--preset", "hero-card@1", "--set", "theme=neon", "--out", td)
            self.assertEqual(rc_bad, 2)
            self.assertIn("theme", db["err"])
            rc_unk, _ = run_cli("--preset", "hero-card@1", "--set", "ghost=1", "--out", td)
            self.assertEqual(rc_unk, 2)

    def test_knobs_and_standalone_offline_copy(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            iso = Path(td) / "prism_only"
            (iso / "scripts").mkdir(parents=True)
            shutil.copy2(SCRIPT, iso / "scripts" / "apply_preset.py")
            shutil.copytree(SKILL_ROOT / "assets" / "presets", iso / "assets" / "presets")
            out_a, out_b = Path(td) / "a", Path(td) / "b"
            rc1, _ = run_cli("--preset", "hero-card@1", "--out", str(out_a), script=iso / "scripts" / "apply_preset.py")
            rc2, _ = run_cli(
                "--preset", "hero-card@1",
                "--set", "title=Fast UI Kit",
                "--set", "accent=#10b981",
                "--set", "theme=light",
                "--out", str(out_b),
                script=iso / "scripts" / "apply_preset.py",
            )
            self.assertEqual(rc1, 0)
            self.assertEqual(rc2, 0)
            txt = (out_b / "index.html").read_text(encoding="utf-8")
            self.assertIn("Fast UI Kit", txt)
            self.assertIn("#10b981", txt)
            self.assertIn('data-theme="light"', txt)

    def test_preview_pixels_differ(self) -> None:
        try:
            import playwright  # noqa: F401
        except ImportError:
            self.skipTest("playwright not installed")
        with tempfile.TemporaryDirectory() as td:
            a, b = Path(td) / "a", Path(td) / "b"
            rc1, _ = run_cli("--preset", "hero-card@1", "--preview", "--out", str(a))
            rc2, _ = run_cli(
                "--preset", "hero-card@1",
                "--set", "title=Light Mode Hero",
                "--set", "accent=#f59e0b",
                "--set", "theme=light",
                "--preview", "--out", str(b),
            )
            self.assertEqual(rc1, 0)
            self.assertEqual(rc2, 0)
            self.assertNotEqual(
                hashlib.sha256((a / "preview.png").read_bytes()).hexdigest(),
                hashlib.sha256((b / "preview.png").read_bytes()).hexdigest(),
            )


if __name__ == "__main__":
    unittest.main()
