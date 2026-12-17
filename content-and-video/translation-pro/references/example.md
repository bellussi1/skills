# translation-pro — worked example

## Request

Translate a UI string containing {count} and a product name.

## Expected approach

Keep the placeholder and product name intact. Request locale and plural context. Render zero, one and several items in the destination UI.

## Failure to catch

Reject a translation that changes the placeholder key.
