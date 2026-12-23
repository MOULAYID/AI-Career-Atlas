# Generative AI Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **Generative AI Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds products and features that generate text, images, audio, video or code with foundation models — and owns the unglamorous half of that job: evaluation, consistency, safety, latency and cost. The demo is the easy part; this role exists because generated output is probabilistic, so someone has to prove it is good enough, safe enough and cheap enough to ship.

| Question | Answer |
|---|---|
| Best for | Builders who like shipping user-facing features, enjoy comparing models and prompts experimentally, and are comfortable judging quality with data instead of vibes. |
| Not for you if | You want deterministic systems with exact right answers, dislike ambiguity in "is this output good?", or need a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | High — production Python (or TypeScript), APIs, async jobs, and enough ML tooling to fine-tune and evaluate |
| Maths level | Low–Medium for product roles; Medium–High if you go deep into diffusion/transformer internals |
| Difficulty | Medium–Hard |
| Realistic time to job-ready | 4–9 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Very high |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](ai-engineer.md), [LLM Engineer](llm-engineer.md), [AI Content & Video Creator](../business-applied/ai-content-video-creator.md), [AI Agent Developer](../product-engineering/ai-agent-developer.md), [RAG & Search Engineer](../product-engineering/rag-search-engineer.md), [AI QA, Evaluation & Red Teaming](../safety-governance/ai-qa-evaluation-red-teamer.md) |

**How this role differs from its neighbours.** An [LLM Engineer](llm-engineer.md) specialises in language models; a Generative AI Engineer works across modalities (text, image, audio, video) and owns output quality end to end. An [AI Agent Developer](../product-engineering/ai-agent-developer.md) builds systems that *act* over multiple steps with tools; this role builds systems that *generate* artefacts. The overlap is real — evaluation, guardrails and cost control are shared craft — but the centre of gravity is different: here it is the generated artefact and whether it is fit to show a user.

## What this role does day to day

Concrete work, roughly in the order it fills a week:

- **Model selection experiments.** Take a product requirement ("generate on-brand product photos", "summarise support calls in our tone") and run the same test set through two or three candidate models/providers. Artifact: a short comparison note with quality scores, latency, cost per output and failure examples — not a screenshot of the best result.
- **Prompt and system design.** Write and version system prompts, few-shot examples, structured-output schemas and generation parameters (temperature, seed, aspect ratio, duration). Artifact: prompts in version control with a changelog, treated like code.
- **Evaluation set building.** Collect representative inputs — including ugly edge cases, other languages, adversarial requests — and define scoring rubrics with product/design stakeholders. Artifact: a labelled eval set plus a rubric a second human can apply consistently.
- **Quality review loops.** Read or view sampled production outputs, classify failures (hallucination, off-brand, broken anatomy, wrong language, unsafe), and decide whether the fix is prompt, retrieval, fine-tuning, a filter, or a product change. Artifact: failure taxonomy with counts by category.
- **Fine-tuning and adaptation.** Prepare and clean training data, run LoRA/SFT jobs, compare against the prompting baseline, and check for regressions and catastrophic forgetting. Artifact: training config, data card, before/after eval report.
- **Media workflows.** Build image/video/audio pipelines: reference images, masks, upscaling, consistency checks across a set, captions/subtitles, loudness normalisation. Artifact: a reproducible workflow (e.g. a saved node graph or pipeline config) others can rerun.
- **Safety and policy work.** Add input/output moderation, blocklists, human review queues for public-facing content, provenance/watermarking where required, and check model/data licences before commercial use. Artifact: a launch checklist signed off with legal/product.
- **Cost and latency engineering.** Cache, batch, route easy requests to smaller models, set per-user budgets, add fallbacks when a provider is down or a model version changes. Artifact: a dashboard of cost per successful output, not just cost per call.
- **Stakeholder translation.** Explain to product, design, marketing or legal why output quality varies, what a model upgrade would change, and what cannot be promised. Artifact: honest capability notes in the launch doc.

Typical collaborators: product manager (scope and success metric), designer/brand owner (what "on-brand" means), backend engineer (queues, storage, rate limits), data/legal (rights, consent, retention), and support (what users actually complain about).

## Skills map

### Must have

- **One production language, deeply.** Python is the default; TypeScript is common in product teams. *Good looks like:* you can build an async generation service with retries, timeouts, job queues, structured logging and tests — not just a notebook.
- **Foundation-model APIs across modalities.** Text, image, and at least one of audio/video. *Good:* you know each model's input/output contract, limits, pricing unit and failure behaviour, and you pin model versions instead of floating on "latest".
- **Prompt/system design as engineering.** Instructions, examples, structured outputs, parameter tuning. *Good:* prompts are versioned, tested against an eval set, and changed one variable at a time.
- **Evaluation.** Rubrics, human rating, LLM-as-judge (and its biases), automated checks, A/B comparisons. *Good:* you can state quality as a measured rate on a named test set, with known failure categories — never "it looked good in the demo".
- **Retrieval grounding (RAG) basics.** Chunking, embeddings, search, citation. *Good:* you know when generation must be grounded in source material and how to test whether it actually is.
- **Fine-tuning literacy.** When to fine-tune vs prompt vs retrieve; SFT data quality; LoRA/PEFT; preference tuning concepts. *Good:* you always beat (or honestly fail to beat) a prompting baseline before recommending training.
- **Safety, rights and policy.** Moderation, consent for voice/likeness, copyright/provenance, data retention. *Good:* you raise licence and consent questions before launch, not after a complaint.
- **Cost/latency management.** Caching, batching, model routing, budgets, fallbacks. *Good:* you can quote cost per *accepted* output and p95 latency for your feature.

### Should have

- Diffusion/media pipeline skills: seeds, guidance, reference/control images, inpainting, upscaling, consistency across a series.
- Open-weights workflow: running models locally or self-hosted, quantisation trade-offs, GPU memory budgeting.
- Experiment tracking and dataset versioning; reproducible configs for every training/generation run.
- Multimodal evaluation: judging images/video/audio quality with rubrics, not only text metrics.
- Clear written communication: model comparison notes, launch checklists, and explaining limits to non-specialists.

### Nice to have

- Adjacent-role depth from: [Speech & Audio AI Engineer](speech-audio-ai-engineer.md), [Computer Vision Engineer](computer-vision-engineer.md), [Prompt Engineer](../product-engineering/prompt-engineer.md), [NLP Engineer](nlp-engineer.md).
- Training-internals knowledge: transformer and diffusion maths, reading papers and reproducing results (the deep path below).
- Public writing, open-source contributions, or community teaching in this niche.

### Keywords from real job posts

`generative AI engineer, GenAI, LLM applications, diffusion models, fine-tuning, LoRA, evaluation / evals, RAG, prompt engineering, multimodal, model serving, guardrails`

## Prerequisites

Python, Git, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md). Role-specific starting point: you should already be able to call a REST API, handle JSON, and write a small script that retries on failure. You do **not** need deep-learning theory before starting; you need it before the deep path, and the roadmap tells you when.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — AI Product Builder](https://roadmap.sh/ai-product-builder) — an interactive topic map with progress tracking; it building products on AI APIs; depth on models, evals and media pipelines is in our phases below. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

### Phase 1 — Foundations: generate, then measure (weeks 1–6)

- Learn: how tokenisation, context windows, temperature/sampling and structured outputs behave; calling text and image model APIs; storing prompts and outputs; building your first eval set and rubric.
- Build: beginner project below (brand-safe content generator with review queue).
- [ ] ✅ Checkpoint: You should now be able to generate text and images from code, explain why the same prompt gives different outputs, and score 50 outputs against a written rubric without fooling yourself.

### Phase 2 — Core generation craft (months 2–4)

- Learn: prompt/system design patterns, few-shot design, RAG grounding with citations, image workflows (reference images, seeds, consistency), moderation filters, cost/latency measurement, caching and fallbacks.
- Build: intermediate project below (image workflow with consistency checks).
- [ ] ✅ Checkpoint: You should now be able to compare two models or two prompts on the same eval set and defend a choice with quality, latency and cost numbers; and show where your system fails, by category.

### Phase 3 — Depth: adaptation and evaluation rigour (months 4–8)

- Learn: fine-tuning decision-making, SFT data curation, LoRA/PEFT training, preference-tuning concepts, LLM-as-judge calibration against human ratings, red-teaming your own feature, benchmark literacy (what public benchmarks do and do not prove).
- Build: a fine-tune that must beat your Phase 2 prompting baseline on a held-out set — or a written report on why it did not.
- [ ] ✅ Checkpoint: You should now be able to decide prompt vs retrieve vs fine-tune for a new requirement, run a LoRA fine-tune end to end, and detect regressions your change introduced elsewhere.

### Phase 4 — Production & portfolio (months 6–12)

- Learn: serving patterns (queues, batching, streaming), observability for generation quality, provider/version drift management, launch checklists, human-review operations.
- Build: portfolio project below (GenAI feature with cost + quality dashboard).
- [ ] ✅ Checkpoint: You should now be able to ship a feature a stranger can use, with a dashboard showing quality, cost per accepted output and latency — and explain every major trade-off in 10 minutes.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [YouTube](../../shared/sources/youtube.md#youtube) + the free docs/repos below, building the three projects. Cost: your time and possibly small compute/API usage — set spending limits before you start.
- **Fastest path:** One structured course from the [source bank](../../shared/sources/courses.md#courses), then projects 2 and 3 with a real eval set, then targeted interview preparation. Skip model-internals theory you cannot yet use; employers test shipped quality judgement first.
- **Deep path:** Add the [books](../../shared/sources/books.md#books) and [research](../../shared/sources/research.md#research) sources, work through the CS236 notes and the build-an-LLM repo below, reproduce one strong public result, and write up what you learned publicly. This is the route toward model-side roles ([Deep Learning Engineer](deep-learning-engineer.md), [Machine Learning Engineer](machine-learning-engineer.md)).

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations live once in the source bank — start there for general courses, books and docs, and use this page for role-specific depth:

- [Courses](../../shared/sources/courses.md#courses) · [Official docs](../../shared/sources/docs.md#official-docs) · [Books](../../shared/sources/books.md#books) · [YouTube](../../shared/sources/youtube.md#youtube) · [Research](../../shared/sources/research.md#research) · [Governance](../../shared/sources/governance.md#governance) · [Communities](../../shared/sources/communities.md#communities)

Role-specific sources (verified 2026-12-22). Tags: cost · level · language · estimated time · roadmap phase.

### Official docs & platforms

- [Hugging Face Diffusers — Quickstart](https://huggingface.co/docs/diffusers/quicktour) — Free · Intermediate · English · ~2–3 hours · Phase 2. Why: the standard open library for image/video/audio diffusion pipelines; teaches pipelines, schedulers and LoRA loading in code, which is how media generation actually gets built and customised.
- [Hugging Face PEFT — Quicktour](../../shared/sources/docs.md#official-docs) — Free · Intermediate · English · ~2 hours · Phase 3. Why: parameter-efficient fine-tuning (LoRA and friends) explained with runnable configs; the practical core of adapting open models without full training runs.
- [Hugging Face TRL — SFT Trainer](../../shared/sources/docs.md#official-docs) — Free · Intermediate–Advanced · English · ~3–4 hours · Phase 3. Why: supervised fine-tuning with correct dataset formats, completion-only loss and PEFT integration; read it before your first training run, not after it fails.
- [Replicate — Official models](https://replicate.com/docs/topics/models/official-models) — Docs free, API paid per output · Beginner–Intermediate · English · ~1 hour · Phase 1–2. Why: a clear example of hosted multimodal model APIs with stable interfaces and per-output pricing; useful for learning the prototype-fast vs self-host trade-off. Check current per-model pricing before budgeting.
- [OpenAI Cookbook](../../shared/sources/docs.md#official-docs) — Free (API usage paid) · Beginner–Intermediate · English · dip in per recipe · Phase 1–3. Why: official, runnable recipes for generation, vision, audio and evaluation patterns; treat as provider-specific examples of transferable techniques, not as neutral guidance.

### Evaluation tooling

- [Promptfoo — Introduction](https://www.promptfoo.dev/docs/intro) — Free/open-source · Intermediate · English · ~2 hours · Phase 2–4. Why: declarative test cases for prompts/models with metrics, comparisons and CI integration; the fastest way to make "we changed the prompt" a tested claim.
- [Ragas documentation](../../shared/sources/docs.md#official-docs) — Free/open-source · Intermediate · English · ~2–3 hours · Phase 2–3. Why: systematic evaluation for LLM/RAG applications (faithfulness, relevance and related metrics); teaches eval-dataset thinking for grounded generation.
- [EleutherAI lm-evaluation-harness](../../shared/sources/research.md#research) — Free/open-source · Advanced · English · ~half a day to run a first benchmark · Phase 3. Why: the widely used framework behind public LLM benchmarks; study it to understand benchmark methodology — and its limits: prompt-format sensitivity and contamination mean benchmark scores never replace product-specific evals.

### GitHub repos & workflows to study

- [ComfyUI](https://github.com/Comfy-Org/ComfyUI) — Free/open-source (GPL-3.0; check licence before commercial reuse) · Intermediate · English · a weekend to build real workflows · Phase 2. Why: node-graph diffusion/media workflows for image, video and audio with reusable workflow files; the best way to learn how professional media pipelines are composed and made reproducible.
- [LLMs-from-scratch (Sebastian Raschka)](https://github.com/rasbt/LLMs-from-scratch) — Code free/open-source; companion book paid · Intermediate–Advanced · English · several weekends · Phase 3 / deep path. Why: build tokenisation, attention, a GPT, pretraining and fine-tuning (including LoRA) yourself; demystifies what the APIs hide.

### Books, course notes, video & newsletters

- [Chip Huyen — *AI Engineering* (O'Reilly)](../../shared/sources/books.md#books) — Paid book · Intermediate–Advanced · English · ~2–4 weeks part-time · Phase 2–4. Why: the most complete treatment of building applications on foundation models — evaluation, prompt engineering, RAG, fine-tuning, agents, dataset engineering, latency/cost. Read the evaluation chapters first.
- [Stanford CS236 — Deep Generative Models notes](https://deepgenerativemodels.github.io/notes) — Free · Advanced · English · a term of part-time study · Deep path. Why: concise university notes on autoregressive models, VAEs, flows, GANs and diffusion; the theory spine if you want model-side depth. Note: the notes themselves say they are still under construction, so expect gaps.
- [Two Minute Papers (YouTube)](https://www.youtube.com/@TwoMinutePapers) — Free · Beginner–Intermediate · English · minutes per video · All phases. Why: short visual summaries of generative/graphics/video research for frontier awareness. Use it to spot what to read properly — never as implementation guidance.
- [Ahead of AI — Sebastian Raschka](../../shared/sources/blogs-newsletters.md#blogs--newsletters) — Free and paid tiers · Intermediate–Advanced · English · ~30 min/week · Phase 3–4. Why: research-level explanations of LLM architectures and training developments, written to be usable in your own work.

Start with one course from the source bank and one project. A second course is rarely the bottleneck; evaluated practice is.

</details>

## Tools & stack

Learn concepts first, tools second — names change faster than the craft.

- **Model access:** hosted text/image/audio/video APIs (see [official docs](../../shared/sources/docs.md#official-docs) in the source bank) and hosted model platforms such as Replicate; open-weights models via Hugging Face Diffusers/Transformers for local or self-hosted generation.
- **Media workflows:** ComfyUI node graphs for reproducible image/video/audio pipelines; FFmpeg-style processing for captions, formats and loudness (learn the concepts; any current tool will do).
- **Adaptation:** PEFT/LoRA and TRL for fine-tuning; dataset curation and versioning before any training framework.
- **Evaluation:** Promptfoo for prompt/model regression tests, Ragas for grounded-generation metrics, lm-evaluation-harness for benchmark literacy, plus a spreadsheet or labelling tool for human rating — human judgement is still the ground truth.
- **Grounding:** embeddings + vector search for RAG; a reranker and citation checks when answers must trace to sources.
- **Production:** job queues for slow generation, object storage for media, caching, rate limiting, per-user budgets, structured logging of prompts/outputs (with retention rules), and dashboards for quality, latency and cost per accepted output.
- **Safety:** input/output moderation classifiers, blocklists, human review queues, provenance metadata where required.

## Projects to build

### 1. Beginner — Brand-safe content generator with review queue

Generate marketing/social copy (or product descriptions) from a brief, in a defined tone, with nothing publishing automatically.

- **Acceptance criteria:** structured input (audience, tone, banned claims); at least two variants per brief; automatic checks for banned words, length and required elements; a human approve/reject queue; every output logged with prompt version and model version; an eval set of 30+ briefs scored against a written rubric.
- **What it proves to an employer:** you can turn a vague creative request into a controlled, measurable workflow — the exact shape of most real GenAI work.

### 2. Intermediate — Image workflow with consistency checks

Generate a series of images that must belong together (same product, character, style or brand palette) using reference images/seeds and a reproducible pipeline (e.g. ComfyUI or Diffusers).

- **Acceptance criteria:** saved, rerunnable workflow/config; a consistency rubric (subject identity, palette, composition, artefacts) applied to a batch, with pass rate reported; failure gallery with categories (anatomy, text rendering, style drift); cost and time per accepted image; licence check documented for model and any reference assets.
- **What it proves:** multimodal craft beyond one lucky image — consistency, reproducibility and honest quality measurement.

### 3. Portfolio — GenAI feature with cost + quality dashboard

Ship one end-to-end feature (your choice of modality) with real users or realistic simulated load, grounded or fine-tuned where justified.

- **Acceptance criteria:** baseline (prompting-only) vs shipped version compared on a held-out eval set; dashboard showing quality score, cost per accepted output, p95 latency and failure categories; moderation + human review for public output; fallback behaviour when the provider fails or a model version changes; README with problem, data, method, metrics, failure cases, limits and how to run it.
- **What it proves:** job-level judgement — scoping, trade-offs, safety and communication, not just model access.

For every project, publish: problem, data/source, method, baseline, metrics, failure cases, limits, and how to run it. That README is your evidence.

## GitHub repos to study

Study these from the [learning sources](#learning-sources) above — read code, examples and issues, not just READMEs:

- **ComfyUI** — how a large media-workflow system structures nodes, custom extensions and workflow serialisation.
- **LLMs-from-scratch** — clean, chapter-by-chapter model implementation; compare its fine-tuning code with the TRL/PEFT docs.
- **lm-evaluation-harness** — how benchmark tasks, prompts and metrics are defined; a masterclass in why evaluation details change scores.
- **Promptfoo / Ragas** — how evaluation tooling is designed for CI and regression testing.

Contribute a small fix or documentation improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Worth it only when a target employer or cloud platform asks for it — for example a cloud provider's generative-AI/ML certification on the stack you will actually use, with an assessed, project-like exam. Skip generic "AI certificates" with no assessed work; they do not evidence the evaluation judgement this role is hired for. Before paying, check the official exam guide and its date: syllabi lag the field, and a certificate about last year's models is weak evidence. Your three projects with eval reports outweigh most certificates.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- **Finding roles:** search with the keywords above plus modality terms (`diffusion`, `multimodal`, `fine-tuning`). Read 20 real postings and tally repeated requirements — that tally is your personal syllabus. Titles vary: Generative AI Engineer, GenAI Engineer, AI Engineer (GenAI), Applied AI Engineer.
- **CV/LinkedIn keywords (only ones you can defend):** `generative AI, LLM applications, diffusion models, LoRA / PEFT, SFT, RAG, evaluation & evals, LLM-as-judge, prompt engineering, guardrails, multimodal, model serving, cost optimisation`. Lead with projects and measured results ("raised rubric pass rate on a 200-case eval set", "cut cost per accepted image by routing drafts to a smaller model"), link GitHub/portfolio, cut anything you cannot discuss.
- **Interview topics specific to this role:**
  - *Model selection:* "Two models, one cheaper and faster, one better on your rubric — how do you choose, and what do you measure before deciding?"
  - *Evaluation design:* "Design an eval for generated product photos / support summaries. What is your rubric, who labels, how do you handle rater disagreement and LLM-judge bias?"
  - *Adaptation decisions:* "When do you prompt, retrieve, or fine-tune? What data would you need, and how would you prove the fine-tune helped?"
  - *Consistency & control:* "How do you keep a character/product consistent across 100 generated images? What breaks first?"
  - *Safety & rights:* "Users can generate public content with your feature. What moderation, review, consent and licence checks do you ship?"
  - *Failure debugging:* "Quality dropped after a provider model update. How do you detect, diagnose and roll back?"
  - *Cost/latency:* "Your feature is loved but unprofitable. Where do you cut cost without silently cutting quality?"
- Expect a deep walkthrough of one project: baseline, eval set, failures, trade-offs. Bring numbers and a failure gallery; "the demo worked" is the answer that ends interviews.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured outcome, not a model. Offers that fit this role:

- **GenAI feature pilot:** one feature, fixed scope, baseline + eval set + success metric agreed up front, human review included.
- **Content-generation workflow:** brief → variants → brand/safety checks → approval queue, for marketing or e-commerce teams drowning in copy/photo variants.
- **Product-image workflow:** consistent catalogue imagery pipeline with a pass-rate report and per-accepted-image cost.
- **Evaluation / red-team audit:** independent eval set, rubric and failure report for a team that shipped on vibes.
- **Fine-tuning sprint:** only after a prompting baseline exists; deliverable is the before/after eval report, whether or not training wins.

Price pilots fixed-scope; follow with a maintenance/evaluation retainer (model updates, eval refresh, cost monitoring). Never promise output quality you have not measured, and put licence/consent responsibilities in writing.

</details>

## Career progression

Typical growth: junior/associate GenAI engineer → independent practitioner owning a feature → senior/lead owning quality across features → specialist (media generation, fine-tuning, evaluation), AI architect, product-minded founder, or manager. Natural adjacent moves: [AI Engineer](ai-engineer.md), [LLM Engineer](llm-engineer.md), [AI Agent Developer](../product-engineering/ai-agent-developer.md) (from generating artefacts to taking actions), [AI QA, Evaluation & Red Teaming](../safety-governance/ai-qa-evaluation-red-teamer.md), [AI Content & Video Creator](../business-applied/ai-content-video-creator.md) for the creative-production side, and — via the deep path — [Deep Learning Engineer](deep-learning-engineer.md).

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- **Demo-driven development:** shipping the best of 20 generations with no eval set, then discovering the average in production.
- **Fine-tuning first:** training before a prompting/RAG baseline exists, on uncurated data, with no held-out set to prove it helped.
- **Treating benchmarks as product quality:** public scores measure other people's tasks, prompts and data — not your users.
- **No human review for public output:** unmoderated generation in front of customers, with brand, legal and safety consequences.
- **Ignoring licences and consent:** commercial use of models, voices, likenesses or reference images without checking terms.
- **Uncontrolled spend:** no budgets, caching or routing; retries and regeneration loops quietly multiply cost.
- **Floating model versions:** "latest" changes under you and quality shifts with no detection or rollback.
- **Consistency blindness:** judging single images/outputs instead of the series, set or conversation users actually see.
- **Logging everything forever:** prompts and outputs retained without purpose or policy — a privacy liability, not an asset.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources are curated in the [shared source bank](../../shared/source-bank.md); role-specific sources above were verified against official pages on 2026-12-22.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
