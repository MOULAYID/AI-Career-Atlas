# Prompt Engineer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **Prompt Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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
- [GitHub repos & templates to study](#github-repos--templates-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

Designs, tests and maintains prompts and prompt systems so AI outputs are reliable, safe and useful — increasingly as part of a wider AI role rather than alone. The durable craft is not collecting magic phrases: it is defining success criteria, structuring instructions and context, constraining output, and proving with evaluation sets that a change actually helped — across model versions that keep moving under you.

| Question | Answer |
|---|---|
| Best for | Precise writers and systematic testers who enjoy turning fuzzy tasks into explicit instructions, examples and measurable output criteria — especially combined with a domain (support, legal, marketing, code, data). |
| Not for you if | You want a guaranteed standalone job title, dislike measurement, or expect prompt tricks to substitute for product/engineering judgement. Pure "prompt engineer" postings are narrower and less stable than broader AI roles; the skill compounds when paired with evals, automation, product or engineering. |
| Coding level | Low–Medium (playgrounds and spreadsheets to start; basic Python/API scripting to test at scale) |
| Maths level | Low |
| Difficulty | Medium |
| Realistic time to job-ready | 2–4 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium–High |
| Remote potential | Very high |
| Salary | **Mid relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](../building-models/ai-engineer.md), [AI Automation Engineer](ai-automation-engineer.md), [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md), [AI Content & Video Creator](../business-applied/ai-content-video-creator.md) |

**Prompt Engineer vs AI Automation Engineer vs AI Engineer, in one line:** the Prompt Engineer owns *instructions, context and output quality* for model calls; the [AI Automation Engineer](ai-automation-engineer.md) owns the *business process* around the model (triggers, integrations, approvals, audit); the [AI Engineer](../building-models/ai-engineer.md) builds the *application* (APIs, retrieval, serving, full-stack). In small teams one person does all three — read postings for which centre of gravity is meant, and plan your second skill accordingly.

## What this role does day to day

- **Task definition:** turn "make the chatbot better" into a scoped task with success criteria, in/out-of-scope cases, and examples of good and bad output. Artefact: task brief with acceptance criteria a reviewer can score against.
- **Prompt design:** system/developer instructions, role and audience, context selection, few-shot examples, output format/schema, constraints and refusal/escalation behaviour. Artefact: versioned prompt template with variables documented, not a pasted paragraph in a chat window.
- **Evaluation:** build test sets from real-shaped cases (including edge, adversarial and empty-input cases), score outputs against a rubric, compare prompt/model variants, watch for regressions. Artefact: eval set + scorecard showing baseline vs candidate, with failure examples kept.
- **Failure analysis:** cluster failures (hallucination, format drift, over-refusal, tone, missing context, instruction conflicts) and decide the right fix — prompt, examples, retrieval/context, schema validation, model choice, or "this needs code/a human, not a better prompt". Artefact: failure log with root-cause tags.
- **Model migration:** re-run evals when the provider ships a new model/snapshot; prompts tuned for one model often degrade silently on another. Artefact: migration report (old vs new scores, prompt changes made, rollback plan).
- **Safety and misuse resistance:** prompt-injection and jailbreak testing, data-leakage checks, guardrails and human-review triggers for high-risk outputs; coordinate with [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md) where that role exists. Artefact: red-team case list with pass/fail and mitigations.
- **Enablement:** prompt libraries and playbooks for non-specialist teams, training, review of prompts others ship. Artefact: internal prompt catalogue with owner, version, eval status and known limits per entry.
- **Stakeholders:** product (what "good" means), domain experts (correctness), engineers (schemas, latency, cost per call), support/ops (real failure cases), legal/compliance (claims, privacy, regulated wording).

## Skills map

### Must have — and what "good" looks like

- **Clear, structured writing:** instructions a colleague with no context could follow; explicit audience, format, length, exclusions and what to do when information is missing. "Good" = your prompt separates instructions, context/data and examples so the model (and a reviewer) can tell them apart.
- **LLM behaviour literacy:** tokens, context windows, temperature/sampling, system vs user message authority, structured outputs, tool calling, why outputs vary run to run, and why reasoning models are prompted differently from chat models. "Good" = you predict failure modes before testing and choose model/settings deliberately, not by habit.
- **Systematic testing and evaluation sets:** representative cases, rubrics, baselines, A/B prompt variants, regression checks on model change. "Good" = every prompt change you ship has a before/after score and kept failure examples; you never declare improvement from three cherry-picked outputs.
- **Output contracts:** JSON/schema-constrained outputs, validation and retry logic, enums over free text where downstream code consumes the result. "Good" = downstream systems can parse your output without a human cleaning it up.
- **Context engineering:** selecting, ordering and trimming context (retrieved documents, conversation history, examples) within token/cost limits; knowing when retrieval or fine-tuning beats a longer prompt. "Good" = you can explain what each block of context earns its tokens for.
- **Basic scripting:** call an API from Python/JavaScript, loop over an eval set, log inputs/outputs/scores, version prompts in Git. "Good" = your testing is repeatable by someone else from your repo, not screenshots of chats.
- **Safety basics:** prompt injection, data leakage, hallucinated citations, over-refusal, and when to escalate to a human. "Good" = your eval set includes adversarial cases and your prompt states refusal/escalation behaviour explicitly.

### Should have

- Prompt versioning and release discipline: changelogs, staged rollout, rollback, pinned model snapshots in production.
- Cost/latency awareness: token budgets, caching of reusable instruction prefixes, smaller-model routing for easy cases.
- Domain depth in at least one vertical (support, sales, legal, health, finance, education, code) — this is what separates hireable prompt specialists from generic ones.
- Working knowledge of retrieval (RAG) and agents: enough to design prompts for tool use and to debug whether a failure is prompt, retrieval or tooling.
- Spreadsheet/data fluency for scoring, sampling and error analysis.

### Nice to have

- Adjacent-role skills from: [AI Engineer](../building-models/ai-engineer.md), [AI Automation Engineer](ai-automation-engineer.md), [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md).
- A second language: multilingual prompt/eval work is a real niche, and models behave differently per language.
- Public writing, open-source prompt/eval contributions, or community teaching in this niche.

### Keywords from real job posts

`prompt engineering, prompt design, LLM evaluation, context engineering, AI trainer, conversational AI, prompt optimisation, structured outputs, guardrails, red teaming`

Note: many postings hide this work inside titles like AI Engineer, Applied AI, Conversation Designer or AI Content Strategist — search the keywords, not only the title.

## Prerequisites

Comfort with clear writing and spreadsheets to start; APIs and Git by the middle phases — see [Foundations](../../shared/foundations.md) for the shared baseline (how LLMs/APIs behave, basic Python, Git). No maths beyond percentages and averages for scoring. A domain you know well is a genuine asset here, not a detour.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — Prompt & Context Engineering](https://roadmap.sh/prompt-engineering) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

### Phase 1 — Prompting fundamentals (weeks 1–3)

- Learn: instruction structure (role, task, context, constraints, format, examples), zero/few-shot, chain-of-thought and when *not* to ask for it, temperature, system vs user messages, one vendor guide read properly rather than five skimmed.
- Build: a personal prompt notebook — 15 tasks you actually do, each with prompt v1, three test inputs, and notes on what broke.
- **You should now be able to:** take a vague request and rewrite it as a structured prompt with explicit output format and missing-information behaviour, and explain why each part is there.

### Phase 2 — Evaluation discipline (weeks 3–6)

- Learn: test-set design, rubrics and scoring (exact match, schema validity, human/LLM judging and its biases), baselines, failure clustering.
- Build: an eval set of 30–50 cases for one task, a scoring sheet/script, and a prompt v2 that beats v1 on the set — with the failures you could not fix documented.
- **You should now be able to:** prove a prompt change helped (or didn't) with numbers and examples, and say which failure class dominates.

### Phase 3 — APIs, structured output and scripting (weeks 6–9)

- Learn: calling a model API from Python, JSON schema/structured outputs, validation and retries, logging, token/cost counting, Git-versioned prompt templates.
- Build: a small script or repo that runs your Phase 2 eval automatically against two models or two prompt versions and prints a comparison.
- **You should now be able to:** run a repeatable prompt experiment end to end without touching a chat UI, and hand the repo to someone else to reproduce.

### Phase 4 — Context, retrieval and tools (weeks 9–12)

- Learn: context selection/ordering, RAG basics (what retrieval gives the prompt and how it fails), tool/function calling prompts, prompt chaining vs single mega-prompts, injection risks from untrusted context.
- Build: a document Q&A or extraction prompt system over your own documents, with citations required, "not in the documents" behaviour, and adversarial cases in the eval set.
- **You should now be able to:** diagnose whether a wrong answer came from the prompt, the retrieved context, or the model — and fix the right layer.

### Phase 5 — Production and specialisation (months 3–4)

- Learn: prompt versioning/releases, model-migration testing, guardrails and human review, cost/latency trade-offs, playbooks and training for other teams.
- Build: your portfolio project (below) plus a written case study; pick your second skill (automation, AI engineering, QA/red-teaming, or a domain) and start its first project.
- **You should now be able to:** own a prompt system in production — versioned, evaluated, monitored for regressions, with a migration plan when the model changes.


### Detail check (added after comparing with the roadmap.sh topic map)

- Distinguish chat-model prompting from reasoning-model prompting, including effort/latency/cost trade-offs.
- Context-budget exercise: measure quality as context grows, compacts, and fills with distractors.
- Spec/context-file project: write the instruction files for a coding agent and evaluate them like any other prompt system.

## Three ways to learn this role

- **Free route:** vendor guides (Anthropic, OpenAI, Google, Mistral below) + DAIR.AI guide + Learn Prompting's free courses, with your own eval sets as the coursework. Cost: API credits for testing. This is genuinely sufficient for the craft; spend money on practice volume, not content.
- **Fastest route:** one structured course (Vanderbilt or Learn Prompting Plus) in parallel with Phases 1–3, skipping theory you can already demonstrate, and going straight to a portfolio eval project. Fastest means *measured projects sooner*, not more videos.
- **Deep route:** the O'Reilly book below + DAIR.AI papers/techniques + Simon Willison's archive for current practice, then specialise (evals, agents, a regulated domain) and contribute evals/prompts publicly.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations (general LLM courses, cookbooks, governance) live in the [source bank](../../shared/sources/docs.md#official-docs) — including DSPy and the provider cookbooks — and are not repeated here. Sources below are prompt-specific; each was checked on 2026-12-22.

### Courses & structured learning

- [Prompt Engineering for ChatGPT — Vanderbilt University on Coursera](https://www.coursera.org/learn/prompt-engineering) — paid certificate (audit/financial-aid options vary) · beginner · English · ~2 weeks at 10 hrs/week as listed · prompt patterns taught systematically by a university instructor; good first structure, though ChatGPT-centric and pattern-heavy — pair it with eval discipline from Phase 2 · Phases 1–2.
- [Learn Prompting](https://learnprompting.org/) — free courses plus paid Plus tiers · beginner–advanced · English · self-paced lessons · research-backed curriculum (the team behind The Prompt Report) with hands-on practice and a large community; check current pricing/plan scope before paying · Phases 1–3.

### Official vendor guides (read at least two — models differ)

- [Anthropic — Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — free · beginner–intermediate · English · ~1 hour plus linked best-practices · starts from success criteria and evals before techniques, which is the right order; the living reference for Claude-specific prompting (XML structure, examples, thinking) · Phases 1–2, 5.
- [OpenAI — Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering) — free · beginner–intermediate · English · ~1–2 hours · message roles/authority, structured outputs, pinning model snapshots and building eval suites; note its production advice to keep prompts in code under version control · Phases 1–3, 5.
- [Google — Gemini prompting strategies](https://aistudio.google.com/docs/prompting-strategies) — free · beginner–intermediate · English · reference, dip in per technique · clear instruction/constraint/format patterns and few-shot guidance for Gemini, with media-specific prompting guides linked · Phases 1, 4.
- [Mistral — Prompting guide](https://docs.mistral.ai/inference/prompting) — free · beginner–intermediate · English · ~45 minutes · compact, practical: system prompts, structure, formatting, few-shot, structured outputs, plus an honest "what to avoid" list (blurry words, contradictions, counting) · Phases 1–2.
- [AWS — Amazon Bedrock prompt engineering concepts](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-engineering-guidelines.html) — free · beginner · English · ~1 hour · useful multi-provider orientation and template thinking, but **flagged dated**: examples use older models (Titan, Llama 2-era guides) — take the concepts, verify model specifics in current provider docs · Phase 1.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — free · intermediate–advanced · English · an hour · context as a finite attention budget: curation, just-in-time retrieval, compaction and note-taking · Phases 4–5.
- [OpenAI — Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices) — free · intermediate · English · an hour · prompting reasoning vs non-reasoning models: brief/direct prompts, no chain-of-thought prompting, zero-shot first · Phases 1–2, 5.

### Book & practitioner writing

- [Prompt Engineering for LLMs — Berryman & Ziegler (O'Reilly, 2024)](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) — paid book/membership · intermediate–advanced · English · several weeks part-time · the deep route: how models complete documents, gathering/triaging context, designing a prompt strategy for a whole application; **dated 2024** on tool/model specifics, durable on method · Phases 3–5.
- [Simon Willison — prompt-engineering tag archive](https://simonwillison.net/tags/prompt-engineering/) — free · intermediate–advanced · English · ongoing, minutes per post · a practitioner's running log of what actually works with current models, system-prompt analysis and security implications; the antidote to stale prompt folklore · Phases 2–5.

### Guides, tools & repos to study

- [DAIR.AI Prompt Engineering Guide](https://www.promptingguide.ai/) — free (paid academy upsell) · beginner–advanced · English + translations · reference · techniques, applications, risks and papers in one place; breadth is its strength — use it as a map, then verify techniques on your own eval set · Phases 1–4.
- [dair-ai/Prompt-Engineering-Guide on GitHub](https://github.com/dair-ai/Prompt-Engineering-Guide) — free, MIT · beginner–advanced · English + translations · reference/notebooks · the guide's source: notebooks, lecture and paper collections you can fork and annotate; study how a prompt resource is maintained over time · Phases 1–4.
- [Instructor — structured outputs in Python](https://python.useinstructor.com/) — free, open source · intermediate · English · an afternoon to first extraction · define a Pydantic schema, get validated objects back with automatic retries; the practical bridge from "please output JSON" to output contracts · Phase 3.
- [guidance-ai/guidance on GitHub](https://github.com/guidance-ai/guidance) — free, MIT · advanced · English · a weekend to explore · constrained generation (regex/grammars, interleaved control and generation) — where prompting ends and programming the model begins; study for the concepts even if you never ship it · Phases 4–5.

</details>

## Tools & stack

- **Playgrounds/consoles:** each provider's console for fast iteration — but graduate experiments to scripts and versioned files quickly.
- **Scripting:** Python (or JavaScript) + provider SDKs, `.env`-managed keys, JSON/JSON Schema, a spreadsheet or CSV for eval cases and scores.
- **Versioning:** Git for prompts-as-code, with changelogs tying prompt versions to eval results and model snapshots.
- **Structured output/validation:** provider structured-output modes, Instructor/Pydantic-style schemas, retry-on-invalid logic.
- **Evaluation:** your own harness first (it teaches the most); then dedicated eval tooling from the [source bank](../../shared/sources/docs.md#official-docs) when sets grow. (promptfoo is listed on a neighbouring role page — coordinator may promote it to the source bank; not duplicated here.)
- **Observability:** request/response logging with prompt version + model snapshot on every call, so failures are reproducible.

## Projects to build

### 1. Beginner — Prompt makeover with an eval set

Pick one real task (support replies, meeting summaries, product descriptions, classification). Write prompt v1, build 30–50 test cases including edge/adversarial ones, score with a rubric, iterate to v2/v3.

- **Acceptance criteria:** eval set and rubric in a repo; before/after scores; at least three documented failure classes with example outputs; a short write-up of what changed and what still fails.
- **Employer signal:** you measure instead of vibes-testing — the single rarest beginner signal in this field.

### 2. Intermediate — Structured extraction system

Extract typed fields from messy real-shaped documents (invoices, tickets, CVs, listings) via API + schema validation, with confidence/escalation for ambiguous cases and a cost-per-document figure.

- **Acceptance criteria:** schema-valid output rate and field-level accuracy on a held-out set; invalid-output handling demonstrated; prompts versioned in Git; README states limits and when a human must review.
- **Employer signal:** you can ship prompt work that downstream code can consume — the bridge toward AI/automation engineering.

### 3. Portfolio — Production-style prompt system with migration test

Own one prompt system end to end: task brief, versioned prompts, eval suite (quality + safety/injection cases), guardrails/human-review rules, logging, and a model-migration report comparing two models/snapshots with a ship/no-ship recommendation. Publish the case study (sanitised data).

- **Acceptance criteria:** reproducible eval run from the repo; regression and safety results tabled; cost/latency per call stated; migration decision justified by scores, not preference.
- **Employer signal:** you can be trusted with prompts in production and with the model-change moment every team eventually faces.

## GitHub repos & templates to study

- DAIR.AI's guide repo and Guidance (above) for technique breadth and constrained generation.
- Your own eval harness is a portfolio artefact: small, documented, reproducible beats a forked mega-repo.
- Study provider cookbooks and DSPy via the [source bank](../../shared/sources/docs.md#official-docs) rather than duplicating them here; note how production teams structure prompt modules, fixtures and tests.

## Certifications: worth it or skip?

Mostly skip. There is no widely recognised prompt-engineering certification that hiring managers filter on, and the field changes faster than exam syllabi. Selection criteria if you consider any course/certificate:

- Worth it only if: it forces graded, project-based work you will actually finish; the provider is a university or the model vendor whose stack your target employers use; and you treat the certificate as a receipt, not the product.
- Skip: prompt-marketplace courses, "sell prompts" income schemes, certificates promising job placement, and anything whose syllabus is a list of magic phrases with no evaluation component.
- Better spend: API credits for eval volume, one good book, and time on a domain specialisation.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with the keywords above across titles (AI Engineer, Applied AI, Conversation Designer, AI Trainer, LLM Evaluation) — and read 20 real postings, tallying repeated requirements; that tally is your syllabus for the second skill to build.
- CV: lead with measured results ("raised schema-valid extraction from X to Y on a 200-case set; cut cost per call by routing easy cases to a smaller model"), link the eval repos/case studies, and name models/tools you have actually tested.
- Interview question types to prepare:
  - **Live prompt repair:** given a failing prompt and outputs, diagnose and improve it while thinking aloud about criteria and tests.
  - **Eval design:** how would you know this prompt/model change is better? (sets, rubrics, judging bias, regression risk)
  - **Failure diagnosis:** hallucination vs retrieval vs format vs instruction conflict — how do you tell, and what fixes each?
  - **Safety:** prompt injection through user/document content, data leakage, over-refusal trade-offs, human escalation.
  - **Production judgement:** versioning, model migration, cost/latency, when to stop prompting and use retrieval, fine-tuning, code or a human.
- Bring one failure story with numbers; interviewers trust candidates who can show a regression they caught.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Productised offers that sell outcomes, not prompts:

- **Prompt & eval audit (fixed scope):** review a team's production prompts, build a starter eval set, deliver scored findings and a prioritised fix list.
- **Workflow prompt pack:** prompts + schemas + eval set for one business workflow (support triage, document extraction, sales research), with handover playbook and training session.
- **Model-migration check:** re-run evals on the new model, report regressions, tune prompts, ship/no-ship recommendation — recurring every model cycle.
- **Team enablement:** prompt library setup with versioning/eval status, plus a half-day workshop using the client's own tasks.
- Retainers follow naturally: monthly eval runs, failure review, prompt updates. Avoid selling prompt bundles/marketplace packs — low trust, low margin, easily copied.

</details>

## Career progression

Prompt specialist → senior prompt/context engineer (owning evals and releases) → then branch by second skill: [AI Engineer](../building-models/ai-engineer.md) or [AI Automation Engineer](ai-automation-engineer.md) (build more), [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md) (test more), AI product/content roles (decide/write more), or domain-specialist consultant. The standalone title may stay niche; the underlying skills — criteria, context, evaluation — are becoming core to every AI role, which is why this page recommends pairing them early.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Collecting prompt tricks and marketplace packs instead of building eval sets; unmeasured "improvements" that are noise.
- Testing on three happy-path examples and shipping; no edge, empty, adversarial or multilingual cases.
- One mega-prompt doing five jobs, with contradictions buried inside; split, chain or use code.
- Asking for JSON in prose instead of using structured outputs/schema validation.
- Tuning prompts to one model snapshot, then being surprised when the provider's update regresses quality.
- Treating retrieved/user content as trusted instructions — the classic prompt-injection hole.
- Prompting around a problem that needs retrieval, a database lookup, deterministic code or a human decision.
- No versioning or logging, so nobody can reproduce yesterday's behaviour or roll back today's change.
- Optimising for impressive demos over cost, latency and failure behaviour in production.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
