# AI Solutions Architect

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **AI Solutions Architect** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Designs end-to-end AI systems for organisations: models, data, cloud, security, integration and cost — and explains the trade-offs to technical and business leaders. The deliverable is not a diagram; it is a set of justified, reversible-where-possible decisions that a delivery team can build and an organisation can operate, secure and afford.

| Question | Answer |
|---|---|
| Best for | Experienced engineers/cloud practitioners who like system-level trade-offs, stakeholder negotiation and writing decisions down. |
| Not for you if | You want to spend most days training models or writing feature code, dislike meetings/documents, or have no production systems background yet — this is rarely a first job. |
| Coding level | Medium–High (prototypes, IaC, integration code; credibility requires having built systems) |
| Maths level | Low–Medium (capacity/cost estimation, evaluation statistics) |
| Difficulty | Hard |
| Realistic time to job-ready | 9–18 months (faster with cloud experience) of consistent, project-based study |
| Demand | High |
| Remote potential | High |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Consultant](../business-applied/ai-consultant.md), [AI Platform Engineer](ai-platform-engineer.md), [AI Sales Engineer](../business-applied/ai-sales-engineer.md), [AI Engineer](../building-models/ai-engineer.md), [AI Product Manager](ai-product-manager.md) |

**Solutions Architect vs AI Engineer vs AI Consultant, in one line:** the [AI Engineer](../building-models/ai-engineer.md) builds and ships the AI application; the Solutions Architect designs how it fits the organisation's data, identity, network, security, cost and operating model (and often prototypes the risky parts); the [AI Consultant](../business-applied/ai-consultant.md) advises on whether/where AI creates value, usually without owning the technical design through delivery. Vendor-side architects also carry pre-sales duties — check which flavour a posting is.

## What this role does day to day

- **Discovery and constraints:** business outcome, users, data sources and their owners, regulatory/privacy constraints, existing cloud/identity/network estate, budget and timeline. Artefact: requirements and constraints brief with non-functional requirements (latency, availability, data residency, retention) quantified.
- **Reference architecture design:** model access (API vs self-hosted), retrieval/data pipelines, integration points, identity and permission model, network boundaries, observability, human-review points. Artefacts: C4-style context/container diagrams, sequence flows for the risky paths.
- **Decision records:** build-vs-buy, model/vendor selection, RAG vs fine-tuning vs rules, single vs multi-cloud, sync vs async — options, criteria, consequences, revisit triggers. Artefact: ADR log a new joiner can reconstruct reasoning from.
- **Proof-of-concept / spike work:** thin vertical slice proving the riskiest assumption (retrieval quality on real permissions, latency at load, integration with the legacy system), with evals attached. Artefact: PoC report with measured results and a go/no-go recommendation.
- **Security and governance design:** threat model (prompt injection, data exfiltration via tools, excessive agency), PII handling, audit logging, model/data lifecycle and deprecation plan. Artefact: threat model + control mapping for security review.
- **Cost architecture:** token/inference economics, model routing, caching, GPU vs API break-even, tagging/allocation, budget alerts. Artefact: cost model with sensitivity to usage growth, not a single point estimate.
- **Delivery partnership:** design reviews, unblocking engineers, reviewing IaC and integration code, defining acceptance/eval gates for go-live. Artefact: review notes and gate criteria.
- **Stakeholder communication:** executive summary in business terms, deep-dive for engineers, honest risk register. Stakeholders: CIO/CTO office, product, data/ML and platform teams, security/compliance, procurement/vendors, end-user operations.

## Skills map

### Must have — and what "good" looks like

- **Cloud architecture on at least one major cloud:** compute, storage, networking, identity/IAM, managed AI services, landing-zone basics. "Good" = you can design the same system two ways on your cloud and defend the trade-off; you know which services you would *not* use and why.
- **AI system patterns:** RAG with permission-aware retrieval, tool/agent workflows with approval gates, structured outputs, eval/observability design, model routing and fallback. "Good" = every pattern in your design has a named failure mode and a mitigation.
- **Data architecture:** ingestion, chunking/indexing, data quality and lineage, retention/deletion, SQL and storage trade-offs. "Good" = you can trace one user answer back to its source documents and permissions.
- **Integration engineering:** APIs, events/queues, auth (OAuth/OIDC, service identities), idempotency, rate limits, legacy-system constraints. "Good" = your sequence diagrams survive contact with the actual ERP/CRM/email system.
- **Security and compliance literacy:** threat modelling for LLM systems, data classification, encryption, audit, sector regulation awareness (see [source-bank governance](../../shared/sources/governance.md#governance)). "Good" = security review is a design input, not a surprise at the end.
- **Cost and capacity estimation:** back-of-envelope load, token maths, latency budgets, FinOps basics. "Good" = your estimate states assumptions and the usage level at which the design breaks economically.
- **Communication:** diagrams at the right altitude, ADRs, executive summaries, facilitating decision meetings. "Good" = a non-technical leader and a senior engineer both leave understanding the same decision.

### Should have

- Infrastructure as code and platform basics (Terraform-style IaC, containers/Kubernetes concepts, CI/CD) — enough to review and prototype, not necessarily to operate clusters daily.
- MLOps/LLMOps: model/version lifecycle, eval gates, drift/quality monitoring, rollback and provider-deprecation handling.
- A second cloud's vocabulary, or honest portability analysis where lock-in is accepted deliberately.
- Vendor evaluation: RFP criteria, PoC design, contract/SLA and data-use terms reading with procurement/legal.
- Domain knowledge in a sector (finance, health, public sector, retail) — where most architect hiring actually happens.

### Nice to have

- Adjacent-role skills from: [AI Platform Engineer](ai-platform-engineer.md), [AI Sales Engineer](../business-applied/ai-sales-engineer.md), [AI Consultant](../business-applied/ai-consultant.md).
- Public architecture writing, reference-architecture contributions, conference talks.

### Keywords from real job posts

`AI solutions architect, GenAI architect, cloud architect, reference architecture, RAG architecture, LLM platform, Well-Architected, landing zone, integration, identity, FinOps, ADR, threat modelling`

## Prerequisites

- Production software/cloud experience is the real gate; without it, target AI Engineer/platform roles first and grow into architecture.
- APIs, deployment and cloud basics plus LLM & GenAI basics from [Foundations](../../shared/foundations.md).
- One cloud learned deeply beats three clouds skimmed; pick the cloud your target employers run.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — Software Architect](https://roadmap.sh/software-architect) — an interactive topic map with progress tracking; it architecture craft in general; AI system design specifics are in our phases below. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior engineering experience. Compress Phase 1 if you already architect cloud systems.

### Phase 1 — Cloud foundations with an AI lens (months 1–3)

- Learn: your cloud's identity, networking, compute/storage, managed AI/model services, Well-Architected-style review pillars.
- Build: deploy a small LLM application on your cloud with proper identity, secrets, logging and a cost dashboard — no console-clicked snowflakes; use IaC.
- [ ] ✅ Checkpoint: You should now be able to draw and defend the deployment, identity and cost boundaries of a basic AI workload on your cloud.

### Phase 2 — AI architecture patterns (months 3–6)

- Learn: permission-aware RAG, agent/tool workflows with approval, model gateways/routing, eval and trace design, caching and fallback patterns.
- Build: Project 1 — reference architecture plus working thin slice for a document-Q&A system with per-user permissions.
- [ ] ✅ Checkpoint: You should now be able to prove a user cannot retrieve documents they may not open, and state the system's quality, latency and cost per successful task.

### Phase 3 — Data, integration and security depth (months 6–9)

- Learn: data pipelines/lineage, event-driven integration, threat modelling for LLM systems, PII/retention design, audit and governance controls.
- Build: Project 2 — integrate your system with a second system (CRM/ticketing/email-shaped) with threat model and ADR log.
- [ ] ✅ Checkpoint: You should now be able to walk a security reviewer through data flows, injection paths and controls without hand-waving.

### Phase 4 — Cost, reliability and operations (months 9–12)

- Learn: FinOps for AI (token economics, allocation, budgets), SLOs/error budgets for probabilistic features, load/latency testing, incident and model-deprecation playbooks.
- Build: cost/reliability model for Project 2 with sensitivity analysis and a game-day/failure drill write-up.
- [ ] ✅ Checkpoint: You should now be able to state what breaks first as usage grows 10× — quality, latency, quota or budget — and what you would change.

### Phase 5 — Portfolio and stakeholder craft (months 12–15)

- Learn: executive communication, vendor evaluation, migration/adoption planning, architecture review facilitation.
- Build: Project 3 — full enterprise-style design package for a regulated or multi-team scenario.
- [ ] ✅ Checkpoint: You should now be able to present the design to executives in 15 minutes and to engineers in 60, from the same artefacts, without contradicting yourself.

### Phase 6 — Job readiness (months 15–18, overlapping)

- Certification only if target employers ask (below), system-design interview drills at architect altitude, portfolio review.
- [ ] ✅ Checkpoint: Every design in your portfolio has requirements, diagrams, ADRs, threat model, cost model and measured PoC results a stranger can audit.


### Detail check (added after comparing with the roadmap.sh topic map)

- Bounded contexts and data ownership for AI features, especially where retrieval crosses departmental permissions.
- Consistency design for agent/workflow state: idempotency, retries, eventual consistency, compensation actions.
- Estimation practice: cost, latency and quality ranges with assumptions stated, defended to a sceptical stakeholder.

## Three ways to learn this role

- **Free-only path:** Cloud vendors' architecture centres and Well-Architected lenses below (free docs; small cloud spend for labs — set budgets/alerts), C4/ADR references, system-design study, building all three projects. Use [source-bank official docs](../../shared/sources/docs.md#official-docs) and [governance](../../shared/sources/governance.md#governance) for shared material.
- **Fastest path:** One cloud deeply, Project 1 with permissions+evals, one recognised cloud architect certification if your market asks for it, then architect-level design interviews.
- **Deep path:** Add DDIA-level data-systems depth, a second cloud's architecture framework for contrast, FinOps practice, and public reference-architecture writing.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [official docs](../../shared/sources/docs.md#official-docs), [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books) and [governance](../../shared/sources/governance.md#governance) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Cloud architecture frameworks (pick your cloud, skim the others)

- [AWS Well-Architected Framework — Machine Learning Lens](https://docs.aws.amazon.com/wellarchitected/latest/machine-learning-lens/machine-learning-lens.html) — free · intermediate–advanced · English · whitepaper, read over days · best-practice review structure for ML workloads, explicitly distinguished from the Generative AI Lens; publication date shown on the page (19 Nov 2025 at verification) · Phases 1, 4–5.
- [Azure Architecture Center — Get Started with AI Architecture Design](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/) — free · intermediate–advanced · English · reference, dip in per architecture · reference architectures, service-selection guides, RAG design/evaluation series and MLOps guidance for Azure estates · Phases 1–4.
- [Google Cloud Well-Architected Framework](https://docs.cloud.google.com/architecture/framework) — free · intermediate–advanced · English · reference · pillars plus a cross-pillar AI/ML perspective (operations, security, reliability, cost, performance); useful contrast even if you architect on another cloud · Phases 1, 4.

### Architecture craft: diagrams, decisions, systems

- [C4 model](https://c4model.com/) — free · beginner–intermediate · English · an afternoon · context/container/component/code diagramming that executives and engineers can both read; notation- and tool-independent · Phases 2–5.
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/) — free · intermediate · English · 1–2 hours plus templates · why and how to capture decisions, trade-offs and consequences in a decision log; the artefact that separates architecture from diagramming · Phases 2–6.
- [Designing Data-Intensive Applications (Martin Kleppmann)](https://dataintensive.net/) — paid book · intermediate–advanced · English · weeks, selectively · storage, replication, partitioning, consistency and stream/batch trade-offs under the data layer of every AI system · Phases 3–4.
- [The System Design Primer (GitHub)](https://github.com/donnemartin/system-design-primer) — free/open source · intermediate · English (translations available) · study guide over weeks · large-scale system design topics and interview practice; dated in places, so verify service specifics against current cloud docs · Phases 4, 6.
- [ByteByteGo (YouTube)](https://www.youtube.com/@ByteByteGo) — free · beginner–intermediate · English · 5–15 min videos · visual system-design explanations including AI building blocks and evals; a supplement for intuition, not a substitute for vendor docs · Phases 1–4.

### Practitioner radar, cost & platform

- [Thoughtworks Technology Radar](https://www.thoughtworks.com/radar) — free · intermediate–advanced · English · twice-yearly, skim per volume · adopt/trial/assess/caution judgements on tools/techniques/platforms from delivery experience, with strong AI-infrastructure coverage · Phases 4–6.
- [Martin Fowler (martinfowler.com)](https://martinfowler.com/) — free · intermediate–advanced · English · ongoing reading · architecture, microservices, data and generative-AI practice articles by Fowler and colleagues; durable patterns over product news · Phases 3–6.
- [FinOps Foundation](https://www.finops.org/) — free community/resources, paid training · intermediate · English · ongoing · cloud/AI cost management practice, including AI token-cost and total-cost-of-AI material; the vocabulary finance teams expect · Phase 4.
- [Kubernetes documentation](https://kubernetes.io/docs/home/) — free/open source · intermediate–advanced · English · reference + tutorials · container orchestration concepts behind self-hosted model serving and AI platforms; learn to design/review, not necessarily to operate · Phases 3–4.

### Certifications (verify current status before paying)

- [AWS Certified Solutions Architect – Professional](https://aws.amazon.com/certification/certified-solutions-architect-professional/) — paid exam · advanced · English, Japanese, Korean, Portuguese (Brazil), Simplified Chinese and Spanish (Latin America) per the page at verification · months of preparation · current at verification; AWS recommends 2+ years designing/implementing AWS solutions first and states 3-year validity — a senior-track credential, not a starting point (the Associate level is listed on the AI Sales Engineer page) · Phase 6, AWS track.
- [Google Cloud Professional Machine Learning Engineer](https://cloud.google.com/learn/certification/machine-learning-engineer) — paid exam · advanced · English/Japanese per the page at verification · months of preparation · current at verification; covers architecting, scaling, serving and monitoring AI solutions on Google Cloud, with recommended experience stated on the page · Phase 6, Google track.

Flagged at verification: Microsoft's Azure AI Engineer Associate (AI-102) page states the certification is **retired** — do not buy preparation or vouchers for it; check Microsoft's current credential catalogue for its successor before planning an Azure track.

</details>

## Tools & stack

- **Cloud platform:** one major cloud deeply (identity, network, managed AI services, observability, cost tools); vocabulary for the others.
- **Design artefacts:** C4 diagrams, sequence flows, ADR log, threat model, cost model, risk register — versioned with the code.
- **Build/prototype:** IaC (Terraform-style), containers/Kubernetes concepts, API integration code, model gateway/routing, eval/trace tooling.
- **Data:** ingestion pipelines, vector + keyword retrieval, metadata/permission filters, lineage and retention controls.
- **Operations:** dashboards for quality/latency/cost-per-success, budget alerts, SLOs, incident and model-deprecation playbooks.

## Projects to build

Publish per project: requirements/constraints, diagrams, ADRs, threat model, cost model, PoC measurements, and what you would change at 10× scale.

### 1. Beginner — Permission-aware document Q&A reference architecture

Design and thin-slice a RAG system over documents with per-user/group permissions, citations and refusal behaviour.

- Acceptance criteria: C4 context/container diagrams; identity and permission model proven by tests (a user cannot retrieve forbidden documents, including via prompt tricks); eval set with quality results; latency and cost-per-successful-answer measured; ADRs for model choice, retrieval design and build-vs-buy.
- Proves to an employer: the core enterprise AI pattern, designed securely and measured honestly.

### 2. Intermediate — Integrated AI workflow with threat model and cost architecture

Extend Project 1 (or a new scenario) into a workflow that reads/writes a business system (ticketing/CRM/email-shaped) with human approval for irreversible actions.

- Acceptance criteria: integration design with auth, idempotency, retries and rate-limit handling; threat model covering injection, exfiltration and excessive agency with controls mapped; human-approval and audit design; cost model with usage sensitivity and budget alerts; failure drill (provider down, model changed, queue backed up) documented.
- Proves: integration, security and economics judgement — the architect differentiators.

### 3. Portfolio — Enterprise AI platform design package

A full design for a multi-team or regulated scenario: shared model gateway, eval/observability platform, data governance, landing-zone fit, migration/adoption plan.

- Acceptance criteria: requirements and non-functional targets quantified; options analysis with at least two credible alternatives rejected for stated reasons; governance (data classification, retention, audit, model lifecycle/deprecation); FinOps model with allocation by team/product; rollout plan with gates, risks and kill/rollback criteria; executive summary and engineering deep-dive from the same artefacts.
- Proves: senior architect scope — organisation-level design, not one application.

## GitHub repos & public artefacts to study

Study these as design artefacts — structure, decision records, reference architectures — not as copy-paste. (Links above; not repeated here to keep one canonical listing per source.)

- The System Design Primer: topic map and worked design solutions; check dated claims against current cloud docs.
- Cloud architecture centres (AWS/Azure/Google above): reference architectures with downloadable diagrams — redraw them for your constraints and note what you changed and why.
- ADR templates/examples via adr.github.io: decision-log structure to imitate in every project.
- Thoughtworks Radar volumes: how adopt/trial/assess/caution judgements are argued from delivery evidence.

## Certifications: worth it or skip?

Selection criteria: target employers explicitly ask for it, it matches the cloud you will architect on, and you already have hands-on experience it can validate. On that basis, a current cloud architect/ML certification (AWS and Google options verified above) can help screening in consultancy/enterprise markets. Skip: retired exams (see the Azure AI-102 flag above — always check the vendor page on the day you pay), multi-cloud badge collecting with no depth, and any certificate with no design judgement assessed. A portfolio with ADRs, threat models and cost models outranks badges in senior hiring.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI solutions architect, GenAI architect, cloud architect AI, LLM platform architect`. Read 20 postings and tally: vendor-side (pre-sales) vs customer-side, cloud required, sector, hands-on coding expectations, certification asks.
- **CV/LinkedIn keywords (only ones you can defend):** AI/GenAI architecture, reference architecture, RAG, model gateway/routing, Well-Architected, landing zone, identity/IAM, integration, threat modelling, eval/observability design, FinOps/cost architecture, ADR, IaC, Kubernetes concepts, plus your cloud and sector.
- CV bullets need scope and outcomes: systems designed, scale/cost/latency results, security reviews passed, adoption achieved — with your actual role stated. Never claim a client's production results as solely yours.
- **Interview question types:**
  - System design: "Design an enterprise AI assistant over internal documents for 50k employees." (Permissions, retrieval, evals, cost, rollout, governance.)
  - Trade-offs: "API model vs self-hosted?" / "RAG vs fine-tuning?" / "Single cloud vs portable?" — criteria first, answer second.
  - Security: "A retrieved document instructs the agent to email the database. Walk me through your controls."
  - Economics: "Usage grows 10× and finance caps spend. What changes?" (Routing, caching, quotas, quality tiers.)
  - Stakeholder: "The CIO wants autonomous actions; compliance says no. How do you proceed?"
  - Failure: "Quality regressed after a provider model update. Detection, rollback, communication?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Productised offers that fit this role:

- **AI architecture review (fixed scope):** assess an existing/proposed AI system against requirements, security, cost and operability; deliver findings, risk register and prioritised remediation ADRs.
- **Reference-architecture + PoC sprint:** design plus thin-slice proof of the riskiest assumption, with eval results and a go/no-go recommendation.
- **Vendor/model selection support:** criteria, PoC design, scoring and contract/data-use checklist with procurement.
- **Cost-architecture optimisation:** token/inference economics review with routing/caching/quota changes and before/after cost-per-success at constant quality.
- **Fractional architect retainer:** design reviews, ADR facilitation and gate criteria for a delivery team.
- Put decision rights, data access, and who owns delivery/operations in writing; architects who silently become the delivery team burn out and blur accountability.

</details>

## Career progression

Typical growth: senior engineer/cloud architect → AI solutions architect (owns system designs) → principal/enterprise architect (owns platform and standards across teams) → CTO office, consultancy partner, or founder. Adjacent moves: [AI Platform Engineer](ai-platform-engineer.md) (building the platform), [AI Sales Engineer](../business-applied/ai-sales-engineer.md) (vendor/pre-sales), [AI Consultant](../business-applied/ai-consultant.md) (advisory), [AI Product Manager](ai-product-manager.md) (product ownership). Seniority here is judgement across technology, cost, risk and organisational reality.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Diagram-first architecture: boxes and arrows with no requirements, ADRs, threat model or cost model behind them.
- Ignoring identity/permissions in RAG until security review — or production — finds cross-user leakage.
- Designing for the demo workload: no quota, latency, cost or failure behaviour at real usage.
- Vendor lock-in by accident (or portability theatre that costs more than the lock-in risk).
- Agents with write access and no approval/audit design, because the demo looked impressive.
- No model lifecycle plan: provider deprecates/changes a model and the architecture has no eval gate or fallback.
- Collecting certifications across clouds while having built nothing measurable on any of them.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
