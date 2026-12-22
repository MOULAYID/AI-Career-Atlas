# AI Full-Stack Developer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **AI Full-Stack Developer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

## Contents

- [Quick decision card](#quick-decision-card)
- [What this role does day to day](#what-this-role-does-day-to-day)
- [Skills map](#skills-map)
- [Prerequisites](#prerequisites)
- [Roadmap with checkpoints](#roadmap-with-checkpoints)
- [Three ways to learn this role](#three-ways-to-learn-this-role)
- [Learning sources](#learning-sources)
- [Tools & stack](#tools--stack)
- [Decision heuristics](#decision-heuristics)
- [Projects to build](#projects-to-build)
- [GitHub repos to study](#github-repos-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

Builds complete AI products: frontend, backend, database, auth, payments and the AI feature itself. The indie-builder and startup generalist role — judged on whether real users can sign up, pay, succeed at the task, and stay, not on model cleverness alone.

| Question | Answer |
|---|---|
| Best for | Builders who want to ship whole products: UI, APIs, data, auth, billing, deployment and AI features, especially in startups/indie settings. |
| Not for you if | You want deep model/retrieval specialisation (see [LLM Engineer](../building-models/llm-engineer.md) / [RAG / Search Engineer](rag-search-engineer.md)) or dislike frontend, product ambiguity and user feedback. |
| Coding level | High — TypeScript/JavaScript (or Python backend), React-class frontend, SQL, APIs, testing, deployment. |
| Maths level | Low — product analytics and eval sampling basics; little formal maths. |
| Difficulty | Medium–Hard — breadth is the difficulty: every layer can break the product. |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Very high |
| Remote potential | Very high |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](../building-models/ai-engineer.md), [AI Automation Engineer](ai-automation-engineer.md), [AI Product Manager](ai-product-manager.md) |

**AI Full-Stack vs AI Engineer:** the full-stack developer owns the *complete product surface* — UX, frontend state, backend APIs, database, auth, payments, deployment, analytics and the AI feature integrated into it. The [AI Engineer](../building-models/ai-engineer.md) goes deeper on LLM application quality: retrieval, tools, evals, guardrails, cost/latency of the AI system itself. Startups often hire one person for both; larger teams split product breadth from AI depth. Know which half a job post actually wants.

## What this role does day to day

- **Product scoping:** turn an idea into the smallest shippable slice — user, job-to-be-done, AI vs deterministic parts, success metric, pricing/abuse limits. Artifact: one-page spec with non-goals.
- **Frontend:** responsive accessible UI, forms/validation, streaming AI responses, loading/empty/error states, optimistic updates, edit/regenerate/feedback affordances for imperfect AI output.
- **Backend and data:** APIs, database schema/migrations, background jobs, file uploads, webhooks, caching, rate limits, idempotency. Artifact: typed API + schema a stranger can run.
- **Auth and payments:** sign-up/login, sessions, roles/permissions, subscription checkout, customer portal, webhook-driven entitlement, failed-payment handling. Money code gets tests.
- **AI integration:** provider APIs, structured outputs, retrieval/tool use where needed, prompt/version management, eval set for the feature, cost-per-user accounting, fallback when the model/provider fails.
- **Shipping and operating:** deployment, environments/secrets, error tracking, analytics/funnels, feature flags, backups, abuse/cost controls (a public AI endpoint is a wallet with a URL).
- **User loop:** support, feedback triage, retention/activation analysis, iterating on onboarding and pricing. Stakeholders: users first, then founders/product, design, and any AI/platform specialists.

## Skills map

### Must have — and what "good" looks like

- **TypeScript + React-class frontend:** components, state, data fetching, forms, accessibility, responsive layout. "Good" = keyboard/screen-reader usable, no layout-breaking loading states.
- **Backend APIs:** Node/Next.js route handlers or Python/FastAPI, validation, auth checks on every mutation, error handling, background jobs/webhooks. "Good" = server never trusts client-supplied user IDs, prices or entitlements.
- **Database:** Postgres/SQL, schema design, migrations, indexes, transactions; ORM/query builder literacy. "Good" = migrations are reversible and tested on production-like data.
- **Auth and payments:** sessions/OAuth, roles, Stripe-class checkout/subscriptions/webhooks, entitlement logic. "Good" = webhook replay/duplicate events cannot double-grant or double-charge.
- **LLM integration:** streaming UX, structured outputs with schema validation, tool/RAG basics, eval set, cost/latency budgets, provider fallback. "Good" = AI failure degrades the feature, not the whole product.
- **Delivery:** Git, CI, automated tests (unit + end-to-end), deployment, env/secrets, monitoring/analytics. "Good" = deploy and rollback are routine, not heroic.

### Should have

- Product analytics: activation/retention funnels, A/B tests, pricing experiments.
- Security basics: XSS/CSRF/SSRF awareness, prompt injection, PII handling, rate limiting/abuse prevention.
- Design fluency: component systems, typography/spacing, empty/error-state design.
- SEO/performance: Core Web Vitals awareness, image/font optimisation, caching.

### Nice to have

- Mobile (React Native-class), realtime/collaboration, offline support.
- Adjacent depth from [AI Engineer](../building-models/ai-engineer.md) (evals/retrieval) or [AI Automation Engineer](ai-automation-engineer.md).

### Keywords from real job posts

`full-stack developer, AI SaaS, Next.js, React, TypeScript, Node.js, Postgres, Stripe, LLM integration, product engineer, founding engineer`

## Prerequisites

- Programming fluency in JavaScript/TypeScript or Python, Git, command line — see [Foundations](../../shared/foundations.md).
- HTML/CSS and HTTP basics; basic SQL.
- No ML maths required; product taste and shipping stamina matter more.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — Full Stack Developer](https://roadmap.sh/full-stack) — an interactive topic map with progress tracking; it the web-stack core; the AI features layer is in our phases below. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week. If you already ship web apps, compress Phases 1–2.

### Phase 1 — Web foundations (weeks 1–5)

- Learn: HTML/CSS/accessibility, JavaScript/TypeScript, HTTP, forms, fetch, state, component thinking.
- Build: accessible multi-page app with forms, validation and API data — no AI yet.
- [ ] ✅ Checkpoint: You should now be able to build a usable, keyboard-navigable interface and explain client vs server rendering trade-offs.

### Phase 2 — Full-stack core: data, auth, APIs (weeks 6–11)

- Learn: React/Next.js-class framework, Postgres schema/migrations, ORM, auth/sessions, protected routes/actions, file uploads, background jobs.
- Build: multi-user CRUD product with accounts, per-user data isolation and tests.
- [ ] ✅ Checkpoint: You should now be able to prove User A cannot read or mutate User B's data, including via direct API calls.

### Phase 3 — AI feature with streaming and evals (weeks 12–17)

- Learn: LLM APIs, streaming UI, structured outputs/schema validation, prompt versioning, golden-set evals, cost-per-user accounting, abuse limits.
- Build: AI feature inside your Phase 2 product (extraction, drafting, Q&A) with feedback capture and fallback.
- [ ] ✅ Checkpoint: You should now be able to state feature quality on your eval set, cost per successful task, and behaviour when the provider is down.

### Phase 4 — Payments and productisation (months 5–7)

- Learn: subscription checkout, webhooks/entitlements, customer portal, pricing tiers/usage limits, transactional email, analytics funnels.
- Build: paid tier with webhook-tested entitlement, downgrade/cancel flows and usage caps tied to AI cost.
- [ ] ✅ Checkpoint: You should now be able to replay payment webhooks safely and show a free user hitting a limit without breaking their data.

### Phase 5 — Reliability, security and growth (months 7–10)

- Learn: end-to-end testing, error tracking, performance, security review (auth, injection, SSRF, secrets), backups, feature flags, A/B testing.
- Build: harden and publicly launch one product; instrument activation/retention; fix the top funnel leak.
- [ ] ✅ Checkpoint: You should now be able to deploy, roll back, restore data, and explain your activation funnel with numbers.

### Phase 6 — Portfolio and job readiness (months 9–12, overlapping)

- Polish three projects with live demos, write build logs, practise product/system-design interviews.
- [ ] ✅ Checkpoint: A stranger can sign up, pay (test mode), succeed at the core task, and see your metrics and trade-offs in 10 minutes.


### Detail check (added after comparing with the roadmap.sh topic map)

- Redis-backed caching/queue for slow AI jobs, with idempotency and retry behaviour proven.
- DNS/TLS, transactional-email deliverability, and a backup/restore you have actually tested.
- Optional checkpoint mirroring project-based roadmaps: a CLI companion or a realtime/collaborative feature.

## Three ways to learn this role

- **Free-only path:** Full Stack Open + MDN + official framework docs below + [source bank courses](../../shared/sources/courses.md#courses), free tiers with hard spending limits, building all three projects.
- **Fastest path:** One framework stack (Next.js/TypeScript/Postgres) end to end, Project 2, then payments. Do not framework-hop.
- **Deep path:** Add Python/FastAPI backend depth, design/accessibility study, product analytics, and contribute to an open-source SaaS/template.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared sources are curated once in the [source bank](../../shared/source-bank.md) — see [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs) (OpenAI/Claude docs and LangChain there) and [communities](../../shared/sources/communities.md#communities). The Vercel AI SDK is already curated on the [AI Engineer](../building-models/ai-engineer.md) page — use it from there rather than duplicating. Role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & web foundations

- [Full Stack Open — General info (University of Helsinki)](https://fullstackopen.com/en/part0/general_info/) — free · beginner–intermediate · English · parts run ~15–20 hours each, select parts over months · rigorous free full-stack curriculum: React, Node, TypeScript, testing, CI/CD, containers, relational DB, Next.js · Phases 1–5.
- [MDN Curriculum — Core modules](https://developer.mozilla.org/en-US/curriculum/core/) — free · beginner · English · weeks, selectively · the web platform itself (HTML/CSS/JS/accessibility) from Mozilla; framework knowledge expires, platform knowledge compounds · Phase 1.
- [React — Describing the UI](https://react.dev/learn/describing-the-ui) — free/open source · beginner–intermediate · English · a few hours for this section, days for Learn · official React mental model: components, props, conditional rendering, lists, purity · Phases 1–2.
- [Next.js documentation](https://nextjs.org/docs) — free/open source · intermediate · English · reference; App Router guide over a weekend · the dominant React full-stack framework: routing, server components/actions, data fetching, deployment · Phases 2–5.
- [TypeScript — Learning resources / Handbook entry](https://www.typescriptlang.org/docs/tutorial.html) — free/open source · beginner–intermediate · English · Handbook selectively over weeks · official path into types that pay rent: narrowing, unions, generics, utility types for API/schema safety · Phases 1–3.

### UI, validation & testing

- [Tailwind CSS — Functions and directives](https://tailwindcss.com/docs/functions-and-directives) — free/open source · beginner–intermediate · English · 1 hour plus reference use · utility-first styling system internals (theme, utilities, variants); note this links the core-concepts reference, not a getting-started tutorial · Phases 1–2.
- [shadcn/ui documentation](https://ui.shadcn.com/docs) — free/open source · intermediate · English · an afternoon to adopt components · copy-own-code accessible components (Radix/Tailwind/TypeScript) — a component system you can actually modify · Phase 2.
- [Zod — Basic usage](https://zod.dev/basics) — free/open source · beginner–intermediate · English · 1–2 hours · runtime schema validation with inferred types: forms, API inputs and LLM structured outputs share one schema discipline · Phases 2–3.
- [Playwright — Test generator](https://playwright.dev/docs/codegen) — free/open source · intermediate · English · an afternoon · end-to-end testing entry point: record/generate tests, locators, assertions; protect auth/payment/AI flows from regressions · Phases 4–5.

### Backend, data, auth & payments

- [Supabase — Auth documentation](https://supabase.com/docs/guides/auth) — free docs/open source, paid hosting · intermediate · English · an afternoon · Postgres-backed auth with JWTs and Row Level Security; teaches authorisation at the data layer, not just route guards · Phase 2.
- [Clerk — Next.js quickstart](https://clerk.com/docs/core-1/quickstarts/nextjs) — free docs, paid service beyond free tier · beginner–intermediate · English · under an hour for quickstart · managed auth alternative: components, middleware route protection, user management. Version caveat: core-1 docs path — check current SDK version · Phase 2.
- [Prisma ORM documentation](https://www.prisma.io/docs/orm) — free/open source · intermediate · English · an afternoon plus reference · typed data layer and migrations for TypeScript/Postgres; check your installed major version against the docs · Phases 2–3.
- [Stripe — How subscriptions work](https://docs.stripe.com/billing/subscriptions/overview) — free docs, transaction fees on live payments · intermediate · English · 1–2 hours, then integration guide · subscription lifecycle, statuses, invoices and entitlement provisioning — learn the state machine before coding checkout · Phase 4.
- [FastAPI — Tutorial / User Guide](https://fastapi.tiangolo.com/tutorial/) — free/open source · beginner–intermediate · English · a weekend selectively · the Python backend route: typed APIs, validation, async, OpenAPI; pairs well when AI/data code is Python · Phases 2–3 (Python track).

Pick one stack and finish a paid-capable product. A second framework is rarely the bottleneck; users are.

</details>

## Tools & stack

- **Frontend:** React/Next.js-class framework, TypeScript, Tailwind/shadcn-class components, accessible forms, streaming AI UI.
- **Backend/data:** Next.js server actions/route handlers or FastAPI; Postgres with Prisma/Supabase-class tooling; Redis/queues for jobs; object storage for uploads.
- **Auth/payments:** Clerk/Supabase-Auth-class identity; Stripe-class subscriptions with webhook entitlements.
- **AI:** provider SDKs (Vercel AI SDK via the [AI Engineer](../building-models/ai-engineer.md) page for TypeScript), Zod-class schema validation, eval set + feedback capture, per-user cost caps.
- **Delivery:** CI, Playwright-class e2e tests, error tracking, analytics, feature flags, backups.

## Decision heuristics

- Buy auth and payments; build the workflow users actually pay for. Hand-rolled billing/auth is risk without differentiation.
- Put entitlement, pricing and usage-limit checks on the server, every time, even when the UI also hides the button.
- Cap AI cost per user/plan before launch; pricing that ignores model cost is a subsidy with a checkout page.
- Ship the deterministic version first where possible; add AI where it measurably beats forms/rules/search.
- Design AI failure states (timeout, refusal, low confidence, provider down) as product states, not error toasts.
- Instrument activation before adding features; the funnel leak you can see beats the feature you imagine.

## Projects to build

For every project publish: live demo, problem/user, architecture, metrics (quality, cost, funnel), failure cases, and how to run it.

### 1. Beginner — AI tool with accounts and history

Single-purpose AI tool (summariser, extractor, generator) with sign-up, saved history, usage limits and streaming output.

- Acceptance criteria: per-user data isolation tested via API; structured/validated AI output with graceful failure states; per-user cost cap enforced; loading/empty/error states designed; e2e test covers sign-up → core task → history.
- Proves to an employer: complete product slice, not an API demo in a chat window.

### 2. Intermediate — AI SaaS MVP with auth and payments

Multi-tier product where the AI feature is the paid value: checkout, entitlements, usage metering tied to AI cost.

- Acceptance criteria: subscription lifecycle handled via webhooks (upgrade, downgrade, cancel, failed payment) with replay-safe tests; free/paid limits enforced server-side; eval set for the AI feature with quality reported per release; analytics funnel from landing to paid; admin view of cost per user.
- Proves: you can build something chargeable without leaking money or data.

### 3. Portfolio — Public AI product with feedback loop

Launched product with real or realistic users, feedback capture, iteration log and reliability hardening.

- Acceptance criteria: public URL with onboarding that a stranger completes unaided; feedback/quality signals reviewed and at least two shipped iterations justified by data; error tracking, backups/restore tested, rollback demonstrated; security pass (auth, injection, rate limits, secrets) documented; metrics stated honestly: activation, retention proxy, quality, cost per successful task.
- Proves: founder/product-engineer judgement — the senior version of this role.

## GitHub repos to study

Study structure, tests and release practices. (Links above; not repeated here to keep one canonical listing per source.)

- Next.js/React/shadcn-ui: framework and component-system architecture, accessibility patterns.
- Supabase/Prisma: auth/RLS model, typed data layer and migration tooling.
- Zod/Playwright/FastAPI: schema validation, e2e testing and typed API design.
- Stripe samples via its docs: webhook handling and subscription state machines.

## Certifications: worth it or skip?

Mostly skip. Employers and clients screen on shipped products, live demos and code quality. A cloud certification helps only for enterprise/consultancy roles on that cloud. Skip generic full-stack/AI certificates with no assessed, deployed product.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `full-stack developer AI, product engineer, founding engineer, Next.js AI SaaS`. Tally 20 postings: stack, auth/payments, and how deep the AI requirements really go.
- **CV/LinkedIn keywords (only ones you can defend):** TypeScript, React, Next.js, Node.js, Postgres, Prisma/Supabase, Stripe subscriptions, authentication, REST APIs, streaming LLM integration, structured outputs, Zod validation, Playwright, CI/CD, product analytics.
- CV bullets carry numbers: activation/retention, paying users (test-mode labelled honestly), AI quality on eval set, cost per user, latency. Never invent revenue or users.
- **Interview topics and example question types:**
  - Product/system design: "Design an AI SaaS for X: data model, auth, payments, AI pipeline, abuse limits."
  - Debugging: "Paid users lost access after a webhook change. Walk your diagnosis."
  - Trade-offs: "Server components vs client fetching here?" / "Managed auth vs roll your own?" / "Usage-based vs seat pricing given AI costs?"
  - Security: "Where can a user cheat entitlements, inject prompts, or run up your model bill?"
  - Coding: build a small full-stack feature live — form, API, DB, validation, test — not just an algorithm.
  - Product: "Activation is 5%. What do you instrument and change first?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

This role productises naturally:

- **AI SaaS MVP build:** fixed-scope product with auth, payments, one AI workflow, eval set and launch checklist.
- **AI feature add-on:** integrate an AI workflow into an existing product with usage caps, feedback capture and cost dashboard.
- **Prototype-to-production rescue:** harden a demo (auth, data isolation, webhooks, tests, monitoring) into something chargeable.
- **Micro-SaaS of your own:** narrow niche, boring distribution, AI cost capped per user; the portfolio and the business are the same asset.
- Put IP, data use, AI-cost responsibility and maintenance boundaries in writing before building.

</details>

## Career progression

AI full-stack developer → senior product engineer / founding engineer → staff, engineering lead, [AI Engineer](../building-models/ai-engineer.md) (AI depth), [AI Product Manager](ai-product-manager.md), or indie founder. Seniority is product judgement under breadth: what not to build, what to buy, and what must never break (auth, payments, data).

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Chatbot-in-a-landing-page: no accounts, data model, limits or reason to return.
- Trusting the client: entitlements, prices and user IDs accepted from the browser.
- Webhook naivety: duplicate/out-of-order payment events corrupting access.
- Uncapped AI endpoints: abuse or a viral moment converts directly into provider bills.
- No eval set: prompt/model changes shipped on vibes; quality regressions found by paying users.
- Framework hopping: three half-built stacks, zero launched products.
- Ignoring empty/error/loading states and accessibility until users complain.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
