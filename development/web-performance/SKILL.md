---
name: web-performance
description: "Diagnose and fix Core Web Vitals (LCP, INP, CLS), bundle bloat, hydration bottlenecks and asset loading with before-and-after measurements."
metadata:
  tags: "development frontend performance"
---

# Web performance

Measure before optimizing. Fix the largest bottleneck on the critical rendering path first, then verify the improvement on the same metric.

## Diagnose by metric

- **LCP (Largest Contentful Paint):** find the LCP element. Remove `loading="lazy"` from the hero image, add `fetchpriority="high"` and explicit dimensions, and eliminate render-blocking CSS/JS or chained client fetches.
- **INP (Interaction to Next Paint):** profile long tasks (>50 ms) on the main thread. Break up heavy synchronous work, debounce/defer non-urgent updates, and avoid layout thrashing (reading layout properties inside write loops).
- **CLS (Cumulative Layout Shift):** reserve explicit `width`/`height` or `aspect-ratio` on images, embeds and async slots; avoid injecting banners above existing content; use `font-display: swap` with matched fallback metrics.

## Trim bundles and hydration

- Inspect actual bundle output (`vite-bundle-visualizer`, `source-map-explorer` or framework build stats) before removing dependencies.
- Lazy-load below-the-fold routes and heavy widgets; keep initial HTML/SSR or prerendered output meaningful without waiting for full JS hydration.
- Use `content-visibility: auto` with `contain-intrinsic-size` on long offscreen lists.

## Verify

Report the baseline measurement, the exact change, and the post-change measurement under the same throttling/viewport conditions. Never claim a percentage speedup without before/after numbers.

## Practice case

> A landing page hero image loads after three client-side API calls complete.

For a worked example and a failure to check, see [the review notes](references/example.md).

Run the [guided exercise](references/lab.md) and use the [worksheet](assets/worksheet.md) to verify the workflow.
