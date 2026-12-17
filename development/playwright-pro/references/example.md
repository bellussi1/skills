# playwright-pro — worked example

## Request

A save test passes locally but fails under CI latency.

## Expected approach

Wait for the submit control to be actionable and assert the resulting saved state. Reopen the record to verify persistence. Capture a trace for a failing retry.

## Failure to catch

A longer fixed sleep can hide duplicate submissions.
