---
name: git-worktrees
description: "Use when asked to isolate independent local changes or compare branches without disrupting current edits."
metadata:
  tags: "development git version-control worktrees"
---

# Git Worktrees

## Establish the scope

Read git status --short --branch and git worktree list --porcelain. Confirm the starting revision, branch ownership and an unused destination outside tracked files.

## Work through the task

Use git worktree add -b NEW_BRANCH NEW_PATH BASE_REF with reviewed values. Verify the new HEAD and keep build output, environment files and ports separate.

## Verify and deliver

Record path, branch, base and tests. Before authorized cleanup inspect tracked and untracked files. Use git worktree remove only on a clean, confirmed target.

## Practice case

> Review a release while a feature branch has uncommitted changes.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
