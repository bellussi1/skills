# Implementation planning lab

## Scenario

A user asks to "add rate limiting to the upload endpoint" in an API that has no Redis dependency yet and runs behind a reverse proxy.

## Task

Write an implementation plan grounded in the repository without inventing unverified files or adding unnecessary infrastructure.

## Acceptance checks

- [ ] Inspects existing middleware, config and proxy headers before choosing a storage backend.
- [ ] Names exact target files, non-goals, rollback path and verification commands.
- [ ] Marks open questions (e.g., per-IP vs. per-user limit, single-instance vs. distributed) as assumptions to confirm.
