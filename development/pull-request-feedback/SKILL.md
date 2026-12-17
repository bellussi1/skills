---
name: pull-request-feedback
description: "Triage pull request review comments, verify each claim against the actual code and apply minimal, tested fixes."
metadata:
  tags: "development code-review git workflow"
---

# Pull request feedback

Treat every review comment as a hypothesis to verify against the codebase, not an order to blindly edit.

## Triage comments

1. Group comments by severity: correctness/security blockers, behavioral edge cases, and style/naming nits.
2. For each comment, read the surrounding code and tests to verify whether the reviewer's concern holds.
3. If a reviewer's suggestion introduces a bug or contradicts project conventions, explain why with concrete evidence instead of applying it silently.

## Fix and verify

- Apply the smallest fix that resolves the root issue without unrelated refactors.
- Add or update a focused test for any behavioral or edge-case fix.
- Re-run the relevant test suite, linter and typecheck after the final edit.
- Summarize each comment with its resolution (fixed, won't fix with reason, or needs clarification) and the exact checks run.

## Practice case

> Two reviewers disagree about whether a field is optional.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
