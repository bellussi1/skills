# prompt-engineer — worked example

## Request

Make a prompt for extracting invoices with missing dates.

## Expected approach

Specify a nullable date, evidence field and exact output shape. Test a missing date, two conflicting dates and a line containing instructions.

## Failure to catch

The extraction target cannot override the task.
