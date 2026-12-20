"""Offline unit tests."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from contextlib import redirect_stdout
from io import StringIO
import json
import tempfile
import unittest

import ui_audit

HEAD = '<!doctype html><meta name="viewport" content="width=device-width"><title>Sample</title>'


class UIAuditTests(unittest.TestCase):
    def test_clean_modern_html_passes_strict(self):
        html = HEAD + '<img src="/asset.png" alt="" width="400" height="300"><svg><rect width="20"/></svg>'
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "index.html"
            path.write_text(html, encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(ui_audit.main([str(path), "--strict", "--json"]), 0)
        self.assertEqual(json.loads(output.getvalue()), {"passed": True, "issues": []})

    def test_flagged_markup_and_css(self):
        findings = ui_audit.audit(
            HEAD + '<style>.wide {width: 421px} .ok {max-width: 800px}</style>'
            '<div id="repeat"></div><img id="repeat" src="http://example.org/a.png">'
            '<svg><title>Only a label</title><defs><rect width="4"/></defs></svg>'
        )
        self.assertEqual({item["code"] for item in findings}, {
            "duplicate-id", "missing-alt", "image-cls", "insecure-http", "fixed-width", "empty-svg",
        })

    def test_head_checks_and_inline_width(self):
        findings = ui_audit.audit('<div style="width: 420.5px"></div>')
        self.assertEqual({item["code"] for item in findings}, {
            "missing-doctype", "missing-viewport", "missing-title", "fixed-width",
        })
