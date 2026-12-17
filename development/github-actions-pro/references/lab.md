# GitHub Actions lab

## Scenario

A CI workflow runs `npm run build` on `pull_request_target` with default `GITHUB_TOKEN` permissions, interpolates `${{ github.event.pull_request.title }}` inside a `run:` shell block, and uses `actions/checkout@v4`.

## Task

Identify the security and reliability risks and produce a hardened workflow diff.

## Acceptance checks

- [ ] Flags `pull_request_target` + PR code checkout/execution as a critical token/secret exposure risk.
- [ ] Replaces inline `${{ github.event.pull_request.title }}` in `run:` with an environment variable to prevent script injection.
- [ ] Sets explicit minimal `permissions:` and pins third-party actions by full commit SHA.
- [ ] Adds `concurrency:` cancellation for superseded PR runs.
