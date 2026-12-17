---
name: changelog-generator
description: "Use when asked to turn a Git revision range into release notes organized by user-visible impact."
metadata:
  tags: "development documentation git release-management"
---

# Changelog Generator

## Establish the scope

Resolve the previous release and target revision. Check ancestry and inspect both the commit range and net diff, including reverted and squashed work.

## Work through the task

Group changes by affected workflow. Explain behavior before and after, list required migration steps and link verified issues. Separate internal maintenance from user changes.

## Verify and deliver

Cross-check every claim against the final tree. Return draft notes, unresolved compatibility questions and the exact range. Keep publishing separate.

## Practice case

> A feature was added and reverted before the release, but a crash fix remains.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
