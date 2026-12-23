# LLM Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **LLM Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Specialises in large language models end to end: how they work, how to adapt them (prompting, RAG, fine-tuning, preference optimisation), how to evaluate them honestly, and how to serve them fast and cheaply (inference optimisation, quantisation, batching, GPU economics). Where the [AI Engineer](ai-engineer.md) owns the application, the LLM Engineer owns the model layer underneath it.

| Question | Answer |
|---|---|
| Best for | Engineers who like systems + ML depth: PyTorch, GPUs, training runs, benchmarks, latency/throughput trade-offs, and reading model cards/papers critically. |
| Not for you if | You mainly want product/UX work, dislike debugging training/inference failures, or have no appetite for maths and hardware constraints. Consider [AI Engineer](ai-engineer.md) or [AI Full-Stack Developer](../product-engineering/ai-full-stack-developer.md). |
| Coding level | High — Python, PyTorch, data pipelines, serving infrastructure; some CUDA/systems literacy helps. |
| Maths level | Medium — linear algebra, probability, optimisation intuition; enough to reason about attention, loss, sampling and evaluation statistics. |
| Difficulty | Hard |
| Realistic time to job-ready | 6–12 months of consistent, project-based study if you already code well; faster with ML/systems experience, slower from zero. |
| Demand | Very high |
| Remote potential | High |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](ai-engineer.md), [RAG / Search Engineer](../product-engineering/rag-search-engineer.md), [AI Agent Developer](../product-engineering/ai-agent-developer.md), [Machine Learning Engineer](machine-learning-engineer.md), [NLP Engineer](nlp-engineer.md), [AI Platform Engineer](../product-engineering/ai-platform-engineer.md) |

## What this role does day to day

- **Model selection and bake-offs:** shortlist open-weight and API models for a task; run them on a task-specific eval set (not public leaderboards alone); report quality vs latency vs cost vs licence/data-residency constraints. Artifact: model comparison report with a recommendation and its risks.
- **Data work for adaptation:** collect/clean/deduplicate instruction or preference data, check licences and contamination, design chat templates and masking, build train/validation/test splits that do not leak. Artifact: dataset card with provenance, filters and known biases.
- **Fine-tuning runs:** SFT with LoRA/QLoRA or full fine-tuning, hyperparameter choices, checkpointing, watching loss and sample outputs, diagnosing divergence, overfitting and catastrophic forgetting. Artifact: training config + run log + checkpoint comparison.
- **Preference/alignment tuning:** DPO/KTO/GRPO-style post-training where justified, reward/verifier design, watching for reward hacking and length/format gaming. Artifact: preference-data spec and before/after evals including regressions.
- **Evaluation engineering:** benchmark harnesses, task-specific golden sets, LLM-as-judge calibration, contamination checks, slice analysis (language, length, difficulty), statistical caution about small deltas. Artifact: eval suite that runs on every candidate model.
- **Inference and serving:** deploy with an inference engine, tune batching/context/KV-cache/quantisation, measure time-to-first-token, tokens/sec, p95 latency and throughput under realistic concurrency, set up autoscaling and fallbacks. Artifact: load-test report and serving config.
- **Cost engineering:** GPU sizing, quantisation (e.g. 8/4-bit) with quality checks, distillation to a smaller model, caching, routing between models. Artifact: cost-per-1k-successful-requests at a stated quality bar.
- **Retrieval/embeddings depth:** embedding model choice, chunking/index experiments, rerankers, hybrid search — often shared with a [RAG / Search Engineer](../product-engineering/rag-search-engineer.md).
- **Debugging the weird stuff:** tokenizer/chat-template mismatches between training and serving, silent truncation, sampling-parameter surprises, numerical issues in quantised models, "works in the notebook, degrades in the server".
- **Stakeholder translation:** explain to product/legal why a bigger model is not automatically better, what a licence permits, what data may leave the building, and what quality claim the evidence actually supports.

Typical collaborators: AI/product engineers (consumers of the model), ML/platform engineers (GPU infra), data engineers, security/legal (licences, data), and researchers when post-training methods are novel.

## Skills map

### Must have — and what "good" looks like

- **Transformer internals:** tokenisation, embeddings, attention (including KV cache and why decode is memory-bound), positional encoding/RoPE, context windows, sampling (temperature, top-p/k), chat templates. "Good" = you can predict how a change (context length, batch size, quantisation) affects memory, latency and quality before running it.
- **Python + PyTorch:** tensors, training loops, mixed precision, gradient checkpointing, loading/saving checkpoints and adapters. "Good" = you can read a training script and find the bug (masking, LR schedule, data collator) without guessing.
- **Fine-tuning craft:** SFT, LoRA/QLoRA (rank, target modules, learning rate), full fine-tuning trade-offs, data formatting, evaluation of checkpoints. "Good" = you can design an experiment that proves a fine-tune beats a strong prompting/RAG baseline — or honestly report that it does not.
- **Evaluation:** task-specific eval design, benchmark harnesses, judge calibration, contamination and leakage awareness, slice/error analysis. "Good" = you distrust a single aggregate score and can say what would change your mind.
- **Inference/serving:** an inference engine (e.g. vLLM/llama.cpp class), continuous batching, prefix/KV caching, quantisation formats, OpenAI-compatible APIs, load testing. "Good" = you can hit a stated p95 latency and throughput target at a stated quality bar, and show the measurements.
- **Data engineering for LLMs:** dataset curation, deduplication, decontamination, synthetic-data generation with quality filters, licence checking.
- **Experiment discipline:** configs in version control, seeded/reproducible runs where feasible, run tracking, baselines before novelty.

### Should have

- Preference optimisation (DPO and relatives) and when it beats SFT or prompting; reward modelling literacy.
- Distributed training basics: data/tensor/pipeline parallelism, ZeRO/FSDP concepts, multi-GPU memory arithmetic.
- RAG/embeddings depth: embedding and reranker selection, retrieval metrics, hybrid search.
- Structured generation: constrained decoding/grammars, tool-calling formats, function-calling fine-tunes.
- Systems basics: Docker, GPU drivers/CUDA versions, monitoring (GPU utilisation, queue depth, token throughput), cost accounting.
- Paper/model-card literacy: read an architecture or post-training paper and extract what to try, what to skip, and what evidence is missing.

### Nice to have

- Adjacent-role skills from: [AI Engineer](ai-engineer.md), [Machine Learning Engineer](machine-learning-engineer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md), [AI Platform Engineer](../product-engineering/ai-platform-engineer.md), [AI Safety / Alignment Researcher](../safety-governance/ai-safety-alignment-researcher.md).
- Kernel-level optimisation, speculative decoding, MoE serving, multimodal models, open-source contributions to training/serving libraries.

### Keywords from real job posts

`LLM engineer, fine-tuning, SFT, LoRA/QLoRA, DPO, RAG, inference optimisation, vLLM, quantisation, evaluation, PyTorch, Hugging Face, model serving, GPU`

## Prerequisites

- Strong Python and software-engineering basics (Git, testing, APIs) — see [Foundations](../../shared/foundations.md).
- Linear algebra and probability at "can reason, not just recall" level; basic ML (train/validation/test, overfitting, metrics).
- Access to a GPU for serious practice (cloud rental, Colab/Kaggle-class notebooks, or a local card) — budget for it explicitly, and learn to do small-model experiments cheaply first.
- Comfort reading documentation and papers; this field's ground truth changes monthly.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI Engineer roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~10 hours/week, prior coding ability, and modest GPU access. Small models first: most concepts are learnable at 0.5–3B scale before spending on larger runs.

### Phase 1 — How LLMs actually work (weeks 1–5)

- Learn: tokenisation/BPE, embeddings, attention and multi-head attention, transformer blocks, pretraining objective, instruction tuning and RLHF/DPO at concept level, sampling, context/KV-cache arithmetic.
- Build: a tiny GPT-style model from scratch (or guided equivalent) trained on a small corpus; generate text and inspect failures.
- [ ] ✅ Checkpoint: You should now be able to explain, with numbers, why decode is memory-bandwidth-bound, what the KV cache costs as context grows, and what temperature/top-p actually change.

### Phase 2 — Using open models well (weeks 6–9)

- Learn: Hugging Face ecosystem (models, tokenizers, chat templates, generation configs), running models locally, quantised formats, prompting/few-shot baselines, structured outputs and tool calling.
- Build: a model bake-off on one task (e.g. extraction or classification): 3+ models, same eval set, quality/latency/cost table.
- [ ] ✅ Checkpoint: You should now be able to load, prompt and benchmark an open model correctly — including spotting chat-template and tokenizer mismatches — and defend a model choice with evidence.

### Phase 3 — Evaluation before adaptation (weeks 10–13)

- Learn: golden-set design, benchmark harnesses, LLM-as-judge calibration, contamination/leakage, slice analysis, significance caution.
- Build: an eval suite for your Phase 2 task that you will reuse for every later experiment; include hard and adversarial slices.
- [ ] ✅ Checkpoint: You should now be able to design an eval that would catch regressions a public leaderboard would miss, and state how much you trust each metric and why.

### Phase 4 — Fine-tuning that proves itself (months 4–6)

- Learn: dataset curation/formatting/masking, SFT, LoRA/QLoRA vs full fine-tuning, hyperparameters, checkpoint selection, forgetting/regression checks, merging/exporting adapters.
- Build: fine-tune a small model for a narrow task and compare against your strongest prompting/RAG baseline on the Phase 3 eval.
- [ ] ✅ Checkpoint: You should now be able to run a clean fine-tuning experiment end to end and report — honestly, including a negative result — whether it beat the baseline, at what cost, and what broke.

### Phase 5 — Preference tuning, RAG depth and distillation (months 6–8)

- Learn: DPO/KTO-style preference optimisation and its failure modes, synthetic preference data, embedding/reranker selection and retrieval metrics, distillation from a large teacher to a small student.
- Build: one of (a) a preference-tuned variant with regression evals, (b) a measured RAG system with retrieval metrics, or (c) a distilled small model with quality/cost comparison.
- [ ] ✅ Checkpoint: You should now be able to choose between prompting, RAG, SFT, preference tuning and distillation for a given problem and justify the choice by data, cost, latency and risk — not fashion.

### Phase 6 — Serving, optimisation and portfolio (months 8–12)

- Learn: inference engines, continuous batching, prefix caching, quantisation with quality checks, load testing, autoscaling, observability, GPU cost accounting.
- Build: serve your best model behind an OpenAI-compatible API, load-test it, and publish the portfolio project below with full measurements.
- [ ] ✅ Checkpoint: You should now be able to state and demonstrate your system's quality, p95 latency, throughput and cost per successful request under load — and name the next bottleneck.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [YouTube](../../shared/sources/youtube.md#youtube) (especially build-from-scratch material) + [official docs](../../shared/sources/docs.md#official-docs) + the free role-specific sources below, on small models and free/cheap GPU tiers. Set hard compute budgets.
- **Fastest path:** One structured LLM course, then Phases 2–4 on a single task with a reusable eval set, then serving. Skip pretraining theory beyond what Phase 1 requires.
- **Deep path:** Add the book and long-form surveys below, read primary papers via [research sources](../../shared/sources/research.md#research), reproduce a post-training result, and contribute to a training/serving library.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — use its [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs) (including PyTorch and Hugging Face Transformers), [YouTube](../../shared/sources/youtube.md#youtube), [books](../../shared/sources/books.md#books), [research](../../shared/sources/research.md#research) and [blogs & newsletters](../../shared/sources/blogs-newsletters.md#blogs--newsletters) instead of repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Foundations & books

- [The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/) — free · beginner–intermediate · English (translations linked) · ~45 min · the visual mental model of attention/transformers most engineers actually retain; note it describes the original encoder–decoder design, so pair it with modern decoder-only material · Phase 1.
- [Build a Large Language Model (From Scratch) (Sebastian Raschka, Manning)](https://www.manning.com/books/build-a-large-language-model-from-scratch) — paid book · intermediate (Python/PyTorch) · English · weeks, chapter by chapter · code a GPT-style model, pretrain it, then fine-tune for classification/instructions; the antidote to treating LLMs as magic APIs · Phases 1, 4.
- [Lil'Log (Lilian Weng)](https://lilianweng.github.io/) — free · intermediate–advanced · English · 30–60 min per survey post · long-form, reference-rich surveys on transformers, inference optimisation, agents, hallucination, RLHF/reward hacking and more; use as targeted deep dives, not cover-to-cover reading · Phases 1, 5–6.
- [Ahead of AI (Sebastian Raschka)](../../shared/sources/blogs-newsletters.md#blogs--newsletters) — free and paid tiers · intermediate–advanced · English · monthly deep dives · LLM architecture comparisons, evaluation approaches and from-scratch implementations that keep you current without chasing every release · Phases 2–6.

### Training & post-training

- [Hugging Face TRL (GitHub)](../../shared/sources/docs.md#official-docs) — free/open source · intermediate–advanced · English · quickstart in an afternoon, reference after · SFT, DPO, GRPO, KTO and reward trainers plus a CLI, integrated with PEFT/Accelerate; the standard post-training toolkit to learn deeply · Phases 4–5.
- [Hugging Face PEFT — Quicktour](../../shared/sources/docs.md#official-docs) — free/open source · intermediate · English · 1–2 hours · LoRA and other parameter-efficient methods: config, trainable-parameter accounting, saving/loading adapters · Phase 4.
- [Unsloth documentation](https://unsloth.ai/docs) — free/open source · beginner–intermediate · English · guided notebooks over days · memory-efficient fine-tuning (LoRA/QLoRA, RL) with beginner-friendly guides and export paths; good for learning on modest GPUs, then verify claims on your own evals · Phase 4.
- [Axolotl documentation](https://docs.axolotl.ai/) — free/open source · intermediate–advanced · English · a weekend to first config-driven run · YAML-config-driven post-training (full, LoRA/QLoRA, preference tuning, multi-GPU); teaches reproducible training configs as an engineering artefact · Phases 4–5.
- [torchtune documentation](https://meta-pytorch.org/torchtune/main/index.html) — free/open source · intermediate–advanced · English · tutorials over days · PyTorch-native, hackable recipes for SFT/DPO/quantisation-aware training with readable model implementations; choose it when you want to see and modify the training code itself · Phases 4–5.
- [DSPy](../../shared/sources/docs.md#official-docs) — free/open source (model API use paid) · intermediate–advanced · English · a few hours to first optimised program · program, don't prompt: typed signatures, modules and optimisers that tune prompts (and can drive fine-tuning) against your metric; a different, measurable way to adapt models · Phases 3–5.

### Evaluation, inference & serving

- [EleutherAI lm-evaluation-harness (GitHub)](../../shared/sources/research.md#research) — free/open source · intermediate–advanced · English · an afternoon to first run · the widely used few-shot benchmark harness behind major leaderboards; learn its task/prompting choices so you can criticise benchmark numbers intelligently · Phase 3.
- [vLLM (GitHub)](https://github.com/vllm-project/vllm) — free/open source · intermediate–advanced · English · quickstart in hours, tuning over weeks · high-throughput serving with PagedAttention, continuous batching, prefix caching, quantisation and an OpenAI-compatible server; the reference inference engine to master · Phase 6.
- [llama.cpp (GitHub)](https://github.com/ggml-org/llama.cpp/) — free/open source · intermediate · English · a weekend to build/run/quantise · C/C++ inference on consumer hardware, GGUF quantisation and a local server; teaches what quantisation and memory limits really do to quality/speed · Phases 2, 6.
- [Ollama — Quickstart](https://ollama.readthedocs.io/en/quickstart/) — free/open source · beginner–intermediate · English · under an hour · the fastest way to run open models locally and call them via API; use for Phase 2 bake-offs, then graduate to engines you can tune · Phase 2.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** Python, PyTorch, Hugging Face Transformers/Datasets/Hub (via [source bank](../../shared/sources/docs.md#official-docs)), CUDA-aware GPU workflow.
- **Post-training:** TRL, PEFT, Unsloth/Axolotl/torchtune-class trainers, experiment tracking (see [source bank data tools](../../shared/sources/data.md#data)).
- **Evaluation:** lm-evaluation-harness for public benchmarks plus your own task-specific golden sets and judge calibration; never one without the other.
- **Serving:** vLLM-class engine for GPU serving, llama.cpp/Ollama-class runtimes for local/edge, quantisation tooling, load-testing and GPU monitoring.
- **Retrieval (shared with AI/RAG engineers):** embedding models, vector search, rerankers, hybrid retrieval.
- **Delivery:** Docker, model/adapter versioning, dataset cards, reproducible configs, cost/latency dashboards.

## Projects to build

For every project publish: problem, data provenance/licence, baseline, method, metrics with slices, failure cases, compute/cost, limits, and how to reproduce it. That README is your evidence.

### 1. Beginner — Fine-tune a small model and prove it beats prompting (or report that it doesn't)

Pick a narrow, measurable task (classification, extraction, format conversion, domain style) with data you may legally use. Build a strong prompting/few-shot baseline first, then LoRA/QLoRA fine-tune a small open model.

- Acceptance criteria: held-out test set untouched during tuning; baseline vs fine-tune compared on the same eval with per-slice results; training config, data card and checkpoint choice documented; regression check on a general capability/format slice; compute time and cost stated; honest conclusion, including if prompting wins.
- Proves to an employer: you can run a clean adaptation experiment and resist fooling yourself — rarer and more valuable than a flashy demo.

### 2. Intermediate — RAG system with measured retrieval quality, or preference-tuned model with regression evals

Either (a) build RAG where retrieval itself is measured (recall/precision of the right chunks, reranker effect, embedding-model comparison, answer faithfulness), or (b) apply DPO/KTO-style preference tuning with curated/synthetic preference data and full regression reporting.

- Acceptance criteria: retrieval or preference metrics reported separately from end-task quality; at least two configurations compared (embedding/chunking/rerank, or SFT vs preference-tuned) with the eval deciding; failure taxonomy with counts (e.g. retrieval miss vs generation error; length gaming vs real improvement); data provenance and contamination checks documented.
- Proves: you can improve the model layer systematically and diagnose which component is actually failing.

### 3. Portfolio — LLM service with latency/cost optimisation under load

Serve your best adapted model (or a well-chosen open model) behind an OpenAI-compatible API with an inference engine, quantisation/batching/cache tuning, and a load test.

- Acceptance criteria: quality measured before/after quantisation and serving changes on your golden set; time-to-first-token, tokens/sec, p50/p95 latency and throughput reported at stated concurrency and context lengths; cost per 1k successful requests calculated from stated hardware assumptions; behaviour under overload/failure described (queueing, timeouts, fallback); a design doc covering model choice, licence, data-residency, alternatives (API vs self-host, bigger vs distilled) and next bottlenecks.
- Proves: job-level judgement across quality, systems and economics — the combination this role is hired for.

## GitHub repos to study

Study these as engineering artefacts — training/serving code, tests, configs, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- TRL and PEFT: trainer design, data collators/masking, adapter saving/loading, config handling.
- Unsloth/Axolotl/torchtune: three different philosophies (efficiency, config-driven, hackable PyTorch) for the same job — compare them.
- vLLM and llama.cpp: scheduling, KV-cache management, quantisation, server APIs, benchmarking practice.
- lm-evaluation-harness: task definitions, prompting/few-shot handling, metric aggregation — and its known limitations.
- DSPy: signatures/modules/optimisers as an alternative adaptation paradigm.
- Contribute a small fix, eval task or docs improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Mostly skip. Hiring for this role screens on training/evaluation/serving evidence and systems judgement. A cloud ML certification helps only where target employers explicitly require it (some enterprise/consultancy roles) and only on the stack you will use. Skip generic "LLM certificates" with no assessed training/evaluation project; a reproducible fine-tune + eval report is worth more.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `LLM engineer, fine-tuning, inference, model serving, applied ML engineer (LLM)`. Read 20 real postings and tally repeated requirements; separate "uses LLM APIs" roles (that's [AI Engineer](ai-engineer.md)) from "trains/serves models" roles (this page).
- **CV/LinkedIn keywords (only ones you can defend):** LLM fine-tuning, SFT, LoRA/QLoRA, DPO/preference optimisation, PyTorch, Hugging Face, TRL/PEFT, vLLM, llama.cpp, quantisation (GGUF/AWQ/GPTQ/FP8), KV cache, continuous batching, RAG, embeddings/reranking, LLM evaluation, lm-evaluation-harness, LLM-as-judge, distillation, model serving, GPU optimisation, dataset curation.
- CV bullets should carry measured deltas: quality vs baseline on a named eval, latency/throughput at stated concurrency, cost-per-request change, memory reduction from quantisation — with conditions stated. Never present public-benchmark numbers as your product's quality.
- **Interview topics and example question types:**
  - Fundamentals: "Walk me through a transformer forward pass / what the KV cache stores / why decode is memory-bound." / "Temperature vs top-p vs top-k?"
  - Adaptation design: "Prompting vs RAG vs SFT vs DPO for this problem — how do you decide, and what data do you need for each?"
  - Debugging: "Loss went down, eval got worse." / "Fine-tune works in training, gibberish when served." (Overfitting, leakage, chat-template/tokenizer mismatch, sampling config, quantisation damage.)
  - Evaluation/metrics: "A vendor claims +8 points on a public benchmark. What do you check before believing it matters for us?" (Contamination, prompting format, task match, variance, slices.)
  - Systems design: "Serve a 30B-class model to N concurrent users with a p95 target — size the GPUs, choose quantisation/batching, estimate cost." (State assumptions; arithmetic matters more than the exact answer.)
  - Trade-offs: "Open-weight self-host vs API?" (Quality, licence, data residency, latency, ops burden, cost at volume.)
  - Coding: implement attention/sampling/a training loop segment, or debug a provided fine-tuning script.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured outcome, not a model. Productised offers that fit this role:

- **Model bake-off / build-vs-buy assessment:** task-specific eval of API vs open-weight candidates with quality/latency/cost/licence report and a recommendation. Deliverables: eval set, results, decision memo.
- **Fine-tuning sprint:** narrow-task SFT/LoRA with dataset curation, baseline comparison, regression evals and export/serving handover. Fixed scope, success metric agreed before training.
- **Inference cost/latency optimisation:** quantisation, batching, caching, engine tuning or distillation, with before/after quality held constant on evals and cost-per-successful-request reported.
- **Private/self-hosted LLM deployment:** open model served inside the client's boundary for data-residency reasons, with evals, monitoring and runbooks. Be explicit about quality gaps vs frontier APIs.
- **Eval-suite build:** golden sets, harness integration and judge calibration so the client can change models/prompts without flying blind.
- Put data rights, model licences, GPU/compute costs and quality-claim limits in writing; never guarantee benchmark scores you do not control.

</details>

## Career progression

Typical growth: LLM/ML engineer → senior LLM engineer (owns model strategy for a product) → staff/principal (post-training, inference platform, eval strategy across teams) → AI architect, research engineer, engineering manager or founder. Natural adjacent moves: [AI Engineer](ai-engineer.md) (product layer), [Machine Learning Engineer](machine-learning-engineer.md), [NLP Engineer](nlp-engineer.md), [AI Platform Engineer](../product-engineering/ai-platform-engineer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md), [AI Research Scientist](ai-research-scientist.md), [AI Safety / Alignment Researcher](../safety-governance/ai-safety-alignment-researcher.md). Seniority is judgement under measurement: choosing the cheapest adaptation that clears a quality bar, and proving it.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Fine-tuning before building a strong prompting/RAG baseline and an eval set — then being unable to prove the fine-tune helped.
- Training on leaked/contaminated or licence-unclear data; test sets that overlap training data.
- Chat-template/tokenizer/sampling mismatches between training and serving; silent truncation at inference.
- Chasing public leaderboards instead of task-specific evals; reporting aggregate scores with no slices or variance.
- Quantising or distilling without re-measuring quality; optimising tokens/sec while p95 latency and failure rate explode.
- Ignoring GPU economics: a model that is marginally better and several times more expensive per successful request.
- Preference tuning on noisy/synthetic preferences with no regression checks — length and format gaming dressed as improvement.
- Portfolio of notebooks with no configs, data cards, metrics or serving measurements.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
