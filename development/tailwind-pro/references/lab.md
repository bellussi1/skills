# Tailwind CSS lab

## Scenario

A component builds dynamic grid columns with ``grid-cols-${columns}`` and repeats a 14-utility-class button string across six templates.

## Task

Fix the dynamic class purge bug and consolidate the repeated button styling cleanly.

## Acceptance checks

- [ ] Replaces ``grid-cols-${columns}`` with a static lookup map of full Tailwind class names so JIT/purge includes them.
- [ ] Extracts the repeated button into a shared component or `@apply`/variant map instead of duplicating 14 utility classes.
- [ ] Verifies the production CSS build contains the expected grid classes.
