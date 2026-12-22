# Data Engineer

> Category: **Data** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Data](README.md) › **Data Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds the pipelines and platforms that collect, clean, store and serve data reliably for analysts and AI models. No good AI without this role. The craft is trustworthy data movement at scale: ingestion from messy sources, idempotent transformations, schema evolution without breakage, orchestration with backfills, quality/lineage/observability, and cost-aware storage — with freshness and correctness SLAs other teams can build on.

| Question | Answer |
|---|---|
| Best for | People who like software engineering + data systems, and want very high demand with high remote potential. |
| Not for you if | You mainly want dashboards/business answers ([Data Analyst](data-analyst.md)) or model training/serving lifecycles ([MLOps Engineer](../product-engineering/mlops-engineer.md)), or you dislike on-call-style reliability ownership. |
| Coding level | High |
| Maths level | Low–Medium |
| Difficulty | Hard |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Very high |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [MLOps Engineer](../product-engineering/mlops-engineer.md), [AI Platform Engineer](../product-engineering/ai-platform-engineer.md), [Data Scientist](data-scientist.md) |

**Data Engineer vs MLOps / Data Analyst, in one line:** the data engineer owns data foundations for everyone — ingestion, storage, transformation, orchestration, quality, lineage, access, reliability and cost; MLOps owns the model lifecycle on top (training/serving, inference reliability, drift), and the analyst consumes modelled data to answer questions. Overlap is real (pipelines, orchestration, quality), but the primary customer and failure mode differ: wrong/late data vs wrong/late predictions vs wrong decisions.

## What this role does day to day

- **Ingestion:** APIs, databases (CDC), files, event streams; connectors (Airbyte-style) vs hand-rolled extractors; handling rate limits, pagination, late/duplicate/out-of-order data. Artifact: source contract — schema, freshness, volume, owner, failure behaviour.
- **Transformation and modelling:** SQL/dbt models, dimensional modelling, incremental merges, deduplication, slowly changing dimensions, semantic-layer definitions shared with analytics. Artifact: tested, documented models with lineage from source to mart.
- **Storage and table formats:** warehouse vs lakehouse, partitioning/clustering, Iceberg/Delta-style table formats, retention and compaction. Artifact: storage design with query-pattern and cost justification.
- **Orchestration:** Airflow/Dagster-style DAGs, scheduling, dependencies, retries, backfills, idempotency, environment promotion (dev/staging/prod). Artifact: pipeline that can re-run any historical window safely and prove it.
- **Data quality and observability:** freshness/volume/schema checks, anomaly alerts, data contracts with producers, incident response when (not if) upstream breaks. Artifact: quality dashboard + runbook linking alert → impact → fix → backfill.
- **Streaming where it earns it:** Kafka/Flink-style event pipelines, exactly-once semantics honestly scoped, stream-batch unification trade-offs. Artifact: latency/cost comparison proving streaming beats micro-batch for this use case — or not building it.
- **Platform and cost engineering:** compute sizing, query optimisation, storage lifecycle, access control/privacy (PII handling, masking, retention/deletion), infrastructure as code. Artifact: cost-per-pipeline report with optimisation actions.
- **Serving AI/analytics consumers:** feature/data products for ML, training-data snapshots with reproducibility, vector/embedding pipelines where relevant, SLAs negotiated with consumers. Artifact: data-product spec — schema, freshness, quality, owner, consumers.
- **Communication:** negotiate SLAs and schema changes with producers/consumers, announce breaking changes with migration windows, write incident post-mortems without blame.

Typical collaborators: data analysts/scientists (consumers), backend engineers (producers), MLOps/AI platform engineers, analytics engineers, security/privacy reviewers, and finance on cost.

## Skills map

### Must have — and what "good" looks like

- **SQL deeply:** joins, window functions, CTEs, incremental logic, query-plan reading, warehouse-specific optimisation. "Good" = you model in tested SQL/dbt, check row counts/grain at each step, and can explain why a query is slow or a join duplicated rows.
- **Python for data systems:** APIs, file formats (Parquet/JSON/CSV), testing, packaging, error handling/retries. "Good" = pipelines are code-reviewed, tested, idempotent and observable — not notebooks scheduled by hope.
- **Data modelling:** dimensional modelling, grain, facts/dimensions, slowly changing dimensions, normalisation trade-offs, semantic definitions. "Good" = analysts can self-serve without reverse-engineering your tables; grain is documented on every model.
- **Orchestration and reliability:** DAG design, scheduling, backfills, idempotency, retry/alerting, environment promotion. "Good" = re-running any window is safe, failures page with impact context, and recovery is a runbook, not heroics.
- **Storage/table-format literacy:** warehouse vs lakehouse, partitioning/clustering, Iceberg/Delta concepts (snapshots, schema evolution, time travel), retention/compaction. "Good" = storage choices justified by query patterns and cost, schema changes never silently break consumers.
- **Data quality, lineage and contracts:** freshness/volume/schema checks, lineage from source to consumption, producer contracts, incident response. "Good" = bad data fails loudly before dashboards/models consume it, and impact analysis takes minutes.
- **Cloud/platform basics:** object storage, compute sizing, IAM/access control, infrastructure as code, cost monitoring. "Good" = least-privilege access, PII handled deliberately, cost per pipeline known.

### Should have

- One warehouse/lakehouse stack deeply (match target employers) plus dbt for transformation/testing/documentation.
- Streaming: Kafka concepts (topics, partitions, consumer groups, schema registry), Flink/stream processing at working level, CDC patterns.
- Distributed processing: Spark (batch/streaming) when single-node tools (DuckDB) stop being enough — and knowing when they are enough.
- Ingestion tooling: Airbyte-style connectors, reverse-ETL awareness, API/CDC source patterns.
- AI-data skills: training-data snapshots/versioning, feature pipelines, embedding/vector ingestion, data products for ML consumers.

### Nice to have

- Adjacent-role skills from: [MLOps Engineer](../product-engineering/mlops-engineer.md), [AI Platform Engineer](../product-engineering/ai-platform-engineer.md), [Data Scientist](data-scientist.md).
- Public writing, open-source contributions, or community teaching in this niche; reproduced benchmarks with honest deltas from the original.

### Keywords from real job posts

`data engineer, SQL, Python, dbt, Airflow, Dagster, Spark, Kafka, data warehouse, lakehouse, Iceberg, Delta Lake, ETL, ELT, data modelling, data quality, lineage, CDC, streaming, DuckDB`

## Prerequisites

- Strong SQL and Python, Git and testing habits — see [Foundations](../../shared/foundations.md) (Python, Git, maths for ML, ML basics) and take the engineering parts first.
- Basic distributed-systems intuition (partitions, replication, eventual consistency) — built during Phase 3 if missing; *Designing Data-Intensive Applications* below is the companion.
- Linux/shell and cloud-account basics; a free-tier or local-first setup (DuckDB/dbt) is enough to start without cloud bills.
- No ML depth required to start; consumer literacy (what analysts/models need) matters more.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — Data Engineer](https://roadmap.sh/data-engineer) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior SQL/Python. Software engineers compress Phases 1–2; analysts compress modelling and spend longer on systems/reliability.

### Phase 1 — SQL, modelling and local-first pipelines (weeks 1–6)

- Learn: advanced SQL, dimensional modelling, dbt (models, tests, docs, lineage) with DuckDB as the local engine; Parquet and columnar thinking.
- Build: Project 1 — ingest public data, model staging → marts in dbt-duckdb, with tests and documentation.
- [ ] ✅ Checkpoint: You should now be able to state the grain of every model, prove row counts reconcile source-to-mart, and re-run the pipeline idempotently.

### Phase 2 — Orchestration, quality and reliability (months 2–4)

- Learn: Airflow (source bank) or Dagster-style orchestration, scheduling/dependencies/backfills, data-quality checks, alerting, environment promotion, incident runbooks.
- Build: schedule Project 1 with backfill support, freshness/volume/schema checks and a failure drill (break upstream, detect, recover, backfill).
- [ ] ✅ Checkpoint: You should now be able to re-run any historical window safely, show an alert firing on bad data before consumers see it, and walk through your recovery runbook.

### Phase 3 — Warehouse/lakehouse and scale-out processing (months 3–6)

- Learn: warehouse vs lakehouse architecture, Iceberg/Delta table formats, partitioning/clustering, Spark batch processing, cost optimisation. Data Engineering Zoomcamp (below) is a structured spine for this phase.
- Build: Project 2 on a warehouse/lakehouse (or local Iceberg/Delta + Spark), with partitioning/cost analysis and schema-evolution exercise.
- [ ] ✅ Checkpoint: You should now be able to justify storage/compute choices by query pattern and cost, evolve a schema without breaking consumers, and explain when Spark beats DuckDB — and when it does not.

### Phase 4 — Streaming, CDC and ingestion breadth (months 5–8)

- Learn: Kafka (topics/partitions/consumer groups/schema registry), CDC patterns, Airbyte-style connectors, stream processing basics (Confluent courses below), exactly-once honesty.
- Build: streaming or CDC pipeline into your lakehouse/warehouse with late/duplicate/out-of-order handling and a micro-batch comparison.
- [ ] ✅ Checkpoint: You should now be able to prove whether streaming earns its complexity for a use case, and handle duplicates/late data without double-counting.

### Phase 5 — Data products, AI consumers and platform judgement (months 7–11)

- Learn: data contracts, semantic layers, training-data snapshots/versioning, feature/embedding pipelines, privacy/access/retention design, cost governance.
- Build: Project 3 — a data product with contract, SLAs, quality/lineage, access control and cost report, serving an analytics and/or ML consumer.
- [ ] ✅ Checkpoint: You should now be able to negotiate an SLA, design a breaking-change migration, and state your platform's cost and residual risks honestly.

### Phase 6 — Portfolio and job readiness (months 9–12, overlapping)

- Polish projects with architecture diagrams, runbooks and cost reports; practise SQL live-coding, pipeline/system-design and incident-scenario interviews.
- [ ] ✅ Checkpoint: A hiring manager can trace data source-to-consumption, watch a failure drill, and see your reliability/cost judgement in 10 minutes.


### Detail check (added after comparing with the roadmap.sh topic map)

- Slowly changing dimensions exercise: preserve customer-segment history and prove point-in-time-correct joins.
- Name the privacy duties in your data product: masking, retention, deletion propagation, access reviews — plus one reverse-ETL output into an operational tool.
- Pipeline code gets unit/integration tests and CI, not only data-quality checks on outputs.

## Three ways to learn this role

- **Free-only path:** Data Engineering Zoomcamp, dbt/DuckDB/Spark/Kafka/Iceberg/Delta/Airbyte docs, Confluent courses, Airflow via the [shared source bank](../../shared/sources/data.md#data) (all free below). Cost: your time; local-first tooling avoids cloud bills until Phase 3.
- **Fastest path:** SQL + dbt + DuckDB project → orchestration + quality/backfill drill → one warehouse/lakehouse stack matching target employers → streaming/CDC breadth → interview practice. Skip hand-rolling connectors where Airbyte-style tooling exists.
- **Deep path:** *Designing Data-Intensive Applications* in full, Spark/Kafka internals, table-format deep dives, contributions to dbt/DuckDB/Airflow-ecosystem projects, and platform/cost-governance portfolio work. This is the staff-leaning route.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs) and [data](../../shared/sources/data.md#data) (including Apache Airflow) there. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [Data Engineering Zoomcamp (GitHub)](https://github.com/DataTalksClub/data-engineering-zoomcamp) — free · beginner–intermediate · English · weeks (annual cohort + self-paced materials) · the standard free spine: ingestion, warehouse, dbt, batch/streaming with projects; check the repo for the current cohort/tools before starting · Phases 2–4.
- [Confluent Developer courses](https://developer.confluent.io/courses/) — free (hands-on cloud exercises may need an account — set spend limits and delete clusters) · beginner–advanced · English · per-course hours–days · Kafka/Flink/streaming taught by the Kafka company, from fundamentals to stream processing · Phase 4.
- [Microsoft DP-700 study guide (Fabric Data Engineer Associate)](https://learn.microsoft.com/en-gb/credentials/certifications/resources/study-guides/dp-700) — free study guide (exam paid; check current pricing) · intermediate · English · weeks of preparation · official skills outline for the Microsoft Fabric data-engineering exam; verified current at review time (skills measured as of 2026-10-19 per the guide). Worth it only for Microsoft/Fabric targets · Phases 3, 6.

### Official docs — transformation, storage & processing

- [dbt documentation — introduction](https://docs.getdbt.com/docs/introduction) — free/open source (paid cloud exists) · beginner–advanced · English · reference + tutorials · SQL transformation with tests, docs and lineage; the analytics-engineering standard and this role's daily driver · Phases 1–3.
- [DuckDB documentation](https://duckdb.org/docs/stable/) — free/open source · beginner–advanced · English · reference · fast local analytical SQL over Parquet/CSV; the zero-bill engine for learning modelling/dbt before cloud scale · Phases 1–3.
- [Apache Spark documentation](https://spark.apache.org/documentation.html) — free/open source · intermediate–advanced · English · reference · distributed batch/streaming processing when single-node tools stop being enough; learn partitioning/shuffle costs, not just APIs · Phase 3.
- [Apache Kafka documentation](https://kafka.apache.org/documentation/) — free/open source · intermediate–advanced · English · reference · event streaming fundamentals: topics, partitions, producers/consumers, delivery semantics · Phase 4.
- [Apache Iceberg documentation](https://iceberg.apache.org/docs/latest/) — free/open source · intermediate–advanced · English · reference · open table format: snapshots, schema/partition evolution, time travel on lakehouse storage · Phase 3.
- [Delta Lake documentation](https://docs.delta.io/index.html) — free/open source · intermediate–advanced · English · reference · the other major open table format (ACID transactions, schema enforcement/evolution); learn one deeply, compare honestly · Phase 3.
- [Airbyte documentation](https://docs.airbyte.com/) — free/open source (paid cloud exists) · beginner–intermediate · English · reference · connector-based ingestion (APIs/databases/files) so you build contracts and quality, not hundreds of extractors · Phases 2, 4.
- [Debezium — open-source change data capture](https://debezium.io/) — free/open source · intermediate–advanced · English · reference + tutorials · log-based CDC (snapshots, deletes, low-delay change events into Kafka) between ingestion and streaming · Phase 4.

### Books & codebases to study

- Kleppmann — *Designing Data-Intensive Applications* (book; already linked from another role page, so named here without repeating the URL — a source-bank promotion candidate) — paid book (check edition before buying; a newer edition was announced around review time) · intermediate–advanced · English · weeks, read selectively · replication, partitioning, transactions, batch/stream processing — the systems intuition behind every pipeline decision. First edition is 2017; concepts endure, tool examples date · Phases 3–5.
- [Data Engineering Zoomcamp — video playlist (YouTube)](https://www.youtube.com/playlist?list=PL3MmuxUbc_hJed7dXYoJw8DoCuVHhGEQb) — free · beginner–intermediate · English · per-video hours · recorded Zoomcamp sessions to follow alongside the GitHub materials above, especially for warehouse/dbt/streaming walkthroughs · Phases 2–4.
- [dbt-duckdb (GitHub)](https://github.com/duckdb/dbt-duckdb) — free/open source · intermediate · English · study + use · run dbt against DuckDB locally; the modern-data-stack-in-a-box for Phase 1 projects and CI · Phases 1–2.

Start with dbt + DuckDB and Project 1, Zoomcamp as the spine. A second warehouse certification is rarely the bottleneck; idempotent, observable, cost-aware pipelines are.
- [Kimball Dimensional Modeling Techniques (PDF)](http://www.kimballgroup.com/wp-content/uploads/2013/08/2013.09-Kimball-Dimensional-Modeling-Techniques1.pdf) — free PDF · intermediate · English · reference · grain, conformed dimensions and slowly changing dimensions from the Kimball method (2013; concepts endure) · Phases 1, 3.
- [OpenLineage](https://github.com/OpenLineage/OpenLineage) — free/open source · intermediate–advanced · English · study the spec/integrations · open standard for lineage metadata (jobs/datasets/runs) across Airflow/Spark/dbt/Flink · Phases 2, 5.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** SQL, Python, Git, testing, Parquet/columnar formats, infrastructure as code, cost monitoring.
- **Transformation/modelling:** dbt (tests/docs/lineage), dimensional modelling, semantic-layer definitions, data contracts.
- **Storage/processing:** DuckDB locally; warehouse/lakehouse with Iceberg/Delta; Spark at scale; partitioning/clustering and retention/compaction.
- **Ingestion/streaming:** Airbyte-style connectors, CDC, Kafka + schema registry, stream processing where it earns it.
- **Orchestration/reliability:** Airflow via the [source bank](../../shared/sources/data.md#data) or Dagster-style assets, backfills, quality/observability, alerting and runbooks.

## Projects to build

For every project publish: architecture diagram, source contracts, grain/model documentation, quality checks, backfill/idempotency proof, failure drill, cost report, and how to re-run it. A pipeline that only ran once on happy-path data is marketing, not evidence. Public/sample data only — never employer/client data.

### 1. Beginner — Local-first dbt + DuckDB warehouse

Ingest a messy public dataset (API/files), model staging → intermediate → marts in dbt-duckdb with tests and docs.

- Acceptance criteria: grain documented per model; source-to-mart row counts reconciled; dbt tests (unique/not-null/relationships/custom) passing; idempotent re-runs proven; lineage/docs generated; README lets a stranger rebuild it locally at zero cloud cost.
- Proves to an employer: SQL/modelling craft, testing discipline and documentation — the daily core of the job.

### 2. Intermediate — Orchestrated pipeline with quality, backfills and failure drill

Schedule Project 1 (or a warehouse/lakehouse version) with orchestration, incremental loads, schema-evolution handling and observability.

- Acceptance criteria: any historical window backfillable safely; freshness/volume/schema checks alert before consumers are affected; failure drill documented (break upstream → detect → impact analysis → fix → backfill); partitioning/cost analysis included; breaking-change migration demonstrated.
- Proves: reliability engineering — idempotency, observability and incident handling, not just ETL.

### 3. Portfolio — Data product serving analytics + AI consumers

End-to-end data product: ingestion (batch + streaming/CDC element), lakehouse/warehouse storage, modelled marts/semantic definitions, training-data snapshot or feature output, access control and SLAs.

- Acceptance criteria: data contract and SLA (freshness, quality, owner, consumers) written; late/duplicate/out-of-order data handled without double-counting; privacy/access/retention design stated; cost-per-pipeline report with optimisation actions; design doc covering alternatives (batch vs streaming, warehouse vs lakehouse, build vs connector) and residual risks.
- Proves: job-level judgement — platform, cost, governance and consumer communication.

## GitHub repos to study

Study these as engineering artefacts — structure, tests, docs, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- Data Engineering Zoomcamp: project structure across ingestion/warehouse/dbt/streaming, and peer-review standards.
- dbt-duckdb and the dbt ecosystem: adapter design, testing patterns, documentation generation.
- Iceberg/Delta/Spark/Kafka: table-format and streaming internals at the level your target jobs probe.
- Contribute a small fix, test or docs improvement to one of them; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Worth it selectively, by stack. The Microsoft DP-700 (Fabric Data Engineer Associate) is a real proctored exam — verified current via the official study guide above — and helps only when target employers run Microsoft Fabric and screen for it. By the same rule, a warehouse/cloud data-engineering exam is worth it only on the exact stack your target postings name, after the portfolio exists; generic multi-cloud certificate stacking does not hire. Spend first on projects with failure drills and cost reports.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `data engineer, analytics engineer, data platform engineer, ETL developer, streaming engineer`. Read 20 real postings and tally repeated requirements — warehouse choice, dbt/Airflow/Spark/Kafka expectations and cloud vary by market; aim your stack at your targets.
- **CV/LinkedIn keywords (only ones you can defend):** data engineering, SQL, Python, dbt, Airflow, Spark, Kafka, data warehouse, lakehouse, Iceberg, Delta Lake, data modelling, data quality, lineage, CDC, streaming, DuckDB, cost optimisation.
- CV bullets should carry measured impact: freshness/latency achieved, data volume, quality incidents prevented/caught, backfill safety, cost saved. Never claim scale or reliability you cannot evidence.
- **Interview topics and example question types:**
  - SQL live-coding: deduplication, incremental merges, sessionisation, slowly changing dimensions — narrate grain and row-count checks.
  - Pipeline design: "Design ingestion + modelling for this source at this volume/freshness. Where does it break first?"
  - Reliability: "Upstream silently changed schema at 03:00 and dashboards are wrong. Walk me through detection, impact, fix, backfill, prevention."
  - Modelling: "Model orders/customers/products for analytics and ML training. Grain, keys, history, semantic definitions?"
  - Streaming vs batch: "When does this use case earn Kafka/Flink complexity? Prove it with latency/cost."
  - Cost/platform: "Warehouse spend doubled. How do you find and fix the drivers without breaking SLAs?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell trustworthy, cost-aware data foundations — not pipelines nobody owns. Productised offers that fit this role:

- **Pipeline build sprint:** fixed-scope ingestion → warehouse/lakehouse → dbt marts for agreed sources, with tests, docs, lineage and handover runbook.
- **Data-quality & lineage audit:** find where numbers break between source and dashboard/model; deliver contracts, checks, alerting and prioritised fixes.
- **Warehouse/lakehouse foundation:** storage/modelling/orchestration setup with access control, environments and cost guardrails for a team outgrowing spreadsheets/scripts.
- **Cost & reliability optimisation:** query/storage/compute audit with measured savings actions that preserve SLAs.
- Price against reliability and risk: agree data access, PII handling, environments and on-call boundaries in writing first; never take production credentials or personal data without a contract covering them.

</details>

## Career progression

Typical growth: junior data/analytics engineer → data engineer owning pipelines/domains end to end → senior/staff (platform architecture, data products, cost/governance) → data platform lead, or sideways into [MLOps Engineer](../product-engineering/mlops-engineer.md), [AI Platform Engineer](../product-engineering/ai-platform-engineer.md) or [Data Scientist](data-scientist.md). Seniority here is mostly judgement: contracts, reliability, cost, schema evolution and knowing when batch beats streaming.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Notebook pipelines: untested, non-idempotent, unobservable jobs that double-count on re-run and fail silently.
- Grain blindness: models with undocumented grain, joins that multiply rows, metrics nobody can reconcile.
- Schema-evolution roulette: upstream changes breaking consumers with no contracts, versioning or migration windows.
- Streaming by fashion: Kafka/Flink complexity where micro-batch would meet the SLA at a fraction of the cost and failure modes.
- Quality as an afterthought: no freshness/volume/schema checks, bad data discovered by stakeholders or models first.
- Cost and access neglect: unpartitioned scans, immortal storage, over-privileged access, PII copied everywhere without retention/deletion design.
- Portfolio of one-off ETL scripts with no tests, backfills, failure drills or cost reports — indistinguishable from coursework.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown, with dated material flagged in place.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
