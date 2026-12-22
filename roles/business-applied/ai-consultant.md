# AI Consultant

> Category: **Business & applied** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Business & applied](README.md) › **AI Consultant** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Helps organisations find valuable, feasible AI use cases, then scopes, pilots and measures them. Sells outcomes and judgement, not just tools: which problems are worth solving with AI, what "good enough" looks like, what it will cost to run, what could go wrong, and how everyone will know whether it worked.

| Question | Answer |
|---|---|
| Best for | People with a business, operations, product or domain background who like ambiguous problems, stakeholder interviews, numbers with caveats, and saying "don't build that" as often as "build this". |
| Not for you if | You want to write production code all day, avoid clients and workshops, or need a guaranteed job in a few weeks — this role is bought on trust and evidence, and both take time to accumulate. |
| Coding level | Low–Medium — enough to prototype, query data, read an API response and judge feasibility; you rarely own production systems. |
| Maths level | Low — estimation, percentages, base rates, simple ROI and sensitivity analysis; statistics literacy matters more than calculus. |
| Difficulty | Medium–Hard — the tools are easy to demo; the judgement, scoping and measurement are the hard part. |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with domain experience). |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Transformation Specialist](ai-transformation-specialist.md), [AI Solutions Architect](../product-engineering/ai-solutions-architect.md), [AI Automation Engineer](../product-engineering/ai-automation-engineer.md) |

**Consultant vs Transformation Specialist vs Solutions Architect vs Automation Engineer, in one line each:** the Consultant decides *what is worth doing and proves it in a pilot*; the [Transformation Specialist](ai-transformation-specialist.md) makes *the whole organisation actually adopt it* (training, workflows, champions, governance); the [Solutions Architect](../product-engineering/ai-solutions-architect.md) designs *the technical system* that will run it at scale; the [Automation Engineer](../product-engineering/ai-automation-engineer.md) *builds the workflow* that removes the manual steps. Small engagements blur all four; the deliverables below show where this role's centre of gravity sits.

Honest risk note: "AI consultant" is also the most hype-exposed title in this Atlas. Anyone can rebrand overnight, clients have been burned by demo-led pitches, and generic advice ("use ChatGPT for emails") is rapidly becoming free. The durable version of this role is narrow and evidenced: a domain you understand, pilots with baselines, and the willingness to recommend *against* AI where a form, a rule or a process fix is cheaper.

## What this role does day to day

- **Discovery interviews:** sit with the people who do the work, not only the people who buy. Map the current process, volumes, error costs, exceptions and the unofficial workarounds. Artifact: process map with volumes and pain points quantified.
- **Use-case triage:** score candidate use cases on value, feasibility, data readiness, risk and time-to-pilot; kill most of them in writing. Artifact: prioritised backlog with kill reasons, not just a wish list.
- **Feasibility and data checks:** inspect sample data, test whether documents/APIs/permissions actually exist, run a model on real examples and count failures. Artifact: feasibility note with sample-based evidence.
- **Pilot design:** define the smallest test that could change the decision — users, baseline, success metric, guardrails, human review, stop criteria. Artifact: one-page pilot charter.
- **Prototyping:** build or direct a thin prototype (prompt + retrieval over sample docs, extraction into a spreadsheet, a draft-and-approve workflow) to test the riskiest assumption first. Artifact: demo with failure cases shown, not hidden.
- **Business case:** estimate build/run costs (including human review time), benefits with ranges and assumptions, and the cost of doing nothing. Artifact: ROI model a finance person can argue with.
- **Vendor/tool evaluation:** compare build vs buy, run the same test set through shortlisted tools, check data-use terms, security and exit costs. Artifact: scored comparison on *your* cases, not vendor slides.
- **Stakeholder communication:** workshops, steering updates, plain-language explanations of limits ("it drafts; a human approves; here is the error rate we measured").
- **Handover:** pilot report with measured results, scale-up requirements, risks, and an explicit go / no-go / iterate recommendation.

Typical collaborators: client sponsor and process owners, frontline users, data/IT/security, legal/compliance, an engineer or architect for build feasibility, and a transformation/change lead when adoption — not the pilot — becomes the bottleneck.

## Skills map

### Must have — and what "good" looks like

- **Business analysis:** process mapping, requirements, stakeholder analysis. "Good" = you can restate a vague request ("AI for customer service") as a scoped problem with volumes, users, exceptions and a measurable outcome.
- **AI capability literacy:** what LLMs, RAG, agents, classification, forecasting and computer vision can and cannot do; failure modes (hallucination, stale retrieval, prompt injection, silent quality drift). "Good" = you predict where a proposed use case will break before the pilot proves it.
- **Evaluation thinking:** baselines, golden/test sets, error counting, human-review sampling. "Good" = every claim in your deck traces to a measured sample, with the sample size stated.
- **ROI and estimation:** cost per task (including review), benefit ranges, sensitivity to adoption and accuracy. "Good" = your model shows which assumption the decision actually hinges on.
- **Workshop and interview craft:** structured discovery, separating symptoms from causes, managing the loudest voice in the room. "Good" = frontline staff tell you things they did not tell their own managers.
- **Prototyping fluency:** prompt design, no/low-code tools, spreadsheets, basic APIs and data wrangling. "Good" = you can test a use case on real examples within days, without waiting for an engineering team.
- **Risk and governance basics:** data privacy, confidentiality, human oversight, when regulation applies. Start from the governance sources in the [source bank](../../shared/sources/governance.md#governance). "Good" = you flag the legal/security conversation early instead of discovering it at procurement.

### Should have

- A domain specialism (healthcare operations, legal workflows, retail, manufacturing, public sector…) — depth here is the main defence against generic competition.
- Change-management literacy: adoption curves, champions, training needs — enough to hand over cleanly to a [Transformation Specialist](ai-transformation-specialist.md).
- Technical architecture literacy: APIs, identity/permissions, integration patterns, build-vs-buy trade-offs, enough to challenge a vendor or brief an [architect](../product-engineering/ai-solutions-architect.md).
- Data skills: SQL/spreadsheet analysis, data-quality assessment, reading a dashboard critically.

### Nice to have

- Adjacent-role skills from: [AI Product Manager](../product-engineering/ai-product-manager.md), [AI Solutions Architect](../product-engineering/ai-solutions-architect.md), [AI Automation Engineer](../product-engineering/ai-automation-engineer.md), [Data Analyst](../data/data-analyst.md).
- Public writing, talks or case studies in your niche; a network that sends you problems before they become job posts.

### Keywords from real job posts

`AI consultant, GenAI consultant, AI strategy, AI adoption, use-case discovery, AI pilot, proof of concept, ROI, change management, AI transformation, responsible AI`

## Prerequisites

- Some exposure to how organisations actually work — operations, product, sales, support, a profession — is worth more here than advanced maths. If you have none, get close to a real workflow first (a job, volunteering, a family business) and study it.
- AI/LLM basics and evaluation intuition: see [Foundations](../../shared/foundations.md), especially LLM & GenAI basics and Communication & portfolio.
- Spreadsheet fluency and basic data handling; light Python or no-code prototyping helps but is not the gate.
- Writing: short, structured documents that busy people can act on.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Product Manager roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week. Compress Phase 1 if you already use AI tools professionally; never compress the measurement phases.

### Phase 1 — AI capability literacy (weeks 1–4)

- Learn: how LLMs work at a working level, RAG, agents, fine-tuning vs prompting, evaluation, costs/latency, main failure modes and risks.
- Build: a personal test set of 30+ tasks from one workflow you know; run them through two tools/models and score the outputs.
- [ ] ✅ Checkpoint: You should now be able to explain, without hand-waving, why a demo that works on five examples can still fail in production — and show your own scored examples as evidence.

### Phase 2 — Business analysis and discovery (months 2–3)

- Learn: process mapping, stakeholder interviews, requirements, value/feasibility scoring, estimation and ROI modelling.
- Build: a discovery report on a real or realistic organisation (anonymised): process map, quantified pain points, 8–12 candidate use cases scored, with kill reasons.
- [ ] ✅ Checkpoint: You should now be able to turn "we should use AI" into a prioritised backlog where every item has an owner, a volume, a baseline and a reason it survived triage.

### Phase 3 — Pilots and measurement (months 3–5)

- Learn: pilot design, baselines, golden sets, human-review workflows, guardrails, success/stop criteria, reading vendor claims critically.
- Build: run one pilot end to end on sample/real data: charter, prototype, measured results, failure taxonomy, go/no-go report.
- [ ] ✅ Checkpoint: You should now be able to state a pilot's result as "X% of cases handled to standard, Y minutes of review per case, top three failure types" — and defend the numbers.

### Phase 4 — Domain depth and governance (months 5–8)

- Learn: your chosen sector's workflows, vocabulary, regulation and data constraints; privacy, security review, procurement and vendor evaluation.
- Build: a sector playbook: typical use cases, data sources, risks, evaluation patterns and reference architecture options.
- [ ] ✅ Checkpoint: You should now be able to walk into a discovery session in your sector and ask the questions that reveal data, permission and adoption problems early.

### Phase 5 — Portfolio and positioning (months 8–10, overlapping)

- Package the three projects below as case studies; write publicly about one measured pilot (including what failed); practise case interviews.
- [ ] ✅ Checkpoint: A prospective client/employer can see, in 10 minutes, a problem you scoped, a pilot you measured and a recommendation you defended — including one where you advised against building.

### Phase 6 — First engagements and specialisation (months 10–12+)

- Take small, fixed-scope work (audit, pilot, vendor evaluation) before selling transformation programmes; deepen the niche that actually buys.
- [ ] ✅ Checkpoint: You should now be able to name your buyer, their recurring expensive problem, and the evidence that your pilot format de-risks it.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) and [governance](../../shared/sources/governance.md#governance) + the free reports and newsletter below + your own pilots on real workflows. Cost: time; the scarce input is access to real problems, so borrow them (volunteer, internal projects, a local business).
- **Fastest path:** One non-technical AI course, one book on AI-and-work, then straight into Project 1 and 2 with measurement discipline. Skip tool tourism.
- **Deep path:** Add the economics and strategy reading below, a domain specialism, and repeated pilot cycles with published post-mortems.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [governance](../../shared/sources/governance.md#governance) and [blogs & newsletters](../../shared/sources/blogs-newsletters.md#blogs--newsletters) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [AI for Everyone (DeepLearning.AI)](https://www.deeplearning.ai/courses/ai-for-everyone) — paid certificate · beginner, non-technical · English · ~7 hours over 4 modules · Andrew Ng's map of what AI can/can't do, building AI projects and AI in organisations; the fastest shared vocabulary with executives · Phase 1.
- [Google AI Essentials](https://grow.google/ai-essentials) — paid via Coursera, Google certificate · beginner · English · 5 modules, under ~10 hours · hands-on productivity use cases and responsible-use basics; useful as the "what staff can do today" baseline in client conversations · Phase 1.
- [OpenAI Academy — expanding learning paths](https://openai.com/index/expanding-openai-academy-with-new-learning-paths/) — free courses with assessed badges · beginner–intermediate · English · ~1–3 hours per course · vendor-run paths for applying AI at work, scoping solutions and leading adoption; useful both for your own fluency and as a model for client enablement — remember it teaches one vendor's stack · Phases 1–2.

### Books

- [*Co-Intelligence* — Ethan Mollick (Portfolio, 2024)](https://www.penguinrandomhouse.com/books/741805/co-intelligence-by-ethan-mollick/) — paid book · all levels · English · 256 pages · the clearest practitioner account of working *with* AI (centaur/cyborg patterns, jagged frontier); directly reusable in workshops · Phases 1–2.
- [*Prediction Machines*, updated & expanded edition — Agrawal, Gans & Goldfarb (2022)](https://blackwells.co.uk/bookshop/product/Prediction-Machines-by-Ajay-Agrawal-Joshua-Gans-Avi-Goldfarb/9781647824679) — paid book · intermediate · English · ~280 pages · AI as cheap prediction: where value moves, what complements matter, why workflows — not models — decide ROI. Flagged: 2022 edition, pre-dates the current agent wave; the economics still hold · Phases 2, 4.
- [The Mom Test (Rob Fitzpatrick)](https://www.momtestbook.com/) — paid book · all levels · English · a weekend · discovery-interview craft: ask about specific past behaviour instead of collecting polite opinions about your idea · Phases 2, 6.

### Reports & official guidance

- [Stanford HAI — The 2026 AI Index Report](https://hai.stanford.edu/ai-index/2026-ai-index-report) — free · intermediate · English · skim the takeaways, dip into chapters · data-driven view of technical progress, investment, adoption and policy; your antidote to vendor statistics. Annual report — always quote the latest edition, not last year's figures · Phases 1, 4.
- [Anthropic Economic Index report: Undercurrents (Dec 2026)](https://www.anthropic.com/document/economic-index-december-2026-report) — free · intermediate · English · ~1 hour skim · evidence on how AI is actually used in work, from a model provider; read as primary data with an obvious interest, and compare against independent sources · Phase 4.
- [McKinsey — Agentic AI advances (chart, Jan 2026)](https://www.mckinsey.com/featured-insights/charts/agentic-ai-advances) — free · all levels · English · 15 minutes · a small, citable window into enterprise survey findings on agentic AI; useful for calibrating client expectations, not as proof of ROI · Phase 4.
- [Deloitte — State of Generative AI in the Enterprise](https://www.deloitte.com/uk/en/issues/generative-ai/state-of-generative-ai-in-enterprise.html) — free · all levels · English · 30–60 minutes · enterprise adoption survey series. Flagged as dated (2024 series): use for the shape of adoption barriers, not current numbers · Phase 4.
- [OECD AI Principles](https://www.oecd.org/en/topics/ai-principles.html) — free · all levels · English (multilingual site) · 30 minutes · the widely referenced principles (adopted 2019, updated 2024) behind many corporate responsible-AI policies; pair with the EU AI Act / NIST AI RMF in the [source bank](../../shared/sources/governance.md#governance) · Phase 4.
- [McKinsey — The state of AI in 2026: On the road to ROI](https://www.mckinsey.com/~/media/mckinsey/business%20functions/quantumblack/our%20insights/the%20state%20of%20ai/the-state-of-ai-in-2026-on-the-road-to-roi.pdf) — free · intermediate · English · skim · current enterprise scaling/returns survey evidence for calibrating ROI claims; self-reported survey, read as such · Phase 4.

### Practitioner writing & research hubs

- [One Useful Thing — Ethan Mollick](https://www.oneusefulthing.org/) — free with paid tier · all levels · English · weekly, 10 minutes each · experiments and evidence on AI at work and in education, written for practitioners; a steady source of workshop material · Phases 1–6.
- [MIT Sloan Management Review — Artificial Intelligence and Business Strategy](https://sloanreview.mit.edu/big-ideas/artificial-intelligence-business-strategy) — partly paywalled · intermediate–advanced · English · per article · management research on AI strategy and organisational change, including MIT SMR–BCG enterprise research; slower and more rigorous than vendor blogs · Phases 4–5.

Start with one course, *Co-Intelligence*, and Project 1. Reports are for calibration; measured pilots are what clients pay for.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Discovery & analysis:** process-mapping/diagramming tools, spreadsheets for volumes and ROI models, interview notes you can search.
- **Prototyping:** a frontier chat model, a document-Q&A/RAG tool, no/low-code automation, basic API clients; enough Python/SQL to inspect data.
- **Evaluation:** a test-set spreadsheet or eval tool, scoring rubrics, human-review sampling sheets.
- **Delivery:** slide/docs tooling for charters and reports, a shared workspace clients can actually open, versioned deliverables.

## Projects to build

For every project publish (anonymised where needed): problem, baseline, method, sample size, measured result, failure cases, limits and recommendation. That write-up is your evidence.

### 1. Beginner — Use-case triage for one real workflow

Pick one organisation or team you can observe (a local business, a club, your own workplace with permission). Interview 3+ people, map one process, and score 8–12 candidate AI use cases.

- Acceptance criteria: process map with volumes/time/error costs; each candidate scored on value, feasibility, data readiness and risk; at least half killed with written reasons (including one "no AI needed" fix); top candidate has an owner, baseline and pilot sketch.
- Proves to an employer/client: you can find and prioritise problems instead of selling a tool looking for a problem.

### 2. Intermediate — Measured pilot with a go/no-go report

Run the top use case from Project 1 (or equivalent) as a time-boxed pilot on real/sample data with human review.

- Acceptance criteria: pilot charter written before building (users, baseline, metric, guardrails, stop criteria); test set of 30+ representative cases scored before/after; failure taxonomy with counts; cost-per-task including review time; explicit go / no-go / iterate recommendation with scale-up requirements.
- Proves: you can de-risk an AI investment with evidence — the core hiring/buying signal for this role.

### 3. Portfolio — Vendor/build-vs-buy evaluation on your own test set

Take one use case and evaluate 2–3 options (build with APIs, buy a product, do nothing/process fix) against the same test cases and criteria.

- Acceptance criteria: identical test set and rubric for every option; data-use, security, integration and exit-cost checks documented; total cost model with assumptions and sensitivity; recommendation that names what would change your mind.
- Proves: independent judgement — you are not a reseller in disguise.

## Public artefacts & case studies to study

Study these as consulting artefacts — structure, evidence, caveats — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- The Stanford AI Index and Anthropic Economic Index: how adoption claims are sourced, sampled and caveated.
- McKinsey/Deloitte enterprise surveys: how executives frame adoption — and where survey optimism diverges from measured pilots.
- Mollick's newsletter experiments: how to design a small, honest test of an AI claim and report the failures.
- OECD AI Principles plus the governance sources in the [source bank](../../shared/sources/governance.md#governance): the language clients' legal teams will use.

## Certifications: worth it or skip?

Mostly skip generic "AI consultant" certificates — clients buy evidence, references and domain knowledge. A cloud/vendor AI certification is worth it only when target employers (consultancies, partners) explicitly require it for staffing or partner status, and only on the stack your clients use. A recognised change-management or project credential can help for transformation-adjacent roles; it does not substitute for a measured pilot.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI consultant, GenAI consultant, AI strategy consultant, AI adoption lead`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus. Note how many ask for a domain, pilots and measurement vs only "prompt engineering"; target the former.
- **CV/LinkedIn keywords (only ones you can defend):** AI strategy, use-case discovery, AI pilots/proofs of concept, ROI modelling, evaluation, RAG, agents, responsible AI, change management, stakeholder workshops, vendor evaluation, process mapping, data readiness.
- CV bullets should carry numbers you measured: cases scored, error-rate change, review minutes saved, pilot decision reached. Never invent client impact; label portfolio pilots as portfolio pilots.
- **Interview topics and example question types:**
  - Case: "A retailer wants AI everywhere. Where do you start?" (Discovery, triage, one pilot, baseline, kill criteria.)
  - Measurement: "The pilot demo impressed the CEO. How do you decide whether to scale?" (Test set, failure counts, review cost, adoption.)
  - Judgement: "When would you recommend *against* AI?" (Rules/forms/process fixes, risk, data quality, unit economics.)
  - Risk: "The use case touches customer data and automated decisions. What do you check first?"
  - Commercial: "How do you price/scope a first engagement so both sides can say no cheaply?"
  - Domain: "What breaks first when AI meets [sector] workflows, and how would you test for it?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a decision, not a deck. Productised offers that fit this role (package by scope, data access and risk — not by hours alone; no prices are quoted here because they depend on market, sector and liability):

- **AI opportunity audit (fixed scope):** interviews, process map, scored use-case backlog with kill reasons, one pilot charter. Deliverable ends with a decision meeting, not a 90-slide deck.
- **Pilot sprint:** one use case, time-boxed, with baseline, test set, human review and a go/no-go report. The natural follow-on to the audit.
- **Vendor evaluation:** same-test-set comparison of shortlisted tools, including data/security/exit checks and total cost.
- **Fractional AI advisor (retainer):** monthly triage of new requests, pilot reviews and governance checks for a leadership team — only after a pilot has built trust.
- Put data-use, confidentiality, IP and "advice vs implementation" boundaries in writing before starting; be explicit about what you will not guarantee (model behaviour, regulatory outcomes, savings you do not control).

</details>

## Career progression

Typical growth: analyst/associate consultant → AI consultant (owns discovery and pilots) → senior/principal (owns sector, client relationship, programme decisions) → practice lead, head of AI, or founder of a niche consultancy. Natural adjacent moves: [AI Transformation Specialist](ai-transformation-specialist.md) (adoption at scale), [AI Product Manager](../product-engineering/ai-product-manager.md), [AI Solutions Architect](../product-engineering/ai-solutions-architect.md), [AI Ethics, Policy & Compliance Specialist](../safety-governance/ai-ethics-policy-compliance-specialist.md). Seniority here is mostly judgement under commercial pressure: scoping, measurement and honest noes.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Selling the tool first: arriving with a platform and hunting for a problem it fits.
- Demo-led pilots: five cherry-picked examples, no baseline, no failure count, then surprise at scale.
- Ignoring human review cost: the model is cheap; the checking, exceptions and rework are the real unit cost.
- Skipping data/permissions reality: the documents exist, but nobody may legally or practically feed them to the model.
- ROI theatre: benefits with no ranges, no adoption assumption and no cost of doing nothing.
- Generic positioning: "AI for any business" competes with everyone, including free advice; a sector and a measured pilot do not.
- Promising transformation when you sold a pilot: adoption, training and workflow redesign are a second job — staff it or hand it over explicitly.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
