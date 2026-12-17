# nextjs-pro — worked example

## Request

A dashboard exposes a private configuration value to the browser.

## Expected approach

Trace imports across the client boundary. Move privileged access into server-only code and return a minimal view model. Inspect built client assets using a synthetic marker.

## Failure to catch

Hiding a value in the rendered UI does not remove it from the bundle.
