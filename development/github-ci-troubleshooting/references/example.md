# github-ci-troubleshooting — worked example

## Request

A build works on Windows but Linux cannot resolve a component import.

## Expected approach

Compare the import spelling to tracked casing. Correct the path and verify on a case-sensitive filesystem or mark the Linux check pending.

## Failure to catch

Do not weaken repository permissions to fix a path error.
