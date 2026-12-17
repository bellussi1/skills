# github-actions-pro — worked example

## Request

A deployment job runs on pull requests.

## Expected approach

Separate read-only checks from deployment. Restrict the deploy job to approved branch events and its protected environment. Inspect job permissions and artifact origin.

## Failure to catch

A fork contribution must not receive deployment credentials.
