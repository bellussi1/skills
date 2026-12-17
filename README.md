# Skills

A collection of AI agent skills I use day to day: reusable Markdown playbooks (`SKILL.md`) for development, content and video, SEO and marketing, career, productivity, and shopping monitoring. Each skill is a tested process — checklists, criteria, and pitfalls — not a loose prompt.

## How to use

1. Pick a skill from a category below and open its folder.
2. Copy the whole folder into your agent's skills directory (e.g. `~/.muse/skills/`, `~/workspace/custom-skills/`, or your tool's equivalent).
3. Adapt the examples to your context. Some skills include their own `SKILL-original.md`, `CREDITS.txt`, `HOW-TO-USE.md`, and `LICENSE` — they are adaptations of open skills, with the original credit and license preserved in the folder.

## Tag standard

Every skill declares its tags in the `SKILL.md` frontmatter (`tags: [...]`), following one taxonomy:

- 3–6 tags per skill, kebab-case, in English.
- The first tag is always the category tag: `development`, `content-and-video`, `seo-marketing`, `career`, `productivity`, or `shopping-monitoring`.
- Remaining tags name the domain, tool, or technique (e.g. `angular`, `typescript`, `video-production`, `short-form-video`, `job-search`).
- One canonical form per concept — no synonyms or duplicates (e.g. always `seo`, never `search-engine-optimization`; always `interview-prep`, never `interview-preparation`).
- Repository topics mirror the same vocabulary at project level.

Full tag index: [TAGS.md](TAGS.md).

## Index

### Development (21)

- [accessibility-design-checker](development/accessibility-design-checker/SKILL.md) — Audit designs for accessibility with WCAG checklists covering color, type, focus, motion, and content.
- [angular-pro](development/angular-pro/SKILL.md) — Idiomatic Angular: standalone components, signals, RxJS patterns, DI, and enterprise structure.
- [astro-pro](development/astro-pro/SKILL.md) — Idiomatic Astro: islands architecture, content collections, SSR/SSG choices, and performance-first builds.
- [cloudflare-pro](development/cloudflare-pro/SKILL.md) — Cloudflare guidance — DNS, CDN caching, WAF, Workers, Pages, Zero Trust, and edge performance tuning.
- [code-review-pro](development/code-review-pro/SKILL.md) — Professional code review craft: review strategy, feedback that lands, reviewer efficiency, and team review culture.
- [debugging-pro](development/debugging-pro/SKILL.md) — Systematic debugging: reproduce, isolate, hypothesize, verify — with tooling for hard bugs.
- [docker-pro](development/docker-pro/SKILL.md) — Docker guidance — Dockerfile best practices, multi-stage builds, Compose, networking, volumes, and image security.
- [epub-pro](development/epub-pro/SKILL.md) — EPUB ebook creation and processing — structure, metadata, validation — use when generating or parsing ebooks.
- [git-pro](development/git-pro/SKILL.md) — Advanced Git — rebasing, history surgery, bisecting, and recovery — use when Git gets complicated or things go wrong.
- [github-actions-pro](development/github-actions-pro/SKILL.md) — GitHub Actions guidance — workflow design, caching, matrices, OIDC, reusable workflows, and secure CI/CD.
- [latex-pro](development/latex-pro/SKILL.md) — LaTeX authoring and automation — documents, templates, and programmatic generation — use for academic papers, reports, and math-heavy docs.
- [nextjs-pro](development/nextjs-pro/SKILL.md) — Idiomatic Next.js: App Router, Server Components, data fetching/caching, and production deployment.
- [ollama-local](development/ollama-local/SKILL.md) — Run LLMs locally — model selection, setup, quantization choices, API usage, and practical local workflows.
- [playwright-pro](development/playwright-pro/SKILL.md) — Browser automation with Playwright — reliable selectors, waits, and test patterns — use for E2E testing and scripted browsing.
- [react-pro](development/react-pro/SKILL.md) — Write professional React: hooks discipline, composition, performance, error boundaries, and modern patterns.
- [release-pro](development/release-pro/SKILL.md) — Run reliable releases: versioning, branching, checklists, staged rollouts, and rollback plans.
- [rxjs-pro](development/rxjs-pro/SKILL.md) — Program reactively with RxJS: observables, operators, subjects, higher-order mapping, and subscription management.
- [sass-pro](development/sass-pro/SKILL.md) — Write maintainable Sass/SCSS: modules (@use), mixins, functions, architecture (7-1), and build integration.
- [tailwind-pro](development/tailwind-pro/SKILL.md) — Professional Tailwind CSS: utility-first workflow, design tokens, component extraction, and maintainable styling.
- [testing-pro](development/testing-pro/SKILL.md) — Professional testing craft: test design, doubles, boundaries, maintainable suites, and testing strategy.
- [typescript-pro](development/typescript-pro/SKILL.md) — Idiomatic TypeScript: strict typing, generics, discriminated unions, project setup, and type-driven design.

### Content and Video (11)

- [animated-curiosity-shorts](content-and-video/animated-curiosity-shorts/SKILL.md) — Production of animated curiosity shorts (YouTube Shorts, TikTok, Reels): low-poly format, script, voice, captions, CTAs, and a publication checklist.
- [article-writing](content-and-video/article-writing/SKILL.md) — Write articles, guides, blog posts, tutorials, and newsletters with a distinctive voice, clear structure, and evidence, without sounding like AI-generated text.
- [brand-voice](content-and-video/brand-voice/SKILL.md) — Build a writing style profile from real texts (posts, articles, emails, website copy) and reuse that profile across content, messages, and social media.
- [content-engine](content-and-video/content-engine/SKILL.md) — Build platform-native content systems (X, LinkedIn, TikTok, YouTube, newsletter, Instagram) and repurpose one source piece across networks.
- [ffmpeg-pro](content-and-video/ffmpeg-pro/SKILL.md) — Write FFmpeg commands to convert, compress, trim, subtitle, extract audio, and batch-process videos.
- [publication-verification](content-and-video/publication-verification/SKILL.md) — Pre-publication verification — revalidate numbers in production and check slot, draft, and approval before citing or publishing.
- [social-media-designer](content-and-video/social-media-designer/SKILL.md) — Create posts, carousels, stories, and reel covers that make people stop scrolling, with per-network sizes, a strong hook, and a consistent visual identity.
- [social-media-manager](content-and-video/social-media-manager/SKILL.md) — Plan, create, and manage a social media presence: posting calendar, platform selection, engagement, crisis handling, and results reporting.
- [subtitle-pro](content-and-video/subtitle-pro/SKILL.md) — Create video subtitles and closed captions with accurate text, comfortable reading time, SRT or VTT format, and a final review.
- [translation-pro](content-and-video/translation-pro/SKILL.md) — Handle professional translation — machine translation workflows, localization, quality assurance, and multilingual comms.
- [video-editor](content-and-video/video-editor/SKILL.md) — Plan and guide video editing with story structure, pacing, cuts, sound, and color.

### SEO and Marketing (5)

- [aeo-geo](seo-and-marketing/aeo-geo/SKILL.md) — Optimize content for AI answer engines (AEO/GEO): citation-friendly structure, factual precision, and measuring AI visibility.
- [personal-branding](seo-and-marketing/personal-branding/SKILL.md) — Define and grow a professional personal brand with positioning, content pillars, and platform strategy.
- [seo-ai-visibility](seo-and-marketing/seo-ai-visibility/SKILL.md) — Audit and fix both halves of being found: classic search (Google) and AI answers (ChatGPT and others).
- [seo-site-auditor](seo-and-marketing/seo-site-auditor/SKILL.md) — Audit websites for SEO: crawling, technical checks, metadata, Core Web Vitals, structured data, and prioritized fixes.
- [seo-specialist](seo-and-marketing/seo-specialist/SKILL.md) — Execute technical and strategic SEO — audits, keyword strategy, link building, and sustainable organic growth.

### Career (9)

- [career-coach](career/career-coach/SKILL.md) — Clarify career direction, set goals, and build actionable development plans through structured coaching.
- [cover-letter-writer](career/cover-letter-writer/SKILL.md) — Write concise, role-specific cover letters that connect the candidate's story to the employer's needs.
- [interview-coach](career/interview-coach/SKILL.md) — Run realistic job interview simulations with structured feedback on answers, delivery, and storytelling.
- [job-search-strategist](career/job-search-strategist/SKILL.md) — Build a job search system with a target-company list, application tracking, outreach messages, and a weekly routine.
- [linkedin-optimizer](career/linkedin-optimizer/SKILL.md) — Rewrite LinkedIn profiles to surface in recruiter searches, with a strong headline that attracts opportunities.
- [portfolio-builder](career/portfolio-builder/SKILL.md) — Design and build a standout professional portfolio with case studies, project curation, and presentation.
- [resume-writer](career/resume-writer/SKILL.md) — Write, tailor, and review resumes for specific roles with results-focused bullets and recruiter conventions.
- [salary-negotiator](career/salary-negotiator/SKILL.md) — Prepare for and run salary and compensation-package negotiations, with market research, ready-to-send messages, and a counteroffer strategy.
- [technical-interview-prep](career/technical-interview-prep/SKILL.md) — Prepare for coding interviews with DSA patterns, timed practice, and communication coaching.

### Productivity and Knowledge (12)

- [calendar-pro](productivity-and-knowledge/calendar-pro/SKILL.md) — Run your calendar like a pro: timeboxing, calendar layering, meeting hygiene, buffer design, and weekly planning rituals.
- [daily-briefing](productivity-and-knowledge/daily-briefing/SKILL.md) — Build a morning briefing ritual with Muse: overnight priorities, today's calendar, weather-aware planning, and top 3 focus items as a concise chat summary.
- [deep-work-planner](productivity-and-knowledge/deep-work-planner/SKILL.md) — Plan and protect deep work: scheduling focus blocks, task selection, shutdown rituals, and measuring depth.
- [email-triage](productivity-and-knowledge/email-triage/SKILL.md) — Reach and maintain inbox zero with triage, filters, canned responses, time blocks, and subscription cleanup.
- [meeting-notes-ai](productivity-and-knowledge/meeting-notes-ai/SKILL.md) — Use AI for meeting notes — automated summaries, action item extraction, and turning meetings into searchable knowledge.
- [obsidian-pro](productivity-and-knowledge/obsidian-pro/SKILL.md) — Power-user Obsidian: plugin stack, Dataview queries, Canvas, daily-note workflows, sync, and vault architecture.
- [para-method](productivity-and-knowledge/para-method/SKILL.md) — Organize everything with the PARA method — Projects, Areas, Resources, and Archives — in any tool.
- [personal-research-assistant](productivity-and-knowledge/personal-research-assistant/SKILL.md) — Research any topic with AI — ask balanced questions, compare options in tables, demand dated sources, say when it is unsure, and flag weak claims.
- [prompt-engineer](productivity-and-knowledge/prompt-engineer/SKILL.md) — Act as a dedicated prompt engineer — audit existing prompts, diagnose failure modes, rewrite for reliability, and build prompt test suites.
- [second-brain](productivity-and-knowledge/second-brain/SKILL.md) — Build a second brain — a trusted external system for capturing, organizing, and refinding everything you learn and need.
- [skill-creator](productivity-and-knowledge/skill-creator/SKILL.md) — Design and author high-quality agent skills: scoping, frontmatter, structure, safety review, and validation.
- [weekly-review](productivity-and-knowledge/weekly-review/SKILL.md) — Run a weekly review that keeps your whole system trusted: capture, clarify, calendar, and project check-ins.

### Shopping and Monitoring (2)

- [book-watch-offer-checks](shopping-and-monitoring/book-watch-offer-checks/SKILL.md) — Verify book watch and price-digest offers against the exact edition, prior verdicts, owned volumes, and total price including freight, and notify only when the stated…
- [shopping-reference-match-checks](shopping-and-monitoring/shopping-reference-match-checks/SKILL.md) — Amend shopping when the user wants an item exactly like a reference piece, so the full spec, price ceiling, and exact size availability are verified before any option is shown.

## License

MIT — see [LICENSE](LICENSE). Skills adapted from third parties keep the original license and credits inside their own folder.
