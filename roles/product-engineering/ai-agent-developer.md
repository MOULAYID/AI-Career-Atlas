# AI Agent Developer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **AI Agent Developer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds AI agents that plan, use tools, remember context and complete multi-step tasks — with guardrails, tracing and human approval for risky actions. The core skill is not making an agent that works once in a demo; it is making one whose failures are bounded, visible and recoverable when it runs unattended against real systems.

| Question | Answer |
|---|---|
| Best for | Engineers who enjoy systems thinking — state, tools, permissions, failure modes — and want to automate real workflows, not just generate text. |
| Not for you if | You dislike debugging non-deterministic systems, want to avoid security/permission questions, or need a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | High — production Python and/or TypeScript, APIs, queues, databases, testing |
| Maths level | Low–Medium (statistics for evaluation matters more than calculus) |
| Difficulty | Hard — the model is the easy part; reliability is the job |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Very high |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](../building-models/ai-engineer.md), [LLM Engineer](../building-models/llm-engineer.md), [AI Automation Engineer](ai-automation-engineer.md), [Generative AI Engineer](../building-models/generative-ai-engineer.md), [AI Full-Stack Developer](ai-full-stack-developer.md), [AI QA, Evaluation & Red Teaming](../safety-governance/ai-qa-evaluation-red-teamer.md) |

**How this role differs from its neighbours.** A [Generative AI Engineer](../building-models/generative-ai-engineer.md) builds systems that *generate* artefacts (text, image, audio, video); an AI Agent Developer builds systems that *act* — calling tools, changing state, and deciding their own next step. An [AI Automation Engineer](ai-automation-engineer.md) wires mostly deterministic workflows; this role starts where the path cannot be fully scripted in advance. And the first professional judgement in this role is often "this should not be an agent at all" — a fixed workflow or a single model call is cheaper, faster and safer when the steps are predictable.

## What this role does day to day

Concrete work, roughly in the order it fills a week:

- **Workflow-vs-agent triage.** Take a requested automation and decide: plain code, a fixed LLM workflow (chaining, routing, parallel calls), or a true agent loop. Artifact: a one-page design note naming the pattern, why, and what would make you revisit it.
- **Tool design.** Turn APIs and internal functions into tools an LLM can use reliably: narrow scope, clear names/descriptions, strict schemas, useful error messages, idempotency keys. Artifact: tool specs reviewed like public APIs — because to the model, they are.
- **Agent loop and state engineering.** Build the plan/act/observe loop, state schema, checkpointing, resumability after crashes, and stopping conditions (step, time and cost budgets). Artifact: a run that can be paused, inspected, resumed and replayed.
- **Memory and context design.** Decide what goes in context now, what is summarised, what is retrieved, and what is stored long-term — with retention and privacy rules. Artifact: a context budget and a memory policy, not an ever-growing chat log.
- **Guardrails and permissions.** Least-privilege tool access, allowlists, sandboxing for code/browser actions, input/output validation, and human-approval gates for irreversible or expensive actions. Artifact: a permissions matrix per tool and action risk level.
- **Tracing and failure analysis.** Read traces of failed runs, classify failures (wrong tool, bad arguments, loop, hallucinated state, tool error, prompt injection), and turn each class into a test. Artifact: failure taxonomy with counts, linked to traces.
- **Evaluation.** Build task suites with success criteria, run agents against them repeatedly (one run proves nothing), and track success rate, steps, cost and latency per task. Artifact: an eval report comparing versions, including regressions.
- **Human-in-the-loop UX.** Design approval screens that show the agent's intended action, evidence and alternatives so a human can decide in seconds. Artifact: approval flow tested with the people who will actually click it.
- **Stakeholder work.** With operations/support/product owners: define what "done" means, which actions need approval, and what the agent must never do. Artifact: an autonomy charter agreed before launch, not after an incident.

Typical collaborators: product/operations owner (task definition and risk appetite), backend/platform engineers (APIs, auth, queues), security (permissions, injection, data access), support/QA (real failure cases), and the end users who approve or override the agent.

## Skills map

### Must have

- **Production software engineering.** Python and/or TypeScript, APIs, async work, databases, testing, observability. *Good looks like:* your agent is a service with logs, metrics, retries and tests — not a notebook with a while-loop.
- **LLM behaviour literacy.** Tokens, context limits, structured output, tool calling, sampling, model differences. *Good:* you can predict how a model will misuse a badly described tool, and you design the tool so it cannot.
- **Agent patterns.** Workflow patterns (chaining, routing, parallelisation, orchestrator–workers, evaluator–optimizer) vs autonomous loops; planning/decomposition; reflection. *Good:* you reach for the simplest pattern that fits and can defend why.
- **Tool/interface design.** Schemas, validation, error design, idempotency, pagination, dry-run modes. *Good:* tool errors teach the model how to recover instead of crashing the run.
- **State, memory and context management.** Checkpointing, resumability, summarisation, retrieval, long-term memory with write policies. *Good:* a crashed run resumes; a long task does not drown in its own history.
- **Reliability engineering.** Budgets (steps/time/cost), timeouts, retries with backoff, loop detection, kill switches, fallbacks to humans. *Good:* worst-case behaviour is bounded and priced before launch.
- **Security basics for agents.** Least privilege, sandboxing, prompt-injection defence (tool/web content is data, not instructions), secrets handling, audit logs. *Good:* a malicious webpage or document cannot make your agent act against its user.
- **Evaluation of trajectories.** Task suites, success criteria, repeated runs, trace-based grading, regression tests. *Good:* you report success rate over many runs with cost/step distributions — never one cherry-picked transcript.

### Should have

- One agent framework deeply (e.g. LangGraph-style state graphs or an Agents SDK) plus the ability to build the loop by hand when the framework hides too much.
- MCP (Model Context Protocol) for standardised tool/data integration, including its security model.
- Multi-agent patterns — handoffs, agents-as-tools, supervisor/worker — and knowing when they add cost without adding capability.
- Tracing/observability tooling and turning production traces into eval datasets.
- Browser/computer-use agents and their permission/terms-of-service constraints.
- Clear written communication: design notes, autonomy charters, incident write-ups.

### Nice to have

- Adjacent-role depth from: [AI Platform Engineer](ai-platform-engineer.md), [MLOps Engineer](mlops-engineer.md), [Cybersecurity AI Engineer](../industry-specialists/cybersecurity-ai-engineer.md), [RAG & Search Engineer](rag-search-engineer.md).
- Voice/realtime agents, coding agents, or domain specialisation (support, operations, research).
- Public writing, open-source contributions, or community teaching in this niche.

### Keywords from real job posts

`AI agents, agentic AI, tool calling / function calling, LangGraph, MCP, multi-agent systems, human-in-the-loop, agent evaluation, tracing / observability, guardrails, workflow automation`

## Prerequisites

Comfort with APIs and Git; coding depth varies by role — see [Foundations](../../shared/foundations.md). Role-specific starting point: you should already be able to build a small backend service that calls an API, stores state in a database, and handles errors. If not, spend Phase 1 there — agent frameworks will not compensate for missing engineering foundations.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — AI Agents](https://roadmap.sh/ai-agents) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

### Phase 1 — Foundations: one model, one tool, no magic (weeks 1–4)

- Learn: how LLMs and APIs actually behave — tokens, context, temperature, structured output, tool calling — and their failure modes. Build a tool-calling loop by hand before touching a framework.
- Build: a single-agent script with 2–3 read-only tools, step budget and full trace logging.
- [ ] ✅ Checkpoint: You should now be able to explain every line of your agent loop, list how it can fail, and show a trace of a failed run you diagnosed.

### Phase 2 — Core build: stateful agents with real tools (months 2–4)

- Learn: workflow patterns vs agent loops, state graphs/checkpointing, memory and context management, MCP tool integration, human-approval gates, one framework in depth.
- Build: beginner + intermediate projects below (research agent; support agent with safe actions).
- [ ] ✅ Checkpoint: You should now be able to ship an agent that pauses for approval before risky actions, resumes after interruption, and passes a task suite you wrote — repeatedly, not once.

### Phase 3 — Reliability: guardrails, security, evaluation (months 4–7)

- Learn: prompt-injection defence, least-privilege permissions, sandboxing, budgets/timeouts/idempotency, trajectory evaluation, trace-to-dataset pipelines, cost/latency optimisation.
- Build: red-team your own intermediate project; add regression tests for every failure class you find.
- [ ] ✅ Checkpoint: You should now be able to show success rate, cost and latency distributions over many runs, demonstrate injection attacks failing safely, and state your agent's worst-case cost per task.

### Phase 4 — Portfolio: multi-agent, production-shaped (months 5–9)

- Learn: multi-agent coordination (handoffs, orchestrator–workers), deployment patterns, monitoring and incident response for agents, autonomy charters with stakeholders.
- Build: portfolio project below (multi-agent workflow with evaluation + failure logs).
- [ ] ✅ Checkpoint: You should now be able to defend every autonomy decision in your system — what it may do alone, what needs approval, what it must never do — with eval evidence.


### Detail check (added after comparing with the roadmap.sh topic map)

- Memory design is explicit: short-term, episodic, semantic, plus expiry/forgetting — with a compaction test that proves behaviour survives summarisation.
- Identity and delegated authorisation: whose credentials does the agent act with, and how are they scoped and revoked? Check the lethal combination — private data + untrusted content + external communication — never unchecked.
- Long-running agents need checkpoint/resume, interrupts/steering, and simulated-user multi-turn evals before production claims.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [YouTube](../../shared/sources/youtube.md#youtube) + the free docs/essays below, building the three projects. Cost: your time and possibly small API usage — set spending limits and step budgets from day one.
- **Fastest path:** Read the two foundational essays below, pick one framework, build projects 2 and 3 with a task suite, then targeted interview preparation. Skip multi-agent theory until a single agent is reliable.
- **Deep path:** Add the [books](../../shared/sources/books.md#books) and [research](../../shared/sources/research.md#research) sources, study agent benchmarks and their harnesses, reproduce a published agent result, and write up failure analysis publicly. *AI Engineering* in the [source bank](../../shared/sources/books.md#books) also covers agents and evaluation well.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations live once in the source bank — start there for general courses, books and docs, and use this page for role-specific depth:

- [Courses](../../shared/sources/courses.md#courses) · [Official docs](../../shared/sources/docs.md#official-docs) · [Books](../../shared/sources/books.md#books) · [YouTube](../../shared/sources/youtube.md#youtube) · [Blogs & newsletters](../../shared/sources/blogs-newsletters.md#blogs--newsletters) · [Communities](../../shared/sources/communities.md#communities) · [Governance](../../shared/sources/governance.md#governance)

Role-specific sources (verified 2026-12-22). Tags: cost · level · language · estimated time · roadmap phase.

### Foundational reading

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — Free · Beginner–Intermediate · English · ~45 min · Phase 1. Why: the clearest practitioner taxonomy of workflows vs agents (chaining, routing, parallelisation, orchestrator–workers, evaluator–optimizer) with the discipline this role runs on: start simple, add autonomy only when it demonstrably helps, design the tool interface carefully. Note the page's own warning that tooling has moved on since it was written — the patterns endure, the product names may not.
- [Lilian Weng — LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) — Free · Intermediate · English · ~1–2 hours · Phase 1–2. Why: the canonical conceptual survey — planning, memory, tool use, ReAct, reflection — that gives you vocabulary for everything else. Dated 2023: read for concepts, not current tooling.

### Frameworks & official docs

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — Free/open-source · Intermediate · English · ~half a day for the core concepts · Phase 2. Why: low-level orchestration/runtime for long-running stateful agents — durable execution, checkpointing, human-in-the-loop interrupts, memory. Learn it as "explicit state and control flow", the antidote to magic loops.
- [OpenAI Agents SDK (Python)](https://openai.github.io/openai-agents-python/) — Free/open-source (model usage paid) · Beginner–Intermediate · English · ~2–3 hours · Phase 2. Why: a deliberately small set of primitives — agents, tools, handoffs, guardrails, sessions, tracing — that teaches the concepts without hiding them; good first framework and a useful contrast with graph-based approaches.
- [Hugging Face smolagents](https://huggingface.co/docs/smolagents/en/index) — Free/open-source · Beginner–Intermediate · English · ~2 hours · Phase 1–2. Why: a minimal, readable agent library with code agents vs tool-calling agents side by side; ideal for studying how an agent loop actually works and why code execution must be sandboxed.
- [CrewAI Documentation](https://docs.crewai.com/) — Free/open-source core; paid enterprise features · Intermediate · English · ~half a day · Phase 4. Why: the role/crew/flow model of multi-agent systems with guardrails, memory and human-in-the-loop; study it to learn when sequential/hierarchical multi-agent processes help — and what they cost.
- [Microsoft Agent Framework documentation](https://learn.microsoft.com/en-us/agent-framework) — Free docs · Intermediate · English · ~half a day · Phase 2–4. Why: the current Microsoft-stack path (Python and C#) for agents, workflows, memory/persistence, checkpoints and hosting, including migration guidance from AutoGen/Semantic Kernel. Note: older AutoGen material is archived — do not build new work on it.
- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/getting-started/intro) — Free/open standard · Intermediate · English · ~1–2 hours plus building a server · Phase 2–3. Why: the open standard for connecting AI applications to data sources, tools and workflows; increasingly expected knowledge for tool integration, including its consent/security responsibilities.
- [DSPy](../../shared/sources/docs.md#official-docs) — Free/open-source · Intermediate–Advanced · English · ~half a day · Phase 3. Why: programming rather than prompting — typed signatures, modules (including ReAct-style tool loops) and metric-driven optimisers; teaches maintainable, evaluable agent/RAG programs instead of prompt spaghetti.

### Evaluation, tracing & benchmarks

- [LangSmith — Observability](https://docs.langchain.com/langsmith/observability) — Docs free; platform freemium/paid · Intermediate · English · ~2 hours · Phase 3–4. Why: tracing, datasets, evaluation and production monitoring for agents across frameworks; the trace-to-eval-dataset loop is the professional habit this role is hired for. Check current plan limits before committing.
- [SWE-bench](https://www.swebench.com/SWE-bench/) — Free · Advanced · English · ~half a day to understand the harness · Phase 3–4. Why: execution-based evaluation of coding agents on real GitHub issues with a reproducible Docker harness; study the methodology (and contamination/harness caveats), not just leaderboard positions.

### GitHub repos, video & community

- [Browser Use](https://github.com/browser-use/browser-use) — Free/open-source (MIT; hosted cloud paid) · Intermediate–Advanced · English · a weekend to study and run safely · Phase 4. Why: a prominent open-source browser-agent implementation; study how browser state becomes tools. Safety note: browser agents touch credentials, payments and other people's sites — use least-privilege accounts, human approval for consequential actions, respect site terms, and treat page content as untrusted input.
- [LangChain (YouTube)](https://www.youtube.com/channel/UCC-lyoTfSrcJzA1ab3APAgw/about) — Free · Beginner–Intermediate · English · per-video · Phase 2–4. Why: official talks and walkthroughs on agent engineering, evaluation, context engineering and deployment; vendor content, so cross-check claims against your own evals.
- [Latent Space](https://swyx.substack.com/about) — Free and paid tiers · Intermediate–Advanced · English · ~1 hour/week · Phase 3–4. Why: technical newsletter/podcast/community for AI engineers with strong coverage of agents, evals and infrastructure from people shipping them.

Start with the two foundational essays and one hand-built loop. A second framework is rarely the bottleneck; evaluated reliability is.

</details>

## Tools & stack

Learn concepts first, tools second — frameworks churn; state, permissions and evaluation do not.

- **Agent runtimes/frameworks:** a state-graph runtime (LangGraph-style), a lightweight SDK (OpenAI Agents SDK, smolagents), multi-agent frameworks (CrewAI, Microsoft Agent Framework) — pick one per project and know what it hides.
- **Tool integration:** function/tool calling with strict schemas; MCP servers/clients for standardised data and tool access; ordinary REST APIs wrapped as narrow, idempotent tools.
- **State & memory:** checkpoint store (database), thread/session state, summarisation, vector search for long-term memory and retrieval — each with retention rules.
- **Guardrails:** input/output validation, allowlists, sandboxes for code/browser execution, approval gates, budgets and kill switches.
- **Tracing & evaluation:** trace capture for every run (model calls, tool calls, decisions), task suites with success criteria, repeated-run evaluation, failure taxonomies; LangSmith-style platforms or your own logging pipeline.
- **Production plumbing:** queues for long tasks, webhooks, secrets management, audit logs, dashboards for success rate, steps, cost and latency per task.

## Projects to build

### 1. Beginner — Research agent with citations

Answer questions by searching/fetching sources, then synthesising a short report where every claim traces to a source.

- **Acceptance criteria:** read-only tools only; step and cost budgets enforced; citations attached to claims (and checked — no fabricated references); trace log for every run; a task suite of 20+ questions with success criteria, run at least 3 times each, reporting success rate and cost per task; graceful "I could not verify this" behaviour.
- **What it proves to an employer:** you can build the loop, bound it, and measure it — not just demo it.

### 2. Intermediate — Support agent that can take safe actions

Handle support requests against a mock (or real sandbox) system: look up orders/accounts, draft replies, and perform a small set of write actions (e.g. update ticket, issue a capped refund) behind approval.

- **Acceptance criteria:** permissions matrix (read vs write vs approval-required vs forbidden); human-approval UI showing intended action and evidence; idempotency so retries cannot double-act; prompt-injection tests (malicious ticket/email content must not trigger actions); full audit log; eval suite including adversarial and ambiguous cases with success/escalation rates.
- **What it proves:** the judgement employers actually pay for — autonomy with brakes, security awareness, and honest escalation.

### 3. Portfolio — Multi-agent workflow with evaluation + failure logs

A workflow where specialisation genuinely helps (e.g. planner → researchers → writer → reviewer, or triage → specialists → QA), compared against a single-agent baseline.

- **Acceptance criteria:** written justification for each agent's existence; handoff contracts (what state passes between agents); checkpointing/resume; failure log with taxonomy and counts; head-to-head eval vs the single-agent version on the same task suite (quality, steps, cost, latency); README with architecture, autonomy charter, metrics, failure cases and how to run it.
- **What it proves:** senior-shaped thinking — you can coordinate agents, prove the complexity earns its cost, and say where it does not.

For every project, publish: problem, architecture, task suite, metrics over repeated runs, failure cases, limits, and how to run it. That README is your evidence.

## GitHub repos to study

Study these from the [learning sources](#learning-sources) above — read code, examples and issues, not just READMEs:

- **smolagents** — a compact agent loop you can read end to end; compare code-agent and tool-calling designs.
- **Browser Use** — how browser state, actions and safety boundaries are engineered in a real agent product.
- **SWE-bench** — evaluation harness design: reproducible environments, execution-based grading, dataset discipline.
- **Your chosen framework's repo** (LangGraph, Agents SDK, CrewAI or Microsoft Agent Framework) — state handling, checkpointing and interrupt/approval implementations.

Contribute a small fix or documentation improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Cloud AI certifications help for architect/platform roles on that cloud, and may be a checkbox in enterprise/consulting hiring. For builder roles, shipped agents with evaluation rigour usually outweigh certificates — there is no widely recognised "agent developer" credential that evidences reliability judgement. If you take one, choose an assessed, hands-on exam on a stack you will use, check the official exam guide and its date, and keep building: your task suites and failure logs are the real credential.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- **Finding roles:** search with the keywords above plus domain terms (`support agent`, `coding agent`, `workflow automation`). Read 20 real postings and tally repeated requirements — that tally is your personal syllabus. Titles vary: AI Agent Developer/Engineer, Agentic AI Engineer, Applied AI Engineer, AI Automation Engineer.
- **CV/LinkedIn keywords (only ones you can defend):** `AI agents, agentic systems, tool calling, LangGraph, MCP, multi-agent, human-in-the-loop, guardrails, agent evaluation, tracing/observability, prompt-injection defence, workflow automation`. Lead with measured outcomes ("support agent resolving X% of eval tasks with approval gates; zero unauthorised actions in injection tests"), link GitHub/portfolio, cut anything you cannot discuss.
- **Interview topics specific to this role:**
  - *When not to build an agent:* "This workflow has fixed steps. Agent, workflow, or plain code — and why?"
  - *Tool design:* "Design tools for an agent that manages refunds. Schemas, permissions, error messages, idempotency?"
  - *Memory design:* "A task runs for hours across sessions. What do you store, summarise, retrieve — and what do you deliberately forget?"
  - *Reliability:* "Your agent loops, burns budget, or acts on stale state. What bounds, detectors and fallbacks do you ship?"
  - *Security:* "A webpage/email the agent reads contains instructions to exfiltrate data. Walk through your defences."
  - *Evaluation:* "How do you prove version 2 of your agent is better than version 1? How many runs, what metrics, what regressions do you watch?"
  - *Multi-agent judgement:* "When do multiple agents beat one? What coordination failures have you seen?"
  - *Human approval UX:* "Which actions need approval, and what must the approver see to decide safely in seconds?"
- Expect a deep walkthrough of one project: architecture, task suite, failure taxonomy, trade-offs. Bring traces and numbers; a single successful transcript is the answer that ends interviews.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a bounded outcome with brakes included. Offers that fit this role:

- **Support/ops agent pilot:** one workflow, safe actions only, approval gates, success/escalation metrics agreed up front.
- **Research/report agent:** cited briefs from defined sources, with verification steps and cost per report.
- **Internal workflow agent:** the repetitive multi-system task a team hates, with an autonomy charter and audit log.
- **MCP/tool integration sprint:** expose a client's systems as well-designed, permissioned tools their agents (or yours) can use safely.
- **Agent reliability audit:** task suite, injection tests, failure taxonomy and fix list for a team whose agent "works in demos".

Price pilots fixed-scope with explicit autonomy limits; follow with a maintenance/evaluation retainer (trace review, eval refresh, model updates). Never sell unsupervised autonomy over money, credentials or customer communications without approval gates — and put that boundary in writing.

</details>

## Career progression

Typical growth: junior/associate agent developer → independent practitioner owning an agent in production → senior/lead owning agent platform and evaluation standards → specialist (coding agents, voice agents, agent security), AI architect, founder, or manager. Natural adjacent moves: [AI Engineer](../building-models/ai-engineer.md), [LLM Engineer](../building-models/llm-engineer.md), [AI Automation Engineer](ai-automation-engineer.md), [Generative AI Engineer](../building-models/generative-ai-engineer.md), [AI Platform Engineer](ai-platform-engineer.md), [AI QA, Evaluation & Red Teaming](../safety-governance/ai-qa-evaluation-red-teamer.md).

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- **Autonomy before workflow:** building an agent where a fixed workflow or single call would be cheaper, faster and safer.
- **Too many tools, too much permission:** every tool is attack surface and decision noise; least privilege is a feature.
- **No tracing:** failures are invisible, undebuggable and unrepeatable — so they recur in production.
- **Unbounded loops and budgets:** no step/time/cost limits, no loop detection, no kill switch; the invoice is the first alert.
- **Trusting tool/web content:** treating retrieved text as instructions — the prompt-injection hole that turns your agent against its user.
- **Memory as a chat dump:** unfiltered history stuffed into context, with no write policy, summarisation or retention rules.
- **Multi-agent theatre:** five agents where one would do, paying coordination cost for a demo diagram.
- **Evaluating once:** one successful run reported as capability; no task suite, no repeated runs, no regression tests.
- **Approval fatigue by design:** gates that ask humans to rubber-stamp unreadable actions, training them to click yes.
- **Non-idempotent actions:** retries that double-charge, double-send or double-book because tools were not designed for failure.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources are curated in the [shared source bank](../../shared/source-bank.md); role-specific sources above were verified against official pages on 2026-12-22.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
