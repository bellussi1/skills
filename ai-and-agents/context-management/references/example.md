# context-management — worked example

## Request

After three attempts the test now passes locally but CI has not run.

## Expected approach

Keep the final change, local command, revision and pending CI check. Retain the discarded hypothesis only if repeating it would be costly.

## Failure to catch

Never collapse local success and CI status into one green status.
