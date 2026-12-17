# test-driven-development — worked example

## Request

Free delivery begins at 50 but 50 incurs a fee.

## Expected approach

Cover 49.99, 50 and 50.01 using the project's currency representation. Observe failure at 50, correct the boundary and rerun all three.

## Failure to catch

A missing import is a setup failure, not evidence of the defect.
