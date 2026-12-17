# motion-design — worked example

## Request

A filter panel closes halfway through opening.

## Expected approach

Reverse from the current position, discard stale completion callbacks and restore focus to the trigger on close. With reduced motion, apply the final state immediately.

## Failure to catch

A hidden panel must not retain keyboard focus.
