---
name: motion-design
description: "Design and test UI transitions, including keyboard input, cancellation, rapid reversal and reduced motion."
metadata:
  tags: "design accessibility animation frontend"
---

# Motion design

Name the relationship the movement explains. Examples include a panel entering from its trigger, a reordered item retaining identity or an operation indicating progress. If the transition communicates nothing, try the static state first.

## Model state and ownership

Write a transition table covering both directions and interruption. Decide which element owns the target state, where focus belongs and when controls are usable. Semantic state must remain correct when CSS is disabled or the animation is skipped.

Use CSS transitions for reversible visual changes with stable endpoints. Use a timeline when multiple elements must coordinate, and measure real geometry only when the motion depends on it. Batch reads before writes. Profile a representative device before attributing jank to a specific property.

For rapid input, let the latest requested state win. Cancel superseded callbacks, sample the current visual state if needed and restore focus before hiding a focused subtree. Avoid relying solely on transitionend because a canceled or zero-duration transition may never fire it.

## Verify

Test keyboard activation, repeated clicks, resizing, background tabs and [reduced motion](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html). Probe mid-flight reversals (closing a panel before it finishes opening), rapid double-triggers and layout-thrashing properties (`width`, `height`, `top`, `left` instead of `transform`/`opacity`). Remove nonessential spatial movement in the reduced path. Preserve feedback through labels, contrast or immediate state changes. Return the state table, observed behavior and remaining performance risks.

## Practice case

> A filter panel closes halfway through opening.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.
