# skill-creator — worked example

## Request

Create a skill for reconciling duplicate catalog records.

## Expected approach

Define an activation example and a counterexample, write a conflict fixture and require a review queue for uncertain matches. Test the folder in isolation.

## Failure to catch

A generic request to summarize a book should not activate a deduplication workflow.
