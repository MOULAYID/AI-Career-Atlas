# AI QA, Evaluation & Red Teamer

> Category: **Safety & governance** · Status: **v1 — solid structured guide, deepening in progress** · Last reviewed: 2026-12-22
> [← Back to the Atlas index](../README.md) · [Foundations](../shared/foundations.md) · [Source bank](../shared/source-bank.md) · [Contribute](../CONTRIBUTING.md)

## Quick decision card

Tries to break AI systems before users or attackers do: test sets, jailbreaks, bias checks, regression suites and clear severity reporting.

| Question | Answer |
|---|---|
| Best for | People who enjoy the core work above and want high demand with high remote potential. |
| Not for you if | You dislike the day-to-day work below, or need a guaranteed job in a few weeks — no honest guide can promise that. |
| Coding level | Medium |
| Maths level | Low–Medium |
| Difficulty | Medium–Hard |
| Realistic time to job-ready | 4–9 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **Mid–High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Prompt Engineer](prompt-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Cybersecurity AI Engineer](cybersecurity-ai-engineer.md) |

## What this role does day to day

- Turns an ambiguous problem into a scoped piece of work with a measurable definition of success.
- Works with data, models or AI tools — and with the people who will use, buy or be affected by the result.
- Evaluates quality honestly, documents limits, and iterates from real feedback rather than demo applause.
- Core craft for this role: systematic testing, prompt attacks, evaluation design, basic scripting, clear reporting.

## Skills map

### Must have
- Systematic testing
- prompt attacks
- evaluation design
- basic scripting
- clear reporting

### Should have
- Evaluation harnesses, LLM APIs, spreadsheets, issue trackers
- Clear written communication: READMEs, short reports, and explaining limits to non-specialists.
- Evaluation thinking: baselines, test sets, and knowing when *not* to use AI.

### Nice to have
- Adjacent-role skills from: [Prompt Engineer](prompt-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Cybersecurity AI Engineer](cybersecurity-ai-engineer.md).
- Public writing, open-source contributions, or community teaching in this niche.

### Keywords from real job posts
`AI red teaming, LLM evaluation, QA, model testing`

## Prerequisites

AI literacy plus careful reasoning; coding depth varies — see [Foundations](../shared/foundations.md). Role-specific starting point: be comfortable with systematic testing before the deep stages, or plan to learn it in stage 1.

## Roadmap with checkpoints

### Foundations (weeks 1–6)

- Learn: How modern AI systems fail: hallucination, bias, prompt injection, data leakage, over-trust.
- Role focus: apply it to ai qa, evaluation & red teamer problems using the skills and tools below.
- ✅ Checkpoint: You can classify failures by severity and who is harmed.

### Core craft (months 2–5)

- Learn: The frameworks and methods of this role applied to a real system, with reproducible evidence.
- Role focus: apply it to ai qa, evaluation & red teamer problems using the skills and tools below.
- ✅ Checkpoint: Your findings can be re-run and checked by someone else.

### Depth (months 5–9)

- Learn: Harder cases, conflicting duties, regulation and standards in depth, stakeholder communication.
- Role focus: apply it to ai qa, evaluation & red teamer problems using the skills and tools below.
- ✅ Checkpoint: You can recommend a proportionate control, not just say 'risky'.

### Portfolio (months 6–12)

- Learn: Public audits, evaluation suites or policy analyses with clear methods and limits.
- Role focus: apply it to ai qa, evaluation & red teamer problems using the skills and tools below.
- ✅ Checkpoint: A reader can see your judgement, not just your checklist.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../shared/source-bank.md#courses) + [YouTube](../shared/source-bank.md#youtube) + official docs, building the three projects below. Cost: your time and possibly small compute/API usage — set spending limits.
- **Fastest path:** One structured course for this role, then project 2 and 3 with an evaluation set, then targeted interview preparation. Skip theory you cannot yet use.
- **Deep path:** Add the [books](../shared/source-bank.md#books) and [research](../shared/source-bank.md#research) sources, reproduce a strong public result, and write up what you learned publicly.

## Learning sources

Curated once in the shared source bank (cost, level, language, time and why each source is included):

- [Governance sources](../shared/source-bank.md#governance)
- [Courses sources](../shared/source-bank.md#courses)
- [Research sources](../shared/source-bank.md#research)
- [Blogs Newsletters sources](../shared/source-bank.md#blogs--newsletters)
- [Communities sources](../shared/source-bank.md#communities)

Start with one course and one project. A second course is rarely the bottleneck; evaluated practice is.

## Tools & stack

- Evaluation harnesses
- LLM APIs
- spreadsheets
- issue trackers

Tool names change faster than concepts. Learn the concept (evaluation, retrieval, deployment, monitoring), then the current tool.

## Projects to build

1. **Beginner — Red-team report with reproducible failures.** Proves the core workflow end to end on clean data.
2. **Intermediate — Golden test set + regression suite.** Proves you can handle messy data, evaluation and failure analysis.
3. **Portfolio — Bias/robustness audit across user groups.** Proves job-level judgement: scoping, metrics, trade-offs and communication.

For every project, publish: problem, data/source, method, baseline, metrics, failure cases, limits, and how to run it. That README is your evidence.

## GitHub repos to study

- Start from the official projects in the [source bank](../shared/source-bank.md#official-docs) for the tools above — read their READMEs, examples and issues before random tutorials.
- Study one well-documented project in this niche end to end: how they structure code, tests, evaluation and releases.
- Contribute a small fix or documentation improvement; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Governance/privacy/security certifications can help where employers screen for them. Demonstrated audits and writing usually carry more weight. Check current exam names before paying — they change.

## Jobs, CV & interviews

- Search job boards and company pages with: `AI red teaming, LLM evaluation, QA, model testing`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus.
- CV: lead with projects and measured results, mirror the posting's keywords honestly, link your GitHub/portfolio, and cut skills you cannot discuss.
- Interviews: Expect: threat/risk modelling a given AI system, prioritising findings, explaining regulation in plain language, and handling disagreement with a product team.

## Freelance & business angle

AI risk audits, red-team sprints, policy drafting and vendor due diligence are sellable to companies adopting AI. Be explicit about scope and that you are not providing legal advice unless qualified.

## Career progression

Typical growth: junior/associate → independent practitioner → senior/lead → specialist, architect, manager or founder, depending on whether you deepen craft, scope or people leadership. Natural adjacent moves: [Prompt Engineer](prompt-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Cybersecurity AI Engineer](cybersecurity-ai-engineer.md).

## Common mistakes

- Checklist theatre: documents nobody uses to make a decision.
- Testing only the happy path.
- Reporting vulnerabilities without reproduction steps or severity.
- Treating a framework as law, or law as optional — know which is which.

## Status & contributing

- Status: **v1 — solid structured guide, deepening in progress.** Sources are curated in the [shared source bank](../shared/source-bank.md); role-specific deepening happens through reviewed contributions.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../docs/how-we-curate.md).
- Improve this page: [Contributing](../CONTRIBUTING.md) · [Suggest a resource](../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../.github/ISSUE_TEMPLATE/broken-link.md)
