# Contributing

Start with a task that recurs across projects. Search [the index](TAGS.md) for overlapping skills. Improve an existing workflow when the trigger and result are the same.

## Add a skill

1. Pick a category from GROUPS in scripts/catalog.py. Use the directory key for the path and its category tag first in metadata.
2. Copy [the template](template/SKILL.md.example) to CATEGORY/NAME/SKILL.md. Use the same lowercase slug for the name and directory. Keep the description on one line as a JSON-quoted string. Use three to five distinct tags from `ALLOWED_TAGS` in `scripts/catalog.py`. Sort secondary tags alphabetically.
3. Write English instructions. Specify the inputs, decisions, output and checks. Keep synthetic examples in references/example.md using the headings in [the example template](template/example.md). Link resources with paths relative to the skill directory.
4. Include assets only if they help complete the task. Document script inputs, side effects and limits. Use synthetic fixtures and test a failure case. Do not include personal paths, secrets, private URLs or production data.
5. Identify the origin and applicable license of reused materials. Preserve attribution and notices, mark changes and include the upstream license. Do not submit unlicensed copies.

## Review behavior

Give a fresh session the request alone, with the worked solution withheld. Record the actual output and compare it with the expected observable result. Repeat with a paraphrase and a nearby request that should select another workflow. Check that unavailable evidence stays unknown and external actions require authorization.

For example, ask for a pooled conversion rate across stores with unequal visit counts. Expect total sales divided by total visits. A request to edit a chart title alone should not trigger a data audit.

## Before submitting

Run these commands from the repository root with Python 3.10 or later.

```sh
python scripts/catalog.py
python scripts/catalog.py --check
python -m unittest discover -s tests
npx skills add . --list
git diff --check
```

Include observed results and disclose skipped checks. The automated checks cover structure and selected helper behavior. Language quality, licensing and judgment still require review.
