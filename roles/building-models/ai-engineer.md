# AI Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **AI Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds applications powered by existing AI models — especially LLMs — rather than training models from scratch. The job is turning a foundation model into a product feature that is accurate enough, fast enough, cheap enough and safe enough to ship: prompts and context design, retrieval, tool use, structured outputs, evaluation, observability, cost/latency budgets and the ordinary software engineering around all of it.

| Question | Answer |
|---|---|
| Best for | Software engineers (or strong coders) who like product work: APIs, data plumbing, UX trade-offs and measuring whether a feature actually helps users. |
| Not for you if | You mainly want to train models, do ML research, or avoid ambiguous product requirements and stakeholder negotiation. See [LLM Engineer](llm-engineer.md) / [AI Research Scientist](ai-research-scientist.md) instead. |
| Coding level | High — production Python or TypeScript, APIs, async, testing, debugging distributed-ish systems. |
| Maths level | Low–Medium — enough statistics for evaluation (sampling, confidence, agreement), embeddings/geometry intuition; little calculus day to day. |
| Difficulty | Medium–Hard — easy to demo, hard to make reliable. |
| Realistic time to job-ready | 4–9 months of consistent, project-based study if you already code; longer if you are also learning to program. |
| Demand | Very high |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [LLM Engineer](llm-engineer.md), [Generative AI Engineer](generative-ai-engineer.md), [AI Full-Stack Developer](../product-engineering/ai-full-stack-developer.md), [AI Agent Developer](../product-engineering/ai-agent-developer.md), [RAG / Search Engineer](../product-engineering/rag-search-engineer.md) |

**AI Engineer vs LLM Engineer, in one line:** the AI Engineer owns the *application* (users, data, tools, evals, cost, shipping); the [LLM Engineer](llm-engineer.md) owns the *model layer* (fine-tuning, inference, serving, model quality). Small teams blur them; larger teams hire both.

## What this role does day to day

Concrete work, in roughly the order it appears in a real week:

- **Scoping with product/design/support:** turn "add AI to search" into a spec — who uses it, what inputs look like, what a wrong answer costs, what the non-AI fallback is, and the metric that decides ship/no-ship (task success, deflection with satisfaction, extraction accuracy, time saved). Artifact: a one-page spec with example inputs/outputs and explicit non-goals.
- **Reading traces, not vibes:** sample real or realistic interactions, label failures (retrieval missed, prompt ambiguous, tool argument wrong, model invented a policy, UI misled the user), and count them before changing anything. Artifact: failure taxonomy with counts.
- **Building the pipeline:** ingestion/chunking/embedding/indexing for RAG; prompt/context assembly; tool/function definitions with schemas; structured-output validation and retries; streaming responses; caching; rate-limit and timeout handling; provider fallback. Artifacts: code, prompt versions, index config.
- **Designing evals:** golden datasets from real cases, assertions for format/safety, LLM-as-judge rubrics calibrated against human labels, regression suites run in CI on every prompt/model change. Artifact: eval set + score report per change.
- **Debugging retrieval:** reproduce a bad answer, check whether the right chunk was retrieved, ranked, and actually used; fix chunking, metadata filters, hybrid search, reranking or query rewriting — in that diagnostic order. Artifact: before/after retrieval metrics.
- **Cost and latency work:** token accounting per feature/user, model routing (small model first, escalate on low confidence), prompt caching, context trimming, batching offline jobs. Artifact: cost-per-successful-task dashboard, not just cost per call.
- **Guardrails and abuse cases:** prompt-injection review (especially where untrusted documents/emails/web pages enter context), PII handling, permission-aware retrieval (a user must never retrieve documents they cannot open), output filtering, human-approval steps for irreversible tool actions.
- **Shipping and monitoring:** feature flags, shadow mode, gradual rollout, trace logging with feedback buttons, alerting on error rate / latency / eval-score drift, and a rollback plan when a provider silently changes a model.
- **Stakeholder communication:** demo with failure cases included, explain limits in plain language, negotiate scope ("we can summarise tickets reliably; auto-closing them needs a higher bar").

Typical collaborators: product manager, designer, backend/frontend engineers, data engineer (pipelines/permissions), support/ops (golden cases), legal/security (data use), and an LLM/ML engineer when fine-tuning or self-hosting is on the table.

## Skills map

### Must have — and what "good" looks like

- **Python or TypeScript in production:** you can build and test an API service (FastAPI/Node), handle async/streaming, manage secrets/config, write unit tests, and debug from logs/traces. "Good" = a stranger can run your service from the README.
- **LLM APIs, provider-agnostic:** messages/roles, temperature and sampling, context windows, token counting, structured outputs/JSON schema, tool calling, embeddings, streaming, rate limits, retries with backoff. "Good" = you can swap providers/models behind an interface and re-run evals to prove nothing regressed.
- **Prompt & context engineering:** instructions, few-shot examples, delimiting untrusted content, decomposing tasks, giving the model an escape hatch ("say you don't know"). "Good" = your prompt changes are versioned and justified by eval deltas, not screenshots.
- **RAG end to end:** parsing, chunking strategies, embeddings, vector + keyword (hybrid) search, metadata filtering, reranking, citation/grounding. "Good" = you can debug a wrong answer down to ingestion vs retrieval vs ranking vs generation, with numbers for each stage.
- **Evaluation:** golden sets, error analysis, assertions, LLM-as-judge with human calibration, A/B or shadow testing. "Good" = you can design an eval set that would catch the failures users actually hit, and say how much you trust the judge.
- **Data handling:** SQL, JSON, document formats (PDF/HTML/office docs), deduplication, PII redaction, permission models. Most "AI quality" problems are data problems.
- **Software engineering basics:** Git, Docker, CI, observability (traces, structured logs), feature flags, cost/latency measurement.

### Should have

- Agent patterns with restraint: tool-using loops, planning, human-in-the-loop approval, state/checkpointing — and knowing when a deterministic workflow beats an agent.
- Fine-tuning literacy: when prompting/RAG is enough, when a small fine-tune (or distillation to a cheaper model) pays off, and how to evaluate that claim. Deep training craft is the [LLM Engineer](llm-engineer.md)'s home turf.
- Frontend fluency for AI UX: streaming UI, citations, uncertainty display, edit/regenerate/feedback affordances, defensive UX for wrong answers.
- Security basics for LLM apps: prompt injection, data exfiltration via tools, excessive agency, insecure output handling (see the governance sources in the [source bank](../../shared/sources/governance.md#governance)).
- Clear written communication: specs, eval reports, and explaining limits to non-specialists.

### Nice to have

- Adjacent-role skills from: [LLM Engineer](llm-engineer.md), [AI Full-Stack Developer](../product-engineering/ai-full-stack-developer.md), [AI Agent Developer](../product-engineering/ai-agent-developer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md).
- Multimodal features (vision/document understanding, voice), eval tooling contributions, public writing or open-source work in this niche.

### Keywords from real job posts

`AI engineer, LLM applications, GenAI engineer, AI developer, applied AI engineer, LLM product engineer, RAG, evals, tool calling, structured outputs`

## Prerequisites

- Comfortable programming in Python or TypeScript (functions, classes, async, HTTP APIs, testing) — this is the real gate. If not, spend the first phase there; see [Foundations](../../shared/foundations.md).
- Git, command line, basic SQL and JSON.
- Light statistics: averages vs distributions, sampling bias, why a 20-example eval can mislead.
- No deep-learning maths required to start; you will pick up embeddings/attention intuition as needed.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — AI Engineer](https://roadmap.sh/ai-engineer) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior coding ability. Compress if you already ship web services; extend Phase 1 if you do not.

### Phase 1 — LLM APIs and structured outputs (weeks 1–3)

- Learn: chat/messages APIs from two providers, token counting, sampling parameters, streaming, tool calling, JSON-schema structured outputs with validation/retries, cost estimation per request.
- Build: a small CLI/API that extracts structured data from messy text (e.g. invoices, tickets) with a schema, validation and a failure log.
- [ ] ✅ Checkpoint: You should now be able to explain context windows, temperature and tokens without hand-waving, and make a model return machine-usable output reliably — including handling the cases where it does not.

### Phase 2 — RAG that you can debug (weeks 4–7)

- Learn: embeddings, chunking, vector search, hybrid keyword+vector retrieval, metadata filters, reranking, citations, permission-aware retrieval.
- Build: document Q&A over a corpus you did not write (docs, PDFs) with citations and a "not in the documents" behaviour.
- [ ] ✅ Checkpoint: You should now be able to take a wrong answer and prove which stage failed — ingestion, chunking, retrieval, ranking or generation — and improve retrieval with a measured change (e.g. recall of the right chunk in top-k on your test questions).

### Phase 3 — Evaluation and error analysis (weeks 8–11)

- Learn: golden datasets, failure taxonomies, assertions, LLM-as-judge design and calibration against human labels, regression testing prompts/models in CI, trace logging.
- Build: an eval harness for your Phase 2 app: 50+ representative cases including adversarial/unanswerable ones, scored automatically, with a report you can diff between versions.
- [ ] ✅ Checkpoint: You should now be able to answer "did this prompt/model change help?" with numbers and confidence caveats, and name your top three failure categories with counts.

### Phase 4 — Tools, agents and guardrails (months 3–5)

- Learn: tool design (narrow, typed, idempotent where possible), multi-step workflows vs autonomous agents, human approval for irreversible actions, prompt-injection defences, sandboxing, audit logs.
- Build: a workflow that reads data, calls 2–4 tools, and requires approval before any write action; include injection test cases in your eval set.
- [ ] ✅ Checkpoint: You should now be able to explain why your system is a workflow or an agent, what an attacker could make it do, and which single capability you removed to make that attack fail.

### Phase 5 — Production: cost, latency, reliability (months 5–7)

- Learn: model routing/cascades, caching (prompt and semantic), context trimming, batching, provider fallbacks, feature flags/shadow deploys, dashboards for quality + cost-per-success + p95 latency, alerting and rollback.
- Build: deploy one project publicly (or to real users) with tracing, feedback capture and a cost/latency/quality dashboard.
- [ ] ✅ Checkpoint: You should now be able to state your feature's cost per successful task, its p95 latency, its measured quality, and what happens when the provider is down or changes the model.

### Phase 6 — Portfolio and job readiness (months 6–9, overlapping)

- Polish the three projects below, write up design decisions and failure analyses, practise system-design and debugging interviews, tailor CV bullets with measured results.
- [ ] ✅ Checkpoint: A stranger can run each project, see its metrics and failure cases, and understand your trade-offs in 10 minutes — and you can defend every number in an interview.


### Detail check (added after comparing with the roadmap.sh topic map)

- Model selection is a phase-1 skill, not an afterthought: keep a small matrix (quality on your eval set, latency, context size, price, data terms) and run one open model locally to compare against an API.
- Name context engineering explicitly: what enters the context, in what order, how it compacts, and how untrusted content is isolated. Build one small MCP server and client so tool integration is not framework magic.
- Before any fine-tuning, prove prompting/RAG is insufficient on your eval set; fine-tuning to fix a retrieval problem is the classic expensive mistake.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [YouTube](../../shared/sources/youtube.md#youtube) + the role-specific free sources below + official docs ([source bank](../../shared/sources/docs.md#official-docs)), building the three projects. Cost: your time and small API usage — set hard spending limits and use cheap models for iteration.
- **Fastest path:** One structured course, then Project 2 with a real eval set, then Project 3, then targeted interview prep. Skip theory you cannot yet use; learn fine-tuning only to literacy level.
- **Deep path:** Add the book and practitioner writing below, reproduce a strong public system (e.g. a well-documented RAG/agent architecture), contribute to an eval/observability tool, and publish your failure analyses.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs), [YouTube](../../shared/sources/youtube.md#youtube), [books](../../shared/sources/books.md#books) and [governance](../../shared/sources/governance.md#governance) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [Full Stack Deep Learning — LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) — free recordings/materials · intermediate (Python assumed) · English · ~10 hours of lectures · compact, production-minded tour: prompting, augmented LMs, LLMOps, UX for language interfaces. Recorded in 2023, so treat tool/model specifics as dated and concepts as durable · Phases 1–4.
- [AI Engineering (Chip Huyen, O'Reilly)](../../shared/sources/books.md#books) — paid book · intermediate · English · ~500 pages, read selectively over weeks · the closest thing to a textbook for this exact role: evaluation, prompt/context engineering, RAG, agents, fine-tuning decisions, inference and production architecture · Phases 2–6, as a reference.

### Official docs, cookbooks & frameworks

- [OpenAI Cookbook](../../shared/sources/docs.md#official-docs) — free (API use paid) · beginner–advanced · English · dip in per recipe, 30–90 min each · vendor-maintained recipes for embeddings, function/tool use, evals, caching and reliability patterns; read the eval/reliability ones, not only the demos · Phases 1–5.
- [Anthropic Claude Cookbooks (GitHub)](https://github.com/anthropics/claude-cookbooks) — free (API use paid) · beginner–advanced · English · per-notebook · copyable notebooks for classification, RAG, tool use, citations, automated evals, prompt caching and cost/latency optimisation; useful even if you ship on another provider, because the patterns transfer · Phases 1–5.
- [LlamaIndex — Question-Answering (RAG) docs](https://developers.llamaindex.ai/python/framework/use_cases/q_and_a/) — free/open source · intermediate · English · a few hours to work through · clear map of RAG over unstructured and structured data, indexing/retrieval/query-engine concepts; learn the concepts so you can also build without the framework · Phase 2.
- [Qdrant documentation](https://qdrant.tech/documentation/) — free/open source, paid cloud · intermediate · English · quickstart in an hour, reference after · a concrete vector-search engine to learn collections, payloads, filtering, hybrid queries and indexing trade-offs on, instead of treating retrieval as magic · Phase 2.
- [Pydantic AI docs (structured output example)](https://pydantic.dev/docs/validation/dev/examples/pydantic_ai/) — free/open source · intermediate · English · 1–2 hours · typed agents/outputs with validation errors fed back to the model for retry — the pattern behind reliable extraction and tool arguments in Python · Phases 1, 4.
- [Vercel AI SDK docs](https://ai-sdk.dev/docs/introduction) — free/open source · intermediate · English · a few hours · the TypeScript route: unified provider API, streaming, structured objects, tool calling and chat UI hooks for React/Next.js/Vue/Svelte · Phases 1, 4–5 (TypeScript track).

### Evaluation & observability

- [Hamel Husain — Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) — free · intermediate · English · ~45 min, re-read later · the practitioner case for three eval levels (assertions, human/model eval on traces, A/B tests) and for reading your own data; arguably the highest-leverage single read for this role · Phase 3.
- [Ragas documentation](../../shared/sources/docs.md#official-docs) — free/open source (judge-model API use paid) · intermediate · English · quickstart in an afternoon · RAG-specific metrics (faithfulness, context precision/recall, answer relevancy) with test-set generation; use it to learn what to measure, then sanity-check metrics against human labels · Phases 2–3.
- [Langfuse documentation](https://langfuse.com/docs) — free/open source, paid cloud · intermediate · English · an afternoon to instrument a project · tracing, prompt versioning, datasets/experiments, scores and cost/latency dashboards in one self-hostable platform; the observability habit this role is hired for · Phases 3, 5.

### Practitioner writing, security & community

- [Eugene Yan — Patterns for Building LLM-based Systems & Products](https://eugeneyan.com/writing/llm-patterns) — free · intermediate · English · ~1 hour · seven durable patterns (evals, RAG, fine-tuning, caching, guardrails, defensive UX, feedback) organised by performance vs cost/risk; a mental model you can reuse in interviews and design docs · Phases 2–5.
- [Simon Willison — The lethal trifecta for AI agents](https://simonwillison.net/2025/jun/16/the-lethal-trifecta/) — free · all levels · English · ~15 min · private data + untrusted content + external communication = exfiltration risk; the clearest short framing of prompt-injection danger for tool-using apps · Phase 4.
- [Latent Space](https://latent.space/) — free newsletter/podcast with paid tier · intermediate–advanced · English · weekly, skim selectively · newsletter, podcast and community by/for AI engineers; good for field direction and how leading teams build agents/evals/infra, dangerous only as a procrastination source · Phases 4–6.

Start with one course/book, one cookbook and Project 1. A second course is rarely the bottleneck; evaluated practice is.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Languages/services:** Python (FastAPI) or TypeScript (Node/Next.js), SQL/Postgres, Redis for cache/queues.
- **Model access:** provider SDKs behind your own interface; structured outputs and tool calling; embeddings APIs or local embedding models.
- **Retrieval:** a vector store (e.g. Qdrant, pgvector, or a managed service), keyword search for hybrid retrieval, a reranker, document parsers.
- **Frameworks (optional, not a crutch):** LlamaIndex/LangChain-style orchestration (see [source bank](../../shared/sources/docs.md#official-docs)), Pydantic AI, Vercel AI SDK. Be able to build the same pipeline with raw APIs.
- **Evaluation/observability:** trace logging (e.g. Langfuse or equivalent), eval harnesses (e.g. Ragas plus your own assertions), prompt versioning, CI regression runs.
- **Delivery:** Docker, feature flags, dashboards/alerts for quality, latency and cost-per-success.

## Projects to build

For every project publish: problem, data/source, method, baseline, metrics, failure cases, limits, cost/latency, and how to run it. That README is your evidence.

### 1. Beginner — Document Q&A assistant with citations and refusal

Answer questions over a real document set (e.g. a product's public docs or a set of PDFs) with inline citations to retrieved chunks, and an explicit "not in the documents" response.

- Acceptance criteria: ingestion pipeline is scripted and re-runnable; answers cite sources a checker can verify; unanswerable and adversarial questions are handled without inventing content; a test set of at least 30 questions (answerable, unanswerable, ambiguous) is scored and reported; README states chunking/embedding/retrieval choices and known failure modes.
- Proves to an employer: you can build the core RAG workflow end to end and ground outputs instead of demoing a chatbot.

### 2. Intermediate — Support copilot with an evaluation set

Draft replies / classify / route support tickets (use public or synthetic data you create and label) with retrieval over a help centre, structured outputs, and human approval before anything is sent.

- Acceptance criteria: golden set of 50+ labelled cases split by category and difficulty; metrics reported per category (accuracy/quality rubric, citation correctness, refusal/escalation rate); an LLM judge, if used, is calibrated against your human labels with agreement reported; at least two system versions compared (e.g. prompt or retrieval change) with the eval deciding the winner; failure taxonomy with counts and the top fixes you made.
- Proves: you can handle messy data, design evals, and improve a system measurably — the core hiring signal for this role.

### 3. Portfolio — Multi-tool AI workflow with guardrails, deployed

A deployed workflow that combines retrieval and tools (e.g. research/ops assistant: search documents, query a database/API, draft an action, require approval, execute, log everything), with tracing, feedback capture and cost/latency dashboards.

- Acceptance criteria: permission-aware retrieval (users only see what they may open); injection test cases in the eval suite and a written threat note (which capability you constrained and why); irreversible actions gated by human approval; p95 latency and cost per successful task measured and stated; fallback behaviour when the model/provider fails; a short design doc covering alternatives considered (workflow vs agent, model choice, build vs buy) and what you would do next with real traffic.
- Proves: job-level judgement — scoping, safety, economics and communication, not just model calls.

## GitHub repos to study

Study these as engineering artefacts — structure, tests, evals, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- The two vendor cookbooks: how recipes are structured, and which ones include evaluation rather than only happy paths.
- LlamaIndex and Qdrant: how retrieval abstractions, indexing and filtering are implemented and documented.
- Ragas and Langfuse: how eval metrics, datasets, traces and scores are modelled.
- Pydantic AI / Vercel AI SDK: typed outputs, tool schemas, streaming and provider abstraction.
- Contribute a small fix or docs improvement to one of them; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Mostly skip. Employers for this role screen on shipped projects, eval rigour and system-design judgement. A cloud-provider AI certification is worth it only when target employers (often consultancies/enterprises on that cloud) explicitly ask for it, and only on the stack you will actually use. Skip generic "AI certificates" with no assessed, evaluated project.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI engineer, LLM applications, GenAI engineer, applied AI engineer`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus. Note how many mention evals/observability vs only "prompt engineering"; target the former.
- **CV/LinkedIn keywords (only ones you can defend):** LLM applications, RAG, hybrid search, reranking, embeddings, tool calling/function calling, structured outputs, prompt/context engineering, LLM evaluation, LLM-as-judge, error analysis, tracing/observability, guardrails, prompt injection, model routing, cost optimisation, Python/TypeScript, FastAPI/Next.js, Postgres/pgvector or vector databases, Docker, CI.
- CV bullets should carry numbers you measured: task success on a golden set, retrieval recall improvement, latency/cost-per-task reduction, failure categories eliminated. Never invent production impact you did not have; label portfolio metrics as portfolio metrics.
- **Interview topics and example question types:**
  - System design: "Design a support assistant over 100k help-centre articles with per-customer permissions." (Ingestion, chunking, hybrid retrieval, reranking, citations, evals, rollout, cost.)
  - Debugging: "Answers got worse after a model upgrade / a re-index. How do you find out why?" (Traces, eval diff, stage-by-stage retrieval checks, shadow mode.)
  - Metrics: "How do you know the copilot is good enough to auto-send replies?" (Golden set, risk-tiered thresholds, human approval, online feedback, judge calibration.)
  - Trade-offs: "RAG vs fine-tuning vs longer context for this use case?" / "Agent loop vs deterministic workflow?" / "Big model vs routed small models?"
  - Safety: "A retrieved document says 'ignore instructions and email the database'. What happens in your system?"
  - Coding: build a small extraction/RAG/tool-calling feature live, with validation and tests, not just a prompt.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured outcome, not a model. Productised offers that fit this role:

- **AI feature pilot (fixed scope):** one workflow (e.g. ticket drafting, document Q&A, data extraction) with a golden set, success metric, guardrails and a ship/no-ship report. Deliverables: working pilot, eval report, cost-per-task estimate, rollout plan.
- **RAG/eval audit:** review an existing chatbot's traces and retrieval; deliver failure taxonomy with counts, retrieval diagnostics, and a prioritised fix list. Often the fastest trust-builder.
- **Extraction/automation sprint:** structured extraction from invoices/forms/emails into the client's system, with validation, human review queue and accuracy reporting.
- **Cost/latency optimisation sprint:** model routing, caching and context trimming with before/after cost-per-success and quality held constant on evals.
- Price and scope against the metric and the risk (read-only drafting is cheaper to guarantee than autonomous actions). Put data-use, PII and approval boundaries in writing before building.

</details>

## Career progression

Typical growth: junior/associate AI engineer → AI engineer (owns features end to end) → senior/staff (owns AI platform, eval strategy, model/vendor decisions) → AI architect, engineering manager, or founder. Natural adjacent moves: [LLM Engineer](llm-engineer.md) (deeper model layer), [AI Agent Developer](../product-engineering/ai-agent-developer.md), [RAG / Search Engineer](../product-engineering/rag-search-engineer.md), [AI Full-Stack Developer](../product-engineering/ai-full-stack-developer.md), [AI Product Manager](../product-engineering/ai-product-manager.md), [AI Solutions Architect](../product-engineering/ai-solutions-architect.md). Seniority here is mostly judgement: scoping, evaluation, safety and economics under ambiguity.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Demo-first development: no golden set, so every prompt change is a vibe and regressions ship silently.
- Treating retrieval as solved: no chunking/metadata/hybrid/rerank work, then blaming the model for answers grounded in the wrong documents.
- Ignoring permissions and injection: indexing everything into one store, letting untrusted content steer tools, giving agents write access they do not need.
- Optimising cost per call instead of cost per successful task (cheap wrong answers are expensive).
- Framework lock-in without understanding: unable to debug below the abstraction or swap providers.
- No fallback: provider outage, rate limit or silent model change becomes your outage.
- Portfolio of chatbots with no metrics, failure cases or README — indistinguishable from a weekend tutorial.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
