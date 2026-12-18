# Test-driven development lab

## Scenario

A discount function `applyDiscount(total)` is supposed to apply 10% off when `total >= 100`, but currently uses `total > 100`.

## Task

Follow strict Red-Green-Refactor without editing production code before seeing the test fail.

## Acceptance checks

- [ ] Writes a focused boundary test for `applyDiscount(100) === 90` first and runs it to confirm failure.
- [ ] Changes only `>` to `>=` to make the test pass.
- [ ] Re-runs adjacent tests and reports both the initial failure and final green output.
