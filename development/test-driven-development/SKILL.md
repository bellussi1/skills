---
name: test-driven-development
description: "Use when asked to implement a behavior change through a focused failing test, minimal fix and refactor."
metadata:
  tags: "development regression-testing test-driven-development testing"
---

# Test Driven Development

## Establish the scope

Choose one observable behavior and state the example in domain terms. Find the nearest existing test boundary and avoid mocking the behavior under test.

## Work through the task

Run the test before editing production code. Require failure for the intended reason. Apply the smallest correction, rerun the focused test and remove duplication while green.

## Verify and deliver

Run adjacent tests and report the initial failure, final result and constraints left outside scope.

## Practice case

> Free delivery begins at 50 but 50 incurs a fee.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
