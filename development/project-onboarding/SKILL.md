---
name: project-onboarding
description: "Map an unfamiliar repository's architecture, runtime dependencies, test commands and local setup without modifying files."
metadata:
  tags: "development architecture workflow"
---

# Project onboarding

Build an accurate mental model of a codebase before proposing edits. Read-only inspection beats guessing.

## Inspect in order

1. **Top-level contracts:** read `README.md`, `AGENTS.md` / `CLAUDE.md`, `package.json` / `pyproject.toml` / `Cargo.toml` and CI workflows (`.github/workflows/`).
2. **Entry points and boundaries:** locate the main application entry, routing, data layer and external service clients.
3. **Verification baseline:** identify the exact lint, typecheck, test and build commands—and run them if authorized to confirm the baseline is green.

## Report what matters

Return a concise map containing:
- **Purpose and stack** (runtime, framework, package manager, deployment target).
- **Key directories** and where state/business logic lives.
- **How to run and verify** locally, noting any missing environment variables or services.
- **Open risks or staleness** (e.g., docs that contradict current CI or config).

## Practice case

> A monorepo has two lockfiles and the root test command skips the app.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
