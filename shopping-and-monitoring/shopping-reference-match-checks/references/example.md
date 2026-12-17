# shopping-reference-match-checks — worked example

## Request

Find the same jacket in medium for under 60. The listing shows 49.

## Expected approach

Select medium and verify its actual price, color, material and stock. If only small is 49 and medium is 65, reject it.

## Failure to catch

A product-level price is not variant evidence.
