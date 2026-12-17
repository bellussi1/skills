---
name: git-worktrees
description: "Use git worktrees to isolate parallel branches, reviews or experiments without polluting the main working tree."
metadata:
  tags: "development git workflow"
---

# Git worktrees

Use `git worktree` when you need to work on two branches simultaneously (for example, reviewing a PR or running a long build while keeping your current feature branch untouched).

## Create and isolate

1. Check `git status` and `git worktree list` first so you know what is already checked out.
2. Create the worktree outside the main repo directory (or in a dedicated `.worktrees/` folder ignored by git) on a new or existing branch:
   ```sh
   git worktree add ../repo-hotfix -b hotfix/auth origin/main
   ```
3. Remember that gitignored files (`.env`, `node_modules`, build caches) are not copied automatically—link or install dependencies inside the new worktree before running tests.

## Avoid common traps

- **Same branch twice:** Git forbids checking out the same branch in two worktrees simultaneously.
- **Dirty cleanup:** Never delete a worktree directory manually with `rm -rf` without running `git worktree remove <path>` (or `git worktree prune` afterward).
- **Orphaned state:** Always verify `git worktree list` after finishing and remove temporary worktrees once merged.

## Practice case

> Review a release while a feature branch has uncommitted changes.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
