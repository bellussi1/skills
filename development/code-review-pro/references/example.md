# code-review-pro — worked example

## Request

A change removes a tenant filter from a shared query.

## Expected approach

Trace the caller and database policy. If isolation is lost, cite the changed line, the cross-tenant scenario and a two-tenant regression test. Mark the impact uncertain if enforcement is external.

## Failure to catch

Do not label a theoretical concern as reproduced.
