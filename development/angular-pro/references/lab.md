# Lab · Keep the latest record visible

A route emits A at 0 ms, B at 10 ms and C at 100 ms. A would return at 80 ms, B fails at 30 ms and C returns at 120 ms. The page must recover without reloading.

## Implementation seam

Use this inside a component with injected route and API instances. The API returns an observable for one record. Adapt names and imports to the workspace.

```ts
readonly state = toSignal(
  this.route.paramMap.pipe(
    map(params => params.get('id')),
    distinctUntilChanged(),
    switchMap(id => {
      if (id === null) return of({ kind: 'empty' } as const);
      return this.api.read(id).pipe(
        map(record => ({ kind: 'ready', id, record } as const)),
        catchError(() => of({ kind: 'failed', id } as const)),
        startWith({ kind: 'loading', id } as const)
      );
    })
  ),
  { initialValue: { kind: 'empty' } as const }
);
```

## Acceptance checks

1. Drive a fake route and controllable request observables. At 10 ms assert loading B and verify A was unsubscribed.
2. Fail B. At 30 ms assert failure B. At 80 ms the failure must still be visible.
3. Emit C and resolve it. Assert ready C and exactly one subscription per ID.
4. Remove the ID. Assert empty and no fourth request. Destroy the fixture and verify no live route subscription.

Moving catchError outside switchMap can complete the route stream. Repeat the C step after that change in a scratch copy to prove the test catches the regression.
