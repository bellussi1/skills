# git-pro — worked example

## Request

Find which commit broke a deterministic parser test.

## Expected approach

Use a clean disposable worktree. Verify known good and bad revisions, then bisect with a script returning 0 for good, 1 for failure and 125 for an unbuildable revision. Reset the bisect session afterward.

## Failure to catch

Confirm the candidate and its parent before assigning cause.
