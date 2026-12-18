---
name: clear-technical-prose
description: "Edit engineering docs, READMEs, PR descriptions and technical posts to remove AI clichés, filler and vague claims."
metadata:
  tags: "content-and-video documentation writing"
---

# Clear technical prose

Cut filler and write like an engineer explaining a real trade-off to another engineer.

## Remove common tells

- **Throat-clearing:** delete openings like "In today's fast-paced software landscape", "Let's dive in", or "It's important to note that". Start with the problem or decision.
- **Inflated adjectives:** replace "seamless", "robust", "cutting-edge", "game-changing" and "comprehensive" with concrete behavior, limits or numbers.
- **Symmetric filler:** cut padded "Not only X, but also Y" and "Whether you're a beginner or an expert" constructions.
- **False certainty:** mark guesses, estimates and unverified assumptions explicitly instead of stating them as facts.

## Structure for clarity

1. **Open on the problem:** state what broke, what changed or what decision the reader faces in the first two sentences.
2. **Show what lost:** when recommending an approach, briefly name the rejected alternative and why it lost.
3. **Use exact numbers and commands:** cite measured timings, versions, exit codes and file paths rather than "significantly faster".

## Practice case

> A README opens with three paragraphs about how "modern teams need seamless workflows" before showing the install command.

For a worked example and a failure to check, see [the review notes](references/example.md).

Run the [guided exercise](references/lab.md) and use the [worksheet](assets/worksheet.md) to verify the workflow.
