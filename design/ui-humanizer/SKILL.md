---
name: ui-humanizer
description: "Audit an existing interface for hierarchy, ambiguous actions and unnecessary friction. Return prioritized fixes and before-and-after checks."
metadata:
  tags: "design frontend visual-design"
---

# UI humanizer

Use this review on an existing screen. Keep brand constraints, business rules and familiar interaction patterns intact. Start with a task and a screenshot or runnable view. Label inferred behavior when only a screenshot is available.

## Audit in task order

1. Identify the entry point, expected decision and visible success state. Write down what the strongest visual element currently asks the user to do.
2. Trace the path by keyboard and pointer. Mark ambiguous labels, duplicate controls, misleading status indicators and lost focus.
3. Remove one decorative layer at a time in a working copy. If spacing already groups related information, test whether an extra panel adds meaning.
4. Replace vague copy with object-specific verbs. Include consequences before destructive actions. Preserve necessary legal or domain terms.
5. Stress-test loading, failure, disabled states, long values and narrow widths. Check for collisions after changing font weight or copy length.

## Prioritize findings

Blockers prevent task completion. High-impact issues cause a wrong choice or expose hidden cost. Lower-priority issues add effort or create inconsistent rhythm. Keep preferences separate from observed defects.

Report each finding as location, evidence, affected task, proposed change and retest. Compare identical data at identical viewport sizes. Avoid claiming faster completion without a timed comparison.

## Stress-test interactions

Before signing off, probe the screen for real-world breakage:
- Resize between desktop and mobile widths to catch horizontal overflow, clipped labels and overlapping sticky bars.
- Tab through every interactive control to verify visible focus, logical order and that modals or drawers trap focus and restore it on close.
- Trigger long labels, empty states, loading states and rapid repeated clicks on primary actions.

## Practice case

> A billing page has four equally prominent buttons and repeated card headers.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
