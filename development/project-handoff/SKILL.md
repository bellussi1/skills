---
name: project-handoff
description: "Resume work in an unfamiliar repository or prepare a concise handoff between sessions or agents."
metadata:
  tags: "development ai-agents documentation git"
---

# Project handoff

1. Locate the repository root and read applicable instructions, the README and any existing handoff. Identify the current branch, revision and uncommitted changes. Keep the user's edits intact.
2. Compare previous claims with the working tree, manifests, tests and recent commits. If a note calls a feature complete but only an interface exists, record the missing implementation and cite the relevant path.
3. Trace the requested behavior from entry point to observable output. Choose the smallest check that distinguishes the current behavior from the desired one. Inspect scripts before running them.
4. Update the established handoff when requested or required by the repository. Otherwise return it in chat. Preserve unresolved decisions and remove stale claims only when evidence supersedes them.

## Return

- Goal and current state, with relative paths and a revision if available.
- Changes made and work already present on arrival.
- Checks run, results and untested assumptions.
- Next action, expected observation and any decision that blocks it.

Omit credentials, local absolute paths, personal details and raw logs. Never mark a planned change as shipped.
