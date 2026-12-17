---
name: github-ci-troubleshooting
description: "Use when asked to diagnose a failed GitHub Actions run and reproduce the failing job locally where possible."
metadata:
  tags: "development ci-cd debugging github-actions"
---

# GitHub CI Troubleshooting

## Establish the scope

Match the run to the commit, event, matrix row and workflow revision. Read the first actionable failure and distinguish skipped dependents from independent failures.

## Work through the task

Compare runner OS, shell, runtime, lockfile, cache keys and permissions with a passing run. Reproduce the smallest failing command in a disposable environment with synthetic inputs.

## Verify and deliver

Return the failed step, sanitized evidence, minimal fix and verification command. Keep remote reruns subject to authorization and distinguish local success from remote confirmation.

## Practice case

> A build works on Windows but Linux cannot resolve a component import.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
