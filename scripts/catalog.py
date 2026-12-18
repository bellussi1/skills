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
}
ALLOWED_TAGS = {
    "accessibility", "ai-agents", "animation", "architecture", "automation",
    "code-review", "content-strategy", "css", "data-analysis", "database",
    "debugging", "devops", "documentation", "frontend", "git",
    "interview-prep", "job-search", "knowledge-management", "marketing",
    "optimization", "performance", "personal-branding", "planning",
    "prompt-engineering", "publishing", "quality", "research", "security",
    "testing", "translation", "video-production", "visual-design", "workflow",
    "writing",
    # Primary stack / platform tags
    "angular", "astro", "cloudflare", "docker", "epub", "github-actions",
    "latex", "nextjs", "obsidian", "ollama", "playwright", "react", "rxjs",
    "sass", "supabase", "tailwind", "typescript", "windows",
}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def read_skill(path):
    folder, name, _ = path.relative_to(ROOT).parts
    category = GROUPS[folder][1]
    text = path.read_text(encoding="utf8")
    if "\r" in text:
        raise ValueError(f"CRLF line endings in {path}")
    header, body = text.split("\n---\n", 1)
    match = re.fullmatch(
        r'---\nname: (.+)\ndescription: (".+")\nmetadata:\n  tags: "([^"]+)"', header
    )
    if not match or match[1] != name or not re.fullmatch(SLUG, name) or len(name) > 64:
        raise ValueError(f"Invalid header or directory name in {path}")
    description = json.loads(match[2])
    if not description.strip() or len(description) > 250 or not body.strip():
        raise ValueError(f"Invalid description or empty body in {path}")
    tags = match[3].split(" ")
    allowed = ALLOWED_TAGS | {tag for _, tag in GROUPS.values()}
    if (not 3 <= len(tags) <= 5 or tags[0] != category
            or tags != [category] + sorted(set(tags) - {category})
            or not all(re.fullmatch(SLUG, tag) and tag in allowed for tag in tags)):
        raise ValueError(f"Invalid tags in {path}: {tags}")
    if category == "ai-and-agents" and "ai-agents" in tags:
        raise ValueError(f"Redundant tag ai-agents in {path}")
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
    if len([line for line in body.splitlines() if line.strip()]) < 10:
        raise ValueError(f"Thin body in {path}")
    return name, description, tags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    groups = defaultdict(list)
    index = defaultdict(list)
    seen = {}
    paths = (path for folder in ROOT.iterdir() if folder.is_dir()
             and folder.name not in {".git", ".claude-plugin", "site"} for path in folder.rglob("SKILL.md"))
    for path in sorted(paths, key=lambda p: p.parent.name):
        name, description, tags = read_skill(path)
        if name in seen:
            raise ValueError(f"Duplicate skill: {name}")
        rel_dir = path.parent.relative_to(ROOT).as_posix()
        seen[name] = f"./{rel_dir}"
        link = f"[{name}]({path.relative_to(ROOT).as_posix()})"
        groups[tags[0]].append(f"- {link} — {description}")
        for tag in tags:
            index[tag].append(link)

    bundles = json.loads((ROOT / "bundles.json").read_text(encoding="utf8"))
    plugins = []
    for bundle in bundles:
        missing = [s for s in bundle["skills"] if s not in seen]
        if missing:
            raise ValueError(f"Unknown skills in bundle {bundle['id']}: {missing}")
        for s in bundle["skills"]:
            skill_dir = ROOT / seen[s][2:]
            lab = skill_dir / "references/lab.md"
            ws = skill_dir / "assets/worksheet.md"
            if not lab.is_file() or "## Acceptance checks" not in lab.read_text(encoding="utf8"):
                raise ValueError(f"Bundle skill {s} missing complete references/lab.md")
            if not ws.is_file():
                raise ValueError(f"Bundle skill {s} missing assets/worksheet.md")
        plugins.append({
            "name": bundle["id"],
            "description": bundle["summary"],
            "source": "./",
            "strict": False,
            "skills": [seen[s] for s in bundle["skills"]],
        })
    plugins.append({
        "name": "all-skills",
        "description": f"Complete catalog of {len(seen)} agent skills.",
        "source": "./",
        "strict": False,
        "skills": [seen[k] for k in sorted(seen)],
    })
    marketplace = {
        "name": "bellussi-skills",
        "owner": {"name": "Bellussi", "url": "https://github.com/bellussi1"},
        "metadata": {
            "description": "Open-source agent skills for software engineering, frontend design and AI workflows."
        },
        "plugins": plugins,
    }
    marketplace_path = ROOT / ".claude-plugin/marketplace.json"
    marketplace_path.parent.mkdir(exist_ok=True)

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
    targets = [
        (readme, "\n\n".join(sections) + "\n"),
        (ROOT / "TAGS.md", "\n".join(lines) + "\n"),
        (marketplace_path, json.dumps(marketplace, indent=2) + "\n"),
    ]
    for path, content in targets:
        if args.check:
            if path.read_text(encoding="utf8") != content:
                raise SystemExit(f"Stale {path.name}. Run python scripts/catalog.py")
        else:
            path.write_text(content, encoding="utf8", newline="\n")
    print(f"{len(seen)} skills, {len(index)} tags")


if __name__ == "__main__":
    main()
