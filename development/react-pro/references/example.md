# react-pro — worked example

## Request

Typing into a row edits a different item after sorting.

## Expected approach

Check whether component keys use array positions. Use persistent item IDs, edit a row, reorder the list and verify its draft follows the item.

## Failure to catch

Random keys reset state on every render.
