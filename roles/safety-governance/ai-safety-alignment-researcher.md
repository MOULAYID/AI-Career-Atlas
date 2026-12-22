# AI Safety & Alignment Researcher

> Category: **Safety & governance** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Safety & governance](README.md) › **AI Safety & Alignment Researcher** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Studies how to make powerful AI systems behave as intended: evaluations, interpretability, alignment methods and failure analysis.

| Question | Answer |
|---|---|
| Best for | People who enjoy deep ML, probability and experimental design, and who want to find out *why* a model fails — not only that it failed — before that failure matters at scale. |
| Not for you if | You need a guaranteed job in a few weeks, dislike reading papers and reproducing other people's results, or mainly want to ship product features. See [AI Engineer](../building-models/ai-engineer.md) or [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md) instead. |
| Coding level | High |
| Maths level | High |
| Difficulty | Very hard |
| Realistic time to job-ready | 12–36 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium |
| Remote potential | Medium |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI Research Scientist](../building-models/ai-research-scientist.md), [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md), [AI Ethics, Policy & Compliance Specialist](ai-ethics-policy-compliance-specialist.md) |

**Safety/Alignment vs Ethics/Policy/Compliance vs QA/Red Teamer, in one line each:** this role asks *can we make the model itself behave as intended, and prove it?* — research on training, internals and capability limits. The [Ethics, Policy & Compliance Specialist](ai-ethics-policy-compliance-specialist.md) asks *what rules, documentation and accountability must surround a deployed system?* The [QA/Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md) asks *where does this specific product break, and can I reproduce it?* Overlap is real — evaluations sit in all three — but the deliverable differs: a research finding, a governance artefact, or a reproduced defect.

## What this role does day to day

- **Turning a vague worry into a measurable claim:** "the model might deceive evaluators" becomes a task, a scoring rule, a baseline, and a statement of what result would change your mind. Artifact: an eval design doc written *before* running the model.
- **Building and auditing evaluations:** capability evals (what can it do?), propensity evals (what does it tend to do?), and robustness checks (does the result survive rephrasing, new seeds, a different grader?). Artifact: versioned eval suite with contamination and grader-agreement checks.
- **Failure analysis:** reading transcripts by hand, clustering failures, separating "model can't" from "model won't" from "our harness is broken". Most apparent alignment results are harness bugs until proven otherwise.
- **Interpretability work:** probing activations, training sparse autoencoders, ablating components, and — the hard part — validating that an internal feature actually causes the behaviour you attribute to it.
- **Alignment-method experiments:** preference optimisation, constitutional/self-critique training, oversight schemes (debate, recursive reward modelling, weak-to-strong generalisation), control protocols that assume the model may be misaligned and constrain what it can do anyway.
- **Reproducing and stress-testing published claims:** re-running a paper's setup at small scale, checking whether the effect survives a change of model, dataset or metric.
- **Writing for decision-makers:** a short memo that states the finding, the evidence strength, the limitations, and what deployment decision it should or should not change. Overclaiming is the cardinal sin in this field.
- **Stakeholders:** research leads (is this question worth compute?), evals/platform engineers (harness reliability), policy colleagues (what threshold triggers what response?), and external reviewers who will try to break your methodology.

## Skills map

### Must have — and what "good" looks like

- **ML depth:** transformers, training dynamics, fine-tuning and preference optimisation, sampling/decoding. "Good" = you can predict roughly what a training change will do before running it, and explain the result afterwards.
- **Probability and experimental design:** confidence intervals, multiple-comparison problems, power, grader noise, dataset contamination. "Good" = your headline number comes with an uncertainty statement and a list of ways it could be an artefact.
- **Evaluation craft:** task design that measures the construct you care about (not a proxy that is easy to game), baselines including trivial ones, human-grader calibration. "Good" = a sceptic can re-run your eval and get the same conclusion.
- **Paper reading:** extracting the actual claim, the evidence, and the unstated assumptions from a paper in under an hour; knowing which famous results are fragile.
- **Failure-mode reasoning:** specification gaming, reward hacking, sycophancy, sandbagging, deceptive alignment, distributional shift — as testable hypotheses, not slogans.
- **Research engineering:** PyTorch, experiment tracking, reproducible configs/seeds, clean notebooks that become scripts. "Good" = a stranger reproduces your figure from your repo.

### Should have

- Interpretability tooling (activation patching, probes, SAEs) and its validation pitfalls.
- Threat modelling: who is harmed, by what capability, through what pathway — and which eval would detect movement along that pathway.
- Clear scientific writing: short memos, honest limitations sections, public write-ups.
- Familiarity with frontier-lab safety frameworks as *voluntary commitments* (thresholds, pre-deployment evals, pre-committed responses) — and how they differ from law.

### Nice to have

- Adjacent-role skills from: [AI Research Scientist](../building-models/ai-research-scientist.md), [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md), [AI Ethics, Policy & Compliance Specialist](ai-ethics-policy-compliance-specialist.md).
- Public writing, open-source eval contributions, mentorship-programme participation, community teaching in this niche.

### Keywords from real job posts

`AI safety, alignment, interpretability, evaluations, model evaluations, dangerous capabilities, scalable oversight, AI control, research scientist safety`

## Prerequisites

- Strong Python and PyTorch; linear algebra, probability and optimisation at undergraduate level or better — see [Foundations](../../shared/foundations.md) and the [source bank courses](../../shared/sources/courses.md#courses).
- You have trained or fine-tuned at least a small model yourself; this role is not learnable from commentary alone.
- Comfort reading arXiv papers weekly ([source bank — research](../../shared/sources/research.md#research)).
- No specific degree is a formal gate, but the hiring bar at frontier labs and institutes is research-level; fellowships and public research output are the usual alternative evidence.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI Red Teaming roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~10–15 focused hours/week and existing ML competence. This is the longest roadmap in the Atlas; compressing it usually means skipping the reproduction work that makes the rest credible.

### Phase 1 — Alignment concepts and ML refresh (months 1–3)

- Learn: outer vs inner alignment, specification gaming, reward hacking, sycophancy, scalable oversight, control vs alignment; refresh transformer internals and fine-tuning.
- Build: a small fine-tune of an open model with a before/after behavioural eval you designed yourself.
- [ ] ✅ Checkpoint: You should now be able to explain, with a concrete example each, the difference between a capability failure, a propensity failure and a harness bug — and show an eval that separates them.

### Phase 2 — Evaluation science (months 3–7)

- Learn: task validity, contamination, grader design and calibration, statistical reporting, eval harnesses; study how public benchmarks get gamed.
- Build: an eval suite for one behaviour (e.g. sycophancy or refusal consistency) with paraphrase robustness and a human-labelled calibration subset.
- [ ] ✅ Checkpoint: You should now be able to defend every number in your eval report: sample size, interval, grader agreement, and what would make the result meaningless.

### Phase 3 — Interpretability or alignment methods (months 6–12, pick a lane)

- Learn (interp lane): activation patching, probes, SAEs, circuit analysis and causal validation. Learn (methods lane): RLHF/DPO and relatives, constitutional training, oversight/control protocols.
- Build: reproduce one published result at small scale, then vary one thing the paper did not.
- [ ] ✅ Checkpoint: You should now be able to state what your reproduction confirms, what it does not, and which assumption of the original work your variation tests.

### Phase 4 — Failure-mode research project (months 10–18)

- Learn: designing a research question with a falsifiable prediction; pre-registering analysis choices where feasible; negative-result reporting.
- Build: an original study — e.g. does a mitigation generalise to a held-out failure class, or does an eval saturate/gaming appear under optimisation pressure?
- [ ] ✅ Checkpoint: You should now be able to write a 4–8 page report whose limitations section a hostile reviewer would call honest.

### Phase 5 — Community and fellowship readiness (months 12–24, overlapping)

- Publish write-ups, contribute evals or fixes upstream, apply to mentorship/fellowship programmes and research-engineer roles; practise research interviews (critique a paper, design an eval live).
- [ ] ✅ Checkpoint: You should now be able to show a researcher who has never met you your public work and tell what questions you can be trusted to investigate unsupervised.

### Phase 6 — Specialisation (months 18–36)

- Deepen one agenda — dangerous-capability evals, interpretability, control, oversight, or alignment theory — and build the publication/collaboration record that agenda's employers screen for.
- [ ] ✅ Checkpoint: You should now be able to name the three open problems in your sub-area, who is working on them, and where your own work sits relative to theirs.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [research](../../shared/sources/research.md#research) + the free curricula and papers below, reproducing results on small open models. Cost: your time and modest compute — set spending limits.
- **Fastest path:** One structured technical-safety course, then Phase 2 eval project, then a reproduction, then fellowship/research-engineer applications. Skip broad commentary; produce artefacts.
- **Deep path:** Add the books and forum literature below, a second reproduction in a different sub-area, and a public failure-mode study with external feedback before applying anywhere.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [research](../../shared/sources/research.md#research), [governance](../../shared/sources/governance.md#governance) and [communities](../../shared/sources/communities.md#communities) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [ARENA curriculum](https://learn.arena.education/) — free · intermediate–advanced (Python/PyTorch assumed) · English · weeks of exercises · hands-on alignment-research curriculum: transformer interpretability, RL and evals taught through code you run, not slides · Phases 1–3.
- [BlueDot Impact — Technical AI Safety course](https://bluedot.org/courses/technical-ai-safety) — free cohort course · intermediate · English · ~30 hours over 6 days or 6 weeks (per course page when checked) · structured tour of the technical field with a cohort and facilitators; good map of the territory before specialising · Phases 1–2.
- [MATS (ML Alignment & Theory Scholars)](https://www.matsprogram.org/) — free, selective mentorship programme · advanced · English · a research term · mentored research with working alignment researchers; treat the site as the canonical source for current cohorts, mentors and application windows — do not rely on third-party summaries · Phases 5–6.

### Career guidance & field maps

- [80,000 Hours — AI safety technical research career review](https://80000hours.org/career-reviews/ai-safety-technical-research/) — free · all levels · English · ~1 hour · honest account of what the job involves, who it suits, and how competitive entry is; read before committing years · Phase 1.
- [80,000 Hours — Technical AI safety upskilling resources](https://80000hours.org/2025/06/technical-ai-safety-upskilling-resources/) — free · intermediate–advanced · English · a reading list to work through over weeks · curated upskilling routes by sub-area; page stated last updated 2025-09-15 when checked, so re-verify links · Phases 1–5.

### Evaluations & research organisations

- [Inspect AI (UK AI Security Institute, GitHub)](https://github.com/UKGovernmentBEIS/inspect_ai) — free/open source · intermediate–advanced · English · an afternoon to first eval · a production-grade framework for building and running model evaluations; learning its task/solver/scorer separation teaches eval design, not just API calls · Phases 2–4.
- [Apollo Research — Science](https://www.apolloresearch.ai/science) — free · advanced · English · per-paper reading · research programme on deceptive alignment/scheming evaluations; a model of how propensity evals are designed and reported with caveats · Phases 2, 4.
- [HarmBench (GitHub)](https://github.com/centerforaisafety/HarmBench) — free/open source · intermediate–advanced · English · hours to run, longer to understand · standardised red-teaming/harm benchmark with published methodology; study both the benchmark and its known limitations before citing scores · Phases 2–3.

### Papers & interpretability

- [Constitutional AI: Harmlessness from AI Feedback (arXiv)](https://arxiv.org/abs/2212.08073) — free · advanced · English · 2–3 hours · the canonical self-critique/RLAIF paper; dated 2022, so read it as a foundation that later methods build on, not the current state of the art · Phase 3.
- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training (arXiv HTML)](https://arxiv.org/html/2401.05566v1) — free · advanced · English · 2–4 hours · model-organism study of backdoored deception surviving safety training; teaches how to build a testable organism instead of speculating · Phases 3–4.
- [Scaling Monosemanticity (Transformer Circuits)](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html) — free · advanced · English · several hours, skim figures first · sparse-autoencoder interpretability at scale, with unusually honest discussion of what features do and do not prove · Phase 3.
- [TransformerLens (GitHub)](https://github.com/TransformerLensOrg/TransformerLens) — free/open source · intermediate–advanced · English · a weekend to first experiments · the standard library for mechanistic interpretability on open models; its demos are a practical on-ramp to activation patching · Phase 3.

### Video & community

- [Robert Miles AI Safety (YouTube)](https://www.youtube.com/@RobertMilesAI/videos) — free · beginner–intermediate · English · 10–30 min videos · clearest accessible explanations of alignment concepts; older videos predate current LLM practice, so use for concepts, not methods · Phase 1.
- [AI Alignment Forum](https://www.alignmentforum.org/) — free · advanced · English · ongoing · where much technical alignment research is posted and argued over first; read critically — forum posts are not peer review · Phases 3–6.

Start with one curriculum, one eval you built yourself, and one reproduction. Reading a second overview is rarely the bottleneck; producing checkable evidence is.

</details>

## Tools & stack

- **Core:** Python, PyTorch ([source bank — official docs](../../shared/sources/docs.md#official-docs)), experiment tracking, versioned configs and seeds.
- **Evals:** an eval framework such as Inspect (above) or the lm-evaluation-harness in the [source bank — research](../../shared/sources/research.md#research); your own graders with human calibration.
- **Interpretability:** TransformerLens-style activation access, SAE training code, probing/ablation utilities.
- **Models:** small open-weight models for organisms and reproductions; API models only where the question requires frontier capability, with costs budgeted.
- **Writing:** memos with limitations sections; public write-ups linked from every repo.

## Projects to build

For every project publish: question, method, baseline, metrics with uncertainty, failure cases, limitations, and how to re-run it. That README is your evidence.

### 1. Beginner — Reproduce an alignment/eval result

Reproduce a published small-scale result (an eval finding or a training effect) on an open model, matching the original setup as closely as you can and documenting every deviation.

- Acceptance criteria: one-command re-run; your headline number reported with interval and sample size next to the original; deviations and their likely effect listed; a short verdict — confirmed, weakened, or not reproduced — with reasons.
- Proves to an employer: you can do careful research engineering and report honestly when reality disagrees with a paper.

### 2. Intermediate — Failure-mode study with a validated eval

Pick one failure class (sycophancy, refusal inconsistency, specification gaming in a toy environment) and build an eval that measures it robustly, then test two mitigations.

- Acceptance criteria: paraphrase/seed robustness reported; grader calibrated against human labels with agreement stated; trivial baselines included; mitigations compared on held-out variants, not only the tuning set; failure transcripts published (redacted where needed).
- Proves: evaluation science — the skill most safety teams actually hire for day to day.

### 3. Portfolio — Original safety research artefact

An original study or open evaluation suite: a new model organism, a control protocol tested against a deliberately misaligned model, or an interpretability claim validated causally.

- Acceptance criteria: falsifiable prediction stated up front; analysis choices and negative results reported; code and data released (or access limits explained); external feedback sought and addressed; a memo stating what deployment or research decision the result should change — and what it should not.
- Proves: research judgement at the level fellowship and lab applications screen for.

## GitHub repos to study

Study these as research artefacts — methodology, tests, limitations — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- Inspect AI: how tasks, solvers and scorers are separated so evals stay auditable.
- TransformerLens: how interpretability experiments are structured and documented.
- HarmBench: how a benchmark publishes methodology, and where its scores can mislead.
- Contribute a small eval, fix or docs improvement to one of them; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Skip generic certificates — no certification verified for this role carries weight with the labs and institutes that hire for it. They screen on research output: reproductions, eval suites, write-ups, fellowship performance. Spend the money on compute for a reproduction instead. (Governance/privacy certificates belong to the [Ethics, Policy & Compliance](ai-ethics-policy-compliance-specialist.md) track, not this one.)

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI safety researcher, alignment researcher, model evaluations, interpretability, dangerous capabilities`. Read 20 real postings and tally repeated requirements — that tally is your personal syllabus.
- **CV/LinkedIn keywords (only ones you can defend):** alignment, model evaluations, dangerous-capability evals, interpretability, mechanistic interpretability, scalable oversight, AI control, RLHF/DPO, red-teaming methodology, experimental design, PyTorch.
- CV bullets should carry evidence strength, not adjectives: "built eval for X; grader agreement Y on n=Z; mitigation generalised to held-out variants" beats "passionate about AI safety".
- **Interview topics and example question types:**
  - Research critique: "Here is a safety paper — what is the claim, what is the weakest link in the evidence, what experiment would you run next?"
  - Eval design: "Design an eval for whether this model sandbags on capability tests. How do you rule out harness artefacts?"
  - Threat modelling: "Which capability increase would most change your deployment recommendation, and how would you detect it early?"
  - Methods: "When does interpretability evidence justify a deployment decision, and when is it decoration?"
  - Coding/research engineering: implement a small eval or probing experiment live, with seeds, baselines and a written limitations note.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

This is primarily an employed-research role; freelance demand is thin and reputation-gated. Productised offers that can work once you have public evidence:

- **Independent eval design review:** audit a company's internal eval suite for validity, contamination and grader quality; deliver a written report with prioritised fixes. Explicitly not a safety certification.
- **Failure-mode study sprint:** a scoped, reproducible study of one behaviour in a client's model, with transcripts and mitigation comparison.
- **Safety-case evidence support:** help a team assemble the eval evidence behind a deployment claim, stating gaps plainly. Do not sell "alignment guarantees" — nobody honest can.
- Put scope, data handling and the limits of the conclusions in writing before starting; your credibility is the product.

</details>

## Career progression

Typical growth: research engineer / fellow → alignment researcher (owns a research question) → senior researcher (owns an agenda) → research lead, institute director, or founder of an evals/safety organisation. Natural adjacent moves: [AI Research Scientist](../building-models/ai-research-scientist.md) (broader ML research), [AI QA, Evaluation & Red Teamer](ai-qa-evaluation-red-teamer.md) (product-level testing), [AI Ethics, Policy & Compliance Specialist](ai-ethics-policy-compliance-specialist.md) (governance translation). Seniority here is judgement about evidence: knowing which result to trust, and saying so plainly.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Commentary instead of artefacts: strong opinions about alignment, no reproduction, no eval, nothing checkable.
- Benchmark theatre: reporting a score without contamination checks, grader calibration or uncertainty.
- Confusing a proxy with the construct: optimising the eval metric until it stops measuring the behaviour you cared about.
- Interpretability overclaiming: a feature that correlates with a behaviour is not yet a mechanism, and not yet a safety case.
- Treating voluntary lab frameworks as law, or law as a substitute for technical evidence.
- Hiding negative results: in this field, a clean null result reported honestly builds more trust than an inflated positive.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
