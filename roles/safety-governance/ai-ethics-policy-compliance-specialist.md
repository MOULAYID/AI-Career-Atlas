# AI Ethics, Policy & Compliance Specialist

> Category: **Safety & governance** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Safety & governance](README.md) › **AI Ethics, Policy & Compliance Specialist** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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
- [GitHub repos to study](#github-repos-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

Translates laws, standards and ethical principles into practical rules for building and buying AI: risk classification, documentation, audits and accountability.

| Question | Answer |
|---|---|
| Best for | People who like reading primary sources (laws, standards, regulator guidance), mapping them to real systems, and writing rules engineers and buyers can actually follow. |
| Not for you if | You want to train models or do alignment research, or you dislike documentation, deadlines set by regulators, and saying "this use case is not allowed as designed". See [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md) instead. |
| Coding level | Low–Medium |
| Maths level | Low |
| Difficulty | Medium–Hard |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Transformation Specialist](../business-applied/ai-transformation-specialist.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Legal AI Specialist](../industry-specialists/legal-ai-specialist.md) |

**Ethics/Policy/Compliance vs Safety/Alignment vs QA/Red Teamer, in one line each:** this role asks *what must we document, classify, disclose and be accountable for so this system may be used?* The [Safety & Alignment Researcher](ai-safety-alignment-researcher.md) asks *can the model itself be made to behave as intended?* The [QA/Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md) asks *where does this product break in practice?* You will commission work from both; you are not a substitute for either — and none of the three is a substitute for qualified legal advice.

## What this role does day to day

- **AI inventory and risk classification:** find every AI system in use (including shadow tools and vendor features), record purpose, data, users and decision impact, and classify each against the applicable regime. Artifact: a living AI register, not a one-off spreadsheet.
- **Translating duties into controls:** a legal duty (risk management, data governance, human oversight, transparency, record-keeping) becomes an owner, a process step, an evidence artefact and a review cadence. Artifact: control matrix mapping duty → control → evidence.
- **Impact and risk assessments:** structured assessment of a proposed use — affected people, foreseeable misuse, bias and safety risks, mitigations, residual risk, go/no-go recommendation. Artifact: signed assessment with dissent recorded, not smoothed away.
- **Documentation review:** model cards, datasheets, technical documentation, vendor questionnaires; checking that claims match evidence and that limitations are stated where users will see them.
- **Procurement and vendor due diligence:** contract clauses on data use, training on customer data, subprocessors, audit rights, incident notification and exit/deletion — asked *before* signature, not after an incident.
- **Policy and training:** acceptable-use rules staff can follow, role-specific guidance (what may go into which tool), and training that uses the company's real workflows.
- **Audit and incident readiness:** evidence packs an auditor can follow, complaint/appeal routes for affected people, incident playbooks, and post-incident reviews that change controls.
- **Stakeholders:** legal/privacy (interpretation), engineering/data (feasibility), product (scope trade-offs), procurement (vendor leverage), HR/works councils where employee monitoring is involved, and regulators/auditors (evidence).

> **Scope honesty:** this role prepares compliance work and spots issues; it does not provide legal advice unless the person is qualified and engaged as a lawyer in the relevant jurisdiction. Dates and duties in AI law change — always check the current consolidated text and regulator guidance before advising a decision.

## Skills map

### Must have — and what "good" looks like

- **Primary-source reading:** regulations, standards and regulator guidance read directly, with article/section-level precision. "Good" = you cite the duty, its scope, who bears it (provider vs deployer), and its application date — and you know which parts are still guidance, not law.
- **Risk classification judgement:** applying risk tiers to messy real systems, including general-purpose models embedded in products. "Good" = your classification memo states assumptions and what fact would change the tier.
- **Control design:** turning duties into owners, steps and evidence. "Good" = an auditor can trace one system from register entry to assessment to test evidence to approval without asking you.
- **Documentation craft:** registers, assessments, model/dataset documentation, policies people actually read.
- **AI literacy:** how ML/LLM systems fail (bias, hallucination/confabulation, data leakage, drift, prompt injection) well enough to ask engineers the right questions. See [Foundations](../../shared/foundations.md).
- **Stakeholder communication:** explaining a prohibition and a proportionate alternative in the same conversation.

### Should have

- Data-protection fluency (lawful basis, DPIAs, special-category data, automated-decision safeguards) alongside AI-specific rules.
- Standards literacy: management-system thinking (plan-do-check-act), conformity assessment, audit evidence.
- Vendor-risk and contract-clause basics; security basics for AI systems.
- Spreadsheet/data skills to maintain a register and report compliance status honestly (including overdue items).

### Nice to have

- Adjacent-role skills from: [AI Transformation Specialist](../business-applied/ai-transformation-specialist.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Legal AI Specialist](../industry-specialists/legal-ai-specialist.md).
- Sector depth (health, finance, employment, education) where AI duties stack on sector regulation.
- Public writing: plain-language explainers of new duties, with dates and sources.

### Keywords from real job posts

`AI governance, AI compliance, responsible AI, AI risk management, EU AI Act, AI policy, model risk governance, AI assurance, algorithmic accountability`

## Prerequisites

- AI literacy plus careful reading; coding depth is secondary — see [Foundations](../../shared/foundations.md) and the [source bank governance sources](../../shared/sources/governance.md#governance).
- Comfort with legal/regulatory text, or a plan to build it: this role reads primary sources weekly.
- A sector or function anchor helps (privacy, risk, audit, legal operations, product) — most employers hire governance into an existing accountability structure.
- No law degree is a universal gate, but know exactly where your competence ends and qualified counsel begins.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI Red Teaming roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week. Regulation dates move; the skill is checking the current text, not memorising a timeline.

### Phase 1 — AI literacy and the governance landscape (weeks 1–6)

- Learn: how ML/LLM systems work and fail; the difference between law, standards, voluntary frameworks and ethics principles; who the main regulators and standard-setters are.
- Build: a one-page map of the regimes that would apply to a fictional company you invent, with sources and dates.
- [ ] ✅ Checkpoint: You should now be able to explain, for one AI use case, which obligations are legal duties, which are voluntary, and which are merely good practice.

### Phase 2 — The core frameworks in depth (months 2–4)

- Learn: EU AI Act structure (risk tiers, provider/deployer duties, transparency, general-purpose AI), NIST AI RMF functions, ISO/IEC 42001 management-system approach, data-protection overlap.
- Build: classify five realistic systems (hiring tool, credit scoring, support chatbot, medical triage aid, content recommender) with a written rationale each.
- [ ] ✅ Checkpoint: You should now be able to defend a classification against a sceptical product manager, citing the text and naming the fact that would change your answer.

### Phase 3 — Assessments and documentation (months 3–6)

- Learn: impact-assessment method, model cards, datasheets, technical documentation, human-oversight design, bias/fairness testing concepts and their limits.
- Build: a full assessment pack for one system: register entry, impact assessment, control matrix, documentation review, residual-risk statement.
- [ ] ✅ Checkpoint: You should now be able to hand your pack to a stranger and have them reconstruct why the system was approved, with what conditions.

### Phase 4 — Vendor, procurement and audit readiness (months 5–8)

- Learn: vendor due-diligence questions, contract clauses, evidence quality, audit sampling, incident and complaint handling.
- Build: a vendor questionnaire plus a worked example scoring two fictional vendors, including a rejection rationale.
- [ ] ✅ Checkpoint: You should now be able to say what evidence would make you block a purchase, and what contractual term would unblock it.

### Phase 5 — Operating a governance programme (months 7–10)

- Learn: governance operating models, RACI, metrics that resist gaming (overdue assessments, exception ageing, incident recurrence), training design, regulatory-change monitoring.
- Build: a 90-day governance plan for your fictional company with owners, cadences and a dashboard mock-up using invented-but-labelled data.
- [ ] ✅ Checkpoint: You should now be able to explain how your programme detects its own failure — the shadow tool, the stale register, the rubber-stamped assessment.

### Phase 6 — Portfolio and job readiness (months 9–12, overlapping)

- Polish the three projects below, write two plain-language explainers with primary sources, practise classification and stakeholder-conflict interviews.
- [ ] ✅ Checkpoint: You should now be able to show a hiring manager your judgement — classifications, trade-offs, dissent handling — not only your checklist.

## Three ways to learn this role

- **Free-only path:** [Source bank governance](../../shared/sources/governance.md#governance) + [courses](../../shared/sources/courses.md#courses) + the free primary sources below, building the three projects. Cost: your time; standards texts themselves are often paid — learn their structure from official overviews first.
- **Fastest path:** One structured governance course, then Project 2 (assessment pack), then vendor/audit project, then targeted interview prep.
- **Deep path:** Add the ethics/policy literature below, a sector specialisation, and a public explainer series tracking one regime's implementation as guidance appears.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [governance](../../shared/sources/governance.md#governance), [courses](../../shared/sources/courses.md#courses) and [blogs & newsletters](../../shared/sources/blogs-newsletters.md#blogs--newsletters) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Law, standards & official frameworks

- [EU AI Act — Regulation (EU) 2024/1689, EUR-Lex consolidated text](https://eur-lex.europa.eu/legal-content/EN-ES/ALL/?uri=CELEX:32024R1689) — free · intermediate–advanced · EU languages · reference, read by article · the legal text itself; start from the Commission overview in the [source bank — governance](../../shared/sources/governance.md#governance), then verify every duty and date here. Application dates have been amended since adoption — check the current consolidated version before relying on any timeline · Phases 2–6.
- [NIST AI 600-1 — Generative AI Profile (PDF)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) — free · intermediate · English · a day to read, reference after · companion to the NIST AI RMF (in the [source bank — governance](../../shared/sources/governance.md#governance)) naming generative-AI risks and suggested actions by function; voluntary guidance, not law. Published July 2024 — check for revisions · Phases 2–5.
- [ISO/IEC 42001 — AI management systems (ISO overview)](https://www.iso.org/artificial-intelligence/ai-management-systems) — free overview, standard itself paid · intermediate · English (overview) · 1–2 hours · the certifiable AI management-system standard (2023); learn its structure and audit logic here before anyone buys the text or a certificate · Phases 2, 5.
- [OECD AI Principles — accountability principle page](https://oecd.ai/en/dashboards/ai-principles/P6) — free · beginner–intermediate · English · under an hour, with linked material · intergovernmental principles that shaped later law; useful for the "why" behind duties and for non-EU comparisons · Phase 1.
- [UNESCO Recommendation on the Ethics of Artificial Intelligence](https://www.unesco.org/ethics-ai/en/recommendation) — free · beginner–intermediate · multiple languages · 1–2 hours · adopted 2021; non-binding global ethics framework — read it as values context, never as a compliance duty. Dated by design; pair with current law · Phase 1.
- [ICO — AI and data protection session material (PDF)](https://ico.org.uk/media2/l1ucleh4/ai-data-protection-and-the-public-sector-session-2-ai-and-data-protection.pdf) — free · intermediate · English · 1–2 hours · UK regulator material on the data-protection side of AI; core ICO AI guidance dates from 2023 and has been under review after later UK data-law changes, so verify current ICO guidance before relying on specifics · Phases 2–3.

### Courses & certification literacy

- [University of Helsinki — Ethics of AI course unit](https://studies.helsinki.fi/courses/course-unit/otm-ec53e9c8-d467-4ed9-86ca-615eecab018d/TKT21031?cpId=hy-lv-77) — free MOOC route (check current implementation) · beginner–intermediate · English/Finnish · ~2 credits of study · structured ethics concepts — accountability, transparency, fairness, privacy — without assuming a technical background · Phase 1.
- [BlueDot Impact — AGI Strategy course](https://bluedot.org/courses/agi-strategy) — free cohort course · intermediate · English · ~25 hours over 5 days or 5 weeks (per course page when checked) · governance/strategy perspective on advanced AI; useful context for policy roles, not a compliance qualification · Phases 1, 5.
- [IAPP — AI Governance Professional (AIGP) Candidate Handbook (PDF)](https://prod.iapp.org/media/pdf/certification/IAPP_AIGP_Candidate_Handbook_FINAL-updated10.31.23.pdf) — free handbook, exam paid · intermediate · English · 1 hour to assess fit · the exam blueprint tells you what employers who ask for AIGP think the job is; handbook file is dated 2023, so confirm the current handbook and exam status on IAPP's site before paying · Phase 6.

### Methods: assessments & documentation

- [AI Now Institute — Algorithmic Impact Assessments](https://ainowinstitute.org/publications/algorithmic-impact-assessments-toward-accountable-automation-in-public-agencies) — free · intermediate · English · 2–3 hours · foundational 2018 framework for assessing automated systems in public agencies; dated — methods and law have moved on — but still the clearest statement of why assessment must involve affected people · Phase 3.
- [Datasheets for Datasets (Communications of the ACM)](https://cacm.acm.org/research/datasheets-for-datasets/) — free · intermediate · English · ~1 hour · the dataset-documentation template behind much current practice: motivation, composition, collection, uses, distribution, maintenance · Phase 3.
- [Model Cards for Model Reporting (arXiv HTML)](https://arxiv.org/html/1810.03993) — free · intermediate · English · ~1 hour · the original model-card proposal (2019): intended use, performance across groups, limitations; dated as a paper, current as a practice — compare with what vendors actually publish · Phase 3.

### Research & community

- [Alan Turing Institute — Make algorithmic systems fair, transparent, and ethical](https://www.turing.ac.uk/research/challenges/make-algorithmic-systems-fair-transparent-and-ethical) — free · intermediate · English · browse per project · UK national institute's work on fairness, transparency and auditing; a source of methods and explainers grounded in public-sector practice · Phases 3–5.

Start with the Commission overview and NIST profile in the source bank, one classification exercise, and Project 1. Memorising article numbers is rarely the bottleneck; defensible judgement is.

</details>

## Tools & stack

- **Register & evidence:** a structured AI register (spreadsheet is fine to start; GRC platforms later), document control with versions and owners, evidence links instead of screenshots.
- **Assessment templates:** impact-assessment, classification-memo and control-matrix templates you adapt per regime — never copy a template's conclusions.
- **Documentation standards:** model cards, datasheets, technical-documentation checklists mapped to the duties that require them.
- **Monitoring:** regulatory-change tracking from primary sources, exception/overdue reporting, incident and complaint logs.
- **AI literacy tools:** enough hands-on LLM/ML exposure ([source bank — courses](../../shared/sources/courses.md#courses)) to test vendor claims yourself at small scale.

## Projects to build

For every project publish: scope, sources with dates, method, assumptions, decision, residual risk, and limits. Label fictional data as fictional. That pack is your evidence.

### 1. Beginner — AI inventory and classification exercise

Invent a mid-size company (or use a public-sector body's published services) and build its AI register: at least eight systems, each classified with rationale.

- Acceptance criteria: every entry has purpose, data, users, decision impact, owner and classification; at least two borderline cases argued both ways; duties cited to primary sources with application-date caveats; a "shadow AI" discovery method described.
- Proves to an employer: you can find the systems and classify them defensibly — the entry-level core of the job.

### 2. Intermediate — Full impact-assessment pack

Take one higher-risk system from Project 1 and produce the complete pack: impact assessment, control matrix, documentation review, human-oversight design, transparency wording for affected people, residual-risk statement.

- Acceptance criteria: affected groups and foreseeable misuse named; bias/safety evidence requested from the vendor/engineering listed with acceptance thresholds; oversight is real (who can override, with what information, in what time); dissent and open questions recorded; go/no-go recommendation with conditions.
- Proves: you can run the assessment process end to end and make a proportionate recommendation, not just say "risky".

### 3. Portfolio — Governance programme design with audit trail

Design the operating programme for your fictional company: governance structure, RACI, cadences, vendor gate, training plan, incident/complaint routes, metrics — plus a mock audit of your own Project 2 pack.

- Acceptance criteria: every duty in scope maps to an owner, control and evidence artefact; metrics include failure indicators (overdue assessments, ageing exceptions); mock audit findings are specific and include at least one major finding against your own earlier work; a 90-day implementation plan with sequencing rationale.
- Proves: job-level judgement — programme design, self-criticism and communication, not checklist theatre.

## GitHub repos to study

This role's artefacts are documents more than code, but study how technical teams publish governance evidence:

- Model-card and datasheet examples in model/dataset hubs (via the [source bank — official docs](../../shared/sources/docs.md#official-docs)): what is disclosed, what is omitted, and whether limitations match the marketing.
- Open eval/red-team tooling linked from the [QA/Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md) guide: what evidence those tools produce for your control matrix.
- Contribute a documentation or template improvement to an open governance toolkit; review feedback teaches evidence standards fast.

## Certifications: worth it or skip?

Worth it selectively. The IAPP AI Governance Professional (AIGP) is a real, current credential when checked on 2026-12-22 (launched 2024; verify the current handbook/exam before paying — see the handbook source above) and is worth it where target employers screen for it, especially alongside privacy credentials. ISO/IEC 42001 certification applies to an organisation's management system, not to you as an individual — be wary of anyone selling it as a personal badge. Skip generic "AI ethics certificates" with no assessed, artefact-based work. In all cases, a portfolio assessment pack outweighs a badge.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI governance, AI compliance, responsible AI, AI risk, EU AI Act`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus. Note which postings want law, privacy, audit or engineering backgrounds; target your anchor.
- **CV/LinkedIn keywords (only ones you can defend):** AI governance, AI risk management, EU AI Act, NIST AI RMF, ISO/IEC 42001, impact assessments, model cards, vendor due diligence, human oversight, transparency, audit evidence, data protection/DPIA.
- CV bullets should carry scope and outcome: systems classified, assessments completed, vendor gates introduced, overdue items reduced — with fictional portfolio work labelled as such.
- **Interview topics and example question types:**
  - Classification: "Is this hiring tool high-risk? What facts would change your answer?" (Scope, deployer/provider duties, exceptions, documentation.)
  - Conflict: "Product wants to launch in two weeks; your assessment says the oversight design is theatre. What do you do?"
  - Vendor: "A vendor refuses to disclose training-data information. What do you ask, what do you accept, when do you block?"
  - Evidence: "An auditor asks why this system was approved. Walk me through your evidence trail."
  - Change: "Guidance just changed an application date. How do you update the programme without re-doing everything?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a decision-ready artefact, not "AI ethics". Productised offers that fit this role:

- **AI inventory & classification sprint:** register of the client's AI systems with risk classification and duty map. Deliverables: register, classification memos, prioritised gap list.
- **Impact-assessment pack:** one system assessed end to end with control matrix and conditions for launch.
- **Vendor AI due-diligence review:** questionnaire, evidence review and contract-clause recommendations for one procurement.
- **Governance starter programme:** policies, RACI, cadences and templates sized to the company, with a 90-day plan.
- State in writing that the work is governance/compliance support, not legal advice, unless you are qualified and engaged as counsel; agree data-handling and confidentiality before seeing client systems.

</details>

## Career progression

Typical growth: governance analyst / privacy-adjacent specialist → AI governance/compliance specialist (owns classifications and assessments) → senior/lead (owns the programme and regulator/auditor relationships) → head of AI governance, chief AI/risk officer track, or independent adviser. Natural adjacent moves: [Legal AI Specialist](../industry-specialists/legal-ai-specialist.md) (legal workflows), [AI Transformation Specialist](../business-applied/ai-transformation-specialist.md) (adoption), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md) (technical research, a bigger jump). Seniority here is judgement under conflicting duties — and evidence that survives audit.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Checklist theatre: documents nobody uses to make a decision, assessments signed after launch.
- Treating a framework as law, or law as optional — know which is which, and say so in the artefact.
- Copying dates from summaries: application timelines change; verify in the consolidated text.
- Assessing the model instead of the system-in-context: same model, different users and decisions, different risk.
- Human oversight that cannot actually override: no time, no information, no authority.
- Vendor trust without evidence: accepting marketing claims where the duty requires documentation and testing.
- Giving legal conclusions beyond your qualification instead of preparing the question for counsel.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
