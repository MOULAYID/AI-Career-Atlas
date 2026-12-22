# Machine Learning Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Building models](README.md) › **Machine Learning Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

A machine learning engineer (MLE) builds, trains, evaluates and **ships** machine-learning models that solve a measured product or business problem — and then keeps them working when the data, users and costs change. The job is roughly one third modelling, one third software engineering, one third data plumbing and operations. If a model never leaves a notebook, an MLE has not finished the job.

| Question | Answer |
|---|---|
| Best for | People who like both modelling and building reliable software: training pipelines, APIs, latency budgets, monitoring dashboards, and arguing about metrics with product managers. |
| Not for you if | You want pure research (see [AI Research Scientist](ai-research-scientist.md)), pure analysis without shipping code (see [Data Scientist](../data/data-scientist.md)), or a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | High — production Python, APIs, tests, containers, some SQL |
| Maths level | Medium — probability, linear algebra and optimisation intuition matter more than proofs for most product MLE roles |
| Difficulty | Hard |
| Realistic time to job-ready | 6–12 months of consistent, project-based study if you already code; longer if you are learning Python and ML at the same time |
| Demand | High (qualitative label, reviewed 2026-12-22) |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](ai-engineer.md), [Data Scientist](../data/data-scientist.md), [MLOps Engineer](../product-engineering/mlops-engineer.md), [Deep Learning Engineer](deep-learning-engineer.md) |

**MLE vs neighbouring roles, in one line each:** a data scientist mainly answers questions and prototypes models; an MLE owns the model in production; an MLOps/platform engineer builds the shared infrastructure many MLEs use; an AI engineer typically builds applications on top of existing foundation models rather than training models from data.

## What this role does day to day

Real MLE work is a loop, not a single training run:

- **Framing with stakeholders.** Turn "can AI predict churn?" into a scoped task with a product manager or domain owner: prediction target, prediction time (what is known when the prediction is made), decision the score will drive, cost of false positives vs false negatives, latency and freshness requirements, and a measurable success criterion. Artifact: a one-page design doc / model spec.
- **Data work (often the biggest chunk).** Query warehouses with SQL, join event logs to labels without leakage, check label delay and label quality, build training datasets with point-in-time correctness, write data validation checks (schema, null rates, distribution ranges), and negotiate fixes with data engineers when a source table silently changes.
- **Feature engineering.** Design features that will also exist at serving time, decide batch vs real-time computation, document each feature's definition, owner and freshness. Artifact: feature definitions in code (ideally shared between training and serving, or in a feature store).
- **Training and evaluation.** Start from a dumb baseline (majority class, last-value, simple heuristic, logistic regression), then iterate: gradient-boosted trees for most tabular problems, neural nets for text/image/audio or very large data. Track every experiment (data version, code commit, hyperparameters, metrics) so results are reproducible. Evaluate with the metric that matches the decision — PR-AUC or precision/recall at the operating threshold for rare events, calibration when scores are used as probabilities, ranking metrics for recommenders — and slice results by segment, geography, device and time.
- **Error analysis.** Read actual false positives and false negatives, not just aggregate scores. Decide whether the fix is better labels, new features, more data, a different threshold, or accepting the limit and changing the product behaviour.
- **Serving.** Package the model behind an API or batch job: input validation, versioning, shadow/canary deployment, rollback plan, latency (p50/p95) and cost-per-prediction measurement, load behaviour, and a fallback when the model or a feature is unavailable.
- **Monitoring and maintenance.** Dashboards and alerts for input drift, prediction drift, delayed-label performance, data freshness and serving errors. Investigate "the model got worse" incidents: is it data, code, traffic mix, a broken upstream pipeline, or genuine concept drift? Retrain on a schedule or on a trigger, and re-validate before promoting.
- **Communication.** Model cards, launch reviews, and honest write-ups of limits: where the model should not be used, which groups it performs worse for, and what would change the decision to ship.

Typical stakeholders: product manager, data scientist/analyst, data engineer, backend engineer (who consumes your API), QA, and sometimes legal/compliance for high-impact decisions (credit, hiring, health).

## Skills map

### Must have

- **Python for production, not just notebooks** — functions, classes, typing, virtual environments/packaging, logging, error handling. *Good looks like:* your training code runs from a CLI with a config file, and a colleague can re-run it and get the same metrics.
- **SQL** — joins, aggregations, window functions, CTEs, deduplication, point-in-time joins. *Good:* you can build a leakage-free training set from raw event tables and explain every join's cardinality.
- **Classical ML done properly** — train/validation/test discipline, cross-validation that respects time and groups, regularisation, tree ensembles, calibration, threshold selection. *Good:* you beat a sensible baseline and can show slice-level failures, not just one headline metric.
- **Evaluation thinking** — offline vs online metrics, leakage, distribution shift, A/B tests or shadow mode for launch decisions. *Good:* you distrust a too-good offline score and go looking for the leak.
- **APIs and serving basics** — HTTP/REST, request/response schemas, batch vs online inference, latency/throughput trade-offs. *Good:* your model is callable by another service with validated inputs and measured p95 latency.
- **Git and testing** — branches, pull requests, unit tests for feature transforms, data tests, CI. *Good:* a broken feature transform fails a test before it reaches production.
- **Experiment tracking and reproducibility** — seeds, data/code/model versioning (MLflow is in the [source bank](../../shared/sources/data.md#data); DVC and similar tools are below).

### Should have

- **One deep-learning framework** (PyTorch is the common default; see [official docs in the source bank](../../shared/sources/docs.md#official-docs)) — training loops, fine-tuning a pretrained model, GPU basics, mixed precision, checkpointing. *Good:* you can fine-tune a pretrained text/image model and explain what froze, what trained, and how you evaluated it.
- **Containers and cloud basics** — Docker (see [source bank](../../shared/sources/docs.md#official-docs)), one cloud's storage/compute/registry, environment variables and secrets handling. *Good:* `docker build` + `docker run` reproduces your service anywhere.
- **Monitoring and drift** — data/prediction drift checks, delayed-label evaluation, alerting that pages a human only when action is needed.
- **Feature stores and pipelines** — offline/online feature consistency, scheduled retraining, orchestration basics (Airflow is in the [source bank](../../shared/sources/data.md#data)).
- **Written communication** — design docs, model cards, READMEs that state limits plainly.

### Nice to have

- Distributed training, model compression/quantisation, inference optimisation (batching, caching, ONNX/Triton-style serving).
- Recommendation/search/ranking, forecasting, or LLM fine-tuning specialisation.
- Adjacent-role skills from [AI Engineer](ai-engineer.md), [Data Scientist](../data/data-scientist.md) and [MLOps Engineer](../product-engineering/mlops-engineer.md); public writing or open-source contributions in this niche.

### Keywords from real job posts

`machine learning engineer, ML engineer, model deployment, model serving, feature engineering, feature store, training pipeline, model monitoring, drift detection, MLOps, PyTorch, scikit-learn, XGBoost, A/B testing, latency, inference`

## Prerequisites

Python, Git, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md). Role-specific starting point: you should be able to write and debug a few hundred lines of Python without copying a tutorial, and be comfortable in a terminal. If not, spend the first phase on that; MLE interviews test coding as well as ML. SQL can be learned alongside phase 1, but do not skip it — most production training data lives in a warehouse.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — Machine Learning](https://roadmap.sh/machine-learning) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume roughly 8–12 focused hours a week. Compress if you already have software-engineering or data experience; do not compress by skipping evaluation.

### Phase 1 — Foundations (weeks 1–6)

- Learn: Python for data work (NumPy, pandas), SQL joins/aggregations/window functions, train/validation/test discipline, logistic regression and decision trees end to end, precision/recall/F1, ROC-AUC vs PR-AUC, calibration basics.
- Build: project 1 below. Use the [source bank courses](../../shared/sources/courses.md#courses) and [YouTube](../../shared/sources/youtube.md#youtube) for concepts (StatQuest and 3Blue1Brown are listed there), plus Daniel Bourke's channel below for project-shaped walkthroughs.
- [ ] ✅ Checkpoint — you should now be able to: explain overfitting, leakage and class imbalance in plain words; evaluate a classifier without fooling yourself; and write SQL that builds a training table with one row per prediction event.

### Phase 2 — Core modelling (months 2–4)

- Learn: gradient-boosted trees (XGBoost/LightGBM-style) and hyperparameter tuning without test-set peeking, feature engineering for tabular data (target encoding done safely, time-based features, categorical handling), cross-validation for time series and grouped data, error analysis by slice, experiment tracking.
- Read: Google's *Rules of Machine Learning* (below) — especially "launch without ML first", "design metrics first", and training–serving skew.
- [ ] ✅ Checkpoint — you should now be able to: beat a heuristic and a logistic-regression baseline with a tuned tree model, show where it fails by segment, and reproduce any past experiment from its tracked config, data version and code commit.

### Phase 3 — Depth: deep learning and ML systems (months 4–8)

- Learn: PyTorch training loops, fine-tuning pretrained models for one modality (text or image), embeddings, data loading/augmentation, and the systems view — data management, feature stores, deployment patterns (batch, online, streaming), monitoring and continual learning. Made With ML, Full Stack Deep Learning and *Designing Machine Learning Systems* (below) cover this phase.
- Build: project 2 below (end-to-end service).
- [ ] ✅ Checkpoint — you should now be able to: read a model card or paper abstract and decide what to try, skip, and why; explain training–serving skew and how you would prevent it; and state the latency/cost budget of your own service from measurements, not guesses.

### Phase 4 — Production & portfolio (months 6–12)

- Learn: serving at modest scale (containers, health checks, canary/shadow deploys, rollback), drift and performance monitoring with delayed labels, retraining triggers, ML system design for interviews, and cost control (right-sizing compute, caching, batching).
- Build: project 3 below, plus a public write-up of one failure you diagnosed.
- [ ] ✅ Checkpoint — you should now be able to: hand a stranger your repo and have them run the service, see the metrics and monitoring, and understand your design choices within about 10 minutes; and whiteboard an ML system (data, features, training, serving, monitoring, feedback loop) for a product you have never seen.


### Detail check (added after comparing with the roadmap.sh topic map)

- Maths diagnostic first, targeted refreshers after — not a full theory detour before building.
- One unsupervised/PCA exercise, with its failure modes stated.
- Explainability with limits: attribution analysis checked against slice performance, never presented as causality. Reinforcement learning: know when to refer out unless target jobs require it.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [YouTube](../../shared/sources/youtube.md#youtube) + official docs, Made With ML and Full Stack Deep Learning (below, free materials), building the three projects below. Cost: your time and possibly small compute/API usage — set spending limits before renting GPUs.
- **Fastest path:** One structured course for this role, then project 2 and 3 with a real evaluation set, then targeted interview preparation (ML system design + coding). Skip theory you cannot yet use, but do not skip evaluation, SQL or serving — those are what separate MLE from notebook ML.
- **Deep path:** Add the [books](../../shared/sources/books.md#books) and [research](../../shared/sources/research.md#research) sources, *Designing Machine Learning Systems* and Stanford CS329S materials (below), reproduce one strong public result properly, and write up what you learned publicly.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations (DeepLearning.AI, fast.ai, Hugging Face Learn, Kaggle Learn, Google's ML Crash Course, Géron's *Hands-On Machine Learning*, PyTorch/scikit-learn/Docker/MLflow docs, StatQuest, Karpathy and others) are curated once in the [shared source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs), [books](../../shared/sources/books.md#books), [YouTube](../../shared/sources/youtube.md#youtube) and [research](../../shared/sources/research.md#research) there rather than re-listing them here. The sources below are the **role-specific** additions for MLE. Start with one course and one project; a second course is rarely the bottleneck — evaluated, shipped practice is.

### Courses

- **Made With ML**(https://madewithml.com/) — free lessons (paid live cohorts) · intermediate · English · self-paced, several weeks part-time · design → develop → deploy → iterate on a production ML application, with testing, tracking, serving and CI/CD; the closest free match to the actual MLE job. Roadmap phase 3–4.
- [Full Stack Deep Learning — 2022 course](https://fullstackdeeplearning.com/course/2022/) — free materials · intermediate–advanced · English · 10-week course materials · the full lifecycle of an ML product: problem selection, data, infrastructure, deployment, monitoring, teams. Tools named in 2022 recordings have moved on; the engineering judgement has not. Roadmap phase 3–4.
- [Stanford CS329S: Machine Learning Systems Design (2021 materials)](https://stanford-cs329s.github.io/2021/) — free slides/notes · advanced · English · one university term · Chip Huyen's course behind *Designing Machine Learning Systems*: data engineering, deployment, monitoring, infrastructure, business integration. Roadmap phase 4.

### Official guides & docs

- [Google — Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) — free · intermediate · English · about 1–2 hours · 43 production rules from Google (metrics first, simple first pipeline, training–serving skew); read it in phase 2 and again before your first launch. Roadmap phase 2–4.
- [XGBoost documentation](https://xgboost.readthedocs.io/en/stable/) — free · intermediate · English · reference + tutorials · gradient-boosted trees are still the workhorse for tabular production models; learn the parameters that matter (depth, learning rate, regularisation, early stopping) from the source. Roadmap phase 2.
- [Feast documentation](https://docs.feast.dev/) — free/open source · advanced · English · tutorial in days, reference ongoing · the open-source feature store: offline/online stores, point-in-time-correct training data, low-latency feature serving. Learn the concepts even if your employer uses a different store. Roadmap phase 4.
- [DVC user guide](https://s.dvc.org/user-guide) — free/open source · intermediate · English · a few days to learn the basics · version datasets and models alongside Git, and define reproducible ML pipelines; one concrete answer to "which data trained this model?". Roadmap phase 3.

### Books

- [Designing Machine Learning Systems — Chip Huyen (O'Reilly)](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/titlepage01.html) — paid · intermediate–advanced · English · a book, several weeks part-time · the standard MLE systems book: data engineering, feature engineering, deployment, monitoring, continual learning, ML platform design. Roadmap phase 3–4.
- [Machine Learning Engineering — Andriy Burkov (Leanpub)](https://leanpub.com/MLE) — paid · intermediate · English · a book, several weeks part-time · project lifecycle view: before the project, data, features, training, evaluation, deployment, serving, monitoring, maintenance. Predates foundation models; still sound for predictive ML systems. Roadmap phase 2–3.
- [Machine Learning Interviews — Chip Huyen (free online book)](https://huyenchip.com/ml-interviews-book/) — free · intermediate · English · reference, dip in over weeks · what ML hiring loops actually test, role by role, with 200+ graded knowledge questions; use it to find blind spots, not to memorise answers. Roadmap phase 4 / job search.

### GitHub repos to study (also listed under that heading below)

- **BentoML**(https://github.com/bentoml/BentoML) — free/open source · intermediate–advanced · English · days to first service · model serving framework: turn an inference script into a REST API, package code+model+dependencies, containerise, batch requests. Study how a serving framework is structured. Roadmap phase 4.
- **Evidently**(https://github.com/evidentlyai/evidently) — free/open source (paid cloud) · intermediate · English · days to first report · evaluate, test and monitor ML systems: data drift, target drift, data quality and performance reports you can wire into CI or a monitoring job. Roadmap phase 4.

### Blog / newsletter

- [Eugene Yan — Start Here](../../shared/sources/blogs-newsletters.md#blogs--newsletters) — free · intermediate–advanced · English · ongoing reading · applied ML in industry: recommendation/search systems, ML systems design patterns, evaluation, and how data/ML roles differ. Roadmap phase 3–4 and beyond.

### YouTube

- [Daniel Bourke](https://www.youtube.com/@mrdbourke) — free videos (paid courses elsewhere) · beginner–intermediate · English · project-length videos · an MLE building and explaining projects end to end, including day-in-the-life and roadmap videos; useful in phase 1–2 to see what the job looks like. Roadmap phase 1–2.

</details>

## Tools & stack

- **Core:** Python, SQL, pandas/NumPy, scikit-learn, XGBoost/LightGBM-style boosting, PyTorch (or TensorFlow where the team uses it).
- **Experiment & data versioning:** MLflow (see [source bank](../../shared/sources/data.md#data)), DVC, Weights & Biases-style trackers — pick one and use it for every run.
- **Serving:** FastAPI-style APIs, BentoML or a cloud model endpoint, Docker, a model registry with versioned artifacts.
- **Features & pipelines:** scheduled batch jobs, Airflow-style orchestration (see [source bank](../../shared/sources/data.md#data)), Feast-style feature store when online features justify it.
- **Monitoring:** Evidently-style drift/performance reports, standard service metrics (latency, errors, saturation), delayed-label evaluation jobs.

Tool names change faster than concepts. Learn the concept (evaluation, feature consistency, deployment, drift monitoring), then the current tool — and be able to say what you would replace it with.

## Projects to build

For every project publish: problem and decision it supports, data source and licence, baseline, metrics with slices, failure cases, limits, latency/cost if served, and how to run it. That README is your evidence.

### 1. Beginner — Churn (or fraud/lead-scoring) predictor with honest validation

Train a classifier on a public tabular dataset with a time-based split, a heuristic baseline and a logistic-regression baseline before any boosting.

- **Acceptance criteria:** no leakage (features only from before the prediction time, stated explicitly); PR-AUC and precision/recall at a chosen threshold reported on a held-out future period; calibration checked; error analysis on at least 20 false positives and 20 false negatives with named patterns; one-command reproduction.
- **What it proves to an employer:** you understand evaluation discipline — the single most common gap in junior MLE portfolios.

### 2. Intermediate — End-to-end ML service with monitoring

Take project 1 (or a text/image classifier) and ship it: training pipeline script, tracked experiments, versioned model artifact, REST API in a container, input validation, health endpoint, request logging, and a drift/performance report comparing a "current" window against the training reference.

- **Acceptance criteria:** a stranger can build and run the container from the README; p50/p95 latency measured under a small load test; bad inputs return clean errors, not crashes; a simulated drifted batch triggers your monitoring report/alert; rollback to the previous model version is documented and tested.
- **What it proves:** you can own a model beyond the notebook — serving, observability and failure handling.

### 3. Portfolio — Recommender or ranking system with offline + online-style evaluation

Build a recommender (or search ranker) with candidate generation + ranking, offline metrics (e.g. NDCG/recall@k against a popularity baseline), slice analysis (cold-start users/items, popularity bias), and a simulated online evaluation: shadow mode or an A/B-test design with primary metric, guardrails, sample-size reasoning and a launch/no-launch decision memo. A forecasting or LLM fine-tuning system with the same rigour is an acceptable substitute.

- **Acceptance criteria:** beats popularity/heuristic baselines offline *and* you explain why offline wins may not transfer online; latency and cost per request measured; feedback-loop and bias risks named with mitigations; design doc covers data, features, training, serving, monitoring and retraining.
- **What it proves:** job-level judgement — scoping, metric choice, trade-offs and communication, which is what senior-leaning MLE interviews probe.

## GitHub repos to study

- **BentoML** — how a model-serving framework packages services, batching and containerisation (tagged in Learning sources above).
- **Evidently** — how drift/performance evaluation is implemented as reports and tests (tagged above).
- The code repositories linked from **Made With ML** and the **Feast docs** — read how a full training/serving codebase and a feature-store codebase are structured, tested and released.
- Start from the official projects in the [source bank](../../shared/sources/docs.md#official-docs) for the tools above — read their READMEs, examples and issues before random tutorials.
- Contribute a small fix or documentation improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Worth it only when a target employer or cloud platform asks for it — for example a cloud ML certification on the stack you will actually use, taken *after* you have shipped a project on that stack. Skip generic "AI certificates" with no assessed project, and never let a certificate substitute for project 2: hiring managers probe serving and monitoring experience that badges do not evidence.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- **Finding roles:** search with the keywords above; read 20 real postings and tally repeated requirements — that tally is your personal syllabus. Note how many postings are really data-science or platform roles wearing an MLE title.
- **CV/LinkedIn keywords:** `model deployment, model serving, feature engineering, training pipeline, experiment tracking, model monitoring, drift detection, A/B testing, PyTorch, scikit-learn, XGBoost, Docker, REST APIs, latency optimisation` — only where true. Lead bullets with measured results ("reduced p95 latency…", "improved PR-AUC from baseline… by…", "cut manual review by…") and link the project repos.
- **Interview topics and example question types:**
  - *ML fundamentals:* "Your model has 99% accuracy and the business is unhappy — what do you check?" (imbalance, threshold, cost asymmetry); bias–variance, regularisation, calibration, when trees beat neural nets.
  - *ML system design:* "Design a recommendation system / fraud detector / ETA predictor" — clarify the decision and constraints, define data and labels, features (batch vs real-time), training and evaluation (offline, shadow, A/B), serving (latency, scale, fallback), monitoring (drift, delayed labels), feedback loops and retraining.
  - *Training/serving:* training–serving skew, feature freshness, point-in-time correctness, batch vs online inference trade-offs, model versioning and rollback, canary/shadow launches.
  - *Drift and debugging:* "Offline metrics are great, live performance dropped — walk me through your investigation" (data pipeline breakage, schema change, traffic mix, label delay, concept drift, in that order of likelihood).
  - *Coding:* production-style Python (data transforms, a small API, tests) plus SQL for training-set construction; some companies add general algorithms rounds.
  - *Project deep-dive:* one project end to end — data, baseline, failures, trade-offs, what you would do differently. Prepare this until it is boring.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured outcome, not a model. Productised offers that fit this role:

- **ML feasibility + baseline pilot:** fixed scope, a heuristic/ML baseline on the client's historical data, honest metric and a go/no-go recommendation.
- **Model audit:** evaluation review of an existing model — leakage check, slice performance, calibration, drift and monitoring gaps — with a prioritised fix list.
- **Productionisation sprint:** take a client's notebook model to a monitored, containerised API with rollback and a runbook.
- **Fine-tuning/evaluation sprint:** adapt a pretrained model to a narrow task with a proper held-out evaluation set the client keeps.

Price the decision and the maintenance, not the training run; agree the success metric, data access, and who owns monitoring after handover before you start. Avoid open-ended research retainers with no measurable target.

</details>

## Career progression

Typical growth: junior/associate MLE → independent MLE owning a model or two end to end → senior MLE owning a system and its roadmap → staff/principal (technical direction across teams), ML architect/platform lead, engineering manager, or founder. Natural adjacent moves: [MLOps Engineer](../product-engineering/mlops-engineer.md) / [AI Platform Engineer](../product-engineering/ai-platform-engineer.md) if you love infrastructure, [AI Engineer](ai-engineer.md) / [LLM Engineer](llm-engineer.md) if you move to foundation-model applications, [Data Scientist](../data/data-scientist.md) if you prefer questions over systems, and domain specialisations such as [Computer Vision Engineer](computer-vision-engineer.md), [NLP Engineer](nlp-engineer.md) or [Recommender-adjacent ranking roles via Deep Learning Engineer](deep-learning-engineer.md).

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Training before defining the decision, the metric and a dumb baseline — then optimising a number nobody acts on.
- Reporting training accuracy, leaking future information into features, or tuning on the test set until it stops being a test set.
- Random train/test splits for time-ordered data, hiding how the model will actually be used.
- Features that exist in the warehouse but not at serving time (training–serving skew), discovered after launch.
- Chasing the newest architecture before mastering evaluation, error analysis and data quality; for tabular data a tuned tree model with clean features usually wins first.
- Shipping without monitoring, rollback or a fallback — the model *will* meet data it has never seen.
- A portfolio of notebooks with no README, no metrics, no failure cases and nothing runnable.
- Ignoring cost and latency until finance or users complain; measure both from project 2 onwards.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources are curated in the [shared source bank](../../shared/source-bank.md); role-specific sources above were verified against their official pages on 2026-12-22.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
