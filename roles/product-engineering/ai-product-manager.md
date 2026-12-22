# AI Product Manager

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **AI Product Manager** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

## Contents

- [Quick decision card](#quick-decision-card)
- [What this role does day to day](#what-this-role-does-day-to-day)
- [Skills map](#skills-map)
- [Prerequisites](#prerequisites)
- [Roadmap with checkpoints](#roadmap-with-checkpoints)
- [Three ways to learn this role](#three-ways-to-learn-this-role)
- [Learning sources](#learning-sources)
- [Tools & stack](#tools--stack)
- [Projects to build](#projects-to-build)
- [Public artefacts & templates to study](#public-artefacts--templates-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

Decides what AI product to build, for whom, and how to know it works — balancing model capability, cost, risk and user value. The AI part is not a badge on ordinary PM work: probabilistic outputs, evaluation, data feedback loops, unit economics per inference, and failure-mode design become core product decisions.

| Question | Answer |
|---|---|
| Best for | PMs (or adjacent operators: analysts, founders, consultants, engineers) who like discovery, metrics and trade-offs, and want to own AI features/products end to end. |
| Not for you if | You want to build models yourself, dislike stakeholder negotiation and ambiguous metrics, or expect a certificate to substitute for shipped product judgement. Entry-level AI PM roles are scarce; most hiring wants prior PM or domain experience. |
| Coding level | Low–Medium (prototype with APIs/no-code; read traces and eval outputs; SQL for analysis) |
| Maths level | Low (metrics, experiment design, cost modelling; statistics literacy helps) |
| Difficulty | Medium–Hard |
| Realistic time to job-ready | 6–12 months (faster with PM experience) of consistent, project-based study |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Consultant](../business-applied/ai-consultant.md), [AI Transformation Specialist](../business-applied/ai-transformation-specialist.md), [AI Solutions Architect](ai-solutions-architect.md), [AI Engineer](../building-models/ai-engineer.md) |

**AI PM vs general PM vs AI Consultant, in one line:** the general PM owns a product outcome where behaviour is mostly deterministic; the AI PM additionally owns *model behaviour as a product surface* (quality bars, evals, data loops, cost/latency, failure UX); the [AI Consultant](../business-applied/ai-consultant.md) advises a client for an engagement and leaves, while the AI PM stays accountable for roadmap, metrics and iteration after launch.

## What this role does day to day

- **Discovery:** customer interviews, support/sales signal, usage data; separate "users ask for AI" from a problem AI uniquely solves. Artefact: opportunity brief with evidence, non-goals, and the non-AI alternative considered.
- **Capability scoping with engineering/data:** what the model can do reliably today, on whose data, at what latency/cost; prototype/spike decisions and kill criteria. Artefact: capability memo with example inputs/outputs, including failures.
- **Defining quality:** golden/eval sets, rubric dimensions, acceptance thresholds by risk tier (draft vs auto-send vs autonomous action), human-review design. Artefact: eval plan the team actually runs before launch.
- **PRD/spec writing for probabilistic systems:** user stories plus failure stories — wrong answer, no answer, unsafe answer, slow answer, expensive answer — and the UX for each (citations, confidence, edit/undo, escalation). Artefact: spec with failure-mode table.
- **Metrics and experiments:** product metrics (activation, retention, task success), AI proxy metrics (accuracy, groundedness, refusal rate), system metrics (latency, cost per successful task); A/B or shadow tests with guardrails. Artefact: metrics tree and experiment readout.
- **Roadmap and prioritisation:** sequence data, model, UX and trust work; negotiate scope with leadership ("summarise reliably now; auto-resolve needs a higher bar and more eval data"). Artefact: roadmap tied to outcomes, not feature dates alone.
- **Launch and iteration:** beta cohorts, feedback capture, trace/error review with engineers, prompt/model change decisions justified by eval deltas, incident response when quality regresses. Artefact: launch review with failure taxonomy and next bets.
- **Risk, legal and trust:** data-use/privacy review, vendor/model selection input, pricing/packaging where inference cost matters, responsible-AI checks proportionate to harm. Artefact: risk register with owners.
- **Stakeholders:** engineers and data scientists (feasibility/evals), design (trust UX), support/ops (golden cases, escalation), sales (honest capability claims), legal/security (data and risk), leadership (investment case).

## Skills map

### Must have — and what "good" looks like

- **Product discovery and strategy:** problem framing, customer evidence, opportunity sizing, saying no. "Good" = you can show why this AI feature, for this segment, now — and what you deliberately did not build.
- **AI capability literacy:** LLM/ML strengths and limits, RAG vs fine-tuning vs prompting at decision level, agents/workflows, context, structured outputs, hallucination and injection risks. "Good" = you prototype with real APIs, read traces, and never promise deterministic behaviour from a probabilistic system.
- **Evaluation thinking:** golden sets, rubrics, human vs LLM-as-judge scoring and its calibration, error analysis, acceptance thresholds. "Good" = every launch claim you make points to an eval set and a failure breakdown.
- **Metrics and experimentation:** North-Star/input metrics, funnels, cohort retention, A/B-test basics and their limits, cost-per-successful-task economics. "Good" = you can design a test that would change your mind, and state its guardrails.
- **Data fluency:** SQL or strong spreadsheet/BI skills, event/trace data, feedback-loop design (what user signal improves which dataset). "Good" = you pull your own numbers and spot a misleading average.
- **Written communication:** PRDs, decision memos, launch reviews that engineers and executives both act on. "Good" = decisions, trade-offs and open risks fit on two pages.
- **Delivery partnership:** working with engineers/designers in sprints, scoping spikes, managing model/vendor dependencies and timelines that include eval and data work.

### Should have

- Prototyping: prompt/API playgrounds, no-code/low-code builders, basic Python notebooks for analysis and eval scoring.
- Pricing/packaging literacy where inference cost, seats vs usage, and gross margin shape the product.
- Responsible-AI and regulation awareness proportionate to your sector (see [source-bank governance](../../shared/sources/governance.md#governance)).
- Domain expertise in the product's industry — often the real differentiator in hiring.
- Stakeholder management upward: investment cases, roadmap negotiation, honest status when quality is not there yet.

### Nice to have

- Adjacent-role skills from: [AI Consultant](../business-applied/ai-consultant.md), [AI Solutions Architect](ai-solutions-architect.md), [AI Engineer](../building-models/ai-engineer.md).
- Public writing/teardowns of AI products, community presence, open-source or side-product shipping record.

### Keywords from real job posts

`AI product manager, GenAI PM, ML product manager, LLM products, evals, RAG, agents, product discovery, experimentation, metrics, roadmap, human-in-the-loop, AI strategy`

## Prerequisites

- Prior product, business, engineering, data or domain experience is the usual gate; pure beginners should plan to enter via APM, product ops, analysis, consulting or a domain role first.
- LLM & GenAI basics plus SQL/data basics from [Foundations](../../shared/foundations.md); no deep-learning maths required.
- Comfort presenting to executives and engineers in the same week, and being measured on outcomes you influence but do not directly control.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — Product Manager](https://roadmap.sh/product-manager) — an interactive topic map with progress tracking; it general product management, not AI-specific; use it for the PM core and our phases for evals, data and model trade-offs. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–10 focused hours/week alongside a job or prior PM experience. Compress Phases 1–2 if you already ship software products.

### Phase 1 — PM core, AI-flavoured (months 1–2)

- Learn: discovery interviews, opportunity mapping, metrics trees, roadmapping, PRD writing; in parallel, LLM basics (tokens, context, RAG, tools, evals) from [Foundations](../../shared/foundations.md).
- Build: teardown of a real AI product — user, job, model surface, failure UX, pricing, moat — with evidence, not opinion.
- [ ] ✅ Checkpoint: You should now be able to explain where AI creates unique value in that product, where it is decoration, and which metric would prove it.

### Phase 2 — Prototype and evaluate (months 2–4)

- Learn: API playgrounds and structured outputs, prompt design, golden-set creation, rubric scoring, LLM-as-judge limits, cost/latency estimation.
- Build: Project 1 — a working prototype with an eval set and a ship/no-ship recommendation.
- [ ] ✅ Checkpoint: You should now be able to answer "is it good enough, for whom, at what cost?" with numbers and named failure categories.

### Phase 3 — Discovery and product sense for AI (months 4–6)

- Learn: continuous discovery habits, assumption testing, trust/calibration UX (when to show confidence, citations, controls), human-in-the-loop design patterns.
- Build: Project 2 — discovery sprint on a real problem with interviews or credible proxy evidence and a tested prototype.
- [ ] ✅ Checkpoint: You should now be able to defend a roadmap bet with customer evidence, an assumption map, and the cheapest test that could kill it.

### Phase 4 — Metrics, experiments and economics (months 6–8)

- Learn: experiment design and pitfalls, retention/cohort analysis, AI proxy vs product metrics, inference unit economics, pricing models for AI features.
- Build: metrics + experiment plan for your Project 2/3 product, including guardrails and a worked cost-per-success model with stated assumptions.
- [ ] ✅ Checkpoint: You should now be able to design a launch test whose result would change the roadmap, and price the feature without ignoring inference cost.

### Phase 5 — Strategy, risk and leadership (months 8–10)

- Learn: build-vs-buy/model-vendor decisions, data moats and feedback loops, responsible-AI review, sector regulation basics, executive communication.
- Build: Project 3 — full product case: strategy memo, roadmap, eval plan, risk register, launch plan.
- [ ] ✅ Checkpoint: You should now be able to present an AI product investment case — upside, cost, risk, kill criteria — to a sceptical leadership audience in 15 minutes.

### Phase 6 — Job readiness (months 10–12, overlapping)

- Portfolio polish, interview drills (product sense, metrics, AI system design at PM level, execution), targeted applications by domain.
- [ ] ✅ Checkpoint: A hiring manager can see, per project, the problem, evidence, prototype/evals, metrics, trade-offs and what you would do next — in 10 minutes.


### Detail check (added after comparing with the roadmap.sh topic map)

- Market/competitive sizing and a go-to-market hypothesis tied to your eval bar, not separate from it.
- Accessibility, localisation and trust-UX checks belong in prototype testing.
- Delivery cadence changes when quality gates, not dates, control launch — plan releases around eval evidence.

## Three ways to learn this role

- **Free-only path:** [Source-bank courses](../../shared/sources/courses.md#courses) (including non-technical AI paths) + PAIR/HAX guides, SVPG/Product Talk writing and Lenny's free archive below + building all three projects. Cost: your time and small API usage for prototypes.
- **Fastest path:** One structured AI PM course/book, Project 1 with real evals, then interview preparation against target-company loops. Prior PMs: skip generic PM theory; spend the time on evals, prototyping and AI economics.
- **Deep path:** Add continuous-discovery practice with real users, a shipped side product with real metrics, pricing/economics depth, and public product teardowns. Aim at senior/staff scope, not just the title.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [blogs & newsletters](../../shared/sources/blogs-newsletters.md#blogs--newsletters) and [governance](../../shared/sources/governance.md#governance) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [Duke University — AI Product Management Specialization (Coursera)](https://www.coursera.org/specializations/ai-product-management-duke) — paid (financial aid may apply) · beginner–intermediate, no programming required · English · 3 courses, ~15 weeks at 3–5 hrs/week per the course page · ML intuition, leading ML projects, human-centred/ethical design with applied projects; pre-LLM in flavour, so pair it with current GenAI prototyping · Phases 1–3.
- [AI Product Management Bootcamp & Certification — Dr. Marily Nika (Maven)](https://maven.com/marily-nika/ai-pm-bootcamp) — paid cohort · intermediate (PM experience helps) · English · multi-week live cohort, check current schedule/price on the page · build/eval/launch a real AI product with guest PMs from frontier labs; judge it as a cohort+capstone purchase, not a credential guarantee · Phases 2–6.
- [Building AI-Powered Products (Marily Nika, O'Reilly, 2025)](https://www.oreilly.com/library/view/building-ai-powered-products/9781098152697/) — paid book · intermediate · English · read selectively over weeks · AI/GenAI PM lifecycle, day-to-day, goals/metrics and AI tools for PMs, from Google/Meta experience · Phases 1–5.

### Human-centred AI design guides

- [Google PAIR Guidebook codelab — Building Trusted AI Products](https://codelabs.developers.google.com/codelabs/pair-guidebook) — free · beginner–intermediate · English · a few hours · hands-on exercises from the People + AI Guidebook: when AI adds value, dataset responsibility, trust calibration, onboarding, error recovery · Phases 1, 3.
- [Microsoft HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/) — free · beginner–intermediate · English · workbook session of a few hours · design library, workbook and failure playbook for user-facing AI, built on the Guidelines for Human-AI Interaction · Phase 3.
- [Microsoft Research — Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/project/guidelines-for-human-ai-interaction/) — free · all levels · English · ~1 hour · 18 research-backed guidelines across first use, regular use, being wrong, and change over time; the checklist behind good failure UX · Phase 3.

### Practitioner writing, newsletters & community

- [Lenny's Newsletter](https://www.lennysnewsletter.com/) — free and paid tiers · intermediate–advanced · English · weekly, skim selectively · deeply researched product/growth/career advice, increasingly AI-product focused; use the archive by topic, not as a feed to finish · Phases 1–6.
- [Lenny's Podcast (YouTube)](https://www.youtube.com/@LennysPodcast) — free · intermediate–advanced · English · 1–2 hrs per episode, pick by guest · product leaders from AI companies on strategy, evals, pricing and org design; listen at the decision level, not for tool tips · Phases 3–6.
- [Product Growth — Aakash Gupta](https://www.news.aakashg.com/) — free and paid tiers · intermediate · English · weekly deep dives · AI product management, growth and PM career tactics from a practising PM; tactical and opinionated, so cross-check claims against your own metrics · Phases 2–6.
- [Silicon Valley Product Group (SVPG)](https://www.svpg.com/) — free articles, paid workshops/books · intermediate–advanced · English · ongoing reading · product operating model, discovery vs delivery, and AI's effect on the product role; the counterweight to feature-factory PM · Phases 1, 3, 5.
- [Product Talk — Teresa Torres](https://www.producttalk.org/) — free guides, paid courses/books · intermediate · English · ongoing reading · continuous discovery, opportunity solution trees, customer interviewing and assumption testing, in practical guide form · Phase 3.
- [Mind the Product](https://www.mindtheproduct.com/) — free articles/newsletter, paid events · all levels · English · weekly briefing · large product community, conference talks and AI-for-builders coverage; good for market awareness and peer examples · Phases 1–6.
- [First Round Review](https://review.firstround.com/) — free · intermediate–advanced · English · long-form articles, weekly · tactical company/product building from operators; best for strategy, hiring and 0-to-1 lessons rather than AI specifics · Phases 5–6.

### Interview preparation

- [Aced (formerly Exponent)](https://www.aced.io/) — free tier, paid membership · intermediate · English · weeks of drills · PM interview frameworks, mock interviews and question banks; use for structure and practice volume, then adapt answers to AI-specific quality/eval thinking · Phase 6.

Start with one course/book, the PAIR/HAX guides, and Project 1. Reading ten newsletters is not a portfolio; an evaluated prototype is.

</details>

## Tools & stack

- **Discovery/roadmap:** interview notes, opportunity maps, roadmap and PRD tools your team already uses; the artefact matters more than the app.
- **Prototyping:** model API playgrounds, structured-output/tool-calling sandboxes, no-code app builders, prompt/version tracking.
- **Evaluation:** golden sets in spreadsheets or eval tools, rubric scoring, trace review, feedback dashboards.
- **Analytics:** SQL/BI, product analytics, experiment platforms, cost dashboards (inference spend per feature/cohort).
- **Delivery:** issue tracker, feature flags, beta cohort management, launch/incident comms templates.

## Projects to build

Publish per project: problem and evidence, prototype, eval set and results, metrics/economics, failure modes, trade-offs, and next bet. Label portfolio metrics as portfolio metrics.

### 1. Beginner — AI feature prototype with an eval-based ship/no-ship call

Pick one narrow workflow (ticket summarisation, document Q&A, meeting-notes extraction) and prototype it with a real model API.

- Acceptance criteria: target user and job stated with evidence or explicit assumptions; golden set of 30+ cases including unanswerable/adversarial ones; rubric scores and top failure categories reported; cost and latency per successful task estimated with assumptions; a written ship / iterate / kill recommendation tied to thresholds you set *before* seeing results.
- Proves to an employer: you can scope AI capability honestly and judge quality with evals, not demos.

### 2. Intermediate — Discovery sprint with tested prototype

Run a time-boxed discovery cycle on a real problem: interviews (or credible proxy research, labelled as such), opportunity map, assumption tests, prototype iteration.

- Acceptance criteria: at least five customer conversations or an honest account of why proxies were used; opportunity solution tree or equivalent; riskiest assumption named and tested cheapest-first; prototype changed at least once because of evidence; success metrics and guardrails defined.
- Proves: product sense and discovery discipline — the core PM hiring signal, AI or not.

### 3. Portfolio — Full AI product case: strategy, roadmap, evals, economics, risk

A complete case for an AI product/feature in a domain you want to work in, as if presenting for investment.

- Acceptance criteria: market/segment and non-AI alternative analysed; build-vs-buy/model-vendor decision with criteria; roadmap sequenced by outcome with data/eval work included; eval plan with risk-tiered acceptance thresholds and human-review design; unit-economics model (inference cost, pricing, margin sensitivity); risk register (privacy, safety, regulation, vendor lock-in) with mitigations and kill criteria.
- Proves: senior-level judgement — strategy, economics and risk, not just feature specification.

## Public artefacts & templates to study

Study these as decision artefacts, not templates to fill blindly. (Links above; not repeated here to keep one canonical listing per source.)

- PAIR Guidebook worksheets and HAX Workbook/Playbook: how trust, feedback/control and failure recovery are turned into team exercises.
- SVPG and Product Talk guides: opportunity mapping, discovery cadence, and outcome-based roadmaps.
- Lenny's/Aakash's AI product deep dives: how strong PMs frame evals, pricing and org decisions — then check their claims against primary sources.
- Your own Project 1–3 artefacts, versioned: PRD with failure-mode table, eval report, metrics tree, decision memo. This portfolio *is* the artefact employers judge.

## Certifications: worth it or skip?

Selection criteria first: does it make you ship and evaluate a real product, is it recognised by your target employers, and does its cost beat spending the same time on portfolio + interview practice? Cohort bootcamps with a capstone (e.g. the Maven option above) can be worth it for structure, peers and a shipped artefact; university specialisations (e.g. Duke above) suit career-changers needing ML foundations and a credential line. Skip certificates that are video-only with a multiple-choice quiz and no evaluated product work, and never present a course certificate as PM experience. No certification substitutes for discovery evidence and measured outcomes.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI product manager, GenAI PM, ML PM, LLM product`. Read 20 postings and tally: prior PM years required, domain, technical depth (evals/SQL/prototyping), and whether the role owns a product or a feature. That tally is your syllabus and your targeting filter.
- **CV/LinkedIn keywords (only ones you can defend):** AI/GenAI product management, product discovery, roadmap, PRD, LLM evaluation/golden sets, RAG, agents, human-in-the-loop, experimentation/A/B testing, metrics, SQL, prototyping, pricing/unit economics, responsible AI.
- CV bullets need outcomes and quality evidence: adoption/retention or task-success movement, eval accuracy at launch, cost-per-task reduction, cycle-time saved — with your actual scope stated. Never invent production impact.
- **Interview question types:**
  - Product sense: "Design an AI assistant for [segment]." (User, job, why AI, failure UX, success metric, rollout.)
  - AI quality: "The demo is great but users churn. How do you diagnose?" (Traces, eval set, failure taxonomy, trust calibration, cost/latency.)
  - Metrics: "Which metrics tell you this AI feature works, and which would mislead you?" (Proxy vs product metrics, guardrails, judge calibration.)
  - Trade-offs: "RAG vs fine-tuning vs bigger model?" / "Ship at 85% accuracy with human review, or wait?" (Risk tiers, economics, eval evidence.)
  - Execution/leadership: roadmap conflict, stakeholder disagreement, a launch that regressed — structured stories with decisions and results.
  - Estimation/economics: inference cost per user, pricing sensitivity, build-vs-buy framing.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Productised offers that fit this role (often sold as fractional/interim PM or product consulting — be explicit about which):

- **AI opportunity assessment (fixed scope):** workflow/user analysis, capability fit, non-AI alternatives, prioritised use-case shortlist with eval and cost sketches. Deliverable: decision memo, not a slide deck of trends.
- **AI feature pilot definition:** prototype scope, golden set and acceptance thresholds, human-review design, launch metrics — the spec an engineering team can build against.
- **Eval & quality audit:** review an existing AI feature's traces/evals; deliver failure taxonomy, metric critique and a prioritised improvement roadmap.
- **Fractional AI PM retainer:** roadmap, discovery cadence, eval reviews and launch decisions for a team without a senior PM.
- Price against decision value and risk; put data access, decision rights and success criteria in writing. Do not sell "AI strategy" with no prototype or eval evidence behind it.

</details>

## Career progression

Typical growth: APM/PM → AI PM (owns AI features) → senior/staff AI PM (owns product area, eval strategy, vendor/model decisions) → group PM / head of product / founder. Adjacent moves: [AI Consultant](../business-applied/ai-consultant.md), [AI Transformation Specialist](../business-applied/ai-transformation-specialist.md), [AI Solutions Architect](ai-solutions-architect.md) (more technical design), [AI Engineer](../building-models/ai-engineer.md) (building). Seniority here is judgement under uncertainty: discovery quality, eval rigour, economics and stakeholder trust.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- AI-first framing: starting from the model ("add a chatbot") instead of a user problem with a non-AI alternative.
- Demo-driven launches: no golden set, no failure taxonomy, quality judged on cherry-picked examples.
- Ignoring unit economics until pricing/margin breaks; cost per call watched, cost per successful task ignored.
- Specifying only the happy path: no failure UX, no human-review/escalation design, no undo.
- Vanity metrics: usage/engagement up while task success, trust or retention quietly fall.
- Promising deterministic accuracy, timelines or compliance outcomes the system cannot guarantee.
- Collecting certificates/newsletters instead of shipping evaluated prototypes with real evidence.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
