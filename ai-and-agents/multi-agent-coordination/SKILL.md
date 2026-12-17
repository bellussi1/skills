---
name: multi-agent-coordination
description: "Plan explicitly authorized parallel work, assign non-overlapping responsibilities and verify the integrated result."
metadata:
  tags: "ai-and-agents ai-agents collaboration planning"
---

# Multi-agent coordination

Confirm authorization before delegating. For a purely sequential task or a change concentrated in one file, use a single owner. Where delegation is unavailable, follow the same dependency order locally.

## Partition by contract

1. Draw the dependency graph. Settle shared types and invariants before implementation begins. Assign one owner to each writable path, including snapshots, lockfiles and generated indexes.
2. Prepare a brief for each participant with the goal, read-only inputs, editable paths, forbidden operations, fixture and expected evidence. Share only the minimum relevant context.
3. Start independent branches of the graph together. Reconcile contradictory assumptions at a checkpoint before dependent work proceeds. A worker blocked on the interface should return a failing example rather than redefine the interface.
4. Integrate in dependency order. Review the combined diff, rerun boundary tests and check for edits outside the agreed paths. Keep publication and other external side effects under one explicitly authorized owner.

## Recover from conflicts

When workers implement incompatible assumptions, freeze the shared interface and construct one counterexample. Choose the behavior supported by the requirement. Update the shared contract once, then retest every affected consumer. Preserve useful partial work from failed tasks.

Return changes by owner, combined verification, unresolved mismatches and the next decision. Label worker-reported evidence separately from checks repeated by the integrator.

## Practice case

> Build a parser and a preview component in parallel.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
