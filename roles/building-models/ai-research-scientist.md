# AI Research Scientist

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **AI Research Scientist** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Asks new questions about AI methods, runs experiments that could prove the idea wrong, reads and writes papers, and turns uncertain ideas into evidence other people can build on. Usually based in a research lab, university, or an industry team with a publication culture.

| Question | Answer |
|---|---|
| Best for | People who love open-ended questions, deep maths, reading papers critically, and months of uncertainty where a negative result is still progress. |
| Not for you if | You mainly want to ship products on a deadline, dislike writing/reviewing, or need a guaranteed job in a few weeks — this is the longest route in the atlas. See [Deep Learning Engineer](deep-learning-engineer.md) / [Machine Learning Engineer](machine-learning-engineer.md) instead. |
| Coding level | High — research code that others can run: training, evaluation, ablations, reproducible releases. |
| Maths level | Very high — probability, linear algebra, optimisation and statistics at proof-reading level; theory depth depends on subfield. |
| Difficulty | Very hard |
| Realistic time to job-ready | 2–5 years (often PhD route) of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium–High |
| Remote potential | Medium |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Deep Learning Engineer](deep-learning-engineer.md), [AI Safety & Alignment Researcher](../safety-governance/ai-safety-alignment-researcher.md), [Machine Learning Engineer](machine-learning-engineer.md), [LLM Engineer](llm-engineer.md) |

**Research Scientist vs neighbours, in one line each:** the [Deep Learning Engineer](deep-learning-engineer.md) makes a method work on a real dataset and deadline; the Research Scientist establishes whether the method works at all, why, and where it breaks — and publishes that evidence. The [AI Safety & Alignment Researcher](../safety-governance/ai-safety-alignment-researcher.md) is a research scientist whose questions are about safety/alignment specifically. A PhD is the common credential for this role, but the real gate is a track record of original, well-evaluated work — however you produced it.

## What this role does day to day

- **Reading and mapping literature:** track arXiv/conference papers in a subfield, maintain notes on claims vs evidence, spot gaps, contradictions and unfair baselines. Artifact: literature map with the three closest prior works to any idea you pursue.
- **Forming a falsifiable hypothesis:** state what should improve, for whom, measured how, and what result would kill the idea — before running anything expensive. Artifact: one-page research proposal with baselines and ablations planned.
- **Designing experiments:** choose datasets/benchmarks (and their known flaws), controls, seeds, compute-matched baselines, and statistical treatment. Artifact: experiment plan a sceptical colleague could execute.
- **Building research code:** implement the method and the strongest baselines cleanly enough to release; instrument training/evaluation so every figure can be regenerated. Artifact: repo with configs, seeds and a reproduction script.
- **Running and debugging experiments:** long training runs, failed hypotheses, silent bugs that fake improvements (leakage, test-set peeking, unequal tuning). Artifact: tracked run log where negative results are kept, not deleted.
- **Analysis:** ablations, error/slice analysis, scaling behaviour, limitations; deciding whether an effect is real, an artifact, or a benchmark quirk.
- **Writing:** papers, technical reports, blog posts and talks that state contributions, evidence and limits precisely; responding to reviewers with new experiments, not adjectives. Artifact: submission-ready manuscript + rebuttal.
- **Reviewing and community work:** peer review, workshops, mentoring junior researchers, collaborating with engineers to test whether a result survives production constraints.
- **Stakeholder translation (industry labs):** explain to product/leadership what is proven, what is promising and what is hype, with timelines that respect uncertainty.

Typical collaborators: other scientists, research engineers (scale/infrastructure), PhD students/postdocs, domain scientists, and product/engineering teams who may adopt the result.

## Skills map

### Must have — and what "good" looks like

- **Maths and statistics:** probability, linear algebra, optimisation, statistical inference (variance, significance, multiple comparisons, power). "Good" = you can read a theory section critically, derive the key step, and say when an empirical claim needs more seeds.
- **Deep learning / ML depth in a subfield:** architectures, training dynamics, evaluation methodology for your area (language, vision, RL, theory, safety, etc.). "Good" = you know the strongest baselines and their failure modes first-hand, not from abstracts.
- **Research coding:** PyTorch (or JAX), experiment tracking, reproducible configs, clean ablations, released code/data where licences allow. "Good" = a stranger reproduces your headline figure from your repo.
- **Literature skill:** fast triage (abstract → figures → limitations → method), citation-graph exploration, keeping a searchable note system. "Good" = you can place a new paper in the field within an hour and name what it did not show.
- **Experimental design:** controls, compute-matched comparisons, benchmark contamination awareness, pre-registered analysis where feasible.
- **Scientific writing:** precise claims, honest limitations, figures that argue, rebuttals that answer the reviewer's actual concern.
- **Research taste:** choosing problems that are important, tractable and not already solved; killing weak directions early.

### Should have

- Distributed/large-scale training literacy, GPU economics, and scaling-law intuition for your subfield.
- Benchmark/evaluation design: building datasets or evals others trust, with contamination and gaming defences.
- Mentoring, reviewing and collaboration skills; presenting to both specialists and leadership.
- Ethics/safety literacy for your area: dual use, data consent/licences, subgroup harms, responsible release decisions (see [governance sources](../../shared/sources/governance.md#governance)).
- Clear written communication beyond papers: reports, posts, and explaining limits to non-specialists.

### Nice to have

- Adjacent-role skills from: [Deep Learning Engineer](deep-learning-engineer.md), [AI Safety & Alignment Researcher](../safety-governance/ai-safety-alignment-researcher.md), [MLOps Engineer](../product-engineering/mlops-engineer.md).
- Open-source research tooling, workshop organisation, public explainers (Distill-style) in your niche.

### Keywords from real job posts

`research scientist, machine learning research, publications, PhD, NeurIPS / ICML / ICLR (venue names vary by subfield), deep learning, evaluation, ablations, reproducibility`

## Prerequisites

- Strong Python, Git, statistics and linear algebra — see [Foundations](../../shared/foundations.md); this role needs its maths block at depth, not skimmed.
- A solid ML/DL base first: you should already be able to train and evaluate models reliably (the [Deep Learning Engineer](deep-learning-engineer.md) roadmap Phases 1–3 are a sensible floor).
- Undergraduate-level probability, calculus and linear algebra, plus willingness to fill gaps (information theory, optimisation, Bayesian methods) as your subfield demands.
- Honest self-assessment on the credential question: many scientist roles expect a PhD or equivalent publication record; research-engineer and applied-scientist roles are the common alternative entry.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI and Data Scientist roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~10–15 focused hours/week. This is a multi-year route; phases overlap and repeat per research project.

### Phase 1 — Foundations at depth (months 1–6)

- Learn: probability/statistics, linear algebra, optimisation, classical ML and deep learning theory alongside code; implement core algorithms from scratch.
- Build: from-scratch implementations with tests (e.g. autograd, attention, a small transformer) and written derivations in your notes.
- [ ] ✅ Checkpoint: You should now be able to read a methods paper's maths without skipping, reproduce its core equation in code, and explain its assumptions in plain words.

### Phase 2 — Literature and reproduction (months 4–12)

- Learn: paper triage, citation-graph tools, benchmark literacy for one subfield; read the field's landmark papers in chronological order.
- Build: reproduce two published results at small scale, including one where you find a discrepancy, unfair baseline or missing ablation — and write it up.
- [ ] ✅ Checkpoint: You should now be able to summarise a subfield's open problems, name the strongest baselines and their flaws, and show reproduction reports with seeds/variance.

### Phase 3 — First original project (year 1–2)

- Learn: hypothesis formation, experiment design, ablation planning, research-code hygiene, tracking and reproducibility.
- Build: one scoped original question (extension, negative result, new evaluation, or careful empirical study) with compute-matched baselines and a public write-up.
- [ ] ✅ Checkpoint: You should now be able to state your claim, the evidence for/against it, and its limitations in one page a sceptic would respect — regardless of whether the result is positive.

### Phase 4 — Writing, review and community (year 2–3)

- Learn: paper structure, figure design, related-work positioning, rebuttal craft; review others' work (workshops, open review, journal clubs).
- Build: submit to a workshop/conference/journal appropriate to the work; release code/data; present a talk/poster.
- [ ] ✅ Checkpoint: You should now be able to survive peer review constructively: answer criticisms with experiments, concede what is true, and revise claims to match evidence.

### Phase 5 — Subfield depth and independence (years 3–5)

- Learn: the theory and systems depth your subfield rewards; mentor juniors; lead a project end to end including compute budgeting and collaboration.
- Build: a second/third project that forms a recognisable research direction, not scattered topics.
- [ ] ✅ Checkpoint: You should now be able to propose a research agenda — three connected questions, why now, what evidence would change your mind — and defend it to specialists.

### Phase 6 — Career positioning (overlapping)

- Decide academia vs industry lab vs research-engineer/applied-scientist routes; build the publication/code/talk record each route actually screens for; practise research talks and chalk-talk interviews.
- [ ] ✅ Checkpoint: Your public record (papers, code, write-ups) lets a hiring committee verify originality, rigour and independence without taking your word for it.

## Three ways to learn this role

- **Free-only path:** [Source bank courses/books](../../shared/sources/courses.md#courses), [research sources](../../shared/sources/research.md#research), the venues/tools below, and reproduction projects. Cost: your time and modest GPU rental; the scarce resource is feedback, so join journal clubs/workshops.
- **Fastest path:** There is no fast version; the fastest honest route is a strong DL base, one subfield, reproduction projects, then a research-engineer/applied-scientist role or PhD application with evidence in hand.
- **Deep path:** A PhD or equivalent multi-year research position, theory depth, multiple publications, reviewing/mentoring, and a coherent agenda.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books) and [research](../../shared/sources/research.md#research) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Venues & proceedings (read where your subfield publishes)

- [OpenReview](https://openreview.net/) — free · advanced · English · ongoing · public submissions, reviews and rebuttals for major ML venues (ICLR, NeurIPS, ICML and many workshops); reading reviews teaches what evidence reviewers actually demand · Phases 2–6.
- [Proceedings of Machine Learning Research (PMLR)](https://proceedings.mlr.press/) — free · advanced · English · ongoing · open-access proceedings including ICML and AISTATS volumes; the canonical free source for those papers · Phases 2–6.
- [Journal of Machine Learning Research (JMLR)](https://www.jmlr.org/) — free · advanced · English · ongoing · long-form, rigorously reviewed ML papers, all freely available; slower than conferences, often deeper · Phases 2–6.
- [Hugging Face Papers — Trending](https://huggingface.co/papers/trending) — free · intermediate–advanced · English · dip in per task · current papers with linked models/datasets/code (Papers With Code now redirects here); useful for finding baselines, dangerous if treated as truth — always check splits, tuning and contamination · Phases 2–4.
- [arXiv](../../shared/sources/research.md#research) — free · advanced · English · daily triage · where preprints appear first; read abstracts, figures and limitations before believing a claim (listed once in the [source bank](../../shared/sources/research.md#research)) · Phases 2–6.

### Literature tools & workflow

- [Semantic Scholar](https://www.semanticscholar.org/) — free · intermediate–advanced · English · ongoing · search, citation graphs, TLDRs and alerts across scientific literature; triage aid, never a substitute for reading · Phases 2–6.
- [Connected Papers](https://www.connectedpapers.com/) — free tier, paid plans · intermediate–advanced · English · minutes per graph · visual map of prior/derivative works around a seed paper; excellent for entering a new subfield without missing ancestors · Phases 2–3.
- [Elicit](https://elicit.com/) — free tier, paid plans · intermediate–advanced · English · per literature review · AI-assisted literature search/extraction with cited sources; verify every extracted claim against the paper itself · Phases 2–4.
- [Zotero](https://www.zotero.org/) — free/open source (sync storage paid) · all levels · many languages · an afternoon to set up · reference manager: collect, annotate, cite and share a research library; the boring tool that prevents citation chaos · Phases 1–6.

### Explainers, lab blogs & research craft

- [Distill](https://distill.pub/) — free · intermediate–advanced · English · per article, 30–90 min · peer-reviewed interactive explainers (momentum, attention, interpretability, GNNs); on hiatus since 2021, so treat as a dated-but-durable archive and a model for clear writing · Phases 1–4.
- [colah's blog (Christopher Olah)](https://colah.github.io/) — free · intermediate–advanced · English · per post · visual essays on neural nets, LSTMs, attention and interpretability, plus research-taste exercises; older posts are dated, the exposition standard is not · Phases 1–3.
- [BAIR Blog (Berkeley AI Research)](https://bair.berkeley.edu/blog/) — free · advanced · English · weekly posts · university lab explaining its own papers for a broad technical audience; a template for research communication · Phases 3–6.
- [Anthropic Research](https://www.anthropic.com/research) — free · advanced · English · per post/report · industry-lab research on alignment, interpretability, evaluations and societal impact; read as primary source with a company's framing, cross-checked against papers · Phases 3–6.
- [A Survival Guide to a PhD (Andrej Karpathy, 2016)](https://karpathy.github.io/2016/09/07/phd/) — free · intermediate · English · ~45 min · dated 2016 and ML-specific, still honest on adviser choice, references, research taste and PhD downsides; read before committing years · Phases 1, 6.

Start with one subfield, its landmark papers, and a reproduction project. Reading everything is not a strategy; evidence about one question is.

</details>

## Tools & stack

- **Core:** Python, PyTorch or JAX, Git, LaTeX, a reference manager, experiment tracking (see [Deep Learning Engineer](deep-learning-engineer.md) tools).
- **Literature:** arXiv, OpenReview, Semantic Scholar/Connected Papers, venue proceedings for your subfield.
- **Experimentation:** tracked runs with configs/seeds, ablation scripts, statistical reporting (variance, intervals), benchmark harnesses with contamination checks.
- **Compute:** GPU budgeting, distributed training literacy, checkpoint/resume discipline for long runs.
- **Communication:** figures that argue, reproducible notebooks/reports, talks, and code/data releases with licences and model/data cards.

## Projects to build

For every project publish: question, prior work, hypothesis, baselines (compute-matched), method, ablations, variance, limitations, and reproduction steps. Negative results, well-evidenced, count.

### 1. Beginner — Reproduce a published result

Pick a well-scoped paper with public data/code and reproduce its headline result at small scale, then vary one thing the paper did not ablate.

- Acceptance criteria: same splits/metrics or explicit deviations justified; at least two seeds with variance; comparison table (paper vs yours) with compute stated; a discrepancy/failure section; repo a stranger can run.
- Proves to an employer/committee: you can read critically, implement faithfully and evaluate honestly.

### 2. Intermediate — Empirical study or new evaluation

Answer a scoped question the literature has not settled (e.g. when does method X beat Y, under what data/compute regime) or build an evaluation that exposes a known benchmark's blind spot.

- Acceptance criteria: falsifiable hypothesis stated up front; strongest baselines tuned fairly; ablations isolating the claimed effect; sliced analysis and limitations; public write-up in paper/report form.
- Proves: experimental design and analysis judgement, not just implementation.

### 3. Portfolio — Original contribution with release

A novel method, dataset, benchmark or theory/empirical insight, submitted to a workshop/conference/journal or released as a rigorous technical report with code/data.

- Acceptance criteria: positioning against the three closest prior works; evidence matched to claim strength (no overclaiming); ablations and failure cases; reproducible release with licences; response to external feedback/review incorporated or answered.
- Proves: independence and originality — the actual hiring signal for scientist roles.

## GitHub repos to study

Study these as research artefacts — configs, ablations, issue history — not as copy-paste sources. (Venue/tool links above; not repeated here.)

- Official code releases for two landmark papers in your subfield: how experiments, configs and evaluation are organised, and what is missing.
- The evaluation harness in the [source bank](../../shared/sources/research.md#research): how task definitions change scores.
- One well-maintained research library in your area; contribute a reproduction, fix or docs improvement and learn the review standard.

## Certifications: worth it or skip?

Skip. No certificate substitutes for publications, reproductions and research judgement, and scientist hiring screens on exactly those. Spend the money/time on compute for a reproduction project, a workshop submission, or coursework that fills a real maths gap. A degree (especially a PhD) is a different decision from a certificate: it buys years of mentored research time and a credential some employers require — weigh it as such, using the PhD guide above.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `research scientist, ML research scientist, applied scientist, research engineer` plus your subfield. Note which postings require a PhD vs equivalent record, and target accordingly.
- **CV/LinkedIn keywords (only ones you can defend):** your subfield, methods you have actually implemented/evaluated, venues/workshops, PyTorch/JAX, experimental design, ablations, reproducibility, benchmark/evaluation design, scientific writing.
- Lead with evidence: papers/reports with your contribution stated, reproductions, released code/data, talks, reviewing. Never inflate authorship, venue prestige or results.
- **Interview topics and example question types:**
  - Research talk: present one project — question, prior work, evidence, limitations — and defend choices under specialist questioning.
  - Chalk talk / agenda: "What are the three most important open problems in your area, and what would you do first?"
  - Critique: given a paper abstract/results table, find the unfair baseline, leakage or missing ablation.
  - Depth: derive/explain a core method in your subfield and its assumptions/failure modes.
  - Design: "Design an experiment to test whether X causes Y, with this compute budget. What would change your mind?"
  - Coding: implement a method component or evaluation correctly, with tests — research code quality is screened too.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Research skill sells as evidence, not hype. Productised offers that fit this role (note: check employer/IP constraints before any outside work):

- **Literature & feasibility review:** map prior work for a product/research bet, with claim-vs-evidence tables and a recommended experiment plan.
- **Reproduction / claim audit:** independently reproduce a vendor/paper claim on the client's data or benchmark, with variance and limitations.
- **Evaluation design:** build a benchmark/eval suite with contamination and gaming defences for a model or product.
- **Research advisory sprint:** hypothesis, baselines and ablation plan for an internal team, plus review of their experiment log.
- Price against uncertainty: you sell a rigorous answer process, not a guaranteed positive result. Put IP, publication rights and data use in writing first.

</details>

## Career progression

Typical growth: PhD student / research engineer → research scientist (owns projects) → senior/staff scientist (owns a direction, mentors, sets agenda) → principal scientist, lab lead, professor, or founder. Natural adjacent moves: [Deep Learning Engineer](deep-learning-engineer.md) / [Machine Learning Engineer](machine-learning-engineer.md) (applied impact), [AI Safety & Alignment Researcher](../safety-governance/ai-safety-alignment-researcher.md) (safety questions), [AI Consultant](../business-applied/ai-consultant.md) (advisory). Seniority here is taste plus evidence: choosing important questions and knowing when the answer is no.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Chasing novelty before baselines: a new method compared against weak or undertuned prior work proves nothing.
- Benchmark worship: leaderboard gains from contamination, test-set peeking or unequal compute/tuning.
- Single-seed, single-split claims with no variance — noise published as insight.
- Reading abstracts and citing claims the paper's own limitations contradict.
- Hoarding negative results, so the same dead end is re-run for months.
- Writing claims stronger than the evidence; reviewers and hiring committees notice immediately.
- Scattered topics with no coherent direction, or a direction chosen for fashion rather than importance/tractability.
- Research code only the author can run, making reproduction — and trust — impossible.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
