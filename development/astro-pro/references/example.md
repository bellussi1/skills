# astro-pro — worked example

## Request

A static article ships JavaScript for every paragraph because it contains a poll.

## Expected approach

Keep the article server-rendered. Hydrate only the poll when its interaction requires it. Compare network requests and inspect the article with scripting disabled.

## Failure to catch

An immediately needed control should not wait for a distant visibility trigger.
