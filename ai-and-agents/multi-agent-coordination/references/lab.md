# Lab · Two implementations, one CSV contract

A parser and a preview can be implemented independently once the integrator defines the interface. The preview must preserve invalid rows and block saving until all errors are resolved.

```ts
type Row =
  | { line: number; ok: true; totalCents: number }
  | { line: number; ok: false; error: 'missing' | 'invalid' };
```

| Owner | Writable area | Proof |
| --- | --- | --- |
| Integrator | Shared type and integration test | Real parser feeds real preview |
| Parser | Parsing module and parser tests | Zero stays valid, blank stays missing |
| Preview | View and view tests | Failed row remains visible and save is blocked |

Fixture with a header and three records:

```csv
id,total
A,0.00
B,
C,12.34
```

## Acceptance checks

Line numbers include the header. Expect success at line 2 with zero cents, missing at line 3 and success at line 4 with 1234 cents. The preview must report two valid rows and one invalid row. Correct B to 1.00 and verify that all three rows become eligible.

If the preview drops zero as a falsy value, fix the discriminator check in the preview. Do not change the parser to turn zero into a string.
