# tailwind-pro — worked example

## Request

Dynamic status colors disappear in production.

## Expected approach

Map each known status to complete class names in scanned files. Include a neutral fallback and render every status against a production build.

## Failure to catch

Runtime string concatenation may generate classes absent from the stylesheet.
