# Code review lab

## Scenario

A pull request refactors an API handler and removes a `tenantId` filter from a shared SQL query while adding a new unit test that mocks the database client.

## Task

Review the diff, classify findings by severity, and propose the minimal fix and regression test.

## Acceptance checks

- [ ] Flags the removed `tenantId` filter as a critical security/isolation blocker.
- [ ] Notes that the mocked unit test does not verify real tenant isolation.
- [ ] Cites the exact changed line and concrete cross-tenant failure scenario.
- [ ] Proposes a two-tenant integration/regression test without inventing unverified runtime behavior.
