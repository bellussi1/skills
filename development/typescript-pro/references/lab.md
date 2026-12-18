# TypeScript lab

## Scenario

An API client parses `response.json() as User` and accesses `user.profile.email.toLowerCase()` directly. In production, `profile` is sometimes `null`.

## Task

Remove the unsafe type assertion and enforce runtime narrowing at the boundary without `any`.

## Acceptance checks

- [ ] Replaces `as User` with `unknown` input and a runtime type guard or schema check.
- [ ] Models nullable `profile` accurately in the TypeScript interface (`profile: Profile | null`).
- [ ] Handles the missing-profile path explicitly so `tsc --strict` passes without non-null assertions (`!`).
