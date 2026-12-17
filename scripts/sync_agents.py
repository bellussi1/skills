"""Sync selected skills or bundles from this repo into local AI agent directories."""
import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()

TARGETS = {
    "agents": HOME / ".agents/skills",
    "antigravity": HOME / ".gemini/config/skills",
    "claude": HOME / ".claude/skills",
    "codex": HOME / ".codex/skills",
    "copilot": HOME / ".copilot/skills",
    "cursor": HOME / ".cursor/skills",
    "opencode": HOME / ".config/opencode/skills",
}


def discover_skills():
    skills = {}
    for path in ROOT.glob("*/*/SKILL.md"):
        if path.parts[-3] not in {".git", ".claude-plugin", "site"}:
            skills[path.parent.name] = path.parent
    return skills


def link_dir(src: Path, dst: Path, mode: str, dry_run: bool, force: bool) -> str:
    if dst.exists() or dst.is_symlink():
        if not force:
            return "skipped (exists)"
        if not dry_run:
            if dst.is_symlink() or (os.name == "nt" and dst.is_dir()):
                try:
                    dst.unlink()
                except OSError:
                    shutil.rmtree(dst)
            else:
                shutil.rmtree(dst)
    if dry_run:
        return f"would {mode}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if mode == "copy":
        shutil.copytree(src, dst)
        return "copied"
    try:
        os.symlink(src, dst, target_is_directory=True)
        return "symlinked"
    except OSError:
        if os.name == "nt":
            res = subprocess.run(
                ["cmd", "/c", "mklink", "/J", str(dst), str(src)],
                capture_output=True, text=True, check=False,
            )
            if res.returncode == 0:
                return "junctioned"
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", action="append", default=[], help="Bundle ID from bundles.json")
    parser.add_argument("--skill", action="append", default=[], help="Individual skill slug")
    parser.add_argument("--all", action="store_true", help="Sync all skills in the catalog")
    parser.add_argument("--target", action="append", choices=sorted(TARGETS), default=[],
                        help="Target agent directory (repeatable, default: agents)")
    parser.add_argument("--mode", choices=["symlink", "copy"], default="symlink")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true", help="Replace existing target entries")
    args = parser.parse_args()

    all_skills = discover_skills()
    bundles = {b["id"]: b["skills"] for b in json.loads((ROOT / "bundles.json").read_text(encoding="utf8"))}
    selected = set(all_skills) if args.all else set(args.skill)
    for b in args.bundle:
        if b not in bundles:
            raise SystemExit(f"Unknown bundle: {b}. Available: {', '.join(sorted(bundles))}")
        selected.update(bundles[b])

    if not selected:
        raise SystemExit("Select at least one --bundle, --skill, or --all.")
    unknown = sorted(s for s in selected if s not in all_skills)
    if unknown:
        raise SystemExit(f"Unknown skills: {', '.join(unknown)}")

    targets = args.target or ["agents"]
    for t in targets:
        base = TARGETS[t]
        print(f"[{t}] -> {base}")
        for name in sorted(selected):
            status = link_dir(all_skills[name], base / name, args.mode, args.dry_run, args.force)
            print(f"  {name}: {status}")


if __name__ == "__main__":
    main()
