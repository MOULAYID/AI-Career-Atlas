# Data Scientist

> Category: **Data** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Data](README.md) › **Data Scientist** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

A data scientist turns data into **decisions**: defining the right metric, designing and analysing experiments, building statistical and machine-learning models, and explaining — with honest uncertainty — what the organisation should do next. The modelling is only part of it; the scarce skill is asking a question that can actually be answered with the available data, and not fooling yourself or the stakeholder with the answer.

| Question | Answer |
|---|---|
| Best for | People who like statistics, business/product questions and storytelling with evidence: "did this change work?", "which users will churn, and what should we do about it?", "what will demand look like next quarter?" |
| Not for you if | You mainly want to ship production software (see [Machine Learning Engineer](../building-models/machine-learning-engineer.md)), build data pipelines all day (see [Data Engineer](data-engineer.md)), or avoid stakeholders — DS findings die without communication. For dashboards and reporting with lighter statistics, see [Data Analyst](data-analyst.md). |
| Coding level | Medium–High — Python (pandas, modelling), strong SQL, notebooks that other people can re-run |
| Maths level | Medium–High — probability, statistical inference, regression, experiment design; causal reasoning increasingly expected |
| Difficulty | Hard |
| Realistic time to job-ready | 6–12 months of consistent, project-based study if you already code or have a quantitative background; longer from zero |
| Demand | High (qualitative label, reviewed 2026-12-22) |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Data Analyst](data-analyst.md), [Machine Learning Engineer](../building-models/machine-learning-engineer.md), [Data Engineer](data-engineer.md), [AI Product Manager](../product-engineering/ai-product-manager.md) |

**Data scientist vs neighbouring roles, in one line each:** a data analyst mainly reports what happened; a data scientist explains why, predicts what happens next, and tests interventions; a machine learning engineer owns models in production; a data engineer builds the pipelines and warehouses everyone else relies on. Job titles blur — always read the actual responsibilities in a posting.

## What this role does day to day

- **Framing questions with stakeholders.** Turn "why are sales down?" or "should we launch this?" into an answerable analysis: population, time window, primary metric, guardrail metrics, decision that will change based on the result. Artifact: a short analysis plan agreed *before* looking at outcomes.
- **Finding and trusting data.** Locate the right tables, understand how each field is generated (logging bugs and definition changes are common), check completeness, duplicates, join fan-out, timezone and currency traps, and reconcile totals against a known source. Artifact: data-quality notes in the analysis, not silent cleaning.
- **Exploratory analysis.** Distributions, missingness, outliers, segment breakdowns — always with denominators. Most "surprising findings" are data bugs or Simpson's paradox; checking is the job.
- **Metric design.** Define metrics that resist gaming (Goodhart's law), choose an overall evaluation criterion for experiments, and maintain metric definitions so two teams do not report two different "active users".
- **Experimentation.** Design A/B tests: hypothesis, randomisation unit, power/sample-size calculation, duration (watch weekly seasonality), pre-registered primary metric and analysis. Analyse with confidence intervals, check sample-ratio mismatch and segment effects, and write a launch/no-launch recommendation that states uncertainty.
- **Modelling.** Regression, classification, forecasting, segmentation, uplift/causal models where appropriate. Validate honestly (time-based splits, backtesting), compare against simple baselines, and quantify error in units stakeholders understand ("typical forecast error is about X units", not just a score).
- **Causal questions without experiments.** When randomisation is impossible: difference-in-differences, matching, regression discontinuity, instrumental variables — or saying plainly that the data cannot answer the question.
- **Communication.** A chart or memo a non-technical decision-maker can act on: headline finding first, evidence second, caveats and next steps explicit. Presenting to product, marketing, finance or leadership is a core duty, not an afterthought.
- **Partnering on production.** Hand models to MLE/data engineering with validation results and monitoring needs, or maintain lightweight scoring yourself; define how success will be measured after launch.

Typical stakeholders: product managers, marketing/growth, finance, operations, engineering, and executives who want a number they can trust.

## Skills map

### Must have

- **SQL, properly** — joins without fan-out, aggregations, window functions, CTEs, deduplication, cohort logic. *Good looks like:* you can define a retention cohort in SQL and defend every filter; your totals reconcile with the dashboard.
- **Python for analysis** — pandas, visualisation (Matplotlib/Seaborn-style), notebooks organised so someone else can re-run them top to bottom. *Good:* cleaning steps are code with reasons, not manual spreadsheet edits.
- **Statistics** — distributions, sampling, confidence intervals, hypothesis tests, p-values and their limits, power, multiple-comparison traps, regression assumptions and diagnostics. *Good:* you report effect sizes with intervals, not just "significant / not significant".
- **Experimentation** — A/B test design and analysis, randomisation units, sample-ratio mismatch, novelty/primacy effects, guardrails. *Good:* you size a test before running it and refuse to peek-and-stop.
- **Modelling fundamentals** — regression, tree models, regularisation, validation that respects time and groups, calibration, feature leakage. *Good:* your forecast/churn model beats a naive baseline on a future holdout, with error stated in business units.
- **Communication** — chart choice, annotation, narrative structure, saying "we don't know yet" clearly. *Good:* a stakeholder can repeat your recommendation and its main caveat after one reading.

### Should have

- **Causal inference** — confounding, DAGs, matching, difference-in-differences, and knowing when observational data cannot support a causal claim.
- **Forecasting** — trend/seasonality, backtesting, prediction intervals, forecast value vs a naive baseline.
- **Product/business sense** — funnels, retention cohorts, unit economics, how the company makes money; this is what separates senior DS work from technique demos.
- **Reproducibility** — Git, pinned environments, seeded runs, documented data snapshots; scheduled analyses that fail loudly.
- **Enough engineering to partner** — APIs, basic pipelines, what productionising a model requires (see [Machine Learning Engineer](../building-models/machine-learning-engineer.md)).

### Nice to have

- Bayesian methods, uplift modelling, survival analysis, geospatial or text analytics, LLM-assisted analysis with verification.
- Domain depth (health, finance, marketplaces, SaaS metrics) and public writing about analyses.

### Keywords from real job posts

`data scientist, experimentation, A/B testing, causal inference, SQL, Python, pandas, statistical analysis, forecasting, churn, retention, cohort analysis, metric design, stakeholder communication`

## Prerequisites

Python, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md). Role-specific starting point: comfort with percentages, averages vs medians, and reading a chart critically. If statistics is new to you, phase 1 below is mostly statistics and SQL — that is normal; DS interviews test both heavily.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** [roadmap.sh — AI and Data Scientist](https://roadmap.sh/ai-data-scientist) is the interactive topic map for this exact role — click topics to expand them and track progress there, then use the phases and checkpoints below for sequencing, build tasks and proof you are ready. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume roughly 8–12 focused hours a week. The order matters: SQL and statistics first, fancy modelling later.

### Phase 1 — Foundations: SQL, Python, statistics (weeks 1–8)

- Learn: SQL from basics to joins, window functions and cohort queries (ThoughtSpot tutorial below); pandas data wrangling; descriptive statistics, probability, sampling distributions, confidence intervals, hypothesis testing and its failure modes. StatQuest in the [source bank](../../shared/sources/youtube.md#youtube) is the friendly on-ramp; *Practical Statistics for Data Scientists* (below) is the reference.
- Build: small analyses of public datasets, each ending in a one-page written finding.
- [ ] ✅ Checkpoint — you should now be able to: answer a business question with SQL + pandas, show the denominator behind every rate, and explain a confidence interval and a p-value without overstating either.

### Phase 2 — Modelling and communication (months 2–5)

- Learn: regression in depth (assumptions, diagnostics, interpretation), classification with honest validation, tree ensembles, feature engineering without leakage, visualisation and narrative (Storytelling with Data, below). *An Introduction to Statistical Learning* (below, free PDF — Python edition) is the backbone text.
- Build: project 1 (A/B test analysis) and the modelling half of project 2.
- [ ] ✅ Checkpoint — you should now be able to: fit and critique a regression, explain a model's errors by segment, and present a finding so a non-technical stakeholder can act on it.

### Phase 3 — Experimentation, forecasting, causality (months 4–8)

- Learn: A/B testing end to end (power, randomisation, guardrails, trustworthy analysis — *Trustworthy Online Controlled Experiments*, below), forecasting with backtesting (*Forecasting: Principles and Practice*, below), and causal inference for non-experimental questions (the Mixtape/Remix online book and DoWhy, below).
- Build: project 2 (forecasting with backtesting).
- [ ] ✅ Checkpoint — you should now be able to: design an experiment that could actually detect the effect the business cares about, state what would make you distrust its result, and explain why a correlation in observational data is not yet a recommendation.

### Phase 4 — Portfolio & job readiness (months 6–12)

- Learn: case-study structure for interviews, metric design for a product you choose, SQL/statistics interview practice (DataLemur, below), and enough production awareness to hand a model over cleanly.
- Build: project 3 (end-to-end study with recommendations), plus one public write-up.
- [ ] ✅ Checkpoint — you should now be able to: take an unfamiliar dataset and an unfamiliar business question, produce a defensible analysis with caveats in a few days, and defend your choices under questioning.


### Detail check (added after comparing with the roadmap.sh topic map)

- Add a maths diagnostic early: the linear algebra and probability needed to read model documentation without bluffing, refreshed only where the diagnostic shows gaps.
- Treat EDA as a craft with a checklist: missingness, duplicates, leakage candidates, distribution shift — and always ask what would make this analysis wrong.
- Deployment literacy checkpoint: package one model behind an API or scheduled job with monitoring and a rollback note, even if deep MLOps belongs to another role.

## Three ways to learn this role

- **Free-only path:** ThoughtSpot SQL tutorial, DataTalks.Club courses/community, free PDFs of *An Introduction to Statistical Learning* and *Forecasting: Principles and Practice*, the causal-inference online book, and the [shared source bank](../../shared/source-bank.md) ([courses](../../shared/sources/courses.md#courses), [YouTube](../../shared/sources/youtube.md#youtube), [books](../../shared/sources/books.md#books), [communities](../../shared/sources/communities.md#communities)) — building the three projects below.
- **Fastest path:** SQL + statistics + one modelling course, project 1 and 3, then interview practice (SQL, statistics, case studies). Do not skip experimentation — it is the most-tested DS-specific skill after SQL.
- **Deep path:** Add *Trustworthy Online Controlled Experiments*, a causal-inference text, Bayesian or survival-analysis depth, and reproduce a published analysis including its data-cleaning decisions.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations (Kaggle Learn, DeepLearning.AI, Hugging Face Learn, StatQuest, 3Blue1Brown, Géron's *Hands-On Machine Learning*, scikit-learn docs and others) are curated once in the [shared source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [YouTube](../../shared/sources/youtube.md#youtube), [books](../../shared/sources/books.md#books), [official docs](../../shared/sources/docs.md#official-docs) and [communities](../../shared/sources/communities.md#communities) there rather than re-listing them here. The sources below are the **role-specific** additions for data science.

### Courses, tutorials & community

- [ThoughtSpot SQL Tutorial](https://www.thoughtspot.com/sql-tutorial) — free · beginner–intermediate · English · self-paced, weeks part-time · SQL for analysis from basics to joins, window functions and analytics patterns (the long-running tutorial formerly hosted by Mode). The fastest route to interview-grade SQL. Roadmap phase 1.
- [DataTalks.Club](https://datatalks.club/) — free · beginner–intermediate · English · multi-week cohort courses ("zoomcamps") or self-paced · free project-based courses (including data-focused tracks) plus a large Slack community for questions, study groups and portfolio feedback. Check the site for current cohort dates; materials stay available self-paced. Roadmap phase 1–3.
- [Alex The Analyst (YouTube)](https://www.youtube.com/@AlexTheAnalyst) — free videos (paid extras elsewhere) · beginner · English · playlist-length · SQL, Python, Excel/BI and portfolio-project walkthroughs from an analyst's perspective; best for phase 1 foundations and seeing how a portfolio is presented, not for advanced statistics. Roadmap phase 1.

### Books

- [An Introduction to Statistical Learning (ISL/ISLP)](https://www.statlearning.com/) — free PDF (paid print) · intermediate · English · one university term · the standard gentle-but-rigorous text: regression, classification, resampling, tree methods, unsupervised learning, with labs. Use the Python edition (ISLP) for this roadmap. Roadmap phase 2.
- [Practical Statistics for Data Scientists, 2nd edition (O'Reilly)](https://www.oreilly.com/library/view/practical-statistics-for/9781492072935/preface01.html) — paid · intermediate · English · reference, weeks part-time · statistics as actually used in DS work: sampling, distributions, experiments, regression, classification, with R/Python examples. Check for a newer edition before buying. Roadmap phase 1–2.
- [Trustworthy Online Controlled Experiments — Kohavi, Tang & Xu (Cambridge)](https://www.cambridge.org/core/books/abs/trustworthy-online-controlled-experiments/trustworthy-online-controlled-experiments/BFFD7CC0B7325B5DCEEFFB1DD9401F7E) — paid · intermediate–advanced · English · a book, several weeks part-time · the A/B-testing reference from large-scale experimentation practitioners: overall evaluation criteria, guardrails, trustworthiness checks, Twyman's law, Simpson's paradox. Roadmap phase 3.
- [Causal Inference: The Mixtape / The Remix — Scott Cunningham (online book)](https://mixtape.scunning.com/01-introduction) — free online (paid print) · advanced · English · one university term · potential outcomes, matching, difference-in-differences, instrumental variables, regression discontinuity, with code. Note the online edition is the second edition ("The Remix") and still being revised — check the site for its current status. Roadmap phase 3–4.
- [Forecasting: Principles and Practice, 3rd edition — Hyndman & Athanasopoulos](https://otexts.com/fpp3/) — free online (paid print) · intermediate · English · one university term · time-series decomposition, exponential smoothing, ARIMA, dynamic regression, and honest forecast evaluation. Examples are in R; the concepts transfer and Python users translate the code. Roadmap phase 3.
- [Storytelling with Data — books](https://www.storytellingwithdata.com/books) — paid · beginner–intermediate · English · a book, days to weeks · chart choice, decluttering, annotation and narrative structure; start with the original *storytelling with data*. Communication is a must-have DS skill, and this is the standard text. Roadmap phase 2–4.

### Official docs & tools

- [statsmodels documentation](https://www.statsmodels.org/stable/index.html) — free/open source · intermediate · English · reference + examples · regression, GLMs, hypothesis tests, diagnostics and time-series models in Python with the statistical detail (standard errors, p-values, intervals) that ML libraries omit. Roadmap phase 2–3.
- [DoWhy documentation](https://www.pywhy.org/dowhy/v0.8/index.html) — free/open source · advanced · English · days to weeks · causal inference as a workflow — model, identify, estimate, refute — with sensitivity/refutation tests that force you to state assumptions. (Link is to the versioned docs found at review time; check the site for the latest version.) Roadmap phase 4.

### Interview practice

- [DataLemur — interview questions](https://datalemur.com/questions) — freemium (some questions paid) · intermediate · English · practice over weeks · SQL, statistics, Python and ML questions in the style of real DS interviews, with solutions. Use after phase 2, timed, and write explanations aloud. Roadmap phase 4 / job search.

### Newsletter

- [Data Elixir](https://dataelixir.com) — free · all levels · English · weekly email · a long-running curated digest of data-science/AI articles, tools and jobs; good for staying current without doom-scrolling. Roadmap: ongoing, from phase 2.

### GitHub repos to study

- [Python Data Science Handbook — Jake VanderPlas](https://github.com/jakevdp/PythonDataScienceHandbook) — free online book + notebooks (paid print) · beginner–intermediate · English · reference · NumPy, pandas, Matplotlib and scikit-learn in depth, as runnable notebooks. The online edition may lag the newest library versions — verify APIs against current docs. Roadmap phase 1–2.

</details>

## Tools & stack

- **Core:** SQL, Python with pandas/NumPy, Matplotlib/Seaborn-style visualisation, scikit-learn, statsmodels for inference-grade regression.
- **Experimentation & causality:** your company's experiment platform where one exists; DoWhy-style causal workflows and careful design docs where it does not.
- **Notebooks & reproducibility:** Jupyter with disciplined structure, Git, pinned environments; scheduled reports that fail loudly when data breaks.
- **BI/communication:** one dashboard tool (Tableau/Looker/Power BI-style) at reading level, plus slides/memos — the deliverable is usually a decision, not a dashboard.

Tool names change faster than concepts. Learn the concept (inference, experimentation, validation, communication), then the current tool.

## Projects to build

For every project publish: the question and decision it supports, data source and licence, definitions, data-quality checks, methods with assumptions, results with uncertainty, limitations, and what you would do next. A finding without caveats reads as naïve; caveats with a clear recommendation read as senior.

### 1. Beginner — A/B test analysis with power calculation

Use a public experiment dataset (or simulate one with known ground truth) and analyse it as if for a launch decision.

- **Acceptance criteria:** primary and guardrail metrics defined before analysis; sample-size/power calculation showing what effect size the test could detect; randomisation sanity checks (sample-ratio mismatch, covariate balance); result reported as effect size with confidence interval, not only a p-value; segment analysis with multiple-comparison caution; a written launch/no-launch recommendation.
- **What it proves to an employer:** you can run the single most common DS decision process without the classic errors (peeking, underpowered tests, metric shopping).

### 2. Intermediate — Forecasting model with backtesting

Forecast demand, sales, traffic or similar with a seasonal pattern, comparing naive/seasonal-naive baselines against a statistical model (and optionally a tree model with calendar features).

- **Acceptance criteria:** rolling-origin backtest over multiple horizons, never training on the future; error in business units plus a relative measure; prediction intervals with checked coverage; error breakdown by horizon and segment; a short note on when the forecast should not be trusted (promotions, regime changes, data delays).
- **What it proves:** time-series judgement — validation discipline, baseline honesty and uncertainty quantification.

### 3. Portfolio — Churn/retention study with recommendations

End-to-end study: define churn/retention precisely, build cohorts, find drivers (with causal caution), model risk if useful, and estimate the value of plausible interventions.

- **Acceptance criteria:** metric and cohort definitions a stakeholder could re-use; data-quality and leakage checks documented; driver analysis separates correlation from plausible causation and says what experiment would settle it; any model is validated on a future period and evaluated by the decision it drives (e.g. precision at the number of users the team can actually contact); recommendations are prioritised with expected impact ranges and costs, not a feature-importance chart alone.
- **What it proves:** job-level DS — framing, analysis, modelling and communication in one defensible package.

## GitHub repos to study

- **Python Data Science Handbook** — how a complete, runnable analysis textbook is structured (tagged in Learning sources above).
- The example galleries and source linked from the **statsmodels** and **DoWhy** documentation — read how statistical methods are implemented and tested.
- Start from the official projects in the [source bank](../../shared/sources/docs.md#official-docs) for your core libraries — read their READMEs, examples and issues before random tutorials.
- Publish your three projects as repos with the structure described above; that portfolio is the repo employers will actually study.

## Certifications: worth it or skip?

Usually skip generic data-science certificates — hiring managers probe SQL, statistics and case reasoning live, and badges do not evidence them. Worth it only when a target employer or platform specifically asks (for example a cloud data certification on the stack you will use), and only after the projects above exist.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- **Finding roles:** search with the keywords above; read 20 real postings and tally repeated requirements — product DS (experimentation/metrics), modelling DS and analytics-engineering-leaning roles are different jobs under one title. Apply to the flavour your projects evidence.
- **CV/LinkedIn keywords:** `A/B testing, experimentation, causal inference, SQL, Python, pandas, statistical modelling, forecasting, cohort analysis, retention, metric design, stakeholder communication` — only where true. Lead bullets with decisions and measured impact ("designed experiment that…", "forecast used for… reduced error vs baseline by…"), and link project write-ups.
- **Interview topics and example question types:**
  - *SQL, live:* "Write a query for weekly retention by signup cohort", deduplication, window functions, join fan-out traps. Practise explaining your query as you write it.
  - *Statistics:* "Explain a p-value / confidence interval to a product manager"; power and sample size; "your test is significant at day 3 — do you stop?"; multiple comparisons; regression interpretation and assumptions; Simpson's paradox.
  - *Experimentation:* "Design an A/B test for this feature" — hypothesis, randomisation unit, primary/guardrail metrics, duration, risks (network effects, novelty), and how you would decide to launch.
  - *Case studies / product sense:* "Engagement dropped 5% — what do you do?" (verify data first, segment, check releases/external factors); "define success metrics for this product"; "this chart looks misleading — why?"
  - *Modelling:* validation design, leakage, class imbalance, when a simple model beats a complex one, explaining a model to a non-technical stakeholder.
  - *Data trustworthiness:* "How do you know this data is correct?" — reconciliation, definition checks, freshness, known logging issues. Weak answers here sink otherwise strong candidates.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell decisions and clarity, not notebooks. Productised offers that fit this role:

- **Experimentation audit:** review a client's A/B-testing process — power, randomisation, metric definitions, peeking — with a prioritised fix list.
- **Metric & dashboard sanity check:** reconcile conflicting numbers, define canonical metrics, and document them so teams stop arguing about whose figure is right.
- **Forecasting sprint:** a backtested forecast with intervals and a maintenance note, for inventory, staffing or cash-flow planning.
- **Churn/retention diagnostic:** cohort analysis, driver hypotheses, and an experiment plan to test interventions — priced as a fixed-scope diagnostic.

Agree the decision, data access and success criteria up front; deliver a memo a non-technical owner can act on, with methods in an appendix. Avoid open-ended "find insights in our data" retainers with no decision attached.

</details>

## Career progression

Typical growth: junior/associate data scientist → independent DS owning a product area or model family → senior/staff DS (metric strategy, experimentation culture, mentoring) → DS manager, head of data, or specialist (experimentation lead, causal-inference specialist, forecasting lead). Natural adjacent moves: [Machine Learning Engineer](../building-models/machine-learning-engineer.md) if you want production systems, [Data Engineer](data-engineer.md) / analytics engineering if you love pipelines, [AI Product Manager](../product-engineering/ai-product-manager.md) if you want to own the roadmap, and [Data Analyst](data-analyst.md) leadership if reporting and BI strategy appeal.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Charts without a question, a denominator or a caveat — a rate with no base, a truncated axis, a cherry-picked window.
- Silent data cleaning: dropping rows, imputing or deduplicating without recording why, so nobody can audit the result.
- Correlation presented as causation, and recommendations built on confounded observational data with no experiment plan.
- No data-quality checks: trusting a table whose definition changed, joining with fan-out, mixing timezones or currencies.
- Peeking at A/B tests and stopping when significant; running underpowered tests and calling "no effect" what is really "no information".
- Metric shopping — testing twenty metrics and reporting the one that moved.
- Modelling before baselines: a complex model that never had to beat last-week's value or a simple regression.
- Notebooks nobody can re-run, and findings with no written recommendation — analysis that changes no decision.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources are curated in the [shared source bank](../../shared/source-bank.md); role-specific sources above were verified against their official pages on 2026-12-22.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
