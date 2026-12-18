# RxJS lab

## Scenario

A search input triggers `this.api.search(term)` on every keystroke using `mergeMap`. Typing "angular" quickly causes an older response for "ang" to overwrite the results for "angular".

## Task

Fix the concurrency policy, handle transient HTTP errors without killing the outer stream, and verify teardown.

## Acceptance checks

- [ ] Replaces `mergeMap` with `switchMap` so stale in-flight requests are cancelled.
- [ ] Places `catchError` inside the inner `pipe()` so one failed request does not complete the input stream.
- [ ] Adds `debounceTime` and `distinctUntilChanged` only if appropriate for the input contract.
- [ ] Tests out-of-order responses with marble/fake-timer tests.
