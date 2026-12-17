"""Validate the collection's restricted YAML layout and rebuild both indexes."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "design": ("Design", "design"),
    "ai-and-agents": ("AI and Agents", "ai-and-agents"),
    "development": ("Development", "development"),
    "content-and-video": ("Content and Video", "content-and-video"),
    "seo-and-marketing": ("SEO and Marketing", "seo-marketing"),
    "career": ("Career", "career"),
    "productivity-and-knowledge": ("Productivity and Knowledge", "productivity"),
    "shopping-and-monitoring": ("Shopping and Monitoring", "shopping-monitoring"),
}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def read_skill(path):
    folder, name, _ = path.relative_to(ROOT).parts
    category = GROUPS[folder][1]
    text = path.read_text(encoding="utf8")
    header, body = text.split("\n---\n", 1)
    match = re.fullmatch(
        r'---\nname: (.+)\ndescription: (".+")\nmetadata:\n  tags: "([^"]+)"', header
    )
    if not match or match[1] != name or not re.fullmatch(SLUG, name) or len(name) > 64:
        raise ValueError(f"Invalid header or directory name in {path}")
    description = json.loads(match[2])
    if not description.strip() or len(description) > 1024 or not body.strip():
        raise ValueError(f"Invalid description or empty body in {path}")
    tags = match[3].split(" ")
    if (not 3 <= len(tags) <= 6 or tags[0] != category
            or tags != [category] + sorted(set(tags) - {category})
            or not all(re.fullmatch(SLUG, tag) for tag in tags)):
        raise ValueError(f"Invalid tags in {path}: {tags}")
    example = path.parent / "references/example.md"
    if "(references/example.md)" not in body or not example.is_file():
        raise ValueError(f"Missing linked example in {path}")
    notes = example.read_text(encoding="utf8")
    if not all(section in notes for section in ("## Request", "## Expected approach", "## Failure to catch")):
        raise ValueError(f"Incomplete example in {path}")
    if (path.parent / "CREDITS.txt").exists() and not (path.parent / "LICENSE").is_file():
        raise ValueError(f"Missing upstream license in {path}")
    for url in re.findall(r"\]\(((?:references|assets|scripts)/[^)]+)\)", body):
        target = (path.parent / url).resolve()
        if not target.is_relative_to(path.parent.resolve()) or not target.is_file():
            raise ValueError(f"Invalid resource {url} in {path}")
    return name, description, tags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    groups = defaultdict(list)
    index = defaultdict(list)
    seen = set()
    paths = (path for folder in ROOT.iterdir() if folder.is_dir()
             and folder.name not in {".git", "site"} for path in folder.rglob("SKILL.md"))
    for path in sorted(paths, key=lambda p: p.parent.name):
        name, description, tags = read_skill(path)
        if name in seen:
            raise ValueError(f"Duplicate skill: {name}")
        seen.add(name)
        link = f"[{name}]({path.relative_to(ROOT).as_posix()})"
        groups[tags[0]].append(f"- {link} — {description}")
        for tag in tags:
            index[tag].append(link)

    readme = ROOT / "README.md"
    intro, rest = readme.read_text(encoding="utf8").split("\n## Index\n")
    _, license_text = rest.split("\n## License\n")
    intro = re.sub(r"\*\*\d+ skills across \d+ categories\.\*\*",
                   f"**{len(seen)} skills across {len(GROUPS)} categories.**", intro)
    sections = [intro.rstrip(), "## Index", "Expand a category to browse its skills."]
    for title, tag in GROUPS.values():
        rows = groups[tag]
        if not rows:
            raise ValueError(f"Empty category: {tag}")
        sections.extend([f"<details>\n<summary><strong>{title}</strong> · {len(rows)}</summary>",
                         "\n".join(rows), "</details>"])
    sections.append("## License\n" + license_text.rstrip())
    lines = ["# Tag index", "", "Generated from [skill metadata](README.md#tag-standard).", ""]
    for tag, links in sorted(index.items()):
        lines.append(f"- **{tag}** ({len(links)}): " + ", ".join(links))
    for path, content in [(readme, "\n\n".join(sections)), (ROOT / "TAGS.md", "\n".join(lines))]:
        if args.check:
            if path.read_text(encoding="utf8") != content + "\n":
                raise SystemExit(f"Stale {path.name}. Run python scripts/catalog.py")
        else:
            path.write_text(content + "\n", encoding="utf8")
    print(f"{len(seen)} skills, {len(index)} tags")


if __name__ == "__main__":
    main()
