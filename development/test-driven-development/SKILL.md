---
name: test-driven-development
description: "Implement a behavior change or bug fix through a focused failing test, minimal production edit and clean refactor."
metadata:
  tags: "development testing workflow"
---

# Test-driven development

Write the test first so you prove the test can actually fail for the right reason before touching production code.

## Red: write a failing test

1. Pick one observable behavior or bug reproduction in domain terms.
2. Find the nearest existing test boundary. Avoid mocking the behavior you are trying to verify.
3. Run the test and **confirm it fails** for the expected reason (not a syntax error or missing import).

## Green: minimal fix

1. Write the smallest production change that makes the failing test pass.
2. Re-run the focused test and confirm it passes.

## Refactor: clean while green

1. Remove duplication, clarify naming or extract helpers without changing behavior.
2. Re-run the focused test and adjacent suite to confirm nothing regressed.
3. Report the initial failure, the minimal change, and the final test output.

## Practice case

> Free delivery begins at 50 but 50 incurs a fee.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
