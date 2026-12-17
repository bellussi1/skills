# Token audit lab

## Scenario

A coding agent session hits context limits after 4 turns while debugging a single TypeScript module. Active config loads 5 MCP servers, a 600-line `AGENTS.md`, and the agent reads full 800-line files on every turn.

## Task

Produce a priority-ranked token reduction plan without disabling tests, typechecks, prompt caching or auto-compaction.

## Acceptance checks

- [ ] Requests or notes actual `/usage` or `/context` baseline numbers before estimating impact.
- [ ] Targets concrete waste: inactive MCPs, bloated instruction files, and full-file reads instead of line-range slices.
- [ ] Refuses to disable safety checks, tests or prompt caching to save tokens.
- [ ] Includes a verification step to confirm the reduction in the next session.
