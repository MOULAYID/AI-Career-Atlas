# AI Career Atlas

**A free, open-source map of AI careers: every major AI role, what it really does, what to learn, where to learn it, and how to prove you can do it.**

`License: CC BY 4.0` · `39 role guides` · `6 categories` · `587 verified sources, none listed twice` · `PRs welcome`

🌐 **Website:** https://moulayid.github.io/AI-Career-Atlas/ — search, filter and compare all 39 roles, and read every guide on the site.

<a href="https://moulayid.github.io/AI-Career-Atlas/"><img src="assets/website-screenshot.png" alt="AI Career Atlas website: search, filter and compare 39 AI careers" width="720"></a>

For students, career changers, developers moving into AI, non-coders who want an AI-adjacent career, freelancers, and founders. Each guide has a decision card, skills map, checkpoint roadmap, free/fastest/deep learning paths, curated sources, projects, interview preparation and a freelance/business angle.

> ⭐ If this atlas helps you choose or learn a role, star the repo so others can find it — and consider contributing one improvement back.

## The map: 6 categories, 39 roles

| Category | Roles | Who it is for |
|---|---|---|
| [Building models](roles/building-models/README.md) | 11 | People who want to train, adapt or deeply specialise models themselves |
| [Data](roles/data/README.md) | 4 | People who turn raw data into answers, pipelines and training signal |
| [Product & engineering](roles/product-engineering/README.md) | 10 | People who turn models into reliable products and platforms |
| [Business & applied](roles/business-applied/README.md) | 5 | People who sell, lead and apply AI inside organisations |
| [Safety & governance](roles/safety-governance/README.md) | 3 | People who keep AI systems safe, legal and trustworthy |
| [Industry specialists](roles/industry-specialists/README.md) | 6 | People who apply AI inside one regulated or technical industry, where domain knowledge is the moat. |

```mermaid
flowchart LR
    A[AI Career Atlas] --> B[Building models · 11]
    A --> C[Data · 4]
    A --> D[Product & engineering · 10]
    A --> E[Business & applied · 5]
    A --> F[Safety & governance · 3]
    A --> G[Industry specialists · 6]
```

**[Compare all 39 roles side by side →](docs/compare-all-roles.md)** (coding, maths, difficulty, time to job-ready, demand, remote, salary label)

## How to use this atlas in 3 steps

1. **Choose a direction** using [Start here](#start-here-choose-your-path) below or the [comparison tables](docs/compare-all-roles.md).
2. **Open that role's guide** and read the quick decision card first. If it still fits, follow its roadmap — tick the checkpoint boxes as you go — and build its projects.
3. **Learn from the shared [source bank](shared/source-bank.md)** — every external source is listed once, tagged by cost, level, language and time, with a reason it was chosen.

## Start here: choose your path

| You are… | Start with | Why |
|---|---|---|
| A student | [Data Analyst](roles/data/data-analyst.md), [Machine Learning Engineer](roles/building-models/machine-learning-engineer.md), [AI Engineer](roles/building-models/ai-engineer.md) | Strong foundations plus visible projects beat chasing every new tool. |
| A developer switching to AI | [AI Engineer](roles/building-models/ai-engineer.md), [LLM Engineer](roles/building-models/llm-engineer.md), [AI Agent Developer](roles/product-engineering/ai-agent-developer.md) | Your software skills transfer directly; add evaluation and retrieval. |
| A non-coder | [Data Annotation / AI Trainer](roles/data/data-annotation-ai-trainer.md), [AI Content & Video Creator](roles/business-applied/ai-content-video-creator.md), [AI Marketing Specialist](roles/business-applied/ai-marketing-specialist.md), [Prompt Engineer](roles/product-engineering/prompt-engineer.md) | Real entry points where domain knowledge and judgement matter most. |
| Freelance / business-minded | [AI Automation Engineer](roles/product-engineering/ai-automation-engineer.md), [AI Consultant](roles/business-applied/ai-consultant.md), [AI Full-Stack Developer](roles/product-engineering/ai-full-stack-developer.md) | Sell measured outcomes to a niche, not generic 'AI services'. |
| Want the fastest job route | [Data Analyst](roles/data/data-analyst.md), [AI Automation Engineer](roles/product-engineering/ai-automation-engineer.md), [Data Annotation / AI Trainer](roles/data/data-annotation-ai-trainer.md) | Shortest realistic time to employable evidence — still months of consistent work, not days. |
| Want the deepest technical route | [AI Research Scientist](roles/building-models/ai-research-scientist.md), [Deep Learning Engineer](roles/building-models/deep-learning-engineer.md), [AI Safety & Alignment Researcher](roles/safety-governance/ai-safety-alignment-researcher.md) | Maths-heavy, long-horizon, high-ceiling paths. |

Not sure? Read the [shared foundations](shared/foundations.md), then compare three roles in the [comparison tables](docs/compare-all-roles.md) by coding, maths and time.

## Contents

- **[Roles by category](roles/building-models/README.md)** — 39 guides in 6 category folders, one file per role, same trusted structure every time.
- **[Compare all roles](docs/compare-all-roles.md)** — the full side-by-side tables.
- **[Shared foundations](shared/foundations.md)** — Python, Git, SQL, maths, ML and LLM basics, listed once and linked everywhere.
- **[Shared source bank](shared/source-bank.md)** — courses, YouTube, books, official docs, data, research, governance, blogs, roadmaps and communities, split by type, each source listed once.
- **[Role template](templates/role-template.md)** — the exact structure every role page follows.
- **[How we curate](docs/how-we-curate.md)** — inclusion criteria, no undisclosed affiliate links, salary/demand evidence rules, review cadence.
- **[Structured data](data/roles.json)** — machine-readable role index for search, filtering and a future website.
- **[Changelog](CHANGELOG.md)** — every pass, dated, with honest counts.

<details>
<summary><strong>How sources are curated and verified</strong> — click to expand</summary>

## How sources are curated and verified

- Official documentation and primary sources first; well-known free courses before paid ones.
- Every source states cost, level, language, approximate time and **why it is here**.
- No affiliate links. No source is listed twice — role pages link to the [source bank](shared/source-bank.md); the one structured exception is roadmap.sh, where each role page links directly to its own dedicated visual roadmap (each roadmap URL appears once) and the bank explains the arrangement.
- Salary and demand are labelled broadly and dated, never invented as precise figures.
- Full rules: [How we curate](docs/how-we-curate.md).

</details>

<details>
<summary><strong>Status & roadmap</strong> — click to expand</summary>

## Status & roadmap

- **v1 (2026-12-22):** 38 structured role guides, shared foundations, source bank, contribution system and structured data.
- **Refinement pass 1 (2026-12-22):** six flagship roles deepened to v2 with role-specific roadmaps, projects, interview preparation and verified sources — [AI Engineer](roles/building-models/ai-engineer.md), [LLM Engineer](roles/building-models/llm-engineer.md), [Machine Learning Engineer](roles/building-models/machine-learning-engineer.md), [Generative AI Engineer](roles/building-models/generative-ai-engineer.md), [AI Agent Developer](roles/product-engineering/ai-agent-developer.md) and [Data Scientist](roles/data/data-scientist.md). Full link audit completed; shared sources promoted into the source bank so nothing is listed twice.
- **Completion pass (2026-12-22): all 38 roles are now v2-deepened** to the same standard — role-specific day-to-day work, proficiency-barred skills, checkpoint roadmaps, projects with acceptance criteria, interview preparation, freelance offers, and roughly 12–14 verified role-specific sources per guide (532 unique external sources repo-wide, none listed twice). Every page carries its status and last-reviewed date; dated sources are flagged rather than hidden.
- **Perfection audit 1 (2026-12-22):** all 532 external URLs re-checked live (482 returned 200; most of the rest are bot-blocked official pages verified alive by search/fetch; 2 truly dead links replaced — Guardrails docs and the BDD100K download portal), 17+ redirected URLs canonicalised, versioned docs moved to current/latest (Ray, Prometheus, Stable Baselines3, LeRobot), Stanford AI Index and UK Judiciary guidance updated to their newest editions, 26 verified sources added to the thinnest roles, and every roadmap strengthened against roadmap.sh (see the [source bank](shared/sources/roadmaps.md#roadmaps)): 8 roles link their exact visual roadmap, 7 link a labelled closest match, 23 honestly state no dedicated map exists yet; 14 roadmaps gained a detail-check subsection. Now 574 unique external URLs, zero duplicates, 1,396 internal links checked clean.
- **Role 39 (2026-12-23):** [Forward Deployed Engineer](roles/product-engineering/forward-deployed-engineer.md) added under Product & engineering (now 10 roles there, 39 total) at the same v2 standard, with 13 new verified sources (587 unique external URLs, zero duplicates) including its exact roadmap.sh map.
- Next: weekly perfection maintenance (link checks, stale/missing content, new sources), translations, and a searchable website generated from [`data/roles.json`](data/roles.json).
- Changes are recorded in the [changelog](CHANGELOG.md).

</details>

<details>
<summary><strong>FAQ</strong> — click to expand</summary>

## FAQ

**Do I need a degree?** For most applied roles, demonstrable projects and evaluation rigour matter more. Research-scientist roles often do expect a PhD or equivalent publication record.

**Do I need maths?** It depends on the role — the comparison tables show maths level per role. Non-coder and business roles need AI literacy, not calculus.

**How long will it take?** Each role page gives a realistic range. Anyone promising a high-paying AI job in a few weeks is selling something.

**Can I reuse this guide?** Yes — see [License](#license). Attribution required.

**How do I suggest a role or resource?** See [Contributing](#contributing).

</details>

## Contributing

Contributions are welcome: fix a link, deepen a role, add a verified source, translate a page, or propose a missing role. Start with [CONTRIBUTING.md](CONTRIBUTING.md), use the [role template](templates/role-template.md), and follow the [code of conduct](CODE_OF_CONDUCT.md). Quality and honesty beat volume — one verified source with a reason is worth more than twenty dumped links.

## License

Content is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE): share and adapt it, including commercially, with attribution to **AI Career Atlas (MOULAYID)** and a link to this repository. External resources remain under their own licences and terms.

---

Maintained as an open guide for learners everywhere. Related: [Repo Radar](https://github.com/MOULAYID/repo-radar) — curated open-source AI/dev tools.
