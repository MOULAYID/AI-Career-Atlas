# Forward Deployed Engineer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-23, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **Forward Deployed Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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
- [GitHub repos & public artefacts to study](#github-repos--public-artefacts-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

An engineer embedded inside a customer: you sit with their teams, learn how the work really happens, and build and deploy AI/software in their environment, on their data, under their security and integration constraints — then stay accountable until it is used in production and the outcome is real. Palantir pioneered the model (its FDEs are "Deltas"); AI labs and cloud/platform companies have since adopted it because enterprise AI only works once it is connected to real systems, data and permissions. The second half of the job is the feedback loop: every gap you hit in the field becomes a product requirement back home.

| Question | Answer |
|---|---|
| Best for | Production engineers who like ambiguity, customers and ownership — people who would rather ship one workflow that a hospital, bank or factory actually uses than polish a roadmap item nobody touches. |
| Not for you if | You dislike travel, meetings and stakeholder politics, want a stable single codebase and ticket queue, or have never shipped production software yet — most postings ask for several years of engineering, often customer-facing. |
| Coding level | High (production code in the customer's stack: Python/TypeScript/Java, APIs, data pipelines, LLM/agent workflows) |
| Maths level | Low–Medium (evaluation statistics, capacity/cost estimation; domain maths only in specialist verticals) |
| Difficulty | Hard |
| Realistic time to job-ready | 9–18 months (faster with production + customer-facing experience) of consistent, project-based study; rarely a first job |
| Demand | Very high |
| Remote potential | Low–Medium (customer-site and travel time is the point of the role; exact mix varies by employer and account) |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Solutions Architect](ai-solutions-architect.md), [AI Consultant](../business-applied/ai-consultant.md), [AI Sales Engineer](../business-applied/ai-sales-engineer.md), [AI Engineer](../building-models/ai-engineer.md), [AI Agent Developer](ai-agent-developer.md) |

**Forward Deployed Engineer vs its neighbours, in one line each:** the [AI Solutions Architect](ai-solutions-architect.md) designs how a system fits an organisation and proves the risky parts — the FDE then lives inside that organisation and builds it into production. The [AI Consultant](../business-applied/ai-consultant.md) advises on whether and where AI creates value, usually without owning production code. The [AI Sales Engineer](../business-applied/ai-sales-engineer.md) works pre-sales — demos, proofs of concept, winning the deal; the FDE starts where that handover ends and is judged on adoption and outcomes, not the signature. The [AI Engineer](../building-models/ai-engineer.md) builds the product for many customers; the FDE builds many capabilities for one customer at a time, in that customer's reality.

## What this role does day to day

- **Discovery in the field:** shadow the people who do the work, interview operators about what they did last week (not what they wish for), map the real workflow including the spreadsheets, shadow systems and approval chains nobody documented. Artefact: a problem brief with the workflow, constraints, data owners and a success measure the customer agrees counts as done.
- **Scoping and decomposition:** turn a vague executive ask ("use AI in claims") into a first deployable slice with explicit in-scope/out-of-scope, acceptance criteria and eval set. Artefact: scoped plan with risks, dependencies and a kill/continue gate.
- **Building in the customer's environment:** integrate with their identity, network, data stores and legacy systems; write the ingestion, retrieval/agent workflow, APIs and UI glue in their stack and cloud account. Artefact: working system behind their security boundary, not a demo on your laptop.
- **Data wrangling:** profile messy extracts, reconcile schemas and permissions, build pipelines that survive late, duplicated and malformed records. Artefact: data contract plus quality checks that fail loudly instead of silently corrupting answers.
- **Evaluation with the customer:** build golden sets from real cases (including cases that should refuse), measure quality/latency/cost per successful task, and review failures with domain experts. Artefact: eval report the customer's own team can re-run.
- **Security and compliance partnership:** threat-model prompt injection, data exfiltration via tools and excessive agency; design least-privilege access, human approval for irreversible actions, audit logging. Artefact: controls mapped for the customer's security review.
- **Deployment and operations:** ship through their CI/CD and change process, instrument traces and dashboards, write the runbook, join the incident when it breaks at 2 a.m. their time. Artefact: production system with SLOs, alerts and an owner who is not only you.
- **Adoption and enablement:** train users and champions, diagnose why a shipped system is not being used, fix the actual barrier. Artefact: usage and outcome metrics, not launch announcements.
- **Product feedback loop:** report every missing capability, awkward API and repeated workaround back to your own product/engineering teams, generalised so the next deployment is faster. Artefact: field notes and feature requests grounded in named customer evidence.

## Skills map

Proficiency bars show the level employers screen for (▰ = required depth, ▱ = not required): 5/5 means you can lead it in front of a customer unaided.

| Skill | Bar | What "good" looks like |
|---|---|---|
| Production software engineering (Python and/or TypeScript/Java) | ▰▰▰▰▰ | You ship tested, observable services in an unfamiliar codebase and stack. |
| LLM/agent application building (RAG, tools, structured outputs) | ▰▰▰▰▱ | You design workflows vs agents deliberately and prove quality with evals. |
| Data engineering & SQL | ▰▰▰▰▱ | You profile, pipeline and permission messy customer data without leaking it. |
| Cloud, deployment & operations | ▰▰▰▰▱ | You deploy inside a customer's account/VPC and operate what you shipped. |
| Customer discovery & stakeholder communication | ▰▰▰▰▰ | Executives and operators both leave understanding the same decision. |
| Security, privacy & compliance literacy | ▰▰▰▱▱ | Security review is a design input, not a surprise at the end. |
| Product judgement & scoping | ▰▰▰▰▱ | You cut scope to the slice that proves value and say no defensibly. |
| Maths / ML theory | ▰▰▱▱▱ | Enough for evals and estimation; you integrate models, not train them. |

### Must have — and what "good" looks like

- **Production engineering in at least one mainstream stack:** APIs, auth, testing, CI/CD, observability, debugging from logs/traces. "Good" = a customer's engineers accept your code into their repo without a rewrite.
- **Applied LLM systems:** prompt/context engineering, RAG over permissioned data, tool/agent workflows with approval gates, structured outputs, model routing/fallback. "Good" = every design choice has a named failure mode, a mitigation and an eval that would catch it.
- **Integration engineering:** REST/events, idempotency, retries, rate limits, legacy-system constraints, identity (OAuth/OIDC, service identities). "Good" = your integration survives the customer's worst input, not their demo data.
- **Data skills:** SQL, pipelines, schema reconciliation, data quality and lineage, PII handling. "Good" = you can trace one AI answer back to its source records and permissions.
- **Discovery and communication:** operator interviews, workflow mapping, executive briefs, demoing the customer's before/after instead of your features. "Good" = the customer repeats your problem statement back to you, unprompted, correctly.
- **Ownership under ambiguity:** decomposing open-ended problems, prioritising by outcome, escalating early with options. "Good" = no stakeholder is surprised by status, risk or scope — ever.

### Should have

- Infrastructure as code and container/Kubernetes concepts — enough to deploy and review inside a customer estate.
- Evaluation depth: golden sets, error analysis, LLM-as-judge with human calibration, online quality monitoring.
- One cloud deeply (the one your target employers' customers run) plus vocabulary for the others.
- Domain knowledge in a vertical (finance, health, legal, public sector, manufacturing) — where much FDE hiring is specialised.
- MCP/tool-integration standards and agent artefact delivery (servers, sub-agents, skills) as customers adopt them.

### Nice to have

- Adjacent-role skills from: [AI Solutions Architect](ai-solutions-architect.md), [AI Agent Developer](ai-agent-developer.md), [RAG / Search Engineer](rag-search-engineer.md), [MLOps Engineer](mlops-engineer.md).
- Pre-sales or consulting experience, a second language for regional accounts, security-clearance eligibility for government work.
- Public writing about deployments (sanitised) — field credibility compounds.

### Keywords from real job posts

`forward deployed engineer, FDE, FDSE, Delta, applied AI engineer, customer engineer, deployment engineer, embedded engineer, solutions engineering, production LLM, RAG, agents, MCP, evals, enterprise deployment`

## Prerequisites

- Production software experience is the real gate; without it, target [AI Engineer](../building-models/ai-engineer.md) or [AI Full-Stack Developer](ai-full-stack-developer.md) first and add customer-facing work.
- APIs, deployment, SQL and LLM & GenAI basics from [Foundations](../../shared/foundations.md).
- Comfort being the only person from your company in the room — technically and socially.

## Roadmap with checkpoints

> 🗺️ **Visual companion (exact match):** [roadmap.sh — Forward Deployed Engineer](https://roadmap.sh/forward-deployed-engineer) — an interactive topic map with progress tracking, verified live 2026-12-23. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior production engineering experience. Compress Phase 1 if you already ship customer-facing systems.

### Phase 1 — Production engineering refresh (months 1–3)

- Learn: one stack deeply (Python/FastAPI or TypeScript), testing, Docker, CI/CD, observability, auth and secrets.
- Build: a small production-shaped API service with traces, structured logs, health checks and a runbook.
- [ ] ✅ Checkpoint: You should now be able to deploy, observe and debug a service a stranger can run from your README.

### Phase 2 — Applied LLM systems with evals (months 3–6)

- Learn: LLM APIs, structured outputs, RAG over permissioned documents, tool/agent patterns, evaluation and error analysis.
- Build: Project 1 — permission-aware document Q&A with citations, refusal behaviour and a golden eval set.
- [ ] ✅ Checkpoint: You should now be able to prove a user cannot retrieve documents they may not open, and state quality, latency and cost per successful answer.

### Phase 3 — Data and integration depth (months 6–9)

- Learn: SQL and pipelines, idempotency and retries, event-driven integration, data contracts and quality checks, PII/retention handling.
- Build: Project 2 — integrate your system with a second, messy system (ticketing/CRM/email-shaped) that duplicates, delays and corrupts records on purpose.
- [ ] ✅ Checkpoint: You should now be able to show the system recovering from bad inputs without data loss, leakage or silent wrong answers.

### Phase 4 — Customer discovery and scoping craft (months 9–12)

- Learn: operator interviewing, workflow mapping, decomposition, acceptance criteria, executive briefs, adoption diagnosis.
- Build: run a simulated engagement end to end — discovery notes, scoped brief with out-of-scope list, demo of before/after, handover pack (Project 3).
- [ ] ✅ Checkpoint: You should now be able to turn a vague executive ask into a signed-off first slice with a success measure and a kill/continue gate.

### Phase 5 — Deployment inside someone else's estate (months 12–15)

- Learn: cloud landing-zone basics, private networking, identity boundaries, threat modelling for LLM systems, cost architecture.
- Build: deploy Project 2/3 into a locked-down environment (private endpoint, least-privilege roles, audit logging) and pass a mock security review.
- [ ] ✅ Checkpoint: You should now be able to walk a sceptical security reviewer through data flows, injection paths and controls without hand-waving.

### Phase 6 — Job readiness (months 15–18, overlapping)

- Portfolio write-ups in engagement form (problem, constraints, what shipped, measured outcome, what you would generalise), decomposition/system-design drills at customer altitude, coding practice in your main language.
- [ ] ✅ Checkpoint: Every portfolio project reads like a deployment a hiring manager can interrogate — scope, evals, security, operations, adoption — not a demo screenshot.

## Three ways to learn this role

- **Free-only path:** Employer role pages and the a16z essay below for what the job actually is, Palantir's public docs for the original platform model, roadmap.sh for topic coverage, and building all three projects. Reuse shared material via the [source bank](../../shared/source-bank.md) instead of repeating it here.
- **Fastest path:** If you already ship production software: Project 1 with permissions+evals, one simulated engagement write-up, then target FDE/applied-AI postings and practise decomposition interviews.
- **Deep path:** Add data-engineering depth, a second cloud's deployment model, a vertical domain, and public (sanitised) deployment writing.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [official docs](../../shared/sources/docs.md#official-docs), [courses](../../shared/sources/courses.md#courses) and [books](../../shared/sources/books.md#books) there rather than repeating them here. The role-specific sources below were verified on 2026-12-23. Job postings rotate — treat them as dated evidence of what employers ask for, and re-check the employer's careers page before applying. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### What the role is, from the companies that hire it

- [Palantir — Careers (Echos, Deltas, Devs)](https://www.palantir.com/careers) — free · all levels · English · 30 min · the originator's own framing: Deltas (FDEs) build and deliver tangible outcomes, distinct from Devs who create the platform · Phases 1, 6.
- [Palantir — Students & Early Talent: Dev vs Delta](https://www.palantir.com/careers/students-and-early-talent) — free · beginner · English · 20 min · the clearest one-line distinction in print — a Dev is "one capability, many customers", a Delta is "one customer, many capabilities" — plus interview-process shape · Phases 1, 6.
- [a16z — Trading Margin for Moat (Joe Schmidt)](https://a16z.com/services-led-growth/) — free · intermediate · English · ~20 min · why the role exists economically: enterprise AI needs heavy implementation, and services-led deployment buys the moat; the essay every FDE hiring manager has read · Phases 1, 4.
- [FDE Council — Deployment Strategist vs FDE](https://www.fdecouncil.com/insights/deployment-strategist-vs-forward-deployed-engineer/) — free · intermediate · English · ~15 min · practitioner comparison of the Echo/Delta split and where FDE ends and product/consulting begins; independent of any one employer · Phases 1, 4.

### Employer postings as curriculum (dated evidence, verified 2026-12-23)

- [OpenAI — Forward Deployed Engineer (FDE), Seattle](https://openai.com/careers/forward-deployed-engineer-(fde)-seattle-seattle/) — free · advanced · English · 15 min · frontier-lab flavour: own discovery, scoping, system design, build and production rollout with strategic customers; note the experience and travel expectations stated on the page · Phases 4–6.
- [Anthropic — Forward Deployed Engineer (Applied AI)](https://job-boards.greenhouse.io/anthropic/jobs/5302966008) — free · advanced · English · 15 min · embed with strategic customers, build production applications in customer systems, deliver artefacts such as MCP servers and agent skills · Phases 4–6.
- [Google Cloud — Forward Deployed Engineer IV, Data Cloud](https://www.google.com/about/careers/applications/jobs/results/120277076228874950) — free · advanced · English · 15 min · cloud-vendor flavour: embedded builder shipping production data/ML workloads with customers, Python and SQL depth expected · Phases 3, 5–6.
- [Databricks — AI Engineer, AI FDE (evergreen)](https://www.databricks.com/company/careers/professional-services-operations/evergreen---ai-engineer-ai-fde-8878949002) — free · advanced · English · 15 min · data-platform flavour: first-of-its-kind GenAI applications productionised with customers, RAG/agents/evals named explicitly · Phases 2–3, 6.
- [Microsoft — Principal Forward Deployed Engineer (Frontier Company)](https://apply.careers.microsoft.com/careers/job/1970393556939578-principal-forward-deployed-engineer-software-engineering-united-states-multiple-locations-multiple-locations) — free · advanced · English · 15 min · enterprise-software flavour at principal level: primary technical leader embedded with a strategic account, outcomes over tickets · Phases 5–6.

### Platform, course and book

- [Palantir — Getting started with Palantir (Foundry/AIP docs)](https://www.palantir.com/docs/foundry/getting-started) — free · intermediate · English · reference, dip in per concept · the platform the original FDEs deploy: ontology, data integration, delivering a use case; read for the operating model even if you never touch Foundry · Phases 3, 5.
- [AI Anytime — Forward Deployed AI Engineer course](https://community.aianytime.net/courses/forward-deployed-ai-engineer) — paid cohort (check current pricing on the page) · intermediate–advanced · English · 6 weeks at ~8 h/week per the page · scoping in the field, prototyping against messy customer data, integration, demos and handover, with a simulated-engagement capstone; new and niche, so weigh reviews before paying · Phases 4–6.
- [Forward Deployed Engineer, Step by Step (Eric W, Leanpub)](https://leanpub.com/fde-step-by-step) — paid ebook · intermediate · English · a weekend plus exercises · one complete fictional engagement from first call to signed handover, producing the thirteen artefacts (discovery notes, scope, eval report, runbook…) this guide's projects ask for; independent author, not employer-endorsed · Phases 4–6.

Already listed once elsewhere in the Atlas and directly relevant — read them there rather than duplicating: The Mom Test for discovery interviews ([AI Consultant](../business-applied/ai-consultant.md#learning-sources)), Hamel Husain on evals ([AI Engineer](../building-models/ai-engineer.md#learning-sources)), Anthropic's Building effective agents and the MCP introduction ([AI Agent Developer](ai-agent-developer.md#learning-sources)).

</details>

## Tools & stack

- **Languages/services:** Python and/or TypeScript/Java, FastAPI/Node-style APIs, SQL; whatever the customer already runs.
- **AI layer:** model APIs (provider-agnostic where possible), retrieval over permissioned data, tool/agent workflows with approval gates, MCP servers/connectors, eval and trace tooling.
- **Data:** ingestion pipelines, schema/data contracts, quality checks, lineage, retention/deletion controls.
- **Deployment:** customer's cloud account and CI/CD, containers, IaC, private networking, least-privilege identity, secrets management.
- **Operations:** dashboards for quality/latency/cost-per-success, alerts, runbooks, incident process, model/version change gates.
- **Engagement artefacts:** problem brief, scoped plan with acceptance criteria, ADR log, threat model, eval report, handover pack — versioned where the customer can keep them.

## Projects to build

Publish per project in engagement form: problem and workflow, constraints, scope (and out-of-scope), what shipped, eval/adoption evidence, security/operations notes, and what you would generalise for the next customer.

### 1. Beginner — Permission-aware document Q&A for a fictional customer

Build RAG over documents with per-user/group permissions, citations and refusal behaviour, framed as a deployment for one named (fictional) organisation with a real workflow.

- Acceptance criteria: identity/permission model proven by tests (no cross-boundary retrieval, including via prompt tricks); golden eval set with quality results and refusal cases; latency and cost-per-successful-answer measured; one-page executive brief plus operator-facing notes.
- Proves to an employer: the core enterprise AI pattern, built securely and measured honestly.

### 2. Intermediate — Integrated workflow against a hostile system

Extend Project 1 into a workflow that reads/writes a business system (ticketing/CRM/email-shaped) that duplicates, delays and corrupts records, with human approval for irreversible actions.

- Acceptance criteria: idempotent integration with retries/rate-limit handling proven under injected failures; data contract and quality checks; threat model (injection, exfiltration, excessive agency) with controls mapped; audit log and approval design; failure drill documented.
- Proves: integration and data judgement under customer-grade mess — the FDE differentiator.

### 3. Portfolio — Simulated end-to-end engagement with handover

Run one complete engagement on a realistic scenario: discovery (interview a practitioner or work from a detailed brief), scoped first slice, build, security review, deployment into a locked-down environment, adoption plan and handover to a "customer team" that can operate it without you.

- Acceptance criteria: discovery notes and problem brief; signed-off-style scope with success measure and out-of-scope list; production deployment behind private networking with least-privilege identity; eval report the customer can re-run; runbook, training notes and outcome metrics; generalisation memo — what was customer-specific, what should become product.
- Proves: the whole job, not just the coding — exactly what FDE interviews probe.

## GitHub repos & public artefacts to study

Study these as engagement artefacts — briefs, eval reports, decision records — not as copy-paste. (Links above; not repeated here to keep one canonical listing per source.)

- Employer postings above: read twenty current FDE/applied-AI postings and tally stack, vertical, travel and experience asks before choosing what to learn next.
- Palantir's public docs and careers pages: how the original Delta model describes outcomes, ownership and platform feedback.
- The a16z essay and FDE Council comparison: the economics and role boundaries you will be asked about in interviews.
- Your own three projects, written as engagement packs — the portfolio artefact hiring managers actually screen for.

## Certifications: worth it or skip?

Skip, as a rule: there is no recognised FDE certification, and the employers above screen on production engineering, customer evidence and decomposition judgement, not badges. A current cloud architect/ML certification can help only where a specific employer's customers or procurement require it (see the verified options on the [AI Solutions Architect](ai-solutions-architect.md#learning-sources) page) — and only after you have deployments it can validate. Money and months are better spent on Project 3 and interview practice.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `forward deployed engineer, FDE, FDSE, applied AI engineer, customer engineer, deployment engineer`. Read 20 postings and tally: employer type (AI lab, cloud/platform, startup, consultancy), vertical, stack, travel, experience floor, and whether the role owns production or stops at proof of concept — the title is used loosely.
- **CV/LinkedIn keywords (only ones you can defend):** forward deployed / applied AI engineering, production LLM systems, RAG, agents, MCP, evals, data pipelines, integration, cloud deployment, security review, stakeholder management, plus your stack and vertical.
- CV bullets need customer outcomes with your actual role stated: workflow shipped, adoption, quality/cost/latency measured, time saved — never claim a customer's results as solely yours, and never name a customer you may not name.
- **Interview question types:**
  - Decomposition: "A bank wants AI in claims handling. Where do you start?" (Workflow, data, permissions, first slice, success measure — little or no code.)
  - Coding: production-flavoured tasks in Python/TypeScript — APIs, data wrangling, debugging under time pressure.
  - System design at customer altitude: "Deploy an agent that can read tickets and issue refunds, inside this insurer's VPC." (Identity, approval, audit, evals, rollback.)
  - Customer scenario: "The demo worked, six weeks later nobody uses it. Diagnose." (Adoption barriers before more features.)
  - Stakeholder conflict: "The CIO wants full autonomy; compliance says no. The deadline is Friday. Go."
  - Product feedback: "Three customers asked for the same workaround. What do you tell product, and what do you build meanwhile?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

The FDE skill set productises well as an independent practice — you are selling a deployed outcome, not hours:

- **Deployment sprint (fixed scope):** one workflow, discovery to production in the client's environment, with eval report and handover pack; explicit out-of-scope list and kill/continue gate.
- **Pilot rescue:** diagnose why a stalled AI pilot never reached production or adoption, then fix the actual barrier — data, permissions, evals, workflow fit or trust.
- **Embedded build retainer:** part-time FDE for a startup whose enterprise customers need implementation the product team cannot staff.
- **Security-review readiness:** threat model, controls mapping and eval evidence so a client's AI system survives their own security/compliance process.
- Put data access, decision rights, IP ownership of what you build in their estate, and who operates it after you leave in writing before you start.

</details>

## Career progression

Typical growth: production/software engineer (or solutions/consulting engineer) → Forward Deployed Engineer (owns customer deployments) → senior/staff FDE or deployment lead (owns strategic accounts and other FDEs' engagements) → FDE manager/director, applied-AI leadership, product management, or founder — the role is a known founder pipeline because you see real customer problems up close. Adjacent moves: [AI Solutions Architect](ai-solutions-architect.md) (design altitude), [AI Consultant](../business-applied/ai-consultant.md) (advisory), [AI Product Manager](ai-product-manager.md) (owning the roadmap your field notes inform), [AI Engineer](../building-models/ai-engineer.md) (building the product itself). Seniority here is judgement across engineering, customer reality and commercial outcome.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Demo-ware: a polished proof of concept on clean data that dies on first contact with permissions, legacy systems and real users.
- Building what the executive asked for instead of what the workflow needs — discovery skipped, adoption zero.
- Scope without an out-of-scope list, so the engagement expands until it fails.
- Agents with write access and no approval/audit design, because the demo looked impressive.
- No eval set from real cases, so "quality" is anecdotes and every model change is a gamble.
- Shipping and leaving: no runbook, no trained champions, no owner — value evaporates when the FDE rotates off.
- Treating field work as bespoke forever: never generalising repeated workarounds into product feedback, so every deployment costs the same as the first.
- Claiming customer outcomes, names or numbers you cannot defend in an interview.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-23, sources verified.** Added 2026-12-23 as role 39 after a reader-gap check; shared sources live in the [shared source bank](../../shared/source-bank.md), role-specific sources above were checked on the date shown. Employer postings rotate — if one has closed, the employer's careers page is the current source of truth.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
