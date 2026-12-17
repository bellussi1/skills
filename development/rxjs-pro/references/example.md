# rxjs-pro — worked example

## Request

A search input stops responding after one failed request.

## Expected approach

Handle the request error inside switchMap and emit a recoverable view state. Test failure followed by a successful query on the same subscription.

## Failure to catch

An outer fallback that completes the stream prevents later searches.
