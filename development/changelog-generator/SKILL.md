---
name: changelog-generator
description: "Turn git commit history and pull requests into clear, user-facing release notes grouped by impact, breaking changes and upgrade steps."
metadata:
  tags: "development automation documentation git"
---

# Changelog generator

Users care about what changed for them, not internal commit hygiene. Translate commit logs into impact-oriented release notes.

## Gather verified changes

1. Inspect the exact commit range (`git log <prev>..<next>`) and merged PRs. Never invent changes not present in the diff.
2. Filter out noise: formatting-only commits, CI tweaks, lockfile bumps without user impact and reverted commits.
3. Flag breaking changes first—removed flags, renamed endpoints, changed defaults or required migrations.

## Group and write

Organize entries by user impact:
- **Breaking changes** (with exact before/after migration steps)
- **Features** (what new capability is unlocked)
- **Fixes** (what broken behavior is now resolved)
- **Performance & security** (with measured numbers when available)

Write each item in plain, active language ("Fix crash when..." rather than "Fixed a bug in `ParserImpl`"). Link PRs or issues only when verified in the repo.

## Practice case

> A feature was added and reverted before the release, but a crash fix remains.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
