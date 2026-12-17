![Agent Skills by Bellussi — Open-source workflows for AI agents](brand/banner.svg)

[![Validate skills](https://github.com/bellussi1/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/bellussi1/skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-67D9C2?labelColor=101C22)](#license)
[![Agent Skills](https://img.shields.io/badge/format-Agent_Skills-FF774D?labelColor=101C22)](https://agentskills.io/specification)

# Agent Skills by Bellussi

**60 skills across 7 categories.** Give your coding agent a repeatable way to investigate a bug, design a screen, review data access or pick up unfinished work. Every skill includes a worked example and a failure case you can use to judge the result.

[Install](#install) · [Featured skills](#featured-skills) · [Browse all](#index) · [Find by tag](TAGS.md) · [Contribute](CONTRIBUTING.md)

## Install

**[Copy a prompt for your agent](https://skills.bellussi.dev/)** to get project-specific recommendations or select a single skill.

Start with one skill. Run this in your project and choose your agent in the installer.

```sh
npx skills add bellussi1/skills --skill project-handoff
```

To see every available skill before choosing, run `npx skills add bellussi1/skills --list`.

<details>
<summary>Manual installation and compatibility</summary>

Copy the whole skill folder, including its relative resources, into the directory your agent scans. For example, copy [project-handoff](development/project-handoff) into `~/.agents/skills/project-handoff/` or `~/.claude/skills/project-handoff/`. Check your client's discovery settings and start a fresh session.

The catalog uses the [Agent Skills format](https://agentskills.io/specification). Discovery is checked with the [Vercel CLI](https://github.com/vercel-labs/skills). Client permissions, shell support and available tools vary. Read optional scripts before running them.

</details>

## Try it on a real task

After installing `project-handoff`, ask your agent:

> Prepare a handoff for the next contributor. Compare the latest status note with the current branch. Tell me what was verified, what is still uncertain and which check to run first. Leave the working tree untouched.

Suppose the note says “import shipped” but the branch only contains a parser and its tests. A useful handoff would look like this:

| Evidence | Finding |
| --- | --- |
| Current tree | The parser accepts quoted fields. The upload button still calls a placeholder. |
| Checked locally | The parser fixture passed. No browser test ran. |
| Unknown | The branch alone cannot establish what is deployed. |
| Next check | Open the import screen with a two-row CSV and verify that a preview appears before saving. |

[Read the handoff procedure](development/project-handoff/SKILL.md) · [Try the conflict exercise](development/project-handoff/references/lab.md)

## Featured skills

Pick a workflow by the decision you need to make. Each row links to an exercise with a concrete acceptance check.

| Skill | Use it when… | Practice |
| --- | --- | --- |
| [Angular engineering](development/angular-pro/SKILL.md) | A slow response replaces the current screen. | [Out-of-order reads](development/angular-pro/references/lab.md) |
| [Frontend design](design/frontend-design/SKILL.md) | A dense desktop screen has to work on a phone. | [Order queue](design/frontend-design/references/lab.md) |
| [UI humanizer](design/ui-humanizer/SKILL.md) | Users cannot tell which action to take. | [Billing review](design/ui-humanizer/references/lab.md) |
| [Motion design](design/motion-design/SKILL.md) | A transition breaks under rapid input. | [Interruptible disclosure](design/motion-design/references/lab.md) |
| [Context management](ai-and-agents/context-management/SKILL.md) | Old logs obscure the current blocker. | [Evidence compression](ai-and-agents/context-management/references/lab.md) |
| [Multi-agent coordination](ai-and-agents/multi-agent-coordination/SKILL.md) | Parallel changes must share a stable interface. | [CSV contract](ai-and-agents/multi-agent-coordination/references/lab.md) |
| [Windows development](development/windows-development/SKILL.md) | A build works only in certain folders. | [Path and exit checks](development/windows-development/references/lab.md) |
| [Cloudflare engineering](development/cloudflare-pro/SKILL.md) | A preview environment may use the wrong resources. | [Binding review](development/cloudflare-pro/references/lab.md) |
| [Supabase access review](development/supabase-access-review/SKILL.md) | Tenant isolation needs a regression test. | [Access matrix](development/supabase-access-review/references/lab.md) |
| [Project handoff](development/project-handoff/SKILL.md) | A new contributor needs to resume work. | [Conflicting status](development/project-handoff/references/lab.md) |

## Choose a starting set

- **Build an interface** · [Frontend design](design/frontend-design) → [Angular](development/angular-pro) → [Accessibility](development/accessibility-design-checker) → [Playwright](development/playwright-pro)
- **Review a release** · [Code review](development/code-review-pro) → [Verification](development/verification-before-completion) → [Release](development/release-pro) → [Changelog](development/changelog-generator)
- **Publish a tutorial** · [Web research](development/web-research-and-extraction) → [Technical writing](content-and-video/technical-writing) → [Publication checks](content-and-video/publication-verification)

## Contribute

Bring a repeatable task, a synthetic input and a failure worth catching. Start with the [authoring guide](CONTRIBUTING.md) and [template](template/SKILL.md.example). Report a problem with the skill name, expected behavior and a sanitized reproduction.

## Tag standard

Use 3–5 unique English tags in lowercase kebab-case from the controlled vocabulary in `scripts/catalog.py`. Put the category first, then sort the remaining terms alphabetically. Store them as a space-separated string in `metadata.tags`, for example `development angular frontend rxjs typescript`. Reuse the [tag index](TAGS.md).

## Maintenance

Run `python scripts/catalog.py` after editing metadata, then `python scripts/catalog.py --check` and `python -m unittest discover -s tests`. CI covers catalog integrity and helper tests. Worked examples are review material, not a benchmark of model performance.

## Index

Expand a category to browse its skills.

<details>
<summary><strong>Design</strong> · 4</summary>

- [frontend-design](design/frontend-design/SKILL.md) — Design a responsive interface from content and user tasks. Use for new screens, layout decisions and empty, loading or failure states.
- [image-generation](design/image-generation/SKILL.md) — Create an original image brief, generate visual variants or refine a supplied image while preserving specified subject, composition and brand constraints.
- [motion-design](design/motion-design/SKILL.md) — Design and test UI transitions, including keyboard input, cancellation, rapid reversal and reduced motion.
- [ui-humanizer](design/ui-humanizer/SKILL.md) — Audit an existing interface for hierarchy, ambiguous actions and unnecessary friction. Return prioritized fixes and before-and-after checks.

</details>

<details>
<summary><strong>AI and Agents</strong> · 4</summary>

- [context-management](ai-and-agents/context-management/SKILL.md) — Compress a long session into a decision-ready summary while preserving evidence, constraints and unresolved risks.
- [implementation-planning](ai-and-agents/implementation-planning/SKILL.md) — Turn a feature request or bug report into a step-by-step implementation plan with explicit assumptions, file targets, rollback paths and verification checks.
- [multi-agent-coordination](ai-and-agents/multi-agent-coordination/SKILL.md) — Plan explicitly authorized parallel work, assign non-overlapping responsibilities and verify the integrated result.
- [token-audit](ai-and-agents/token-audit/SKILL.md) — Audit coding agent session context, MCPs, instruction files and tool usage to reduce token waste without sacrificing code quality.

</details>

<details>
<summary><strong>Development</strong> · 32</summary>

- [accessibility-design-checker](development/accessibility-design-checker/SKILL.md) — Audit designs for accessibility with WCAG checklists covering color, type, focus, motion, and content.
- [angular-pro](development/angular-pro/SKILL.md) — Build or review Angular features with standalone components, signals and RxJS. Use for route-driven reads, state ownership and request concurrency.
- [architecture-review](development/architecture-review/SKILL.md) — Review system or module architecture for coupling, state ownership, failure boundaries, data flow and operational trade-offs.
- [astro-pro](development/astro-pro/SKILL.md) — Idiomatic Astro: islands architecture, content collections, SSR/SSG choices, and performance-first builds. Use when writing, reviewing, or structuring Astro sites.
- [changelog-generator](development/changelog-generator/SKILL.md) — Turn git commit history and pull requests into clear, user-facing release notes grouped by impact, breaking changes and upgrade steps.
- [cloudflare-pro](development/cloudflare-pro/SKILL.md) — Review Cloudflare Workers, Wrangler environments, routing, DNS, origin connectivity and shared caching with isolated checks.
- [code-review-pro](development/code-review-pro/SKILL.md) — Professional code review craft: review strategy, feedback that lands, reviewer efficiency, and team review culture. Use when reviewing code or improving a team's review process.
- [debugging-pro](development/debugging-pro/SKILL.md) — Systematic debugging: reproduce, isolate, hypothesize, verify — with tooling for hard bugs. Use when stuck on a bug, flaky failure, or production incident.
- [docker-pro](development/docker-pro/SKILL.md) — Docker guidance — Dockerfile best practices, multi-stage builds, Compose, networking, volumes, and image security.
- [epub-pro](development/epub-pro/SKILL.md) — EPUB ebook creation and processing — structure, metadata, validation — use when generating or parsing ebooks.
- [git-pro](development/git-pro/SKILL.md) — Advanced Git — rebasing, history surgery, bisecting, and recovery — use when Git gets complicated or things go wrong.
- [git-worktrees](development/git-worktrees/SKILL.md) — Use git worktrees to isolate parallel branches, reviews or experiments without polluting the main working tree.
- [github-actions-pro](development/github-actions-pro/SKILL.md) — GitHub Actions guidance — workflow design, caching, matrices, OIDC, reusable workflows, and secure CI/CD.
- [latex-pro](development/latex-pro/SKILL.md) — LaTeX authoring and automation — documents, templates, and programmatic generation — use for academic papers, reports, and math-heavy docs.
- [nextjs-pro](development/nextjs-pro/SKILL.md) — Idiomatic Next.js: App Router, Server Components, data fetching/caching, and production deployment. Use when writing, reviewing, or structuring Next.js applications.
- [ollama-local](development/ollama-local/SKILL.md) — Run LLMs locally — model selection, setup, quantization choices, API usage, and practical local workflows. Use when you want private, offline, or cost-free model inference on your own machine.
- [playwright-pro](development/playwright-pro/SKILL.md) — Browser automation with Playwright — reliable selectors, waits, and test patterns — use for E2E testing and scripted browsing.
- [project-handoff](development/project-handoff/SKILL.md) — Prepare or verify a repository handoff by reconciling status notes with current code, local edits, test results and release evidence.
- [project-onboarding](development/project-onboarding/SKILL.md) — Map an unfamiliar repository's architecture, runtime dependencies, test commands and local setup without modifying files.
- [pull-request-feedback](development/pull-request-feedback/SKILL.md) — Triage pull request review comments, verify each claim against the actual code and apply minimal, tested fixes.
- [react-pro](development/react-pro/SKILL.md) — Write professional React: hooks discipline, composition, performance, error boundaries, and modern patterns. Use for any React development beyond basics.
- [release-pro](development/release-pro/SKILL.md) — Run reliable releases: versioning, branching, checklists, staged rollouts, and rollback plans. Use when cutting releases or designing a release process.
- [rxjs-pro](development/rxjs-pro/SKILL.md) — Program reactively with RxJS: observables, operators, subjects, higher-order mapping, and subscription management. Use for event streams, async orchestration, and complex data flows.
- [sass-pro](development/sass-pro/SKILL.md) — Write maintainable Sass/SCSS: modules (@use), mixins, functions, architecture (7-1), and build integration. Use when styling with Sass in any project.
- [supabase-access-review](development/supabase-access-review/SKILL.md) — Review Supabase application boundaries, grants and row-level security. Design regression tests for membership and tenant isolation.
- [tailwind-pro](development/tailwind-pro/SKILL.md) — Professional Tailwind CSS: utility-first workflow, design tokens, component extraction, and maintainable styling. Use when writing, reviewing, or structuring Tailwind-based UIs.
- [test-driven-development](development/test-driven-development/SKILL.md) — Implement a behavior change or bug fix through a focused failing test, minimal production edit and clean refactor.
- [testing-pro](development/testing-pro/SKILL.md) — Professional testing craft: test design, doubles, boundaries, maintainable suites, and testing strategy. Use when writing tests, designing test suites, or improving testing practice.
- [typescript-pro](development/typescript-pro/SKILL.md) — Idiomatic TypeScript: strict typing, generics, discriminated unions, project setup, and type-driven design. Use when writing or reviewing TypeScript, or configuring TS projects.
- [verification-before-completion](development/verification-before-completion/SKILL.md) — Verify that a requested change is genuinely complete, tested and ready to report or merge before claiming success.
- [web-research-and-extraction](development/web-research-and-extraction/SKILL.md) — Gather verifiable facts from live web sources, extract structured data and cite exact URLs and dates without fabricating.
- [windows-development](development/windows-development/SKILL.md) — Diagnose Windows development and CI failures involving PowerShell, native processes, paths, executable resolution and exit codes.

</details>

<details>
<summary><strong>Content and Video</strong> · 4</summary>

- [animated-curiosity-shorts](content-and-video/animated-curiosity-shorts/SKILL.md) — Plan a short animated explainer around one verifiable fact, from narration and shot timing to caption review.
- [publication-verification](content-and-video/publication-verification/SKILL.md) — Pre-publication verification — revalidate numbers in production and check slot, draft, and approval before citing or publishing.
- [technical-writing](content-and-video/technical-writing/SKILL.md) — Write clear, accurate technical documentation, guides and API references grounded in verified code, commands and failure modes.
- [translation-pro](content-and-video/translation-pro/SKILL.md) — Handle professional translation — machine translation workflows, localization, quality assurance, and multilingual comms.

</details>

<details>
<summary><strong>SEO and Marketing</strong> · 3</summary>

- [aeo-geo](seo-and-marketing/aeo-geo/SKILL.md) — Optimize content for AI answer engines (AEO/GEO): citation-friendly structure, factual precision, and measuring AI visibility. Use when AI search drives discovery.
- [personal-branding](seo-and-marketing/personal-branding/SKILL.md) — Define and grow a professional personal brand with positioning, content pillars, and platform strategy.
- [seo-site-auditor](seo-and-marketing/seo-site-auditor/SKILL.md) — Audit websites for SEO: crawling, technical checks, metadata, Core Web Vitals, structured data, and prioritized fixes. Use when diagnosing search visibility problems.

</details>

<details>
<summary><strong>Career</strong> · 4</summary>

- [career-coach](career/career-coach/SKILL.md) — Clarify career direction, set goals, and build actionable development plans through structured coaching.
- [cover-letter-writer](career/cover-letter-writer/SKILL.md) — Write concise, role-specific cover letters that connect the candidate's story to the employer's needs.
- [portfolio-builder](career/portfolio-builder/SKILL.md) — Design and build a standout professional portfolio with case studies, project curation, and presentation.
- [technical-interview-prep](career/technical-interview-prep/SKILL.md) — Prepare for coding interviews with DSA patterns, timed practice, and communication coaching.

</details>

<details>
<summary><strong>Productivity and Knowledge</strong> · 9</summary>

- [calendar-pro](productivity-and-knowledge/calendar-pro/SKILL.md) — Run your calendar like a pro: timeboxing, calendar layering, meeting hygiene, buffer design, and weekly planning rituals. Use when your schedule feels chaotic or your calendar controls you instead of the reverse.
- [daily-briefing](productivity-and-knowledge/daily-briefing/SKILL.md) — Build a morning briefing ritual: overnight priorities, today's calendar, weather-aware planning, and top 3 focus items as a concise chat summary.
- [deep-work-planner](productivity-and-knowledge/deep-work-planner/SKILL.md) — Plan and protect deep work: scheduling focus blocks, task selection, shutdown rituals, and measuring depth. Use when important work never gets sustained attention or days fill with shallow tasks.
- [meeting-notes-ai](productivity-and-knowledge/meeting-notes-ai/SKILL.md) — Use AI for meeting notes — automated summaries, action item extraction, and turning meetings into searchable knowledge.
- [obsidian-pro](productivity-and-knowledge/obsidian-pro/SKILL.md) — Power-user Obsidian: plugin stack, Dataview queries, Canvas, daily-note workflows, sync, and vault architecture. Use when building a serious markdown-based knowledge system in Obsidian.
- [prompt-engineer](productivity-and-knowledge/prompt-engineer/SKILL.md) — Act as a dedicated prompt engineer — audit existing prompts, diagnose failure modes, rewrite for reliability, and build prompt test suites. Use when you need a systematic review of prompts already in production.
- [skill-creator](productivity-and-knowledge/skill-creator/SKILL.md) — Design and author high-quality agent skills: scoping, frontmatter, structure, safety review, and validation. Use when creating a new reusable skill from scratch or refining a draft into publishable form.
- [spreadsheet-analysis](productivity-and-knowledge/spreadsheet-analysis/SKILL.md) — Use when asked to audit a workbook or summarize tabular data with traceable calculations.
- [weekly-review](productivity-and-knowledge/weekly-review/SKILL.md) — Run a weekly review that keeps your whole system trusted: capture, clarify, calendar, and project check-ins. Use when tasks slip, the system goes stale, or weeks feel reactive.

</details>

## License

MIT — see [LICENSE](LICENSE). Skills adapted from third parties keep the original license and credits inside their own folder.
