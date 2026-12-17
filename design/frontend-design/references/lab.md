# Lab · Order queue under pressure

Build a queue where an operator must identify the oldest unpaid order and open it. Keep the timestamp, total, status and full order identifier available without hover.

| Order | Age | Total | State |
| --- | ---: | ---: | --- |
| A-17 | 12 h | $9.00 | Paid |
| B-2048-NORTH-REPLACEMENT | 9 h | $1,230.00 | Unpaid |
| C-42 | 2 h | $85.50 | Unpaid |

## Layout experiment

Keep native list semantics if each row is a self-contained task. Use a table when users need persistent column comparisons. For a list, start with this defensive grid:

```css
.order { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: .5rem 1rem; }
.order__id { overflow-wrap: anywhere; }
.order__total { font-variant-numeric: tabular-nums; }
.order__action { grid-column: 1 / -1; }
```

At 320 CSS pixels, inspect the longest row and confirm the price remains intact. At a wide viewport, align totals and keep action labels meaningful outside visual context. If a larger font causes collision, stack the price too.

## Acceptance checks

The first unpaid target is B, even though A is older. A keyboard user must reach B and return from details without losing their place. Clear filters after a zero-result search and verify all three rows return. Record width, zoom, target found and any overflow.
