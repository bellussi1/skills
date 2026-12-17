# cloudflare-pro — worked example

## Request

A Worker serves personalized results through a shared cache.

## Expected approach

Inspect the route, deployed environment, cache rules and explicit Cache API calls. Bypass shared storage for personalized responses. Test with two synthetic accounts and a public control in isolation.

## Failure to catch

Verify prior cached responses separately. Never purge a production zone during diagnosis.
