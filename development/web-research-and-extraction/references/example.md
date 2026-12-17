# web-research-and-extraction — worked example

## Request

Two stores list the same model in different sizes.

## Expected approach

Use model plus size as the key. Keep advertised and delivered prices separate. Store unknown shipping as null and retain both source links.

## Failure to catch

Do not bypass access controls or convert missing shipping to zero.
