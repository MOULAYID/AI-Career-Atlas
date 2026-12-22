# AI Research Scientist

> Category: **Building models** · Status: **v1 — solid structured guide, deepening in progress** · Last reviewed: 2026-12-22
> [← Back to the Atlas index](../README.md) · [Foundations](../shared/foundations.md) · [Source bank](../shared/source-bank.md) · [Contribute](../CONTRIBUTING.md)

## Quick decision card

Asks new questions about AI methods, runs experiments, reads and writes papers, and turns uncertain ideas into evidence. Usually research-lab or university based.

| Question | Answer |
|---|---|
| Best for | People who enjoy the core work above and want medium–high demand with medium remote potential. |
| Not for you if | You dislike the day-to-day work below, or need a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | High |
| Maths level | Very high |
| Difficulty | Very hard |
| Realistic time to job-ready | 2–5 years (often PhD route) of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium–High |
| Remote potential | Medium |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Deep Learning Engineer](deep-learning-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Machine Learning Engineer](machine-learning-engineer.md) |

## What this role does day to day

- Turns an ambiguous problem into a scoped piece of work with a measurable definition of success.
- Works with data, models or AI tools — and with the people who will use, buy or be affected by the result.
- Evaluates quality honestly, documents limits, and iterates from real feedback rather than demo applause.
- Core craft for this role: advanced maths, probability, optimisation, pytorch, experimental design.

## Skills map

### Must have
- Advanced maths
- probability
- optimisation
- PyTorch
- experimental design
- paper reading/writing

### Should have
- PyTorch, arXiv, experiment tracking, LaTeX
- Clear written communication: READMEs, short reports, and explaining limits to non-specialists.
- Evaluation thinking: baselines, test sets, and knowing when *not* to use AI.

### Nice to have
- Adjacent-role skills from: [Deep Learning Engineer](deep-learning-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Machine Learning Engineer](machine-learning-engineer.md).
- Public writing, open-source contributions, or community teaching in this niche.

### Keywords from real job posts
`research scientist, machine learning research, publications, PhD`

## Prerequisites

Python, Git, basic statistics and linear algebra — see [Foundations](../shared/foundations.md). Role-specific starting point: be comfortable with advanced maths before the deep stages, or plan to learn it in stage 1.

## Roadmap with checkpoints

### Foundations (weeks 1–6)

- Learn: Python for data work, NumPy/pandas basics, train/validation/test discipline, one classical ML model end to end.
- Role focus: apply it to ai research scientist problems using the skills and tools below.
- ✅ Checkpoint: You can explain overfitting and leakage, and evaluate a model without fooling yourself.

### Core modelling (months 2–4)

- Learn: The main model families for this role, proper metrics, error analysis, experiment tracking.
- Role focus: apply it to ai research scientist problems using the skills and tools below.
- ✅ Checkpoint: You can beat a sensible baseline and show, with slices of the data, where your model fails.

### Depth (months 4–8)

- Learn: Modern architectures and training practice for this specialism; reproduce one strong public result or tutorial properly.
- Role focus: apply it to ai research scientist problems using the skills and tools below.
- ✅ Checkpoint: You can read a model card or paper abstract and decide what to try, what to skip, and why.

### Production & portfolio (months 6–12)

- Learn: Serving, latency/cost measurement, monitoring, a polished public project with a clear README.
- Role focus: apply it to ai research scientist problems using the skills and tools below.
- ✅ Checkpoint: A stranger can run your project, see your metrics, and understand your design choices in 10 minutes.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../shared/source-bank.md#courses) + [YouTube](../shared/source-bank.md#youtube) + official docs, building the three projects below. Cost: your time and possibly small compute/API usage — set spending limits.
- **Fastest path:** One structured course for this role, then project 2 and 3 with an evaluation set, then targeted interview preparation. Skip theory you cannot yet use.
- **Deep path:** Add the [books](../shared/source-bank.md#books) and [research](../shared/source-bank.md#research) sources, reproduce a strong public result, and write up what you learned publicly.

## Learning sources

Curated once in the shared source bank (cost, level, language, time and why each source is included):

- [Courses sources](../shared/source-bank.md#courses)
- [Official Docs sources](../shared/source-bank.md#official-docs)
- [Books sources](../shared/source-bank.md#books)
- [Youtube sources](../shared/source-bank.md#youtube)
- [Research sources](../shared/source-bank.md#research)

Start with one course and one project. A second course is rarely the bottleneck; evaluated practice is.

## Tools & stack

- PyTorch
- arXiv
- experiment tracking
- LaTeX
- GPU clusters

Tool names change faster than concepts. Learn the concept (evaluation, retrieval, deployment, monitoring), then the current tool.

## Projects to build

1. **Beginner — Reproduce a published result.** Proves the core workflow end to end on clean data.
2. **Intermediate — Novel ablation study with clear write-up.** Proves you can handle messy data, evaluation and failure analysis.
3. **Portfolio — Open-source research codebase + paper-style report.** Proves job-level judgement: scoping, metrics, trade-offs and communication.

For every project, publish: problem, data/source, method, baseline, metrics, failure cases, limits, and how to run it. That README is your evidence.

## GitHub repos to study

- Start from the official projects in the [source bank](../shared/source-bank.md#official-docs) for the tools above — read their READMEs, examples and issues before random tutorials.
- Study one well-documented project in this niche end to end: how they structure code, tests, evaluation and releases.
- Contribute a small fix or documentation improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Worth it only when a target employer or cloud platform asks for it (for example a cloud ML certification on the stack you will actually use). Skip generic 'AI certificates' with no assessed project.

## Jobs, CV & interviews

- Search job boards and company pages with: `research scientist, machine learning research, publications, PhD`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus.
- CV: lead with projects and measured results, mirror the posting's keywords honestly, link your GitHub/portfolio, and cut skills you cannot discuss.
- Interviews: Expect: ML fundamentals, metric choice for imbalanced or costly errors, debugging a model that works offline but fails live, and a deep walkthrough of one project — data, baseline, failures, trade-offs.

## Freelance & business angle

Sell a measured outcome, not a model: a pilot with a baseline, a success metric and a fixed scope. Productised audits and fine-tuning/evaluation sprints work better than open-ended research.

## Career progression

Typical growth: junior/associate → independent practitioner → senior/lead → specialist, architect, manager or founder, depending on whether you deepen craft, scope or people leadership. Natural adjacent moves: [Deep Learning Engineer](deep-learning-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Machine Learning Engineer](machine-learning-engineer.md).

## Common mistakes

- Training before defining the metric and a dumb baseline.
- Reporting training accuracy, or leaking test data into training.
- Chasing the newest architecture before mastering evaluation and error analysis.
- A portfolio of notebooks with no README, no metrics and no failure cases.

## Status & contributing

- Status: **v1 — solid structured guide, deepening in progress.** Sources are curated in the [shared source bank](../shared/source-bank.md); role-specific deepening happens through reviewed contributions.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../docs/how-we-curate.md).
- Improve this page: [Contributing](../CONTRIBUTING.md) · [Suggest a resource](../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../.github/ISSUE_TEMPLATE/broken-link.md)
