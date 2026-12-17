# typescript-pro — worked example

## Request

An API sometimes returns null in a required field.

## Expected approach

Accept unknown at the boundary, narrow with a runtime check and return a typed success or failure. Test valid, missing and null fields under strict checking.

## Failure to catch

A type assertion cannot validate a response.
