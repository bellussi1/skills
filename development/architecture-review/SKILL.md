---
name: architecture-review
description: "Review system or module architecture for coupling, state ownership, failure boundaries, data flow and operational trade-offs."
metadata:
  tags: "development architecture code-review"
---

# Architecture review

Evaluate how a system behaves under change, failure and scale—not just whether the diagram looks clean.

## Map the boundaries

1. **Entry points and data flow:** trace a request from ingress through validation, business logic, persistence and external calls.
2. **State ownership:** identify which component owns each piece of mutable state and whether duplicate sources of truth can drift.
3. **Failure boundaries:** check what happens when a downstream dependency times out, returns partial data or is retried.

## Evaluate trade-offs

- **Coupling:** flag shared mutable globals, circular imports and leaky abstractions where callers depend on internal storage details.
- **Consistency vs. availability:** verify whether operations need transactions, idempotency keys or eventual consistency.
- **Operational cost:** check observability (logs, metrics, traces), deployment blast radius and rollback safety.

## Deliver actionable findings

Rank findings by risk (data loss/security, correctness, maintainability). For each finding, cite the exact module or boundary, the failure scenario and the smallest structural fix.

## Practice case

> A checkout imports a reporting module solely to format money.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
