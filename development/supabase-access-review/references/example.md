# supabase-access-review — worked example

## Request

An owner can update a title. Can they also transfer it into another tenant?

## Expected approach

Seed two tenants locally. Test a permitted title change and a denied tenant change using the same identity. Verify both returned data and the stored tenant ID.

## Failure to catch

A privileged setup client would invalidate the isolation test.
