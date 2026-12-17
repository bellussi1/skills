---
name: verification-before-completion
description: "Use when asked to check whether a requested change is ready to report as complete or ready to merge."
metadata:
  tags: "development quality testing verification"
---

# Verification Before Completion

## Establish the scope

Convert each acceptance criterion into observable behavior, including one failure case. Identify the exact revision and relevant outstanding edits.

## Work through the task

Select the closest test, build, manual observation or artifact inspection for each claim. Run against the final state and check exit status, skipped tests and artifact freshness.

## Verify and deliver

Return a claim-to-evidence table with passed, failed, blocked and untested rows. Rerun affected checks after any correction.

## Practice case

> A build succeeds but the mobile navigation was changed.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
