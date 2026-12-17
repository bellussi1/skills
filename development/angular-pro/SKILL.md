---
name: angular-pro
description: "Build or review Angular features with standalone components, signals and RxJS. Use for route-driven reads, state ownership and request concurrency."
metadata:
  tags: "development angular frontend rxjs typescript"
---

# Angular engineering

Use the installed Angular and TypeScript versions, workspace targets and neighboring tests as the baseline. Identify the route, component lifetime and service scope before choosing a state model.

## Assign ownership

| Value | Owner | Reason |
| --- | --- | --- |
| Shareable filter or selected record | Router | Back and reload should reproduce the view |
| Draft text before submission | Component or form | A sibling should not inherit a half-written value |
| Derived label or count | Computed signal | Avoid a second mutable source of truth |
| Ordered or cancellable operations | Observable pipeline | The timing policy is part of the behavior |

Keep new feature components, templates, styles and tests together. Prefer standalone components where supported. Keep DTO validation in the data layer. A presentational component should receive a view model and emit user intent.

## Choose the concurrency policy

Use switchMap for replaceable reads, concatMap when each write must finish in order, and exhaustMap only when ignoring later input while busy is intentional. For parallel independent work, decide whether completion order affects rendering. Client cancellation cannot guarantee a server mutation was rolled back.

Represent loading, empty, ready and failure explicitly. Create the signal bridge once in an injection context when using toSignal. Avoid reading the same cold observable through multiple independent subscriptions. Keep errors inside the individual request if the outer stream must survive.

## Review the result

Trace request count and current record ID while switching routes. Verify the pending state, failure recovery and teardown on navigation. Return affected files, the ownership decision and actual build and test outcomes. Check the [Angular interop guide](https://angular.dev/ecosystem/rxjs-interop) against the installed version.

## Practice case

> A product route changes from A to B and a late A response replaces B.

For a worked example and a failure to check, see [the review notes](references/example.md).

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.

Record the decision in the [review worksheet](assets/worksheet.md).
