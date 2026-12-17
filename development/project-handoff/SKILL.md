---
name: project-handoff
description: "Prepare or verify a repository handoff by reconciling status notes with current code, local edits, test results and release evidence."
metadata:
  tags: "development ai-agents documentation git"
---

# Project handoff

Identify the intended reader, next task and scope. Check repository instructions, current branch, revision, working-tree status and the existing handoff. Read only the files needed to establish the current state. Preserve unrelated edits.

## Resolve conflicting evidence

| Claim | Check | Safe conclusion |
| --- | --- | --- |
| Implemented | Trace a reachable path from entry point to behavior | Distinguish code present from a feature wired into the app |
| Tested | Match command, result and revision | Earlier passes apply only to the covered revision |
| Released | Look for an authorized release or deployment record | A merged commit alone leaves production unknown |
| Blocked | Recheck the prerequisite without side effects | State the precise missing input and independent work still possible |

Separate inherited edits from work completed in the current session. If a file is dirty and its changes affect the result, describe the relevant diff alongside the revision. Avoid assigning authorship from timestamps.

## Make resumption cheap

Write one concrete next step with its working directory, prerequisites, expected observation and fallback. Include relative paths, the latest meaningful failure and open decisions. Remove machine-specific paths and personal details. If the next agent lacks a tool, provide a portable check or identify what cannot be reproduced.

Update the established status file only when authorized or required by the repository. Otherwise return the handoff in chat. Ask whether a reader starting from this text can distinguish what is done, what is only planned and what they must verify next.

## Practice case

> A note says a migration shipped, but the branch contains only a draft.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
