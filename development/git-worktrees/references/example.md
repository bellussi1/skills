# git-worktrees — worked example

## Request

Review a release while a feature branch has uncommitted changes.

## Expected approach

Use git worktree add --detach NEW_PATH RELEASE_REF for a read-only review and compare the original working tree afterward.

## Failure to catch

Never force removal when untracked review notes remain.
