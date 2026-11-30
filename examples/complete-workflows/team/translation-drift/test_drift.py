"""Replay the learner's steps in fresh temporary directories."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class TranslationReview(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name) / "work"
        self.call(0, "init")

    def call(self, rc, *args):
        result = subprocess.run([sys.executable, str(ROOT / "drift.py"), "--work",
                                 str(self.work), *args], capture_output=True,
                                encoding="utf-8")
        self.assertEqual(result.returncode, rc, result.stdout + result.stderr)
        return result.stdout

    def change(self, name, old, new):
        page = self.work / (name + ".md")
        before = page.read_text(encoding="utf-8")
        self.assertIn(old, before)
        page.write_text(before.replace(old, new), encoding="utf-8")

    def test_two_independent_defects_and_reviews(self):
        red = self.call(1, "check")
        self.assertIn("en: EDIT_TARGET", red)
        self.assertIn("ja: DOWNLOAD", red)
        self.assertEqual(red.count("REVIEW "), 2)
        marked = self.call(0, "mark-stale")
        self.assertEqual(marked.count(" stale "), 2)
        self.call(1, "review", "en", "--date", "2026-11-30")
        self.change("en", "starter/cart.js", "work/cart.js")
        self.assertIn("en: REVIEW stale@", self.call(1, "check"))
        self.call(0, "review", "en", "--date", "2026-11-30")
        half = self.call(1, "check")
        self.assertIn("en: OK", half)
        self.assertIn("ja: DOWNLOAD", half)
        self.change("ja", "/ja/downloads/", "/downloads/")
        self.call(0, "review", "ja", "--date", "2026-11-30")
        self.assertEqual(self.call(0, "check"), "en: OK\nja: OK\n")
        for loc in ("en", "ja"):
            self.assertEqual((self.work / (loc + ".md")).read_text(encoding="utf-8"),
                             (ROOT / f"reference/{loc}.md.txt").read_text(encoding="utf-8"))
        self.change("zh", "修改购物车", "修改购物车（再版）")
        self.assertEqual(self.call(1, "check").count("REVIEW "), 2)

    def test_no_overwrite(self):
        self.call(2, "init")

    def test_missing_download_blocks_review(self):
        (self.work / "public/downloads/cart-check-v2.txt").unlink()
        self.call(2, "review", "en", "--date", "2026-11-30")


if __name__ == "__main__":
    unittest.main()
