---
name: security-review
description: "Audit web and API code for auth boundaries, injection, XSS, SSRF, secret exposure and missing validation, with minimal regression tests."
metadata:
  tags: "development code-review security"
---

# Security review

Trace untrusted input from entry point to sink before proposing fixes. Never claim a vulnerability is exploitable without showing the data flow or trust boundary that fails.

## Map trust boundaries

1. **Authentication and authorization:** verify every route, server action and RPC checks both identity and resource ownership (tenant/user ID) on the server, never trusting client-supplied IDs or roles.
2. **Injection and rendering sinks:** inspect SQL/ORM queries for raw string interpolation, shell/file-path calls for traversal, and HTML/Markdown/SVG rendering for unsanitized `innerHTML` or `javascript:` URLs.
3. **SSRF and outbound requests:** check user-controlled URLs for scheme allowlists (`https:`), private/loopback IP blocking and redirect handling.
4. **Secrets and headers:** confirm API keys, tokens and cookies are never logged, committed or exposed in client bundles; check `HttpOnly`, `Secure`, `SameSite` and CSP/CORS defaults.

## Report and verify

- Rank findings by exploitability and blast radius (auth bypass / RCE / data leak first).
- Provide the exact file/line, attack vector, minimal patch and a negative regression test.
- Mark theoretical risks as `unverified` if runtime config or upstream WAF rules are outside the repo.

## Practice case

> An endpoint accepts a `returnUrl` query parameter and redirects the user after login.

For a worked example and a failure to check, see [the review notes](references/example.md).

Run the [guided exercise](references/lab.md) and use the [worksheet](assets/worksheet.md) to verify the workflow.
