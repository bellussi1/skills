# implementation-planning — worked example

## Request

Add CSV import to an app that currently accepts pasted rows.

## Expected approach

Reuse the existing row validator. Plan parsing fixtures first, then a preview with rejected-row counts, then an explicit save and rollback test.

## Failure to catch

Avoid changing persistence before the preview can be verified.
