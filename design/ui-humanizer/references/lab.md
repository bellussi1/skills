# Lab · Recover the billing hierarchy

The screen opens with a colorful account score, four equally prominent buttons labeled “Continue”, “Manage”, “Learn more” and “Download”, and a small overdue amount at the bottom. The user needs to settle invoice 482.

## Before and after

| Observation | Proposed change | Retest |
| --- | --- | --- |
| The amount appears only after scrolling | Group invoice 482, amount and due date above the first action | At phone width the amount remains adjacent to the action |
| Continue has no object | Use “Review invoice 482” if the next step is review | The label does not imply immediate payment |
| All receipts say Download | Include the receipt identifier in the accessible name | Tab through two receipts and distinguish them |
| The score competes with overdue status | Move account history below the invoice | The amount and due date remain explicit without color |

## Acceptance checks

Test a paid account, one overdue invoice and a failed invoice fetch. A paid account should offer a receipt. A failed fetch should show recovery and never claim a zero balance. Capture one before and after pair with the same fixture.

Reject a cleanup that removes the due date, hides secondary actions from keyboard users or presents a review step as final payment.
