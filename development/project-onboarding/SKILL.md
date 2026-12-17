---
name: project-onboarding
description: "Use when asked to map an unfamiliar codebase before the first change or prepare a contributor's first-run guide."
metadata:
  tags: "development architecture documentation onboarding"
---

# Project Onboarding

## Establish the scope

Read repository instructions, supported runtimes, manifests, lockfiles and example configuration. Identify generated areas and existing edits.

## Work through the task

Trace one feature from entry point to storage or external service and back to its test. Identify local substitutes for external dependencies. Inspect install scripts and migration targets before execution.

## Verify and deliver

Record verified startup and test commands, their working directories, expected output and blockers. End with a safe first task and relevant paths.

## Practice case

> A monorepo has two lockfiles and the root test command skips the app.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
