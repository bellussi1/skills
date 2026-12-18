# Accessibility lab

## Scenario

A custom modal dialog uses `<div class="modal">` with a clickable `<span>×</span>` close button, no `aria-modal`, and leaves keyboard focus on the trigger button behind the backdrop.

## Task

Fix semantic structure, keyboard navigation, and focus management.

## Acceptance checks

- [ ] Uses native `<dialog>` or `role="dialog"` with `aria-modal="true"` and `aria-labelledby`.
- [ ] Replaces `<span onclick>` with a real `<button type="button" aria-label="Close">`.
- [ ] Moves focus into the dialog on open, supports `Escape` to close, and restores focus to the trigger on close.
