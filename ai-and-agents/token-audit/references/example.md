# Token audit example

## Request

Audit a coding agent session that runs out of context after three turns on a small TypeScript fix.

## Expected approach

1. Ask for the current `/context` or `/usage` breakdown if unavailable.
2. Check enabled MCP servers, instruction file sizes (`AGENTS.md` / `CLAUDE.md`), and whether full-file reads or broad test logs are flooding the context.
3. Recommend concrete, ranked fixes: disable unused MCPs for this repo, trim repeated rules from instruction files, and use targeted line ranges or `--compact` test output.
4. State how to verify the reduction in the next session without claiming an unmeasured percentage.

## Failure to catch

Claiming "this will cut token usage by 60%" without baseline numbers, or recommending disabling tests and typechecks to save context.
