# Changelog generator lab

## Scenario

Between `v1.2.0` and `v1.3.0`, 18 commits landed: 1 feature that was later reverted before release, 2 dependency bumps, 1 breaking CLI flag rename, and 1 null-pointer fix.

## Task

Generate user-facing release notes from the verified diff.

## Acceptance checks

- [ ] Excludes the reverted feature so users are not told it shipped.
- [ ] Highlights the breaking CLI flag rename first with exact before/after usage.
- [ ] Summarizes the null-pointer fix in user-impact terms without inventing PR numbers.
