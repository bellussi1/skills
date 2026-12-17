---
name: ebook-catalog-review
description: "Reconcile ebook catalog records, identify duplicate editions and propose metadata corrections before a library import."
metadata:
  tags: "productivity books ebooks metadata"
---

# Ebook catalog review

1. Inspect the supplied catalog and embedded metadata read-only. Keep an internal row identifier for each input. Separate the work, edition and individual file.
2. Normalize whitespace, Unicode and identifier punctuation for comparison. Preserve display spelling, accents, author order, translators and series numbering.
3. Compare identifiers with publisher or library records when available. Check language, format, imprint and publication date. Record the source for each proposed correction.
4. Group identical file hashes separately from probable edition matches. A shared title and author with different translators is a review case. Never merge on title alone.
5. Return a change table with record ID, field, original value, candidate value, evidence and verdict. Reconcile input counts against unchanged, proposed and unresolved records.
6. Keep the original files untouched during review. Before an authorized import, test a small copy and verify that covers, identifiers and series order survive a round trip.

## Practice case

> Two books share a title and author but have different translators.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
