# AI Sales Engineer

> Category: **Business & applied** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Business & applied](README.md) › **AI Sales Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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
- [Public artefacts & case studies to study](#public-artefacts--case-studies-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

The technical partner in AI sales: demos, proofs of concept, integration answers and honest scoping so customers buy what will actually work. You win deals by reducing technical risk in public — and you protect the company by killing bad-fit deals early.

| Question | Answer |
|---|---|
| Best for | Technical people who like customers: presenting, discovery, building small proofs fast, and translating between engineers and buyers. |
| Not for you if | You dislike sales cycles, quotas-adjacent pressure, travel/demo days, or saying "our product can't do that" in front of a prospect. |
| Coding level | Medium — APIs, scripting, data wrangling, demo environments; production engineering is someone else's job. |
| Maths level | Low — pricing/usage estimation, basic metrics, reading evaluation results critically. |
| Difficulty | Medium — the craft is learnable; credibility under technical questioning is the bar. |
| Realistic time to job-ready | 4–9 months of consistent, project-based study (faster with B2B technical experience). |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Solutions Architect](../product-engineering/ai-solutions-architect.md), [AI Consultant](ai-consultant.md), [AI Marketing Specialist](ai-marketing-specialist.md) |

**Sales Engineer vs Consultant, in one line:** the Sales Engineer is *vendor-side and deal-bound* — prove this product fits this customer, honestly, before signature; the [AI Consultant](ai-consultant.md) is *buyer-side and vendor-neutral* — decide what is worth doing at all. Same demo skills, opposite incentives; know which chair you are in.

Honest risk note: AI products are demo-friendly and evaluation-hostile — a fluent demo can hide accuracy, data and integration problems that surface after signature, and churn/refunds follow. The durable sales engineer is the one prospects trust to show failure cases and scope limits; pure demo theatre is being automated and discounted.

## What this role does day to day

- **Discovery with account executives:** technical qualification — data sources, volumes, integrations, security requirements, success criteria, who signs off technically. Artifact: discovery notes with disqualifiers checked.
- **Tailored demos:** build demo flows around the prospect's workflow and data shape, with a narrative (problem → workflow → outcome), not a feature tour. Artifact: demo script + environment that survives live questions.
- **Proofs of concept (POCs):** scope a time-boxed test on the customer's cases with agreed success criteria, baselines and a decision date. Artifact: POC plan and results report, including failures.
- **Integration & architecture answers:** APIs, SSO, data residency, deployment options, rate limits, evaluation approach — with diagrams a customer's architect can review. Artifact: solution sketch with assumptions listed.
- **Security/compliance questionnaires:** coordinate accurate answers on data use, retention, subprocessors, SOC 2/ISO status; never improvise. Artifact: completed questionnaire with evidence links.
- **RFP/RFI responses:** technical sections that answer the question asked, flag non-compliance early, and avoid copy-paste promises.
- **Objection handling:** accuracy, hallucination, cost-per-task, build-vs-buy, competitor comparisons — with testable claims, not adjectives.
- **Handover to delivery:** scope, success criteria, risks and customer context documented so implementation does not re-discover them. Artifact: handover note the delivery team actually reads.
- **Feedback to product:** structured loss reasons, feature gaps with deal impact, demo/POC failure patterns.

Typical collaborators: account executives, product management, solutions architects (deeper design), security/legal, customer success/implementation, and the customer's technical evaluators, users and procurement.

## Skills map

### Must have — and what "good" looks like

- **Discovery:** structured questioning that surfaces workflow, data, constraints and decision process. "Good" = you find the disqualifier in week one, not month three.
- **Demo craft:** narrative demos tied to customer outcomes, handling live failure gracefully, showing limits deliberately. "Good" = the prospect sees their workflow, their edge cases and an honest error rate.
- **AI product literacy:** LLMs, RAG, agents, evaluation, cost/latency, failure modes — deep enough to be challenged by a customer's engineers. "Good" = you can design a POC test set that would expose your own product's weaknesses.
- **APIs & integration basics:** REST, auth, webhooks, data formats, SSO concepts, deployment models. "Good" = you can run a Postman collection against a sandbox and explain the integration path on a whiteboard.
- **Scripting & data wrangling:** Python/SQL/spreadsheets to prepare demo data, score POC outputs, estimate usage costs.
- **Commercial awareness:** qualification frameworks, deal stages, procurement, pricing models (seats, usage, outcomes) and their incentives.
- **Written precision:** POC criteria, RFP answers and handover notes that survive legal and delivery review.

### Should have

- Cloud fundamentals (one major cloud deeply enough to discuss architecture, security and cost).
- Security/compliance literacy: SOC 2, ISO 27001, GDPR basics, data-processing terms — knowing what to escalate.
- Competitive positioning without disparagement: testable differences, migration paths.
- Presentation and facilitation for mixed audiences (executives + engineers in one room).

### Nice to have

- Adjacent-role skills from: [AI Solutions Architect](../product-engineering/ai-solutions-architect.md), [AI Consultant](ai-consultant.md), [AI Product Manager](../product-engineering/ai-product-manager.md), [AI Automation Engineer](../product-engineering/ai-automation-engineer.md).
- A vertical specialism (healthcare, finance, legal, retail…) whose workflows and regulations you know cold.

### Keywords from real job posts

`sales engineer, solutions engineer, presales, solutions consultant, technical account, proof of concept, demo, discovery, RFP, API integration, GenAI, enterprise sales`

## Prerequisites

- Comfort presenting technical material to non-technical and technical audiences; this is the real gate.
- AI/LLM basics plus API fluency: see [Foundations](../../shared/foundations.md), especially LLM & GenAI basics and APIs, deployment & cloud basics.
- Enough scripting/data skill to build demo data and score outputs.
- Curiosity about how businesses buy: budgets, procurement, risk.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI Product Builder roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week. Compress Phase 1 if you already work in B2B tech.

### Phase 1 — AI product & API fluency (weeks 1–4)

- Learn: LLM/RAG/agent capabilities and limits, evaluation, cost/latency, REST APIs, auth, webhooks.
- Build: a demo environment for a fictional AI product (or a real open tool) with prepared data and a scripted flow.
- [ ] ✅ Checkpoint: You should now be able to demo a workflow, answer "how accurate is it and how do you know?", and show a failure case without flinching.

### Phase 2 — Discovery & qualification (months 2–3)

- Learn: discovery questioning, qualification frameworks, stakeholder mapping, technical disqualifiers.
- Build: discovery guides for two verticals, with sample answers and red flags; role-play recorded sessions.
- [ ] ✅ Checkpoint: You should now be able to run a 45-minute discovery that ends with success criteria, constraints and a clear next step — or a polite no.

### Phase 3 — POC design & measurement (months 3–5)

- Learn: test-set design, baselines, scoring rubrics, human review, POC scoping and decision criteria.
- Build: a full mock POC: plan, test set of 30+ cases, scored results, failure taxonomy, recommendation.
- [ ] ✅ Checkpoint: You should now be able to state a POC result as measured performance vs criteria — and recommend against purchase when the numbers say so.

### Phase 4 — Enterprise readiness (months 5–7)

- Learn: security questionnaires, SOC 2/ISO/GDPR basics, deployment/data-residency options, RFP craft, procurement stages.
- Build: a mock security/RFP response pack for your demo product, with evidence links and honest gaps.
- [ ] ✅ Checkpoint: You should now be able to survive a customer's security review meeting without improvising compliance claims.

### Phase 5 — Portfolio & interview readiness (months 6–9, overlapping)

- Package the three projects below; record a 10-minute demo; practise technical and commercial interview loops.
- [ ] ✅ Checkpoint: You should now be able to show a hiring manager your demo, POC report and discovery notes in 15 minutes — they can watch your demo, read your POC report and see discovery notes that show judgement — in 15 minutes.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) and [official docs](../../shared/sources/docs.md#official-docs) + the free presales community, API and sales resources below + mock POCs. Cost: time and small API usage.
- **Fastest path:** One presales intro, API fluency, then Project 1 demo + Project 2 POC with recorded role-plays. Skip deep cloud study until a target employer needs it.
- **Deep path:** Add the sales-engineering books, a cloud architecture certification, a vertical specialism and structured deal reviews.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs) and [governance](../../shared/sources/governance.md#governance) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Presales craft & community

- [PreSales Collective — Learn](https://www.presalescollective.com/learn) — free membership/community, paid programmes · all levels · English · ongoing · the largest presales practitioner community: resources, events and peer review of demo/discovery craft · Phases 2, 5.
- [PreSales Collective — Intro to Presales](https://www.presalescollective.com/programs/intro-to-presales) — free course · beginner · English · a few hours · structured entry to the role: discovery, demos, POCs, working with account executives · Phases 1–2.
- [*Mastering Technical Sales: The Sales Engineer's Handbook* — John Care, 4th ed. (2022)](https://blackwells.co.uk/bookshop/product/Mastering-Technical-Sales-by-John-Care/9781630818722) — paid book · beginner–intermediate · English · ~400 pages, read selectively · the standard handbook for the role's mechanics. Flagged: 2022 edition — craft durable, product examples dated · Phases 2–4.
- [*Great Demo!* (3rd ed., 2023) and *Doing Discovery* — Peter E. Cohan](https://greatdemo.com/learn/books/) — paid books · intermediate · English · per book · demo and discovery methodology focused on showing the end result early and qualifying rigorously; directly applicable to AI demos that over-promise · Phases 2–3.
- [MEDDICC — Resources](https://meddicc.com/resources) — free templates/guides, paid training · intermediate · English · per template · qualification framework (metrics, economic buyer, decision criteria/process…) used across enterprise sales; learn the language your account executives speak · Phase 2.
- [Challenger — The Challenger Sale book series](https://challengerinc.com/the-challenger-books/) — paid books/training · intermediate · English · per book · teach–tailor–take-control selling for complex B2B deals. Flagged: original research is from 2011 and vendor-sold — use the conversation craft, not the statistics · Phase 2.

### Technical fluency

- [Postman Academy — API Beginner path](https://academy.postman.com/path/api-beginner) — free · beginner · English · a few hours · hands-on REST/API testing fluency you will use in every integration conversation and POC · Phase 1.
- [AWS Certified Solutions Architect – Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/) — paid exam · intermediate · English (and other languages) · weeks of study · the most commonly requested cloud credential in enterprise presales; verified current. Worth it only if target employers run on AWS · Phase 4.
- [SOC 2 — Trust Services Criteria overview (arc42 quality model)](https://quality.arc42.org/standards/soc-2) — free · intermediate · English · 30 minutes · a clear, non-vendor explanation of what SOC 2 Type I/II and the trust criteria actually mean, so you answer questionnaires accurately · Phase 4.

### Sales process & evidence

- [HubSpot Academy — AI for Sales](https://academy.hubspot.com/courses/ai-for-sales) — free course · beginner · English · 2 lessons · how AI is used inside sales workflows (qualification, deal management); useful both as a learner and as a prospect's-eye view · Phase 1.
- [HubSpot — Sales Training](https://www.hubspot.com/sales/sales-training) — free courses/certifications · beginner · English · per course (hours) · inbound sales and sales-enablement fundamentals; the commercial grammar behind deal stages · Phase 2.
- [Gong Labs](https://www.gong.io/gong-labs) — free · intermediate · English · per study · conversation-intelligence research on what happens in sales calls. Flagged: vendor data from its own platform — read methodology, borrow hypotheses, not conclusions · Phases 2, 5.
- [Gong Blog](https://www.gong.io/blog) — free · all levels · English · per article · practitioner sales content; skim for discovery/objection patterns, discount the product promotion · Phase 5.

Start with Intro to Presales, Postman and Project 1. Recorded demo practice beats another sales book.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Demo/POC:** sandbox environments, demo-data generators, screen recording, a resettable demo tenant.
- **APIs & data:** Postman or equivalent, Python/SQL/spreadsheets for scoring and cost estimates.
- **Deal work:** CRM hygiene, call recording/review where permitted, RFP/questionnaire libraries with evidence links.
- **Communication:** diagramming for architecture sketches, concise one-page POC plans and results.

## Projects to build

For every project publish: customer profile, discovery notes, success criteria, measured results, failure cases and recommendation. That pack is your evidence.

### 1. Beginner — Recorded tailored demo with failure cases

Pick a real open AI tool or build a thin demo; script it for one vertical's workflow and record a 10-minute demo.

- Acceptance criteria: demo opens with the customer's problem and end result, not features; uses realistic data shapes; includes at least two edge/failure cases handled honestly; closes with measurable next step (POC criteria); a one-page demo script accompanies the recording.
- Proves to an employer: you can sell a workflow, not tour a UI.

### 2. Intermediate — Mock POC with scored test set

Run a time-boxed proof of concept for a fictional-but-realistic customer, on cases you create and label.

- Acceptance criteria: POC plan written before building (criteria, baseline, decision date, data rules); 30+ test cases scored against criteria; failure taxonomy with counts; cost-per-task estimate including human review; recommendation that follows the numbers, even if it is "not yet".
- Proves: you de-risk deals with evidence — the core hiring signal.

### 3. Portfolio — Enterprise readiness pack

For the same product, produce the artefacts enterprise deals actually require.

- Acceptance criteria: architecture/integration sketch with assumptions; security questionnaire answered accurately with gaps flagged (no invented certifications); RFP technical section answering a realistic brief; handover note for delivery with scope, risks and success criteria.
- Proves: you can carry a deal through technical, security and procurement scrutiny.

## Public artefacts & case studies to study

Study these as presales artefacts — structure, evidence, caveats — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- PreSales Collective resources: how practitioners structure discovery, demos and POCs.
- MEDDICC templates: how qualification is documented so deals do not drift.
- Gong Labs studies: how sales conversations are analysed — and how vendor data should be caveated.
- SOC 2 criteria overview: the exact language behind security questionnaires.

## Certifications: worth it or skip?

Selective. A cloud architecture certification (e.g. AWS Solutions Architect – Associate, verified current above) is worth it when target employers sell into that cloud and screen for it. Vendor product certifications matter once you join a vendor. Skip generic sales/AI certificates with no assessed demo, discovery or POC component; a recorded demo plus a scored POC report beats them.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `sales engineer AI, solutions engineer GenAI, presales consultant AI, solutions consultant`. Read 20 real postings and tally repeated requirements — note vertical, cloud and security demands.
- **CV/LinkedIn keywords (only ones you can defend):** presales, discovery, demos, proofs of concept, RFP/RFI, API integration, solution design, GenAI, RAG, evaluation, security questionnaires, MEDDICC, enterprise sales.
- CV bullets should carry numbers you measured: POC criteria met, demo-to-POC conversion in mock/real deals, evaluation accuracy on test sets. Never invent quota attainment or customer impact.
- **Interview topics and example question types:**
  - Demo exercise: present an unfamiliar product/workflow in 15 minutes, then handle hostile technical questions.
  - Discovery role-play: qualify a vague prospect; find budget, decision process and disqualifiers.
  - POC design: "The customer wants a pilot on their data. Scope it." (Criteria, data rules, baseline, decision date.)
  - Objections: "Your AI hallucinates / costs too much / we can build this ourselves." (Testable answers, honest limits.)
  - Security: "Can you guarantee our data is never used for training?" (Precise, evidence-based, escalate correctly.)
  - Commercial: "The deal is slipping and the AE wants you to promise a feature. What do you do?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Most sales engineers are employed by vendors, but the craft productises for startups and agencies (package by deal stage and technical depth; no prices quoted — they depend on market and deal size):

- **Fractional presales for AI startups:** discovery, demos and POCs for founders who cannot yet justify a full-time hire.
- **Demo & POC rebuild:** replace feature-tour demos with workflow narratives and scored POC templates.
- **RFP/security response support:** accurate technical sections and questionnaire packs with evidence libraries.
- **Partner/channel enablement:** train resellers' technical staff to demo and qualify honestly.
- Put confidentiality, competitor conflicts and "no misrepresentation" boundaries in writing; your reputation is the asset.

</details>

## Career progression

Typical growth: associate/junior sales engineer → sales/solutions engineer (owns deals technically) → senior/principal (strategic accounts, vertical lead) → presales leadership, solutions architecture, product management or founding a consultancy. Natural adjacent moves: [AI Solutions Architect](../product-engineering/ai-solutions-architect.md), [AI Consultant](ai-consultant.md), [AI Product Manager](../product-engineering/ai-product-manager.md), customer success leadership. Seniority here is credibility: technical depth, commercial judgement and honest scoping under quota pressure.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Feature-tour demos that never touch the customer's workflow or success criteria.
- POCs with no agreed criteria, baseline or decision date — they become free consulting.
- Promising accuracy, roadmap features or compliance status you have not verified.
- Hiding failure cases; the customer finds them in evaluation and trust collapses.
- Skipping technical qualification to keep the deal alive; late disqualifiers waste everyone's quarter.
- Demo data that looks nothing like the customer's data, so results do not transfer.
- Handing over nothing: delivery re-discovers scope, risks and criteria after signature.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
