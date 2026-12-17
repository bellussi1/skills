---
name: architecture-review
description: "Use when asked to evaluate module boundaries and dependencies before a refactor or architecture decision."
metadata:
  tags: "development architecture code-review maintainability"
---

# Architecture Review

## Establish the scope

Choose a representative change and trace its callers, data ownership and side effects. Distinguish actual runtime imports from type-only references.

## Work through the task

Map dependencies and identify where one decision forces unrelated changes. Compare a local seam, a larger extraction and leaving the boundary intact against the same change scenario.

## Verify and deliver

Return a diagram or edge list, file evidence, trade-offs, the smallest reversible step and a check protecting behavior.

## Practice case

> A checkout imports a reporting module solely to format money.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
