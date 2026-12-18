# Security review lab

## Scenario

An Express/Node route `GET /api/invoices/:id/download` fetches `req.params.id` from the database using `req.user.id` only in the `WHERE` clause of the list endpoint, not the download endpoint.

## Task

Identify the broken access control, write the minimal fix, and specify the regression test.

## Acceptance checks

- [ ] Identifies missing ownership/tenant check (IDOR) on `/api/invoices/:id/download`.
- [ ] Scopes the database query by both `id` and `req.user.id` (or `tenantId`) on the server.
- [ ] Adds a two-user regression test confirming user B receives 403/404 for user A's invoice.
- [ ] Avoids leaking whether the invoice ID exists to unauthorized callers.
