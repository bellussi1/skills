# project-onboarding — worked example

## Request

A monorepo has two lockfiles and the root test command skips the app.

## Expected approach

Read workspace membership and CI working directories. Identify the app's own test target and confirm that an app test actually executes.

## Failure to catch

Do not regenerate lockfiles while discovering the workspace.
