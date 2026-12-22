# AI Platform Engineer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **AI Platform Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds the internal platform other teams use to develop, evaluate and ship AI features safely and cheaply: gateways, evals, observability, GPU serving. Your customers are internal developers; your product is paved roads — model access, budgets, evals, tracing, templates and policy — that make the right thing the easy thing.

| Question | Answer |
|---|---|
| Best for | Senior-leaning platform/backend engineers who like developer experience, distributed systems, reliability and cost engineering, with AI as the workload. |
| Not for you if | You want to build one product feature end to end (see [AI Engineer](../building-models/ai-engineer.md)), train models, or avoid internal customers and platform politics. |
| Coding level | High — distributed systems, APIs, Kubernetes, observability, security, multiple languages often. |
| Maths level | Low–Medium — statistics for evals/SLOs, capacity and cost modelling; little model maths. |
| Difficulty | Hard — platform leverage multiplies both impact and blast radius. |
| Realistic time to job-ready | 9–18 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [MLOps Engineer](mlops-engineer.md), [AI Solutions Architect](ai-solutions-architect.md), [LLM Engineer](../building-models/llm-engineer.md) |

**AI Platform vs MLOps vs Data Engineer:** the platform engineer builds *shared capabilities many teams consume* — LLM gateway with virtual keys/budgets/routing/fallbacks, prompt/eval/observability standards, GPU serving capacity, templates, developer portal, policy and cost attribution. [MLOps](mlops-engineer.md) owns the lifecycle of *particular models* using those capabilities. The [Data Engineer](../data/data-engineer.md) owns data pipelines/warehouses; the AI platform integrates data/retrieval services but is judged on AI development/deployment velocity, safety and unit cost.

## What this role does day to day

- **Model gateway:** one internal API for providers/self-hosted models with auth, virtual keys, per-team budgets/rate limits, routing/fallbacks, caching, logging and provider-change insulation. Artifact: gateway with SLOs and cost attribution per team/feature.
- **Evaluation platform:** shared golden-set storage, eval runners in CI, judge calibration tooling, regression gates for prompt/model changes. Artifact: teams can answer "did it get better?" without building their own harness.
- **Observability:** tracing standards (prompts, tools, retrieval, tokens, latency, cost), feedback capture, quality/cost dashboards, alerting on error/quality drift. Artifact: a trace that explains any production answer.
- **GPU/inference capacity:** self-hosted serving where it pays, autoscaling, batching, quantisation choices, capacity planning, build-vs-buy per model. Artifact: cost per 1k tokens/requests by model with latency SLOs.
- **Golden paths and templates:** starter repos/SDKs for RAG, agents, extraction; paved deployment, secrets, feature flags. Artifact: new AI feature to production in days, safely, by a team that is not you.
- **Policy and safety controls:** PII/data-residency routing, approved-model lists, prompt-injection/guardrail standards, audit logs, human-approval patterns for tool actions.
- **Developer experience and adoption:** docs, office hours, migration help, platform metrics (adoption, lead time, incidents, unit cost). Stakeholders: product/AI teams (customers), security/legal, finance (AI spend), SRE/cloud, model vendors.

## Skills map

### Must have — and what "good" looks like

- **Distributed systems and APIs:** auth, rate limiting, queues, caching, idempotency, multi-tenancy, failure modes. "Good" = your gateway degrades gracefully when a provider dies.
- **Kubernetes/cloud platform:** workloads, networking, storage, identity, IaC, GitOps, cost management. "Good" = platform changes are versioned, reviewed and reversible.
- **LLM systems literacy:** tokens/context, structured outputs, tool calling, RAG, evals, streaming, provider differences. "Good" = you can design the abstraction without hiding differences that matter.
- **Observability:** tracing (OpenTelemetry-class), metrics, structured logs, SLOs/error budgets. "Good" = any answer can be traced to prompt, retrieval, tools, model, cost and latency.
- **Evaluation engineering:** golden sets, assertions, LLM-as-judge calibration, CI regression gates, online feedback loops.
- **Security and governance:** secrets, tenant isolation, PII handling, audit, policy enforcement, abuse/rate-limit design.
- **Product sense for internal customers:** roadmapping, adoption metrics, saying no to one-off platform forks.

### Should have

- GPU serving: batching, KV cache, quantisation, autoscaling, capacity/cost modelling.
- Workflow/durable execution for long-running agent jobs, retries and human approval.
- FinOps: showback/chargeback, budget alerts, model routing for cost/quality.
- Developer portal/catalogue thinking and template design.

### Nice to have

- Agent platform depth: tool registries, sandboxing, MCP-style integrations.
- Adjacent depth from [MLOps Engineer](mlops-engineer.md) or [LLM Engineer](../building-models/llm-engineer.md).

### Keywords from real job posts

`AI platform engineer, LLM platform, GenAI platform, model gateway, LLM observability, eval platform, inference infrastructure, GPU serving, developer platform, platform engineering`

## Prerequisites

- Strong backend/platform engineering: APIs, databases, queues, testing — see [Foundations](../../shared/foundations.md).
- Docker/Kubernetes and one cloud; Git/CI/IaC fluency.
- Hands-on LLM application experience; you cannot pave a road you have never driven.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — Inference Engineering](https://roadmap.sh/inference-engineering) — an interactive topic map with progress tracking; it the serving/inference core of platform work; broader platform concerns are in our phases below. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior platform/backend experience; this role is rarely a first job.

### Phase 1 — LLM application internals (weeks 1–5)

- Learn: provider APIs, streaming, tool calling, structured outputs, RAG, token/cost accounting, failure modes.
- Build: a small AI feature with tracing, eval set and cost dashboard — as a platform customer.
- [ ] ✅ Checkpoint: You should now be able to list the repeated plumbing every AI team rebuilds, from experience.

### Phase 2 — Gateway and model access (weeks 6–11)

- Learn: gateway patterns, virtual keys, budgets/rate limits, routing/fallbacks, caching, provider abstraction trade-offs.
- Build: internal-style LLM gateway fronting two providers (or one + local model) with per-key budgets and logs.
- [ ] ✅ Checkpoint: You should now be able to kill a provider and show traffic failing over within budget and latency SLOs.

### Phase 3 — Evals and observability platform (months 3–6)

- Learn: tracing standards, datasets/experiments, judge calibration, CI gates, quality/cost dashboards, alert design.
- Build: eval service/CI integration that blocks a prompt change regressing a golden set, with trace-linked reports.
- [ ] ✅ Checkpoint: You should now be able to answer "which team/feature/model caused this cost/quality change?" from platform data.

### Phase 4 — Serving and GPU capacity (months 6–10)

- Learn: self-hosted inference, batching, quantisation, autoscaling, GPU scheduling, capacity/cost modelling, build-vs-buy analysis.
- Build: GPU (or CPU) model serving deployment with load test, autoscaling behaviour and cost-per-request report vs API alternative.
- [ ] ✅ Checkpoint: You should now be able to defend self-host vs buy for a workload with latency, throughput and unit-cost numbers.

### Phase 5 — Golden paths, policy and adoption (months 10–15)

- Learn: platform product management, templates/SDKs, developer portals, policy-as-code, DORA-style delivery metrics, migration/adoption playbooks.
- Build: paved-path template (RAG or agent starter) with gateway, evals, tracing, guardrails and deployment wired in; onboard a pretend second team and measure lead time.
- [ ] ✅ Checkpoint: You should now be able to show a new team shipping safely on your platform without your hands on their code.

### Phase 6 — Portfolio and job readiness (months 12–18, overlapping)

- Polish platform projects, publish architecture decision records, practise platform system-design interviews.
- [ ] ✅ Checkpoint: A stranger can run your gateway/eval platform, see its SLOs/costs, and understand what you deliberately did not build.


### Detail check (added after comparing with the roadmap.sh topic map)

- Inference internals in depth: prefill vs decode, KV-cache memory, batching — and why throughput and latency trade off.
- Benchmark checkpoint reporting time-to-first-token, inter-token latency, throughput, quality change and cost per successful request together.
- One optimisation lab (quantisation, speculative decoding, or cache-aware routing) accepted only if quality evals stay within a stated tolerance.

## Three ways to learn this role

- **Free-only path:** Open-source gateway/eval/tracing tools below + [source bank official docs](../../shared/sources/docs.md#official-docs), local Kubernetes, simulated multi-team usage.
- **Fastest path:** Gateway + observability + eval gate as one integrated project; skip GPU serving until the platform core is measured.
- **Deep path:** Add platform-engineering literature, durable workflows, GPU serving at load, and contribute to an open-source gateway/eval tool.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared sources are curated once in the [source bank](../../shared/source-bank.md) — see [official docs](../../shared/sources/docs.md#official-docs), [courses](../../shared/sources/courses.md#courses) and [governance](../../shared/sources/governance.md#governance). Role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Platform engineering foundations

- [CNCF — Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/) — free · intermediate–advanced · English · ~1 hour · vendor-neutral platform definition: capabilities, golden paths, platform-as-product; the framing that separates platform from ticket queue · Phases 1, 5.
- [DORA — Metrics guide](https://dora.dev/guides/dora-metrics/) — free · intermediate · English · 30 min · delivery metrics (lead time, deployment frequency, change failure, recovery) to prove platform value instead of asserting it · Phase 5.
- [Backstage documentation (landing page)](https://backstage.io/docs/next/landing-page/doc-landing-page/) — free/open source · intermediate–advanced · English · an afternoon to explore · developer portal/catalogue reference implementation. Dated/version caveat: this is the unreleased "Next" documentation — check the stable docs for production decisions · Phase 5.
- [Temporal — Understanding Temporal](https://docs.temporal.io/evaluate/understanding-temporal) — free/open source, paid cloud · intermediate–advanced · English · ~1 hour · durable execution for long-running agent/workflow jobs: retries, state, human-in-the-loop without hand-rolled queues · Phases 3, 5.

### Gateways & model access

- [LiteLLM — Proxy/gateway provider documentation](https://docs.litellm.ai/docs/providers/litellm_proxy) — free/open source, paid enterprise · intermediate · English · an afternoon · open-source LLM gateway patterns: virtual keys, budgets, routing, provider abstraction you can self-host and read · Phase 2.
- [Portkey — AI Gateway documentation](https://portkey.ai/docs/aigw/product/ai-gateway) — free docs, paid service · intermediate · English · 1–2 hours · commercial gateway reference: routing, fallbacks, guardrails, observability. Naming caveat: search results indicate rebranding (Prisma AIRS AI Gateway) — check current branding · Phase 2.
- [Cloudflare — AI Gateway get started](https://developers.cloudflare.com/ai-gateway/get-started/) — free docs, usage-based service · beginner–intermediate · English · 1 hour · edge gateway with caching, rate limiting, analytics and provider routing; a managed contrast to self-hosting · Phase 2.
- [Helicone — Platform overview](https://docs.helicone.ai/getting-started/platform-overview) — free docs, paid service · intermediate · English · 1 hour · LLM observability/cost platform view: requests, users, properties, caching; what platform telemetry should capture · Phases 2–3.

### Evals, tracing & guardrails

- [Arize Phoenix — Your first traces tutorial](https://arize.com/docs/phoenix/tracing/tutorial/your-first-traces) — free/open source, paid platform · intermediate · English · an afternoon · hands-on LLM tracing/evaluation with OpenTelemetry-style spans; the trace habit platform teams standardise · Phase 3.
- [Braintrust documentation](https://docs.braintrust.dev) — free docs, paid service · intermediate · English · an afternoon · evals + observability platform: datasets, experiments, scoring, production feedback loops as one system · Phase 3.
- [OpenTelemetry — Java instrumentation documentation](https://opentelemetry.io/docs/languages/java/instrumentation/) — free/open source · intermediate · English · 1–2 hours · instrumentation concepts from the vendor-neutral standard; note this page is Java-specific — transfer the concepts (traces/spans/context) to your stack · Phase 3.
- [TruLens — Batch evaluation](https://www.trulens.org/component_guides/evaluation/batch_evaluation/) — free/open source · intermediate · English · an afternoon · feedback functions and batch evaluation for LLM apps; useful for standardised quality signals across teams · Phase 3.
- [Giskard — Open-source documentation](https://docs.giskard.ai/oss) — free/open source, paid platform · intermediate · English · an afternoon · ML/LLM testing: robustness, bias, hallucination checks as platform-provided quality gates · Phase 3.

### GPU serving

- [Modal — GPU guide](https://modal.com/docs/guide/gpu) — free docs, paid usage · intermediate · English · 1–2 hours · serverless GPU execution model, GPU selection and cost awareness; set hard budget limits before experimenting · Phase 4.

Build the gateway/eval/trace core before GPU serving. Most platform value is control and visibility, not owning hardware.

</details>

## Tools & stack

- **Gateway/access:** LiteLLM/Portkey/Cloudflare-class gateways or your own thin layer; virtual keys, budgets, routing, caching.
- **Observability/evals:** OpenTelemetry tracing, Phoenix/Braintrust/Helicone-class tooling, dataset/experiment stores, CI eval gates.
- **Platform substrate:** Kubernetes, IaC, GitOps, identity/secrets, developer portal (Backstage-class), templates/SDKs.
- **Serving:** provider APIs by default; self-hosted inference/GPU (Modal-class serverless or Kubernetes GPU pools) where unit economics prove it.
- **Workflows:** durable execution (Temporal-class) for agents/long jobs; queues for batch.
- **FinOps:** per-team/feature cost attribution, budget alerts, model-routing policy.

## Decision heuristics

- Build for the third team, not the first: one team's request is a feature, three teams' repeated plumbing is a platform.
- Standardise interfaces and telemetry before implementations; teams may choose models, not logging formats.
- Make budgets and attribution visible from day one; cost controls added after finance escalation are always harsher.
- Abstract providers at the seams that are stable (auth, logging, routing); expose provider-specific capabilities explicitly where they matter.
- Gate releases on evals teams trust; an untrusted gate will be bypassed, then resented, then removed.
- Measure adoption and lead time, not platform features shipped; unused paved roads are just expensive roads.

## Projects to build

For every project publish: architecture, SLOs, cost model, failure modes, adoption/lead-time evidence, and what you deliberately excluded.

### 1. Beginner — Internal LLM gateway with budgets and logging

One API fronting two model providers with virtual keys, per-key budgets/rate limits, fallback and structured logs.

- Acceptance criteria: provider outage fails over automatically; budget exhaustion returns a clean, documented error; every request logs team/feature/model/tokens/latency/cost; load test states throughput and added gateway latency; keys can be revoked without redeploying clients.
- Proves to an employer: control-plane fundamentals for AI spend and reliability.

### 2. Intermediate — Evaluation and observability platform

Shared tracing + golden-set evals in CI for at least two sample AI features.

- Acceptance criteria: traces link prompt/retrieval/tools/model/cost per answer; CI eval gate blocks a seeded regression and passes a genuine improvement; judge scores calibrated against human labels with agreement reported; dashboard answers cost/quality by team, feature and model; alert fires on injected quality/error degradation.
- Proves: you can standardise quality measurement across teams — core platform leverage.

### 3. Portfolio — Golden path with GPU serving option and cost report

Paved-path starter (RAG/agent template) on your gateway/evals/tracing, plus a self-hosted model option with build-vs-buy analysis.

- Acceptance criteria: a second pretend team ships a feature using only template+docs, lead time measured; policy controls enforced (approved models, PII routing, budget caps); GPU serving load-tested with autoscaling, p95 latency and cost per 1k requests vs API baseline; architecture decision records cover abstraction boundaries and exit ramps; platform metrics dashboard (adoption, lead time, incidents, unit cost).
- Proves: platform-as-product judgement, not just infrastructure assembly.

## GitHub repos to study

Study architecture, tests and operational docs. (Links above; not repeated here to keep one canonical listing per source.)

- LiteLLM: provider abstraction, virtual keys, routing and spend tracking implementation.
- Backstage/Temporal: plugin/catalogue model and durable-execution semantics.
- Phoenix/TruLens/Giskard: trace/eval data models and quality-gate design.
- CNCF platform material: capability models and golden-path framing.

## Certifications: worth it or skip?

Selectively worth it: cloud platform/architecture and Kubernetes certifications help where employers screen for them, especially consultancies/enterprises. They do not substitute for a gateway/eval platform with SLOs and cost evidence. Skip generic "AI platform" certificates with no assessed system design or hands-on platform build.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI platform engineer, LLM platform, GenAI platform engineer, ML platform, inference platform`. Tally 20 postings for gateway/evals/GPU/Kubernetes emphasis; that ratio is your study plan.
- **CV/LinkedIn keywords (only ones you can defend):** AI platform, LLM gateway, model routing, virtual keys, budgets/FinOps, LLM observability, OpenTelemetry, evaluation platform, CI eval gates, Kubernetes, GPU serving, autoscaling, developer experience, golden paths, SLOs, multi-tenancy, Python/Go/TypeScript.
- CV bullets carry platform numbers: teams onboarded, lead-time reduction, unit-cost change, gateway SLO, incidents prevented by gates. Label portfolio metrics as portfolio metrics.
- **Interview topics and example question types:**
  - System design: "Design the internal LLM platform for 50 product teams with budgets, evals and audit."
  - Failure: "A provider silently changes a model; quality drops for three teams. How does the platform detect, attribute and roll back?"
  - Trade-offs: "Self-host GPU serving vs provider APIs for this workload?" / "One gateway abstraction vs provider-native SDKs?"
  - Adoption: "Teams bypass your platform. What do you measure and change?"
  - Security: "Tenant A must never see Tenant B's prompts/traces/costs. Design isolation."
  - Cost: "AI spend tripled in a month. Attribute it and propose controls that do not kill velocity."

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Platform work sells to companies whose AI usage outgrew ad-hoc API keys:

- **LLM gateway + FinOps setup:** virtual keys, budgets, routing/fallbacks, cost attribution dashboard, provider-exit plan.
- **Eval/observability platform sprint:** tracing standard, golden sets, CI gates and quality/cost dashboards for existing AI features.
- **Golden-path build:** template/SDK so client teams ship AI features safely without reinventing plumbing.
- **Build-vs-buy serving assessment:** GPU self-hosting economics with load-test evidence and a reversible migration plan.
- Put data residency, audit and admin-access boundaries in writing; platform access is crown-jewel access.

</details>

## Career progression

AI platform engineer → senior/staff (owns platform strategy) → principal/architect, platform engineering leadership, [AI Solutions Architect](ai-solutions-architect.md), or founder of developer tooling. Adjacent: [MLOps Engineer](mlops-engineer.md), [LLM Engineer](../building-models/llm-engineer.md). Seniority is leverage with restraint: fewer, better paved roads.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Building a platform before customers: abstractions nobody asked for, adoption zero.
- Hiding provider differences that matter (tool calling, structured outputs, context) behind a leaky "universal" API.
- No budgets/attribution: AI spend discovered by finance, not engineering.
- Evals as dashboard theatre: scores nobody gates releases on.
- GPU-first: owning serving before proving unit economics vs APIs.
- One-off forks per team until the "platform" is five snowflakes.
- Tracing everything except cost, quality and tenant — the three questions leadership asks.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
