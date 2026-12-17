# accessibility-design-checker — worked example

## Request

A modal opens but Tab reaches the page behind it.

## Expected approach

Open by keyboard, inspect initial focus, cycle in both directions and close. Restore focus to the opener or a logical successor if it disappeared.

## Failure to catch

A visible overlay alone does not prove keyboard isolation.
