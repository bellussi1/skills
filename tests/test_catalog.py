import json
import runpy
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
catalog = runpy.run_path(str(ROOT / "scripts/catalog.py"))
sync_agents = runpy.run_path(str(ROOT / "scripts/sync_agents.py"))
csv_skill = ROOT / "productivity-and-knowledge/spreadsheet-analysis"
profile = runpy.run_path(str(csv_skill / "scripts/profile_csv.py"))["profile"]
check = runpy.run_path(str(ROOT / "development/epub-pro/scripts/check_spine.py"))["check"]


class Checks(unittest.TestCase):
    def test_csv(self):
        report = profile(csv_skill / "assets/sample.csv", "order_id")
        self.assertEqual(report, dict(records=4, malformed_records=[5],
                                      blanks={"total": 1}, repeated_keys=1))

    def test_missing_column(self):
        with self.assertRaisesRegex(ValueError, "Key column"):
            profile(csv_skill / "assets/sample.csv", "missing")

    def test_epub(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.epub"
            with zipfile.ZipFile(path, "w") as book:
                book.writestr("META-INF/container.xml",
                              '<container><rootfile full-path="O/book.opf"/></container>')
                book.writestr("O/book.opf", '<package xmlns="http://www.idpf.org/2007/opf">'
                              '<manifest><item id="a" href="chapter%201.xhtml"/></manifest>'
                              '<spine><itemref idref="a"/></spine></package>')
            with self.assertRaisesRegex(ValueError, "Missing spine"):
                check(path)
            with zipfile.ZipFile(path, "a") as book:
                book.writestr("O/chapter 1.xhtml", "<html/>")
            self.assertEqual(check(path), 1)

    def test_discovery_inputs(self):
        for path in ROOT.glob("*/*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                name, _, tags = catalog["read_skill"](path)
                self.assertEqual(name, path.parent.name)
                self.assertEqual(len(tags), len(set(tags)))
                example = (path.parent / "references/example.md").read_text(encoding="utf8")
                request = example.split("## Request")[1].split("## Expected approach")[0].strip()
                self.assertTrue(request)
                self.assertIn(request, path.read_text(encoding="utf8"))

    def test_invalid_submission(self):
        with tempfile.TemporaryDirectory() as folder:
            module = runpy.run_path(str(ROOT / "scripts/catalog.py"))
            read = module["read_skill"]
            read.__globals__["ROOT"] = Path(folder)
            path = Path(folder) / "development/example-task/SKILL.md"
            path.parent.mkdir(parents=True)
            text = (ROOT / "template/SKILL.md.example").read_text(encoding="utf8")
            path.write_text(text.replace("quality testing", "quality quality"), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "Invalid tags"):
                read(path)
            path.write_text(text, encoding="utf8")
            with self.assertRaisesRegex(ValueError, "Missing linked example"):
                read(path)

    def test_bundles_and_marketplace(self):
        bundles = json.loads((ROOT / "bundles.json").read_text(encoding="utf8"))
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf8"))
        self.assertGreaterEqual(len(bundles), 4)
        self.assertEqual(marketplace["name"], "bellussi-skills")
        for plugin in marketplace["plugins"]:
            for rel in plugin["skills"]:
                self.assertTrue((ROOT / rel / "SKILL.md").is_file(), rel)

    def test_sync_agents_copy_and_status(self):
        skills = sync_agents["discover_skills"](ROOT)
        sample = {"token-audit": skills["token-audit"]}
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder)
            first = sync_agents["sync_target"](target, sample, "copy", False, False)
            self.assertEqual(first["token-audit"], "copied")
            self.assertTrue((target / "token-audit/SKILL.md").is_file())
            self.assertEqual(sync_agents["entry_status"](sample["token-audit"], target / "token-audit"), "present")
            second = sync_agents["sync_target"](target, sample, "copy", False, False)
            self.assertEqual(second["token-audit"], "skipped (exists)")
