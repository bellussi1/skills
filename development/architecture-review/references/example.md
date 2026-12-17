# architecture-review — worked example

## Request

A checkout imports a reporting module solely to format money.

## Expected approach

Trace currency and rounding rules. Extract a pure formatter only if both features share semantics. Keep reporting-specific rounding behind its boundary.

## Failure to catch

A similar function name alone does not justify shared ownership.
