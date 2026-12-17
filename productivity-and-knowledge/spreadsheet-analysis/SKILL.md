---
name: spreadsheet-analysis
description: "Use when asked to audit a workbook or summarize tabular data with traceable calculations."
metadata:
  tags: "productivity data-analysis quality spreadsheets"
---

# Spreadsheet Analysis

## Establish the scope

Identify the row grain, unique key, units, date system and formula columns. Preserve an untouched input and distinguish blanks, zeroes and errors.

## Work through the task

Profile duplicate keys, missing values, hidden rows and mixed types. Reconcile counts before and after joins. Calculate results in a separate area with explicit denominators.

## Verify and deliver

Return totals, exception rows and source ranges. Recompute one sample independently and verify that filtered or subtotal rows were handled as intended.

## Practice case

> A store reports 10 sales from 100 visits and another reports 9 from 10.

For a worked example and a failure to check, see [the review notes](references/example.md).

## Local CSV check

From this folder run `python scripts/profile_csv.py assets/sample.csv --key order_id` with Python 3.10+. The [profiler](scripts/profile_csv.py) reads [synthetic data](assets/sample.csv) without modifying it. Expect four records, malformed record 5 counting the header, one blank total and one repeated key. Only well-shaped records contribute to blank and duplicate counts. The reader expects comma-separated UTF-8 text and does not evaluate formulas or inspect workbooks.
