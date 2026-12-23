# Deep Learning Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **Deep Learning Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Designs, trains and debugs neural networks — for vision, language, audio or multimodal problems — and makes them accurate, fast and cheap enough to run in production. The core craft is not calling a model API; it is owning the training loop, the data pipeline, the loss, the evaluation and the failure modes when training silently goes wrong.

| Question | Answer |
|---|---|
| Best for | People who enjoy maths plus code, long experiments, and squeezing measured quality out of a model/data/compute budget. |
| Not for you if | You want to ship product features quickly with existing models (see [AI Engineer](ai-engineer.md)), dislike debugging silent numerical failures, or need a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | High — production Python, PyTorch, data pipelines, GPU training, profiling. |
| Maths level | High — linear algebra, calculus (gradients/chain rule), probability; you must reason about losses, optimisation and generalisation, not just call libraries. |
| Difficulty | Hard |
| Realistic time to job-ready | 9–18 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | Medium–High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Machine Learning Engineer](machine-learning-engineer.md), [Computer Vision Engineer](computer-vision-engineer.md), [AI Research Scientist](ai-research-scientist.md), [NLP Engineer](nlp-engineer.md), [LLM Engineer](llm-engineer.md) |

**Deep Learning Engineer vs neighbours, in one line each:** the [Machine Learning Engineer](machine-learning-engineer.md) owns the whole ML system (data, features, classical and deep models, serving, monitoring) and may rarely train a large network; the Deep Learning Engineer specialises in neural architectures and training itself. The [AI Research Scientist](ai-research-scientist.md) asks whether a new method works at all and publishes evidence; the Deep Learning Engineer makes a known-or-adapted method work reliably on a real dataset, budget and deadline. Small teams blur all three.

## What this role does day to day

- **Framing with stakeholders:** turn "detect defects / understand documents / forecast demand" into a task definition, label schema, metric, latency/cost ceiling and a non-deep baseline that must be beaten. Artifact: one-page spec with example inputs, edge cases and the ship/no-ship metric.
- **Becoming one with the data:** inspect raw examples by eye, check label quality and class balance, hunt leakage and duplicates, design splits that match deployment (by patient, camera, customer, time — not random rows). Artifact: data card + split rationale.
- **Building the training skeleton first:** end-to-end pipeline with a dumb baseline, fixed seeds, loss-at-init sanity checks, overfit-one-batch test, then scale up. Artifact: reproducible training script + config, not a notebook only you can run.
- **Architecture and transfer decisions:** choose/modify a backbone (CNN, transformer, recurrent/state-space where apt), decide pretrain vs fine-tune vs train from scratch, freeze/unfreeze strategy, input resolution/sequence length trade-offs.
- **Training runs and tuning:** learning-rate/batch-size/weight-decay/augmentation search done scientifically (one hypothesis at a time, tracked), mixed precision, gradient clipping, checkpointing, early stopping, distributed/multi-GPU when justified. Artifact: experiment log where every run answers a question.
- **Error analysis:** slice metrics by class, source, difficulty and subgroup; read the worst failures; decide whether the fix is data, labels, augmentation, architecture, loss or threshold. Artifact: failure taxonomy with counts.
- **Efficiency work:** profile data loading vs GPU compute, prune/quantise/distil, export (e.g. ONNX), measure latency/throughput/memory on target hardware, not just accuracy on a benchmark.
- **Handover:** model card (data, metrics, slices, limits, licence), serving interface, monitoring for drift, retraining triggers, and a plain-language summary for product/domain colleagues.

Typical collaborators: ML/MLOps engineers (serving, pipelines), data engineers/annotators, domain experts (what a label really means), product managers, and research scientists when a method is unproven.

## Skills map

### Must have — and what "good" looks like

- **Python + PyTorch in depth:** tensors, autograd, `nn.Module`, datasets/dataloaders, custom losses, hooks, checkpointing, mixed precision. "Good" = you can write a training loop from scratch, explain every shape, and debug a NaN loss to its first cause.
- **Maths for deep learning:** matrix calculus intuition, backpropagation, probability/likelihood (why cross-entropy, why calibration matters), optimisation (SGD/Adam, schedules, warmup, weight decay). "Good" = you can predict what a change will do before running it, and recognise when you cannot.
- **Architectures:** MLPs, CNNs, residual connections, normalisation, attention/transformers, embeddings, sequence models; when each inductive bias helps or hurts.
- **Training craft:** initialisation, augmentation, regularisation, class imbalance, label noise, hyperparameter tuning without fooling yourself, seed variance and significance of small gains.
- **Evaluation:** proper splits, baselines, sliced metrics, calibration, threshold choice under asymmetric costs, test-set discipline.
- **Data engineering for models:** fast input pipelines, augmentation on GPU/CPU, caching, versioned datasets, annotation quality checks.
- **Experiment tracking & reproducibility:** configs, seeds, tracked runs, data/model versioning; a result you cannot reproduce is an anecdote.
- **Deployment literacy:** export formats, quantisation, latency/throughput measurement, memory budgets, batching.

### Should have

- Distributed training basics (data parallel, gradient accumulation, effective batch size), GPU profiling, CUDA-aware debugging (shapes/dtypes/devices, synchronisation costs).
- Self-supervised / foundation-model adaptation: fine-tuning, adapters/LoRA-style methods, distillation from a larger teacher.
- One specialism in depth: vision, language, audio, tabular/time-series or multimodal (see the specialist role pages).
- Reading papers and reproducing a result at small scale, including spotting unfair comparisons.
- Clear written communication: model cards, experiment reports, explaining limits to non-specialists.

### Nice to have

- JAX or TensorFlow alongside PyTorch; custom kernels (Triton/CUDA) for a measured bottleneck.
- Adjacent-role skills from: [Machine Learning Engineer](machine-learning-engineer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md), [AI Research Scientist](ai-research-scientist.md).
- Public writing, open-source contributions, or community teaching in this niche.

### Keywords from real job posts

`deep learning engineer, PyTorch, neural networks, model training, computer vision / NLP / audio (specialism), distributed training, model optimisation, ONNX, TensorRT, fine-tuning, experiment tracking`

## Prerequisites

- Python, Git, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md), especially its maths-for-ML and ML-basics blocks.
- Comfort with NumPy-style array thinking and one classical ML model end to end (so deep learning is a choice, not a reflex).
- Calculus at the level of derivatives and the chain rule; probability at the level of distributions, expectation and Bayes' rule. You will deepen both in Phase 1–2.
- Access to a GPU (cloud, Colab-style notebooks, or local) for the later phases; early phases run on CPU.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week and prior Python. Compress Phase 1 if your maths is fresh; do not skip its checkpoints.

### Phase 1 — Maths and neural nets from scratch (weeks 1–6)

- Learn: linear algebra, gradients/backpropagation, likelihood and losses, gradient descent and its variants; implement micrograd-style autograd and an MLP in raw NumPy/PyTorch tensors.
- Build: a from-scratch MLP classifier with manual backprop, then the same model with autograd; compare gradients numerically.
- [ ] ✅ Checkpoint: You should now be able to derive backprop for a small network on paper, explain why a loss starts near `-log(1/num_classes)`, and diagnose vanishing/exploding gradients from activation/gradient statistics.

### Phase 2 — PyTorch training craft (weeks 7–12)

- Learn: datasets/dataloaders, augmentation, normalisation, residual networks, CNNs, transfer learning, learning-rate schedules, mixed precision, checkpointing, experiment tracking.
- Build: image or text classifier that beats a classical baseline, with tracked runs, sliced error analysis and an overfit-one-batch sanity test in the repo.
- [ ] ✅ Checkpoint: You should now be able to take a new supervised dataset and produce a trustworthy baseline within a day — correct splits, sane loss curves, failure slices — before any architecture heroics.

### Phase 3 — Transformers and sequence/multimodal models (months 4–6)

- Learn: attention from scratch, transformer blocks, embeddings/tokenisation, pretraining vs fine-tuning, encoder vs decoder vs encoder–decoder, vision transformers at concept level.
- Build: a small transformer (character/word language model or sequence classifier) trained from scratch, plus a fine-tune of a pretrained model on the same task; compare data/compute/quality honestly.
- [ ] ✅ Checkpoint: You should now be able to explain attention shapes and masking without notes, and justify pretrain/fine-tune/from-scratch for a given dataset size and budget.

### Phase 4 — Tuning, scale and reproducibility (months 6–9)

- Learn: systematic hyperparameter tuning, augmentation/regularisation trade-offs, label-noise and imbalance handling, gradient accumulation, multi-GPU data parallel, profiling input vs compute bottlenecks, seed variance.
- Build: reproduce a published small-scale result or a strong public tutorial properly — same data discipline, your own ablations, a short report on what did and did not replicate.
- [ ] ✅ Checkpoint: You should now be able to say whether a 0.5-point gain is real (seeds, variance, test discipline) and run a tuning sweep where each run tests one hypothesis.

### Phase 5 — Efficiency and deployment (months 9–12)

- Learn: quantisation (post-training and aware), pruning, distillation, ONNX export, runtime measurement (p50/p95 latency, throughput, memory), batching, hardware constraints (edge vs server).
- Build: take your best model, export and optimise it, and publish an accuracy-vs-latency-vs-size table on stated hardware.
- [ ] ✅ Checkpoint: You should now be able to state your model's quality, size, latency and cost per 1,000 predictions, and what you traded away to get them.

### Phase 6 — Specialism and portfolio (months 12–18, overlapping)

- Go deep in one modality (vision/language/audio/multimodal), read its current papers, finish the three projects below, and practise whiteboard derivations plus training-debugging interviews.
- [ ] ✅ Checkpoint: A stranger can reproduce each project from its README/config, see sliced metrics and failure cases, and you can defend every design choice and number.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) (fast.ai, DeepLearning.AI, Hugging Face Learn) + the free books/courses below + official docs ([source bank](../../shared/sources/docs.md#official-docs)), building the three projects. Cost: your time and modest GPU rental for later phases.
- **Fastest path:** One structured course, PyTorch tutorials, Project 1, then a fine-tuning-heavy Project 2 in your target specialism, then interview prep. Skip from-scratch theory you cannot yet use — but not the Phase 1 checkpoint.
- **Deep path:** Add the textbooks below, reproduce a paper, learn a second framework, contribute to a training/library repo, and publish ablation write-ups.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [official docs](../../shared/sources/docs.md#official-docs) and [YouTube](../../shared/sources/youtube.md#youtube) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [MIT 6.S191 — Introduction to Deep Learning](https://introtodeeplearning.com/) — free lectures/labs · intermediate (calculus, linear algebra, Python helpful) · English · ~9–10 lectures plus labs, a few weeks part-time · fast, annually refreshed tour from MLPs/CNNs to transformers, generative models and RL; good map before going deep · Phases 1–2.
- [Neural Networks: Zero to Hero (Andrej Karpathy, GitHub)](https://github.com/karpathy/nn-zero-to-hero) — free · intermediate · English · 8 long lectures with notebooks/exercises, several weeks · build micrograd, makemore and a GPT from scratch in code; the best antidote to framework magic · Phases 1, 3.
- [Stanford CS25 — Transformers United](https://web.stanford.edu/class/cs25/) — free seminar recordings/slides · intermediate–advanced · English · weekly talks, dip in selectively · researchers who built these systems explain transformers, scaling and serving; use for direction, not as a syllabus · Phases 3–6.

### Books

- [Dive into Deep Learning](https://d2l.smola.org/) — free online (print edition paid) · intermediate–advanced · English · a textbook, read selectively over months · maths, intuition and runnable PyTorch/JAX code in one place, from tensors to transformers and optimisation; exercises throughout · Phases 1–4.
- [Understanding Deep Learning (Simon J. D. Prince, MIT Press, 2023)](https://mitpressbookstore.mit.edu/book/9780262048644) — paid book (publisher page; check for a free author edition) · intermediate–advanced · English · ~540 pages, read selectively · the clearest modern conceptual treatment: losses as likelihood, fitting, generalisation, CNNs/transformers/diffusion with precise figures; little framework code, pair with D2L · Phases 1–4.
- [Deep Learning (Goodfellow, Bengio & Courville)](../../shared/sources/books.md#books) — free to read online · advanced · English · graduate textbook · mathematical foundations reference; predates transformers, so pair with the two books above · Phases 1–2, reference.

### Official docs, training craft & tooling

- [The Annotated Transformer (Harvard NLP, updated 2022)](https://nlp.seas.harvard.edu/annotated-transformer/) — free · intermediate–advanced · English · a weekend to work through · the original transformer paper as a line-by-line working PyTorch notebook; the bridge between reading attention maths and implementing it · Phase 3.
- [PyTorch Tutorials](https://docs.pytorch.org/tutorials/) — free · beginner–advanced · English · per-tutorial, 30 min–a few hours · official, maintained recipes for data loading, transfer learning, distributed training, quantisation and deployment; start with the 60-minute blitz, then follow your specialism · Phases 2–5.
- [A Recipe for Training Neural Networks (Andrej Karpathy, 2019)](http://karpathy.github.io/2019/04/25/recipe/) — free · intermediate · English · ~30 min, re-read per project · dated 2019 and still the sharpest checklist for silent training failures: become one with the data, dumb baselines, overfit, regularise, tune, squeeze · Phases 2, 4.
- [Deep Learning Tuning Playbook (Google Research, GitHub)](https://github.com/google-research/tuning_playbook) — free · intermediate–advanced · English · a long document, read in sections over weeks · systematic hyperparameter tuning as science: what to tune, in what order, and how not to fool yourself; version 1.0 from 2023, concepts durable · Phase 4.
- [PyTorch Lightning documentation](https://lightning.ai/docs/platform/train/pretrain-models/pytorch-lightning) — free/open source · intermediate · English · an afternoon to structure a project · removes training-loop boilerplate and scales to multi-GPU without hiding PyTorch; learn raw PyTorch first so the abstraction stays transparent · Phases 2, 4.
- [Weights & Biases documentation](https://docs.coreweave.com/products/wandb) — free tier, paid plans · intermediate · English · an afternoon to instrument a project · experiment tracking, sweeps and model/dataset versioning (docs now live under CoreWeave Forge; old docs.wandb.ai redirects there); the habit that makes tuning claims checkable (MLflow alternative is in the [source bank](../../shared/sources/data.md#data)) · Phases 2–6.
- [ONNX Runtime — Install & execution providers](https://onnxruntime.ai/docs/install/) — free/open source · intermediate–advanced · English · quickstart in an hour, reference after · export once, run on CPU/GPU/edge providers including TensorRT; learn to measure the exported model, not assume it matches · Phase 5.

Start with one course, D2L or Prince, and Project 1. A second course is rarely the bottleneck; tracked, debugged training runs are.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** Python, PyTorch (see [source bank](../../shared/sources/docs.md#official-docs)), NumPy, Git, Docker.
- **Training:** PyTorch Lightning or your own loop, mixed precision, gradient accumulation, distributed data parallel, augmentation libraries for your modality.
- **Tracking/data:** Weights & Biases or MLflow ([source bank](../../shared/sources/data.md#data)), versioned datasets, annotation tools with quality checks.
- **Adaptation:** Hugging Face Transformers/PEFT for pretrained models ([source bank](../../shared/sources/docs.md#official-docs)).
- **Efficiency/serving:** ONNX Runtime, quantisation tooling, TensorRT/OpenVINO-class runtimes where hardware demands, latency/throughput benchmarking scripts.
- **Hardware literacy:** GPU memory arithmetic (parameters + optimiser states + activations), utilisation profiling, cloud GPU cost estimation before launching runs.

## Projects to build

For every project publish: problem, data/source and licence, splits, baseline, method, sliced metrics, failure cases, compute used, and how to reproduce. That README is your evidence.

### 1. Beginner — Classifier that beats a classical baseline, honestly

Train a neural classifier (image, text or audio) on a public dataset with a non-deep baseline (e.g. logistic regression / gradient boosting on sensible features) for comparison.

- Acceptance criteria: leakage-safe splits with rationale; overfit-one-batch and loss-at-init checks shown; tracked runs with configs/seeds; metrics sliced by class and at least one difficulty/source slice; failure examples inspected and categorised; README states compute and reproduction steps.
- Proves to an employer: you can run a trustworthy training pipeline and evaluate without fooling yourself.

### 2. Intermediate — Fine-tune vs from-scratch, with ablations

On one task in your specialism, compare training from scratch, fine-tuning a pretrained model, and one parameter-efficient adaptation; ablate the two choices that mattered most (e.g. augmentation, learning rate, freezing).

- Acceptance criteria: same splits/metrics for all variants; at least two seeds for headline numbers with variance reported; tuning done one hypothesis at a time and logged; data-size sensitivity shown (e.g. 10%/50%/100% of labels); a written recommendation for a stated budget.
- Proves: judgement about transfer, data and compute — the decisions this role is hired for.

### 3. Portfolio — Efficient deployed model with a quality/latency budget

Take a model to a stated deployment target (edge device, CPU server, or GPU service) with an explicit latency/size/cost budget, using quantisation/distillation/pruning as needed.

- Acceptance criteria: exported model verified against the original on a held-out set (quality delta reported, not assumed); p50/p95 latency, throughput and memory measured on named hardware; accuracy-vs-latency-vs-size table; failure slices re-checked after optimisation; model card with data, limits, licence and retraining triggers; a short design doc on alternatives considered.
- Proves: job-level craft — a model that survives contact with real hardware and real users.

## GitHub repos to study

Study these as engineering artefacts — structure, tests, configs, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- Karpathy's Zero to Hero notebooks: how to build and debug models incrementally, with exercises.
- The Tuning Playbook repo: how tuning decisions are documented and argued.
- PyTorch Lightning: how training engineering (checkpointing, distributed, logging) is organised without hiding the model.
- One strong model repo in your specialism: data pipeline, configs, evaluation scripts and issue history — then contribute a small fix or docs improvement.

## Certifications: worth it or skip?

Mostly skip. Employers screen on training craft, reproduced results and debugging judgement, none of which a multiple-choice exam proves. A cloud-provider ML certification is worth it only when target employers (often consultancies/enterprises on that cloud) explicitly ask for it, and only on the stack you will actually train/serve on; check the exam is current on the provider's official page before paying. Skip generic "deep learning certificates" with no assessed, reproducible project.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `deep learning engineer, PyTorch engineer, ML engineer (deep learning), computer vision / NLP / speech engineer` for your specialism. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus.
- **CV/LinkedIn keywords (only ones you can defend):** PyTorch, neural network training, CNNs, transformers, transfer learning, fine-tuning, distributed training, mixed precision, hyperparameter tuning, experiment tracking, data augmentation, model optimisation, quantisation, distillation, ONNX, TensorRT, error analysis, reproducibility.
- CV bullets should carry numbers you measured: metric vs baseline with slice/variance, latency/size reduction at stated quality, dataset scale, compute saved. Label portfolio metrics as portfolio metrics.
- **Interview topics and example question types:**
  - Derivations: "Derive backprop through softmax + cross-entropy." / "Why does batch normalisation help, and when does it hurt?"
  - Debugging: "Training loss is NaN after 200 steps / validation accuracy is suspiciously perfect / the model predicts one class. Walk me through your checks, in order."
  - Design: "You have 5,000 labelled images, a latency budget and one GPU. Pretrain, fine-tune or scratch — and how do you prove the choice?"
  - Tuning: "Your sweep found a 0.4-point gain. Is it real? What do you run next?"
  - Systems: "Estimate GPU memory for this model/optimiser/batch." / "Data loading is starving the GPU — how do you prove and fix it?"
  - Coding: implement attention, a training loop with accumulation/clipping, or a custom loss, live and with shape checks.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured model outcome, not "AI". Productised offers that fit this role:

- **Model feasibility sprint (fixed scope):** baseline + fine-tune on the client's labelled data, sliced metrics, data-quality report and a go/no-go recommendation with compute costs. Deliverables: report, reproducible code, model card.
- **Training-pipeline rescue:** audit a failing training setup (splits, leakage, loss curves, tuning log); deliver a failure taxonomy and a corrected, tracked pipeline.
- **Edge/efficiency optimisation:** quantise/distil/export an existing model to a stated latency/size budget, with quality re-measured after optimisation.
- **Custom model build:** one well-scoped classifier/detector/extractor with annotation guidelines, evaluation set and handover training.
- Price against data readiness and risk: unlabelled, messy data is a data project first. Put data ownership, licence and evaluation criteria in writing before training anything.

</details>

## Career progression

Typical growth: junior DL/ML engineer → deep learning engineer (owns models end to end) → senior/staff (owns modelling strategy, compute budget, platform choices) → ML architect, research engineer/scientist, engineering manager, or founder. Natural adjacent moves: [Machine Learning Engineer](machine-learning-engineer.md) (broader systems), [Computer Vision Engineer](computer-vision-engineer.md) / [NLP Engineer](nlp-engineer.md) / [Speech & Audio AI Engineer](speech-audio-ai-engineer.md) (specialise), [LLM Engineer](llm-engineer.md) (language-model layer), [AI Research Scientist](ai-research-scientist.md) (publishable novelty). Seniority here is judgement under a compute budget: knowing which experiment not to run.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Framework-first learning: able to call `Trainer.fit`, unable to debug shapes, gradients or a silent data bug.
- Random splits on grouped/time-ordered data, then celebrating leaked validation scores.
- Tuning many knobs at once with no tracking, so no run teaches anything and nothing reproduces.
- Reporting a single aggregate metric with no slices, seeds or variance — small gains that are noise dressed as progress.
- Training from scratch on small data when a pretrained backbone plus honest fine-tuning would win on quality and cost.
- Ignoring the input pipeline: GPU idle, augmentation on CPU, or augmentation so strong the task changes.
- Optimising accuracy only, then discovering the model misses the latency/memory/cost budget it was for.
- Portfolio of notebooks with no configs, data cards, baselines or failure cases.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
