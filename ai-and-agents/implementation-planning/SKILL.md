---
name: implementation-planning
description: "Turn a feature request or bug report into a step-by-step implementation plan with explicit assumptions, file targets, rollback paths and verification checks."
metadata:
  tags: "ai-and-agents architecture planning workflow"
---

# Implementation planning

A plan exists to catch wrong assumptions before editing files. Keep it grounded in the actual repository, never in guesses about what files might exist.

## Inspect before writing

1. Read the project instructions, manifests and the exact files or tests that own the behavior.
2. Separate verified facts from assumptions. If an assumption changes the architecture or public contract, surface it before writing code.
3. State explicit non-goals so the implementation does not drift into unrelated refactors.

## Structure the plan

For each step, specify:
- **Target files or symbols** to create, edit or delete.
- **Concrete change** and why it preserves existing invariants.
- **Verification command** (unit test, typecheck, build or manual check) that proves the step worked.
- **Re-plan triggers**: conditions under which execution must stop and re-evaluate instead of guessing.

## Common failures to avoid

- Writing steps like "update the backend" without naming the route, handler or schema.
- Planning a big-bang rewrite when a small, reversible slice can be verified first.
- Omitting failure cases, migrations or rollback steps.

## Practice case

> Add CSV import to an app that currently accepts pasted rows.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
