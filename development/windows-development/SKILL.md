---
name: windows-development
description: "Diagnose Windows development and CI failures involving PowerShell, native processes, paths, executable resolution and exit codes."
metadata:
  tags: "development automation powershell windows"
---

# Windows development

Identify the running shell, its version, the project root and the executable actually selected. Distinguish a PowerShell script, a command shim and a native program. Keep the repository's package manager and lockfile policy.

## Locate the failure boundary

| Symptom | Inspect first | Smallest comparison |
| --- | --- | --- |
| Works interactively but fails in CI | Shell profile, working directory, executable resolution | Repeat with the same shell and a clean profile |
| Fails under a path with spaces | Argument boundaries and quoting | Pass the path as one argument |
| Brackets cause missing files | Wildcard expansion | Use LiteralPath on supporting cmdlets |
| Command fails but build passes | Exit code overwritten by a later command | Save the native exit code immediately |
| Linux cannot resolve a file | Import spelling and Git index casing | Compare tracked paths with imports |

Run Get-Command with the executable name and -All before changing PATH. Keep arguments as an array and use the call operator. Avoid concatenating data into executable shell strings. Use try/finally around location changes. For PowerShell cmdlets use terminating errors when recovery depends on failure. For native programs check [LASTEXITCODE](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables) separately.

## Deliver

Report shell edition, executable type, sanitized command, expected and actual exit status, and any filesystem effects. Prefer a project-local correction. Avoid changing machine-wide policy or exporting the complete environment.

## Practice case

> A build succeeds in a plain folder but fails under a path with brackets.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
