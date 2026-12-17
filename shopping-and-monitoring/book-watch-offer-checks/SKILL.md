---
name: book-watch-offer-checks
description: "Verify a book deal or price alert against the requested edition, ownership and total delivered price."
metadata:
  tags: "shopping-monitoring books offer-verification price-monitoring"
---

# Verify a book offer

- Recover the target title, volume, edition, language, binding, permitted condition, budget and currency. Use an existing watch list only if available. Ask for missing constraints that could change the verdict.
- Open the actual listing. Compare ISBN, publisher, year and selected variant. For a set, list included volumes and flag duplicates against known holdings. A generic cover image cannot resolve conflicting ISBNs.
- Confirm stock, seller and condition. Add shipping and mandatory fees to the item price. Count only discounts available to this buyer. Use a shipping estimate without copying the buyer's address into the report.
- Return a dated verdict with listing link, edition evidence, price breakdown and reason. Reject a known mismatch. Mark missing evidence as unverified. A 24 item with 7 shipping exceeds a 30 ceiling even if the search result looks eligible.
- For repeated checks, compare the same edition and condition against prior results. Follow the configured notification rule and suppress unchanged offers. Send alerts only through an authorized channel. Without a schedule, report this check only.

## Practice case

> A listing costs 22 plus 6 shipping. The ceiling is 27.

For a worked example and a failure to check, see [the review notes](references/example.md).
