# Prompt Engineer

> Category: **Product & engineering** · Status: **v1 — solid structured guide, deepening in progress** · Last reviewed: 2026-12-22
> [← Back to the Atlas index](../README.md) · [Foundations](../shared/foundations.md) · [Source bank](../shared/source-bank.md) · [Contribute](../CONTRIBUTING.md)

## Quick decision card

Designs, tests and maintains prompts and prompt systems so AI outputs are reliable, safe and useful — increasingly as part of a wider AI role rather than alone.

| Question | Answer |
|---|---|
| Best for | People who enjoy the core work above and want medium–high demand with very high remote potential. |
| Not for you if | You dislike the day-to-day work below, or need a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | Low–Medium |
| Maths level | Low |
| Difficulty | Medium |
| Realistic time to job-ready | 2–4 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium–High |
| Remote potential | Very high |
| Salary | **Mid relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Engineer](ai-engineer.md), [AI Content & Video Creator](ai-content-video-creator.md), [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md) |

## What this role does day to day

- Turns an ambiguous problem into a scoped piece of work with a measurable definition of success.
- Works with data, models or AI tools — and with the people who will use, buy or be affected by the result.
- Evaluates quality honestly, documents limits, and iterates from real feedback rather than demo applause.
- Core craft for this role: clear writing, systematic testing, llm behaviour, evaluation sets, basic scripting.

## Skills map

### Must have
- Clear writing
- systematic testing
- LLM behaviour
- evaluation sets
- basic scripting

### Should have
- LLM playgrounds/APIs, evaluation spreadsheets, version control for prompts
- Clear written communication: READMEs, short reports, and explaining limits to non-specialists.
- Evaluation thinking: baselines, test sets, and knowing when *not* to use AI.

### Nice to have
- Adjacent-role skills from: [AI Engineer](ai-engineer.md), [AI Content & Video Creator](ai-content-video-creator.md), [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md).
- Public writing, open-source contributions, or community teaching in this niche.

### Keywords from real job posts
`prompt engineering, prompt design, LLM evaluation`

## Prerequisites

Comfort with APIs and Git; coding depth varies by role — see [Foundations](../shared/foundations.md). Role-specific starting point: be comfortable with clear writing before the deep stages, or plan to learn it in stage 1.

## Roadmap with checkpoints

### Foundations (weeks 1–4)

- Learn: How LLMs and APIs actually behave: tokens, context, temperature, structured output, failure modes.
- Role focus: apply it to prompt engineer problems using the skills and tools below.
- ✅ Checkpoint: You can build a small AI feature and list how it can fail.

### Core build (months 2–4)

- Learn: The main patterns of this role (retrieval, tools, evaluation, deployment) in one real project.
- Role focus: apply it to prompt engineer problems using the skills and tools below.
- ✅ Checkpoint: Your project has an evaluation set, not just a demo that worked once.

### Reliability (months 4–7)

- Learn: Guardrails, tracing, cost/latency budgets, human approval for risky actions, regression tests.
- Role focus: apply it to prompt engineer problems using the skills and tools below.
- ✅ Checkpoint: You can show quality, cost and latency numbers and what you traded off.

### Portfolio (months 5–9)

- Learn: Ship something public, gather feedback, iterate, document architecture and failures.
- Role focus: apply it to prompt engineer problems using the skills and tools below.
- ✅ Checkpoint: A stranger can use it, and you can explain every major design choice.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../shared/source-bank.md#courses) + [YouTube](../shared/source-bank.md#youtube) + official docs, building the three projects below. Cost: your time and possibly small compute/API usage — set spending limits.
- **Fastest path:** One structured course for this role, then project 2 and 3 with an evaluation set, then targeted interview preparation. Skip theory you cannot yet use.
- **Deep path:** Add the [books](../shared/source-bank.md#books) and [research](../shared/source-bank.md#research) sources, reproduce a strong public result, and write up what you learned publicly.

## Learning sources

Curated once in the shared source bank (cost, level, language, time and why each source is included):

- [Courses sources](../shared/source-bank.md#courses)
- [Official Docs sources](../shared/source-bank.md#official-docs)
- [Youtube sources](../shared/source-bank.md#youtube)
- [Blogs Newsletters sources](../shared/source-bank.md#blogs--newsletters)
- [Communities sources](../shared/source-bank.md#communities)

Start with one course and one project. A second course is rarely the bottleneck; evaluated practice is.

## Tools & stack

- LLM playgrounds/APIs
- evaluation spreadsheets
- version control for prompts

Tool names change faster than concepts. Learn the concept (evaluation, retrieval, deployment, monitoring), then the current tool.

## Projects to build

1. **Beginner — Prompt library with test cases.** Proves the core workflow end to end on clean data.
2. **Intermediate — Extraction prompt with accuracy measurement.** Proves you can handle messy data, evaluation and failure analysis.
3. **Portfolio — Prompt regression suite for a product feature.** Proves job-level judgement: scoping, metrics, trade-offs and communication.

For every project, publish: problem, data/source, method, baseline, metrics, failure cases, limits, and how to run it. That README is your evidence.

## GitHub repos to study

- Start from the official projects in the [source bank](../shared/source-bank.md#official-docs) for the tools above — read their READMEs, examples and issues before random tutorials.
- Study one well-documented project in this niche end to end: how they structure code, tests, evaluation and releases.
- Contribute a small fix or documentation improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Cloud AI certifications help for architect/platform roles on that cloud. For builder roles, shipped products and evaluation rigour usually outweigh certificates.

## Jobs, CV & interviews

- Search job boards and company pages with: `prompt engineering, prompt design, LLM evaluation`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus.
- CV: lead with projects and measured results, mirror the posting's keywords honestly, link your GitHub/portfolio, and cut skills you cannot discuss.
- Interviews: Expect: system design for an AI feature, how you evaluate quality, handling hallucinations and prompt injection, cost/latency trade-offs, and a project walkthrough with failures.

## Freelance & business angle

Fixed-scope pilots work well: one workflow, one integration, measured time saved, human review where risk exists. Maintenance and evaluation retainers follow naturally.

## Career progression

Typical growth: junior/associate → independent practitioner → senior/lead → specialist, architect, manager or founder, depending on whether you deepen craft, scope or people leadership. Natural adjacent moves: [AI Engineer](ai-engineer.md), [AI Content & Video Creator](ai-content-video-creator.md), [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md).

## Common mistakes

- Demo-first development with no evaluation set.
- Ignoring cost, latency and rate limits until production.
- Giving an agent tools and permissions it does not need.
- No logging, so failures are invisible and undebuggable.

## Status & contributing

- Status: **v1 — solid structured guide, deepening in progress.** Sources are curated in the [shared source bank](../shared/source-bank.md); role-specific deepening happens through reviewed contributions.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../docs/how-we-curate.md).
- Improve this page: [Contributing](../CONTRIBUTING.md) · [Suggest a resource](../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../.github/ISSUE_TEMPLATE/broken-link.md)
