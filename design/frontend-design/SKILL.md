---
name: frontend-design
description: "Design a responsive interface from content and user tasks. Use for new screens, layout decisions and empty, loading or failure states."
metadata:
  tags: "design frontend responsive-design visual-design"
---

# Frontend design

Collect the primary task, representative content, current tokens and supported devices. If the brief lacks real data, use explicit synthetic extremes. Choose a visual direction that fits the reading task and name the element that should win attention.

## Design from content pressure

1. Write the reading order without layout. Mark which fields must be compared across rows and which can move behind disclosure.
2. Sketch the narrow view first. Give numeric comparisons stable alignment, headings room to wrap and controls enough space for their full labels.
3. Expand until a second region can hold meaningful content. Set the transition where the content fits. Avoid device-specific breakpoints without a demonstrated reason.
4. Reuse type, spacing and color tokens. Spend strong contrast on the primary action and current selection. Use proximity before adding another border or card.

## Specify behavior before polishing

For initial loading, keep the page title and stable geometry. For an empty dataset, explain the first action. For zero filtered results, offer a filter reset that preserves unrelated preferences. For a failed refresh, identify stale content and preserve the user's place.

Compare the DOM order with keyboard navigation. Test [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), zoom, focus visibility, long translations and reduced motion. Document exceptions such as genuinely two-dimensional data tables.

Deliver a working layout, viewport evidence, the most consequential compromise and a list of states that were not exercised.

## Practice case

> Design a narrow order history with long product names.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
