import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


class FeaturedSkills(unittest.TestCase):
    def test_featured_resources(self):
        readme = (ROOT / "README.md").read_text(encoding="utf8")
        section = readme.split("## Featured skills\n")[1].split("\n## ")[0]
        labs = re.findall(r"\]\(([^)]+/references/lab.md)\)", section)
        self.assertEqual(len(set(labs)), 10)
        for relative in labs:
            with self.subTest(path=relative):
                lab = ROOT / relative
                folder = lab.parent.parent
                self.assertIn("## Acceptance checks", lab.read_text(encoding="utf8"))
                self.assertIn("(references/lab.md)", (folder / "SKILL.md").read_text(encoding="utf8"))
                self.assertTrue((folder / "assets/worksheet.md").is_file())

    def test_readme_links(self):
        text = (ROOT / "README.md").read_text(encoding="utf8")
        anchors = {title.lower().replace(" ", "-") for title in re.findall(r"^## (.+)$", text, re.M)}
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target.startswith("#"):
                self.assertIn(target[1:], anchors)
            elif not target.startswith("https://"):
                self.assertTrue((ROOT / target).exists(), target)
        for name in ("banner", "mark"):
            ElementTree.parse(ROOT / "brand" / f"{name}.svg")
