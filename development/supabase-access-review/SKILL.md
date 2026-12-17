---
name: supabase-access-review
description: "Review Supabase application boundaries, grants and row-level security. Design regression tests for membership and tenant isolation."
metadata:
  tags: "development database postgresql security supabase"
---

# Supabase architecture and access review

Map one user action from client identity through the API, database object and policy to the stored row. Record the intended actor, tenant, operation and fields before reading policy code. Use a synthetic local dataset for behavior checks.

## Trace effective access

1. Inspect exposed schemas and object grants, application queries and RLS enablement. Identify privileged paths separately. A successful administrative query cannot establish what a client may access.
2. List every applicable policy, its role and operation. Consider how permissive and restrictive policies combine. Review membership checks and the visibility of referenced tables.
3. For reads and deletes, inspect the predicate selecting existing rows. For inserts, inspect the proposed row. For updates, check both the old row and the resulting row, plus the visibility required by the query.
4. Trace views and functions that change execution identity. Record their owners, execution grants, search path assumptions and the minimum required privileges. Check the [Supabase RLS guide](https://supabase.com/docs/guides/database/postgres/row-level-security) before relying on environment-specific behavior.

## Design regression coverage

Use separate ordinary client sessions for each actor. Create fixtures with a privileged setup connection only in a disposable database. Pair every permitted operation with a denied control. Re-read stored state independently after a write. A filtered update can affect zero rows without producing an error.

Return migration paths, expected versus observed access, evidence and the smallest proposed correction. Distinguish an untested policy concern from a confirmed cross-tenant read. Keep live migrations outside the review.

## Practice case

> An owner can update a title. Can they also transfer it into another tenant?

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
