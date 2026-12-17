---
name: supabase-access-review
description: "Review Supabase row-level security policies against expected data access, or design regression tests for tenant isolation."
metadata:
  tags: "development database postgresql security supabase"
---

# Supabase access review

1. Read migrations, grants, policies and application queries. Define the intended actors and operations with the owner. Separate observed permissions from requirements.
2. Build a matrix of actor, resource, operation and expected result. Include anonymous access, owner, another user, a revoked member and a different tenant where relevant.
3. Check schema and object grants, RLS enablement, policy roles and combinations. For updates, inspect both existing-row visibility and proposed-row constraints. Review views and privileged functions separately.
4. In a disposable local test database, seed synthetic tenants with identifiable rows. Exercise the normal client identity for each actor. Keep privileged setup separate from assertions.
5. Pair each allowed action with a denied case. For example, allow editing one's own title and deny moving that row into another tenant. Check returned rows and final stored values, since a filtered update may affect zero rows without an error.
6. Report expected versus observed behavior, migration paths, missing tests and the smallest proposed correction. Label static findings as untested. Keep production changes outside this review.

## Practice case

> An owner can update a title. Can they also transfer it into another tenant?

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
