# Web performance example

## Request

A landing page hero image loads after three client-side API calls complete.

## Expected approach

1. Identify that the hero image URL or container is blocked behind client-side data fetching, delaying LCP.
2. Move the hero markup and image URL into the initial HTML/SSR/prerendered response, add `fetchpriority="high"`, and remove `loading="lazy"`.
3. Measure LCP before and after the change under the same network/CPU profile.

## Failure to catch

Compressing the hero image by 15% while leaving it blocked behind three sequential client fetches.
