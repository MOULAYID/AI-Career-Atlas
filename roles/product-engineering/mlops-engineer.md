# MLOps Engineer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **MLOps Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Puts models into production and keeps them healthy: CI/CD, deployment, monitoring, drift detection, rollback and cost control. The job is the lifecycle of specific models — training pipelines, registry, serving, monitoring, retraining — made reproducible, observable and boring in the best sense.

| Question | Answer |
|---|---|
| Best for | Software/platform engineers who like reliability, automation and measurable systems, and want ML without research maths as the main job. |
| Not for you if | You mainly want to design models (see [Machine Learning Engineer](../building-models/machine-learning-engineer.md)) or avoid on-call, infrastructure and incident work. |
| Coding level | High — Python, CI/CD, containers, cloud/Kubernetes, infrastructure as code, APIs. |
| Maths level | Low–Medium — statistics for drift/monitoring, metrics literacy; little model derivation. |
| Difficulty | Hard — many moving parts, and failures are silent (a model can be up and wrong). |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Platform Engineer](ai-platform-engineer.md), [Machine Learning Engineer](../building-models/machine-learning-engineer.md), [Data Engineer](../data/data-engineer.md) |

**MLOps vs AI Platform Engineer vs Data Engineer:** MLOps owns the *lifecycle of particular models* — train, register, deploy, monitor, retrain, roll back. The [AI Platform Engineer](ai-platform-engineer.md) builds the *shared internal platform* (gateways, evals, observability, GPU serving, golden paths) that many teams consume. The [Data Engineer](../data/data-engineer.md) owns upstream data pipelines, warehouses and data quality; MLOps consumes that data/features and owns what happens to the model afterwards. Overlap is real at feature pipelines and data validation — agree the seam explicitly.

## What this role does day to day

- **Training pipelines:** turn notebooks into versioned, scheduled, reproducible pipelines with pinned data/code/dependencies and experiment tracking. Artifact: pipeline definition + run metadata anyone can re-run.
- **Model registry and promotion:** version models with lineage (data, code, metrics), staging/production promotion gates, approval and audit trail. Artifact: registry entry that answers "which model is live, trained on what, approved by whom?"
- **Deployment and serving:** containerise models, canary/shadow deployments, autoscaling, batch vs online inference, latency/throughput budgets, rollback in minutes. Artifact: deployment runbook tested before it is needed.
- **CI/CD for ML:** code tests plus data validation, model quality gates, infrastructure tests; continuous training triggers when data/performance shifts. Artifact: pipeline that fails loudly on bad data or a worse model.
- **Monitoring:** input/feature drift, prediction drift, performance proxies, data quality, latency/errors, cost per prediction; alerting with owners and thresholds that mean something. Artifact: dashboard + alert runbooks, not just charts.
- **Incident response:** a model degrades or a pipeline breaks; diagnose data vs code vs infrastructure vs concept drift; roll back, communicate impact. Artifact: post-incident note with detection gap fixed.
- **Cost and capacity:** GPU/CPU right-sizing, batching, caching, spot capacity, idle-resource cleanup. Stakeholders: ML/data scientists, data engineering, platform/SRE, product, security/compliance for regulated models.

## Skills map

### Must have — and what "good" looks like

- **Python and software engineering:** packaging, testing, APIs, logging; pipelines as code, not notebook archaeology. "Good" = a stranger can reproduce your training run from the repo.
- **Containers and orchestration:** Docker, Kubernetes basics (deployments, services, resources, probes), Helm/GitOps awareness. "Good" = you can debug a failing pod and explain requests vs limits.
- **CI/CD and infrastructure as code:** pipelines, artifact registries, Terraform-class IaC, environments, secrets. "Good" = production changes are reviewed, versioned and reversible.
- **Model lifecycle tooling:** experiment tracking, model registry, pipeline orchestration, feature/data versioning concepts. "Good" = lineage from prediction back to training data exists.
- **Serving:** REST/gRPC inference, batch scoring, model formats (ONNX-class export), autoscaling, canary/shadow, rollback. "Good" = p95 latency and cost per 1k predictions are known numbers.
- **Monitoring and statistics:** drift types (covariate, label, concept), data-quality checks, alert design, sampling. "Good" = alerts fire on real degradation, not noise, and each has a runbook.

### Should have

- Cloud ML services on one cloud deeply, plus portability awareness.
- Data engineering literacy: warehouses, feature stores, streaming vs batch, schema evolution.
- Security/compliance: model/data access control, audit logs, supply-chain checks for model artifacts.
- LLM serving basics: token throughput, KV-cache intuition, GPU memory — increasingly part of the job.

### Nice to have

- SRE practices (SLOs, error budgets), chaos/game days for ML systems.
- Adjacent depth from [AI Platform Engineer](ai-platform-engineer.md) or [Data Engineer](../data/data-engineer.md).

### Keywords from real job posts

`MLOps engineer, model deployment, ML platform, model registry, drift monitoring, CI/CD for ML, Kubernetes, Kubeflow, MLflow, model serving, continuous training`

## Prerequisites

- Production Python, Git, Linux/command line, HTTP APIs — see [Foundations](../../shared/foundations.md).
- Docker and one cloud's basics; basic SQL.
- Enough ML literacy to train/evaluate a simple model and read its metrics; deep modelling is not the gate.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — MLOps](https://roadmap.sh/mlops) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior coding ability.

### Phase 1 — Reproducible training (weeks 1–4)

- Learn: environments/dependencies, experiment tracking, data versioning concepts, train/validation discipline, model packaging.
- Build: scripted training pipeline that logs params/metrics/artifacts and reproduces from a clean checkout.
- [ ] ✅ Checkpoint: You should now be able to re-run training and get the same model, and prove which data/code produced it.

### Phase 2 — Serving and deployment (weeks 5–9)

- Learn: containerised inference API, health/readiness, batch scoring, model export formats, load/latency measurement.
- Build: model API in Docker with tests, structured logs and a load-test report.
- [ ] ✅ Checkpoint: You should now be able to state p50/p95 latency, throughput and failure behaviour of your endpoint.

### Phase 3 — CI/CD and promotion gates (weeks 10–14)

- Learn: CI for code+data+model, registry promotion, canary/shadow deploys, rollback, IaC basics.
- Build: pipeline that trains, validates against a quality gate, registers, deploys to staging, and can roll back production in one action.
- [ ] ✅ Checkpoint: You should now be able to ship a worse model and watch the gate stop it — then explain the gate's limits.

### Phase 4 — Orchestration and Kubernetes (months 4–6)

- Learn: pipeline orchestration, Kubernetes concepts, GitOps deployment, resource management, GPU scheduling basics.
- Build: scheduled retraining pipeline on Kubernetes (or a managed equivalent) with retries and alerting on failure.
- [ ] ✅ Checkpoint: You should now be able to debug a failed training/serving workload from logs, events and resource metrics.

### Phase 5 — Monitoring, drift and incidents (months 6–9)

- Learn: data-quality validation, drift detection, performance monitoring with delayed labels, alert/runbook design, cost dashboards.
- Build: drift + data-quality monitoring that catches an injected distribution shift and a broken upstream schema.
- [ ] ✅ Checkpoint: You should now be able to distinguish data bug, drift and infrastructure failure from monitoring signals, and run the rollback.

### Phase 6 — Portfolio and job readiness (months 9–12, overlapping)

- Polish projects, write runbooks/postmortems, practise ML system-design and incident interviews.
- [ ] ✅ Checkpoint: A stranger can deploy, monitor, break and roll back your system from the README and runbooks.


### Detail check (added after comparing with the roadmap.sh topic map)

- Serving decision checkpoint: batch vs online vs streaming, justified with latency/freshness numbers.
- Registry promotion gate requires a model card and an explainability artefact, not just metrics.
- Optional edge/mobile exercise (model size, quantisation, offline behaviour) only if your target jobs need it.

## Three ways to learn this role

- **Free-only path:** Official docs below + [source bank](../../shared/sources/docs.md#official-docs) (MLflow, Airflow, Docker there) + local Kubernetes, building all three projects.
- **Fastest path:** One cloud's ML stack end to end, Project 2, then monitoring depth. Learn Kubernetes concepts, not every operator.
- **Deep path:** Add platform/SRE reading, run a multi-model serving setup, contribute to an open-source MLOps tool, publish incident-style write-ups.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared sources are curated once in the [source bank](../../shared/source-bank.md) — MLflow, Apache Airflow and Docker are in [official docs](../../shared/sources/docs.md#official-docs); see also [courses](../../shared/sources/courses.md#courses) and [data](../../shared/sources/data.md#data). Role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Architecture & pipelines

- [Google Cloud — MLOps: Continuous delivery and automation pipelines in ML](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) — free · intermediate · English · ~1 hour · the reference maturity model (manual → ML pipeline automation → CI/CD/CT) hiring managers actually quote; primarily predictive-ML framing, apply judgement to LLM systems · Phases 1, 3.
- [Kubeflow Pipelines — Pipeline concepts](https://www.kubeflow.org/docs/components/pipelines/concepts/pipeline/) — free/open source · intermediate–advanced · English · an afternoon · Kubernetes-native ML pipelines: components, DAGs, artifacts and lineage in the ecosystem where MLOps meets platform · Phase 4.
- [ZenML — Production guide](https://docs.zenml.io/user-guides/production-guide) — free/open source, paid cloud · intermediate · English · a few hours · vendor-neutral pipeline/stack thinking: orchestrators, artifact stores, deployers as swappable components · Phases 1, 3–4.
- [Dagster — API documentation](https://dagster.io/docs/api/dagster) — free/open source, paid cloud · intermediate · English · reference, dip in per project · asset-based orchestration popular for data+ML pipelines; note the URL's capitalisation is as returned by search — if it fails, navigate from Dagster's docs home · Phases 1, 4.

### Serving

- [KServe — Serving runtime overview](https://kserve.github.io/archive/0.14/modelserving/v1beta1/serving_runtime/) — free/open source · advanced · English · a few hours · Kubernetes model serving: runtimes, autoscaling, canary. Dated/versioned: this is archived 0.14 docs — check the current version before relying on specifics · Phases 2, 4.
- [Ray Serve documentation](https://docs.ray.io/en/latest/serve/index.html) — free/open source · intermediate–advanced · English · an afternoon · scalable Python model serving with composition/autoscaling · Phase 2.
- [Triton Inference Server (GitHub)](https://github.com/triton-inference-server/server) — free/open source · advanced · English · a weekend to run a model · high-performance GPU/CPU inference server: batching, concurrent models, metrics; the serving layer under many production systems · Phases 2, 5.
- [ONNX — Get started](https://onnx.ai/get-started.html) — free/open source · intermediate · English · 1–2 hours · portable model format for export/serving across runtimes; learn to validate exported-model parity, not assume it · Phase 2.

### Platform, delivery & observability

- [Kubernetes — Concepts](https://kubernetes.io/docs/concepts/) — free/open source · intermediate · English · read selectively over weeks · the substrate under most MLOps platforms: workloads, services, storage, scheduling, resource management · Phase 4.
- [Argo CD — Getting started](https://argo-cd.readthedocs.io/en/latest/getting_started/) — free/open source · intermediate · English · an afternoon · GitOps deployment: desired state in Git, drift detection, rollback — the delivery pattern for model services · Phases 3–4.
- [Terraform — Introduction](https://developer.hashicorp.com/terraform/intro) — free/open source core, paid cloud · beginner–intermediate · English · a few hours · infrastructure as code fundamentals: state, plan/apply, modules; ML infrastructure must be reproducible too · Phase 3.
- [Prometheus — Getting started](https://prometheus.io/docs/prometheus/latest/getting_started/) — free/open source · intermediate · English · an afternoon · metrics collection/alerting fundamentals for model and pipeline health · Phase 5.
- [Grafana — Link alert rules to panels](https://grafana.com/docs/grafana/latest/alerting/alerting-rules/link-alert-rules-to-panels/?pg=oncall) — free/open source, paid cloud · intermediate · English · 30 min · small but telling: alerts tied to the dashboard panel that diagnoses them — the alert-to-runbook habit · Phase 5.
- [Great Expectations — Overview](https://docs.greatexpectations.io/docs/0.18/reference/learn/conceptual_guides/gx_overview/) — free/open source, paid cloud · intermediate · English · an afternoon · data validation expectations/suites/checkpoints; catches upstream breakage before it becomes model degradation. Dated/versioned: 0.18 docs — check current version · Phases 3, 5.

Start with reproducible training and one serving path. Kubernetes before a model worth deploying is theatre.

</details>

## Tools & stack

- **Languages/pipelines:** Python, SQL, pipeline orchestrator (Airflow in the [source bank](../../shared/sources/docs.md#official-docs), Kubeflow/Dagster/ZenML-class), experiment tracking + registry (MLflow in the source bank).
- **Delivery:** Docker, Kubernetes, GitOps (Argo CD-class), Terraform-class IaC, CI with data/model gates.
- **Serving:** FastAPI-class APIs for simple cases; KServe/Ray Serve/Triton-class for scale/GPU; ONNX export where portability matters.
- **Monitoring:** Prometheus/Grafana-class metrics, data validation (Great Expectations-class), drift reports, structured logs/traces.
- **Cloud:** one cloud's ML/storage/identity stack learned deeply; cost dashboards per model.

## Decision heuristics

- Automate the second occurrence: first deployment can be manual and documented; the repeat must be pipeline, gate and runbook.
- Gate on data quality before model quality; a great model trained/served on broken data is still broken.
- Prefer boring serving (container + autoscaling + rollback) until load/latency measurements justify specialised runtimes.
- Every alert needs an owner, a dashboard and a runbook; otherwise delete or downgrade it before it trains people to ignore alerts.
- Retrain on evidence — drift, performance decay, new labelled data — with scheduled retraining as backstop, not superstition.
- Rollback is a feature: rehearse it, time it, and keep the previous model/data/config deployable.

## Projects to build

For every project publish: architecture, how to run/deploy, metrics, failure cases, rollback procedure, cost, and limits.

### 1. Beginner — Model API with CI/CD and rollback

Train a small model, serve it as a containerised API, deploy through CI with tests and a tested rollback.

- Acceptance criteria: training reproducible from clean checkout with tracked run; API has health checks, input validation, structured logs; CI runs code+data tests; rollback to previous model version demonstrated and timed; latency/throughput measured under load.
- Proves to an employer: the core delivery loop, end to end.

### 2. Intermediate — Drift and data-quality monitoring

Serve a model with input/prediction monitoring, data validation and alerting; inject faults to prove detection.

- Acceptance criteria: schema/range validation catches a broken upstream feed; drift detector fires on an injected distribution shift with stated false-alarm behaviour on normal data; alerts link to dashboard/runbook; delayed-label performance tracking simulated; incident note written for one injected failure.
- Proves: you can keep a model healthy after launch, where most MLOps value lives.

### 3. Portfolio — Continuous training pipeline with promotion gates

Scheduled retraining with registry, quality gates, canary deployment and automatic rollback on degradation.

- Acceptance criteria: pipeline runs unattended on schedule/trigger with retries and failure alerts; a deliberately worse model is blocked by the gate; canary compares new vs old on live or replayed traffic; lineage from production prediction to data/code/run is demonstrable; cost per training run and per 1k predictions reported; design doc covers batch vs online and build-vs-managed choices.
- Proves: job-level lifecycle ownership, not just deployment.

## GitHub repos to study

Study structure, tests and operational docs. (Links above; not repeated here to keep one canonical listing per source.)

- KServe/Triton/Ray Serve: serving runtimes, autoscaling, metrics and failure handling.
- Kubeflow Pipelines/ZenML/Dagster: pipeline/asset abstractions and artifact lineage.
- Argo CD/Prometheus/Great Expectations: GitOps reconciliation, alerting model, validation suites.
- MLflow (source bank): tracking/registry data model — the lineage habit.

## Certifications: worth it or skip?

Worth it selectively: a cloud ML/platform certification helps when target employers run that cloud and screen for it (consultancies, enterprises, regulated industries). Kubernetes certification can help for platform-leaning roles. Skip generic MLOps certificates with no hands-on pipeline/serving assessment; projects with rollback and monitoring evidence outweigh them.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `MLOps engineer, ML platform engineer, model deployment, ML infrastructure`. Tally 20 postings: cloud, Kubernetes, orchestrator and registry requirements form your syllabus.
- **CV/LinkedIn keywords (only ones you can defend):** MLOps, CI/CD, continuous training, model registry, model serving, Kubernetes, Docker, Terraform, Kubeflow/Airflow, MLflow, drift monitoring, data validation, Prometheus/Grafana, canary deployment, rollback, GPU serving, Python.
- CV bullets carry numbers: deployment frequency/lead time, rollback time, p95 latency, cost per prediction, drift incidents caught. Label portfolio metrics as portfolio metrics.
- **Interview topics and example question types:**
  - System design: "Design training + serving for a fraud model retrained daily with delayed labels."
  - Incident: "Predictions degraded overnight; infra is green. Walk your diagnosis."
  - Trade-offs: "Batch vs online inference?" / "Managed ML platform vs Kubernetes DIY?" / "Retrain on schedule vs on drift trigger?"
  - Reliability: "How do you roll back a bad model at 3am, and how do you know it worked?"
  - Cost: "GPU bill doubled. Where do you look first?"
  - Coding/practical: containerise a model, add validation/monitoring, or debug a failing pipeline live.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell reliability outcomes, not tooling:

- **Productionisation sprint:** notebook model → reproducible pipeline, registry, serving API, CI/CD and rollback, with runbook.
- **Monitoring/drift audit:** instrument an existing model, deliver drift/data-quality findings and alert/runbook setup.
- **Cost optimisation sprint:** right-size serving/training, batching/caching, before/after cost per prediction at held quality.
- **MLOps maturity assessment:** Google-style maturity levels applied to the client's lifecycle, prioritised roadmap.
- Agree on-call, data access and change-control boundaries in writing; production access is trust.

</details>

## Career progression

MLOps engineer → senior (owns lifecycle for a model family) → staff ML platform / [AI Platform Engineer](ai-platform-engineer.md), [Machine Learning Engineer](../building-models/machine-learning-engineer.md), SRE/platform leadership, or [AI Solutions Architect](ai-solutions-architect.md). Seniority is reliability judgement: gates, alerts and rollbacks that work at 3am.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Notebook-to-production copy-paste: no reproducibility, lineage or tests.
- Monitoring uptime only: model is "healthy" while predictions rot.
- Alerts without runbooks, or thresholds copied from a tutorial.
- No rollback rehearsal: first rollback happens during the incident.
- Kubernetes-first: platform complexity before a model worth scaling.
- Training/serving skew: features computed differently offline vs online, discovered via degraded metrics.
- Cost blindness: idle GPUs and unbatched inference quietly eating the budget.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
