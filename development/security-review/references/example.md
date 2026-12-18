# Security review example

## Request

An endpoint accepts a `returnUrl` query parameter and redirects the user after login.

## Expected approach

1. Check whether `returnUrl` is validated against an allowlist of relative paths or same-origin URLs.
2. Flag open-redirect risk if external origins (`https://evil.com`) or protocol-relative URLs (`//evil.com`) are accepted.
3. Propose parsing with `new URL(returnUrl, base)` and rejecting any origin mismatch, plus a unit test for `//evil.com`.

## Failure to catch

Validating only `returnUrl.startsWith('/')` without rejecting `//evil.com` or `\\evil.com`.
