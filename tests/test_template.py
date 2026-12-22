"""Standard-library checks for the review renderer and its packaged copy."""

import base64
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER = Path("review-ml-paper/scripts/render_review.py")
EXAMPLE = ROOT / "examples/review.json"


class TemplateTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        self.review = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.unit = self.review["sections"][0]["units"][1]
        self.output = self.tmp / "out"

    def render(self, script=ROOT / RENDER, expect_success=True):
        source = self.tmp / "input.json"
        source.write_text(json.dumps(self.review), encoding="utf-8")
        run = subprocess.run(
            [sys.executable, script, source, self.output],
            cwd=self.tmp,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.returncode == 0, expect_success, run.stderr)
        if expect_success:
            return (self.output / "review.html").read_text(encoding="utf-8")
        return run.stderr

    def test_ledger_and_links(self):
        manuscript = 'A & B, "quotes"\n</script><img src=x onerror=alert(1)> {{ledger}}'
        self.unit["original"] = manuscript
        page = self.render()
        self.assertNotIn("<img", page)
        self.assertIn("&lt;/script&gt;", page)
        self.assertIn("{{ledger}}", page)
        self.assertIn("<table>", page)
        self.assertIn("<del>", page)
        self.assertIn("<ins>", page)
        with (self.output / "ledger.csv").open(encoding="utf-8", newline="") as f:
            ledger = list(csv.DictReader(f))
        self.assertEqual(ledger[1]["original"], manuscript)
        keys = [u["id"] for s in self.review["sections"] for u in s["units"]]
        self.assertEqual([row["id"] for row in ledger], keys)
        for key in keys:
            for prefix in ("read-", "edit-"):
                self.assertEqual(page.count(f'id="{prefix}{key}"'), 1)
                self.assertIn(f'href="#{prefix}{key}"', page)
        script = re.search(r"<script>(.*?)</script>", page, re.DOTALL)[1]
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        self.assertIn("script-src 'sha256-" + digest + "'", page)
        self.render(expect_success=False)
        self.assertEqual(
            (self.output / "review.html").read_text(encoding="utf-8"), page
        )

    def test_invalid_ledger_leaves_no_partial_copy(self):
        for change in (
            {"id": "T1"},
            {"id": "A B"},
            {"decision": "revise"},
            {"decision": "revsie"},
            {"rationale": " "},
            {"replacement": "unexpected"},
            {"table": [["X"], ["X", "Y"]]},
            {"image": "missing.png", "alt": "Example"},
            {"join": True},
        ):
            with self.subTest(change=change):
                original = self.unit.copy()
                self.unit.update(change)
                self.render(expect_success=False)
                self.assertFalse(self.output.exists())
                self.unit.clear()
                self.unit.update(original)

    def test_images(self):
        self.unit = self.review["sections"][1]["units"][0]
        self.unit.update(type="figure", image="chart.png", alt="A & B")
        image = self.tmp / "chart.png"
        image.symlink_to(EXAMPLE)
        self.assertIn("inside the review directory", self.render(expect_success=False))
        image.unlink()
        image.write_text("<svg/>", encoding="utf-8")
        self.assertIn("PNG and JPEG", self.render(expect_success=False))
        # One black pixel exercises embedding without distributing manuscript art.
        image.write_bytes(
            base64.b64decode(
                "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
            )
        )
        page = self.render()
        self.assertIn('alt="A &amp; B" src="data:image/png;base64,', page)
        self.assertNotIn(str(self.tmp), page)

    def test_archive_works_after_extraction(self):
        # Exercise package.py in isolation without touching any published ZIP.
        src = self.tmp / "source"
        shutil.copytree(ROOT / "review-ml-paper", src / "review-ml-paper")
        (src / "downloads/releases").mkdir(parents=True)
        guide = (src / "review-ml-paper/SKILL.md").read_text(encoding="utf-8")
        version = re.search(r"^# ML Paper Review · (v[\d.]+)$", guide, re.MULTILINE)[1]
        subprocess.run(
            [sys.executable, ROOT / "package.py", version],
            cwd=src,
            check=True,
            capture_output=True,
        )
        with zipfile.ZipFile(src / "downloads/review-ml-paper.zip") as archive:
            archive.extractall(self.tmp / "unpacked")
        packaged = self.render(self.tmp / "unpacked" / RENDER)
        self.output = self.tmp / "local"
        self.assertEqual(packaged, self.render())
