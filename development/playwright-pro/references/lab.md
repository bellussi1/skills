# Playwright lab

## Scenario

An end-to-end checkout test clicks "Submit order", waits with `page.waitForTimeout(2000)`, and asserts the confirmation banner is visible. It passes locally and flakes 30% of the time in CI.

## Task

Rewrite the test using deterministic locators and web-first assertions, and capture failure artifacts for CI triage.

## Acceptance checks

- [ ] Removes `waitForTimeout(2000)` and replaces it with web-first assertions (`expect(locator).toBeVisible()`) or response/URL waits.
- [ ] Uses accessible role/label locators (`getByRole`, `getByLabel`) instead of brittle CSS/XPath selectors.
- [ ] Enables trace/screenshot on first retry (`trace: 'on-first-retry'`) for CI debugging.
- [ ] Verifies stability by running the test repeatedly (`--repeat-each=5`).
