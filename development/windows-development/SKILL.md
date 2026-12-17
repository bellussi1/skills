---
name: windows-development
description: "Use when asked to reproduce a development workflow on Windows or adapt commands across Windows shells."
metadata:
  tags: "development automation powershell windows"
---

# Windows Development

## Establish the scope

Identify the actual shell, runtime, package manager and repository line-ending policy. Use Get-Command to check executable resolution and Get-Location to confirm the root.

## Work through the task

Use native argument arrays and literal paths for spaces and brackets. Inspect the exit code immediately after each native command. Avoid machine-wide changes for a project-local issue.

## Verify and deliver

Test in a temporary path containing spaces, run one intentional failure and verify that it propagates. Document shell-specific steps and rollback.

## Practice case

> A build succeeds in a plain folder but fails under a path with brackets.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
