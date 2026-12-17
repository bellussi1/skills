# Debugging lab

## Scenario

`test_invoice_total` passes when run alone, passes on retry, but fails whenever `test_timezone_override` runs before it in the same process.

## Task

Isolate the root cause systematically and propose a minimal fix without masking the failure with retries.

## Acceptance checks

- [ ] Reproduces the failure deterministically by running the two tests in order.
- [ ] Isolates shared mutable state (environment variable, global clock, singleton or fixture) one variable at a time.
- [ ] Fixes state teardown in the polluting test rather than adding sleep or retry logic.
- [ ] Re-runs both the isolated pair and the full suite to confirm green order-independence.
