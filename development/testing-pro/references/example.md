# testing-pro — worked example

## Request

A checkout rounds discounts differently in the UI and API.

## Expected approach

Use a table of rounding boundaries in the calculation unit tests, a shared API fixture and one end-to-end checkout assertion. Specify which layer owns rounding.

## Failure to catch

Avoid duplicating the implementation inside the expected-value calculation.
