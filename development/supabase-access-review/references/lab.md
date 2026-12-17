# Lab · A title edit must not transfer a document

In a local fixture, user A belongs only to tenant red and user B only to blue. Document R belongs to red and document B belongs to blue. Members may edit titles. Ordinary clients may never change tenant ownership.

## Acceptance checks

| Client | Operation | Visible outcome | Stored invariant |
| --- | --- | --- | --- |
| A | Read R and B | R only | Both unchanged |
| A | Change title on R | One update | R remains red |
| B | Change title on R | Denial or zero matching rows | R unchanged |
| A | Change R to blue | Denial or zero matching rows | R remains red |
| Anonymous | Read documents | No document content | Both unchanged |
| A after membership removal | Read R with refreshed identity | R absent | R unchanged |

Reset the fixture between cases. Record response status, affected row count and an independent postcondition. Do not log tokens or row contents.

## Counterexample

Add a user who belongs to both red and blue. A membership check on the old row and another on the proposed row may both pass. If transfers are forbidden even for dual members, test this actor explicitly. Review column update privileges and any privileged transfer function before choosing a correction. A title-only client form is insufficient evidence of enforcement.
