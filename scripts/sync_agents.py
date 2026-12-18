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


def discover_skills(root: Path = ROOT):
    skills = {}
    for path in root.glob("*/*/SKILL.md"):
        if path.parts[-3] not in {".git", ".claude-plugin", "site"}:
            skills[path.parent.name] = path.parent
    return skills


def entry_status(src: Path, dst: Path) -> str:
    if dst.is_symlink():
        target = dst.resolve() if dst.exists() else None
        if target is None:
            return "broken-link"
        return "linked" if target == src.resolve() else "linked-other"
    if dst.exists():
        return "present"
    return "missing"


def link_dir(src: Path, dst: Path, mode: str, dry_run: bool, force: bool) -> str:
    if dst.exists() or dst.is_symlink():
        if not force:
            return "skipped (exists)"
        if not dry_run:
            if dst.is_symlink():
                dst.unlink()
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


def prune_target(base: Path, root: Path = ROOT, dry_run: bool = False) -> list[str]:
    removed = []
    if not base.is_dir():
        return removed
    for entry in base.iterdir():
        if entry.is_symlink() and not entry.exists():
            try:
                raw_target = Path(os.readlink(entry))
            except OSError:
                continue
            if root in raw_target.parents or raw_target == root:
                if not dry_run:
                    entry.unlink()
                removed.append(entry.name)
    return removed


def sync_target(base: Path, selected: dict[str, Path], mode: str, dry_run: bool, force: bool) -> dict[str, str]:
    results = {}
    for name in sorted(selected):
        results[name] = link_dir(selected[name], base / name, mode, dry_run, force)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", action="append", default=[], help="Bundle ID from bundles.json")
    parser.add_argument("--skill", action="append", default=[], help="Individual skill slug")
    parser.add_argument("--all", action="store_true", help="Sync all skills in the catalog")
    parser.add_argument("--target", action="append", choices=sorted(TARGETS), default=[],
                        help="Target agent directory (repeatable, default: agents)")
    parser.add_argument("--mode", choices=["symlink", "copy"], default="symlink")
    parser.add_argument("--status", action="store_true", help="Show sync status without modifying files")
    parser.add_argument("--prune", action="store_true", help="Remove broken symlinks pointing into this repo")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true", help="Replace existing target entries")
    args = parser.parse_args()

    all_skills = discover_skills()
    bundles = {b["id"]: b["skills"] for b in json.loads((ROOT / "bundles.json").read_text(encoding="utf8"))}
    selected_names = set(all_skills) if args.all else set(args.skill)
    for b in args.bundle:
        if b not in bundles:
            raise SystemExit(f"Unknown bundle: {b}. Available: {', '.join(sorted(bundles))}")
        selected_names.update(bundles[b])

    targets = args.target or ["agents"]
    if args.prune:
        for t in targets:
            pruned = prune_target(TARGETS[t], ROOT, args.dry_run)
            print(f"[{t}] pruned {len(pruned)} broken link(s)" + (f": {', '.join(pruned)}" if pruned else ""))
        if not selected_names:
            return

    if not selected_names:
        raise SystemExit("Select at least one --bundle, --skill, --all, or --prune.")
    unknown = sorted(s for s in selected_names if s not in all_skills)
    if unknown:
        raise SystemExit(f"Unknown skills: {', '.join(unknown)}")

    selected = {name: all_skills[name] for name in selected_names}
    for t in targets:
        base = TARGETS[t]
        print(f"[{t}] -> {base}")
        if args.status:
            for name in sorted(selected):
                print(f"  {name}: {entry_status(selected[name], base / name)}")
        else:
            for name, status in sync_target(base, selected, args.mode, args.dry_run, args.force).items():
                print(f"  {name}: {status}")


if __name__ == "__main__":
    main()
