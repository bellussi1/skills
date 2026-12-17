# debugging-pro — worked example

## Request

A test fails only after another suite runs.

## Expected approach

Run the failing test alone and after the suspected predecessor. Reverse the order and isolate clock, global state and fixture reuse one at a time. Capture a failing order before fixing cleanup.

## Failure to catch

A passing retry alone does not identify the cause.
