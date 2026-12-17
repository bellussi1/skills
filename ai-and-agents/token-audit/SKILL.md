---
name: token-audit
description: "Audit coding agent session context, MCPs, instruction files and tool usage to reduce token waste without sacrificing code quality."
metadata:
  tags: "ai-and-agents debugging optimization workflow"
---

# Token audit

Reduce unnecessary token consumption in coding agent sessions while preserving correctness, verification and code quality.

## Audit the session

1. Ask the operator for current usage or context metrics (for example `/usage` or `/context` output) if they are not already visible.
2. Inspect only the repository's essential instruction files (`AGENTS.md`, `CLAUDE.md`), enabled MCP servers, plugins and the active task. Do not dump full files just to measure them.
3. Identify concrete sources of waste:
   - Inactive or redundant MCP servers loaded into every turn
   - Oversized instruction files repeating rules or full directory trees
   - Duplicate or overlapping skills
   - Verbose tool output (unfiltered logs, full-file reads instead of targeted slices)
   - Excessive subagent fanout or oversized models used for mechanical lookups

## Guardrails

- Never claim a percentage saving without an actual before-and-after measurement.
- Never disable safety checks, tests, prompt caching or auto-compaction solely to save tokens.

## Deliver the plan

Return a compact, priority-ranked list of changes with the expected source of waste removed and how to verify the impact in the next session.

## Practice case

> Audit a coding agent session that runs out of context after three turns on a small TypeScript fix.

For a worked example and a failure to check, see [the review notes](references/example.md).

Run the [guided exercise](references/lab.md) and use the [worksheet](assets/worksheet.md) to verify the workflow.
