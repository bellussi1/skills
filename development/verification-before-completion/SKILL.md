---
name: verification-before-completion
description: "Verify that a requested change is genuinely complete, tested and ready to report or merge before claiming success."
metadata:
  tags: "development code-review quality testing"
---

# Verification before completion

Never claim a task is complete, fixed or passing based on memory or partial checks. Evidence comes before assertions.

## Check every claim

1. Convert each acceptance criterion into an observable check, including at least one failure or edge case.
2. Identify the closest verification command for each claim (unit test, integration test, typecheck, lint, build or live inspection).
3. Run the checks against the **final** working tree—never rely on a run from before your last edit.

## Inspect the output

- Check exit codes, skipped/xfailed tests, relaxed assertions and stale build artifacts.
- If a check was scoped (e.g., a single test file or mocked dependency), state that exact scope instead of claiming a full pass.
- Return a claim-to-evidence table with `passed`, `failed`, `blocked` or `untested` status for every requirement.

## Practice case

> A build succeeds but the mobile navigation was changed.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
