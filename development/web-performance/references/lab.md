# Web performance lab

## Scenario

A product catalog page scores CLS 0.28 because product cards render skeleton boxes without fixed height, and a cookie banner pushes the header down 600 ms after load.

## Task

Identify both layout-shift sources and propose CSS/DOM fixes without hiding real loading states.

## Acceptance checks

- [ ] Reserves explicit `aspect-ratio` or dimensions on card media/skeletons matching final content.
- [ ] Positions the cookie banner as a fixed/overlay region or reserves space so it never shifts the header.
- [ ] Verifies CLS < 0.1 on both desktop and mobile viewports after the fix.
- [ ] Distinguishes lab Lighthouse runs from field CrUX measurements.
