---
name: technical-writing
description: "Write clear, accurate technical documentation, guides and API references grounded in verified code, commands and failure modes."
metadata:
  tags: "content-and-video documentation writing"
---

# Technical writing

Good technical writing respects the reader's time: lead with what the tool or change does, show a working example, and document the exact failure modes.

## Before drafting

1. Identify the reader (new contributor, operator, API consumer) and the single task they need to complete.
2. Verify every command, flag, file path, version and default value against the actual code or tool output. Never document unverified flags from memory.
3. Cut throat-clearing ("In today's fast-paced world...", "Let's dive in"). Start with the concrete purpose.

## Structure for scanning

- **Summary first:** one or two sentences stating what it does and when to use it.
- **Prerequisites:** required runtimes, permissions or environment variables.
- **Runnable example:** copy-pasteable command or snippet with expected output.
- **Failure modes:** common errors, why they happen and how to recover.

## Review against reality

Run the documented commands in a clean environment or check them against the codebase. Remove vague claims ("fast", "easy", "seamless") and replace them with observable behavior.

## Practice case

> Replace “Simply configure the service correctly” in a setup guide.

For a worked example and a failure to check, see [the review notes](references/example.md).

Use the [worksheet](assets/worksheet.md) to record the results when a structured deliverable is useful.
