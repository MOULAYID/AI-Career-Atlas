# Data Analyst

> Category: **Data** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Data](README.md) › **Data Analyst** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Turns raw data into dashboards, reports and clear answers that help teams decide. The most accessible data role and a common entry point into AI-adjacent work. The craft is not chart-making: it is defining metrics precisely, reconciling numbers until they can be trusted, finding the denominator and the driver behind a change, and communicating a decision-ready answer to a stakeholder who will act on it.

| Question | Answer |
|---|---|
| Best for | People who like business questions, spreadsheets/SQL and explaining numbers, and want high demand, high remote potential and the fastest entry in this Atlas. |
| Not for you if | You mainly want to build ML models or data platforms — see [Data Scientist](data-scientist.md) / [Data Engineer](data-engineer.md) — or you dislike stakeholder ambiguity and metric-definition arguments. |
| Coding level | Low–Medium |
| Maths level | Low–Medium |
| Difficulty | Medium |
| Realistic time to job-ready | 3–6 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **Mid relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Data Scientist](data-scientist.md), [Data Engineer](data-engineer.md), [AI Marketing Specialist](../business-applied/ai-marketing-specialist.md) |

**Data Analyst vs Data Scientist, in one line:** the analyst answers defined business questions, owns metric definitions, dashboards and reporting, and explains what happened and likely drivers; the data scientist more often designs experiments and builds statistical/ML models (causal, forecasting, prediction) with deeper uncertainty work. Titles blur badly — read responsibilities, not titles. **Analyst vs Data Engineer:** the analyst consumes modelled data and may do light transformation; the engineer builds the reliable pipelines, contracts and platforms underneath.

## What this role does day to day

- **Clarifying the decision with stakeholders:** what decision, by when, what would change their mind, what grain/segment/time window. Artifact: a one-paragraph question brief agreed before any querying — half of analysis quality is decided here.
- **Metric definition and reconciliation:** define numerator, denominator, filters, timezone, deduplication; reconcile dashboard numbers against source systems/finance until differences are explained. Artifact: metric dictionary entry with owner, definition, caveats and last-verified date.
- **Querying and wrangling:** SQL joins/CTEs/window functions, spreadsheet modelling, Python notebooks for repeatable analysis; data-quality checks (nulls, duplicates, late-arriving rows, schema changes). Artifact: versioned, commented query/notebook a teammate can re-run.
- **Exploratory analysis:** distributions, segments, cohorts, funnels, retention curves; separating signal from seasonality, mix shift and instrumentation changes. Artifact: findings note with charts that show denominators and sample sizes.
- **Dashboards and reporting:** build/maintain BI dashboards (Power BI/Tableau/Looker-style), automate recurring reports, monitor adoption and retire unused assets. Artifact: dashboard with definitions on-page, freshness indicator and an owner.
- **Experiment and campaign readouts:** A/B test and marketing-campaign analysis at analyst level — effect size, uncertainty, segment checks, guardrail metrics — escalating design/causal questions to data science. Artifact: readout that states the decision, not just the p-value.
- **Ad-hoc deep dives:** "why did conversion drop Tuesday?" — driver trees, segment decomposition, change-point checks, instrumentation-bug hunts with engineering. Artifact: root-cause note distinguishing real change, mix shift and measurement break.
- **Communication:** present the answer first, then evidence, then caveats; tailor depth to executives vs operators; document assumptions where the decision-maker will actually see them.
- **Data-quality partnership:** file precise bug reports to data engineering (expected vs actual, example rows, business impact), validate fixes, and track known issues in the metric dictionary.

Typical collaborators: product/marketing/operations/finance stakeholders, data engineers (pipelines and modelled tables), data scientists (experiments/models), and BI/platform owners.

## Skills map

### Must have — and what "good" looks like

- **SQL fluently:** joins, CTEs, aggregation, window functions, date handling, deduplication. "Good" = you write readable, commented queries, check row counts at each step, and can explain why a join multiplied rows before a stakeholder finds it.
- **Spreadsheets in anger:** pivot tables, lookup/index-match, conditional logic, clean model structure, charts that do not lie. "Good" = auditable formulas, inputs separated from calculations, no hard-coded numbers buried in formulas.
- **One BI tool deeply:** Power BI or Tableau (match your target market) — data modelling basics, calculated fields/DAX or LODs, filters, drill-downs, publishing/permissions. "Good" = definitions on the dashboard, freshness visible, performance acceptable, unused dashboards retired.
- **Statistics for decisions:** averages vs medians, distributions, sampling variation, confidence intervals at intuition level, correlation vs causation, Simpson's paradox, base rates. "Good" = you show denominators and uncertainty, and refuse to call noise a trend.
- **Metric thinking:** numerator/denominator, grain, segments, cohorts, funnels, guardrail metrics, leading vs lagging indicators. "Good" = every number you publish has a definition, owner and caveat a new joiner can find.
- **Communication:** answer-first writing, chart choice, honest axes/scales, executive vs operator depth. "Good" = a stakeholder can repeat your conclusion and its caveat correctly after one reading.

### Should have

- Python for analysis: pandas, plotting, notebooks, light automation of recurring work; enough Git to version queries/notebooks.
- Experiment literacy: randomisation, sample size intuition, peeking/multiple-comparison traps, guardrails — and knowing when to escalate to a data scientist.
- Data-modelling literacy: star schemas, fact/dimension tables, slowly changing dimensions at awareness level, so you query modelled data correctly and brief data engineers well.
- Domain fluency in one industry (e-commerce, SaaS, marketing, finance, operations): its metrics, seasonality and failure modes.
- Privacy and governance basics: personal-data handling, aggregation thresholds, access permissions, never publishing confidential data to public tools.

### Nice to have

- Adjacent-role skills from: [Data Scientist](data-scientist.md), [Data Engineer](data-engineer.md), [AI Marketing Specialist](../business-applied/ai-marketing-specialist.md).
- Public writing, open-source contributions, or community teaching in this niche; a public portfolio of decision-focused analyses.

### Keywords from real job posts

`data analyst, SQL, Excel, Power BI, Tableau, dashboards, reporting, KPI, metric definition, stakeholder, A/B testing, cohort analysis, funnel analysis, Python, pandas, business intelligence`

## Prerequisites

- Numeracy and spreadsheet basics; no prior coding required to start — see [Foundations](../../shared/foundations.md) (Python, Git, maths for ML, ML basics) and take only the parts this role needs first.
- Basic statistics intuition (averages, percentages, variation) — built during Phase 1 if missing.
- A target industry in mind helps: analyst value is domain + data, and portfolios land better with a recognisable business context.
- Access to a spreadsheet and a free SQL practice environment is enough to begin.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — Data Analyst](https://roadmap.sh/data-analyst) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week. If you already live in Excel/SQL, compress Phases 1–2 and spend the time on portfolio and interviews.

### Phase 1 — Spreadsheets, SQL and statistics basics (weeks 1–5)

- Learn: Excel/Sheets modelling and pivots (Microsoft Excel help below), SQL fundamentals (SQLBolt/SQLZoo), descriptive statistics and chart honesty.
- Build: clean and analyse a messy public dataset in a spreadsheet, then reproduce the headline numbers in SQL; write the metric definitions down.
- [ ] ✅ Checkpoint: You should now be able to join, filter, aggregate and window-function in SQL without row-multiplication surprises, and explain median vs mean and why denominators matter.

### Phase 2 — BI tool and dashboard craft (weeks 4–9)

- Learn: one BI stack deeply — Microsoft Learn data-analytics path + Power BI, or Tableau training + Tableau Public practice. Data modelling basics, calculated fields, publishing/permissions.
- Build: Project 1 dashboard with on-page definitions, freshness and drill-downs; get one other person to use it and fix what confused them.
- [ ] ✅ Checkpoint: You should now be able to build a dashboard a stakeholder can self-serve from, and state every metric's numerator, denominator and caveats without looking them up.

### Phase 3 — Business analysis patterns (months 2–4)

- Learn: funnels, cohorts/retention, segmentation, driver decomposition, seasonality/mix-shift checks, experiment readouts and guardrails. FlowingData and the Data Visualization Society (below) sharpen communication.
- Build: Project 2 deep dive — "why did X change?" with driver tree, segment decomposition and a measurement-break check.
- [ ] ✅ Checkpoint: You should now be able to distinguish real change, mix shift and instrumentation break in a metric move, and present a decision-ready readout with uncertainty.

### Phase 4 — Python and repeatable analysis (months 3–5)

- Learn: pandas, plotting, notebooks, light automation; Git for queries/notebooks; data-quality checks as code.
- Build: automate one recurring report end to end (query → checks → chart/table → summary), with failure alerts when data is late or malformed.
- [ ] ✅ Checkpoint: You should now be able to re-run an analysis on fresh data in minutes, with quality checks that fail loudly instead of publishing wrong numbers quietly.

### Phase 5 — Portfolio and job readiness (months 4–6, overlapping)

- Polish three projects with question briefs, definitions, findings and decisions; practise SQL live-coding, case interviews and dashboard walkthroughs; tailor CV bullets with measured impact.
- [ ] ✅ Checkpoint: A hiring manager can see the decision each project informed, trust your numbers, and watch you query live without panic.


### Detail check (added after comparing with the roadmap.sh topic map)

- Frame every project by analytics type — descriptive, diagnostic, predictive, prescriptive — and say which one it is; stakeholders often ask for prediction when they need diagnosis.
- Data collection includes APIs and files, with provenance recorded; know the legal/ethical limits of scraping before you scrape.
- Optional ML literacy (clustering, a simple forecast) with a checkpoint on when *not* to use it.

## Three ways to learn this role

- **Free-only path:** SQLBolt/SQLZoo, Microsoft Learn paths, Tableau free training, Excel help, FlowingData, plus the [shared source bank](../../shared/sources/courses.md#courses) for statistics/Python foundations. Cost: your time; publish practice dashboards only with public data.
- **Fastest path:** SQL fundamentals → one BI tool (match target employers) → two decision-focused portfolio projects → interview practice (SQL + case). A structured certificate (below) can pace this, but the portfolio is the hiring signal.
- **Deep path:** Add Python/pandas, experiment design, data-modelling literacy and a domain specialisation; this is the bridge toward [Data Scientist](data-scientist.md) or analytics engineering.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [official docs](../../shared/sources/docs.md#official-docs) and [YouTube](../../shared/sources/youtube.md#youtube) there. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [Google Data Analytics Professional Certificate (Coursera)](https://www.coursera.org/programs/sobma/professional-certificates/google-data-analytics) — paid subscription (check current pricing/audit terms) · beginner · English (subtitles vary) · months at part-time pace · structured spreadsheets/SQL/Tableau/Python path with projects; useful pacing for absolute beginners. Ignore vendor outcome statistics — judge it as training, and build your own portfolio alongside · Phases 1–3.
- [Maven Analytics — learning paths](https://mavenanalytics.io/online-data-analysis-learning-paths) — freemium/paid · beginner–intermediate · English · per-path weeks · Excel, SQL/MySQL, Power BI, Tableau and Python paths with business-case projects; strong for portfolio-style practice · Phases 1–4.
- [Microsoft Learn — Data analytics path](https://learn.microsoft.com/en-us/training/paths/data-analytics-microsoft/) — free · beginner · English · hours–days · official Microsoft on-ramp to data analytics concepts and the Power BI ecosystem; pair with PL-300 study guide below if targeting Microsoft-stack employers · Phases 1–2.

### SQL, spreadsheets & BI practice

- [SQLBolt](https://sqlbolt.com/) — free · beginner · English · days · interactive SQL lessons with in-browser exercises, from SELECT to joins and aggregation; the fastest zero-setup start · Phase 1.
- [SQLZoo — SQL Tutorial](https://sqlzoo.net/wiki/SQL_Tutorial) — free · beginner–intermediate · English · days–weeks · deeper exercise sets including joins, aggregation and window-style problems; good interview warm-up · Phases 1, 5.
- [Microsoft Excel help & learning](https://support.microsoft.com/en-us/excel) — free · beginner–advanced · English (localised) · reference · official function/feature reference; use it to learn pivots, lookups and modelling features properly instead of by folklore · Phase 1.
- [Tableau free training](https://www.tableau.com/learn/training) — free (paid courses also exist) · beginner–intermediate · English · hours–days · vendor training for the Tableau track: connecting, calculations, dashboard design · Phase 2.
- [Tableau Public](https://public.tableau.com/) — free · beginner–intermediate · English · ongoing practice · publish practice dashboards and study community work. Warning: everything published is public — public/sample data only, never employer or client data · Phases 2–5.
- [Guy in a Cube (YouTube)](https://www.youtube.com/@GuyInACube) — free · beginner–intermediate · English · video library · practical Power BI/Fabric tips and feature walkthroughs from Microsoft-ecosystem practitioners · Phases 2–4.

### Interviews, certification & community

- [StrataScratch — data analyst interview loops](https://platform.stratascratch.com/interview-loops/social-media-and-entertainment/data-analyst) — freemium/paid · intermediate · English · per-loop practice · realistic SQL/Python/case interview practice structured as company-style loops (link is one industry loop; browse others from there) · Phase 5.
- [Microsoft PL-300 study guide (Power BI Data Analyst)](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-300) — free study guide (exam paid; check current pricing) · intermediate · English · weeks of preparation · official skills outline for the Power BI analyst exam; verified current at review time (skills measured as of 2026-04-20 per the guide). Worth it only for Power BI/Microsoft-stack targets · Phases 2, 5.
- [FlowingData](https://flowingdata.com/) — free blog/newsletter (paid membership/tutorials exist) · beginner–advanced · English · ongoing reading · data-visualisation craft, chart choice and honest communication, with tutorials · Phases 3–5.
- [Data Visualization Society](https://www.datavisualizationsociety.org/) — free community (membership options exist) · all levels · English · ongoing · practitioner community for visualisation standards, feedback and events; useful portfolio critique · Phases 3–5.

Start with SQLBolt, one BI tool and Project 1. A second certificate is rarely the bottleneck; trusted numbers and decision-ready communication are.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** SQL, Excel/Sheets, one BI tool deeply (Power BI or Tableau — match target employers), metric dictionary/documentation habit.
- **Analysis:** Python + pandas + plotting for repeatable work, notebooks versioned in Git, data-quality checks as code.
- **Data access:** modelled warehouse tables (star schemas), governed semantic layers where available, freshness/lineage visibility.
- **Communication:** answer-first memos, honest charts with denominators, dashboard definitions on-page, decision logs.
- **Governance:** permissions, personal-data handling, aggregation thresholds, never publishing confidential data to public tools.

## Projects to build

For every project publish: question brief, metric definitions, data sources and quality checks, findings with denominators/uncertainty, the decision it informs, and caveats. Public/sample data only — never employer/client data.

### 1. Beginner — Decision dashboard with trusted definitions

Dashboard (Power BI/Tableau) over a public business dataset (e-commerce, SaaS-style, marketing) answering 3–5 named stakeholder questions.

- Acceptance criteria: every metric defined on-page (numerator, denominator, filters, timezone); headline numbers reconciled against raw data with differences explained; drill-down by segment/time; freshness/owner shown; one external user tested it and confusions fixed.
- Proves to an employer: BI craft plus metric discipline — the trust layer stakeholders actually hire for.

### 2. Intermediate — "Why did the metric move?" deep dive

Driver analysis of a metric change in a public dataset (or simulated business data you generate transparently): decomposition by segment, cohort/funnel analysis, seasonality and instrumentation-break checks.

- Acceptance criteria: driver tree quantified (how much each segment explains); mix-shift vs within-segment change separated; uncertainty/sample sizes shown; alternative explanations explicitly ruled in/out; one-page decision memo with recommendation and guardrails.
- Proves: analytical reasoning and communication under ambiguity — the core of the job beyond dashboards.

### 3. Portfolio — Automated reporting + experiment/campaign readout

End-to-end recurring report (SQL/Python → quality checks → dashboard/memo) plus an A/B-test or campaign readout with effect size, uncertainty and guardrail metrics.

- Acceptance criteria: pipeline re-runs on fresh data in minutes and fails loudly on late/malformed data; definitions and assumptions documented; readout states the decision, effect, uncertainty and what would change the conclusion; privacy/governance note (what data is excluded and why).
- Proves: job-level ownership — automation, quality, experiment literacy and stakeholder-ready communication.

## GitHub repos to study

Study these as engineering artefacts — structure, documentation, reproducibility — not as copy-paste sources. (Analyst portfolios live as much in BI galleries as GitHub; keep SQL/Python projects versioned either way.)

- Your own project repos first: commented SQL, notebooks with question briefs, metric dictionaries — hiring managers read these.
- Public-data analysis repos in your target industry: how they document definitions, quality checks and caveats.
- BI community galleries (e.g. Tableau Public above): dashboard design patterns — and what not to publish.
- Contribute a small fix or docs improvement to a data tool you use; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Worth it selectively. The Microsoft PL-300 (Power BI Data Analyst) is a real proctored exam — verified current via the official study guide above — and helps when target employers run Microsoft/Power BI and screen for it; it does not replace a portfolio. The Google Data Analytics certificate is structured training with a certificate, not a proctored exam; take it for pacing if you need it, not as a hiring guarantee. Skip stacking multiple beginner certificates; one stack, three decision-focused projects and live SQL fluency hire faster.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `data analyst, business intelligence analyst, product analyst, marketing analyst, reporting analyst, BI developer`. Read 20 real postings and tally repeated requirements — Power BI vs Tableau vs Looker, SQL dialect, Python expectations and domain vary by market; aim your stack at your targets.
- **CV/LinkedIn keywords (only ones you can defend):** data analyst, SQL, Excel, Power BI, Tableau, dashboards, KPI/metric definition, cohort/funnel analysis, A/B testing, Python, pandas, stakeholder communication, data quality.
- CV bullets should carry measured impact: decision informed, time saved by automation, adoption of dashboards, errors caught by reconciliation. Never claim business outcomes you cannot evidence.
- **Interview topics and example question types:**
  - SQL live-coding: joins without duplication, window functions (ranking, running totals), cohort retention, funnel conversion — narrate row-count checks as you go.
  - Case: "Conversion dropped 8% week-on-week. Walk me through your investigation." (Denominator, segments, mix shift, seasonality, instrumentation, driver tree.)
  - Metric design: "Define activation / churn / revenue for this product. What are the edge cases and guardrails?"
  - Dashboard critique: "What's wrong with this chart/dashboard, and how do you fix it for an executive vs an operator?"
  - Statistics: "The A/B test is 'significant' but the effect is tiny and a guardrail worsened. What do you recommend?"
  - Stakeholder: "Finance's number disagrees with yours in the meeting. What do you do?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell decisions and trusted numbers, not dashboards. Productised offers that fit this role:

- **Dashboard build sprint:** fixed-scope Power BI/Tableau dashboard over agreed data sources, with metric dictionary, reconciliation checks and stakeholder training.
- **Metric-definition & reconciliation audit:** find why teams' numbers disagree; deliver definitions, owners, caveats and a single trusted source for headline KPIs.
- **Reporting automation:** replace manual spreadsheet reporting with a scheduled, quality-checked pipeline and summary memo.
- **Excel/SQL cleanup:** rebuild a critical spreadsheet model auditable, or document/optimise a tangle of analyst queries.
- Price against decision value and data-access risk: agree data permissions, confidentiality and public-tool bans in writing first; never publish client data to Tableau Public-style galleries.

</details>

## Career progression

Typical growth: junior analyst → analyst owning a domain's metrics/dashboards → senior analyst / analytics lead (metric strategy, experiment readouts, mentoring) → analytics manager, or sideways into [Data Scientist](data-scientist.md), [Data Engineer](data-engineer.md)/analytics engineering, or product/marketing specialisms such as [AI Marketing Specialist](../business-applied/ai-marketing-specialist.md). Seniority here is mostly judgement: metric definition, driver analysis, stakeholder trust and knowing when a question needs an experiment or a model instead of another dashboard.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Chart-first, question-never: building dashboards before agreeing the decision, grain and definitions.
- Denominator blindness: rates without bases, percentages of tiny samples, averages hiding distributions and segments (Simpson's paradox).
- Join duplication and silent data-quality failures: no row-count checks, no reconciliation, wrong numbers published confidently.
- Calling noise a trend: no seasonality/mix-shift/instrumentation checks, peeking at experiments, guardrails ignored.
- Dashboard sprawl: no owner, no definitions on-page, no freshness, dozens of unused assets nobody retires.
- Privacy leaks: confidential data in public dashboards/portfolios, personal data without aggregation or permission.
- Certificate stacking with no portfolio: three beginner badges, zero decision-focused projects, SQL that collapses live.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown, with dated material flagged in place.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
