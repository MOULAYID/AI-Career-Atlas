# Data Annotation Specialist / AI Trainer (RLHF)

> Category: **Data** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Data](README.md) › **Data Annotation Specialist / AI Trainer (RLHF)** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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
- [GitHub repos & public artefacts to study](#github-repos--public-artefacts-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

Creates the human labels, rankings, demonstrations and feedback that teach and align AI models. Quality, consistency and domain knowledge matter more than code — but the honest version matters too: generalist annotation is one of the lowest-paid, most contract-based entry points in AI, while scarce domain expertise (medicine, law, code, a rare language, safety) is what moves pay and stability up.

| Question | Answer |
|---|---|
| Best for | Detail-obsessed readers/writers, domain experts, linguists, and career-changers who want a real AI foothold without first becoming engineers — and who can sustain careful judgement over hundreds of similar items. |
| Not for you if | Repetitive judgement work drains you, you need stable salaried employment immediately, or you want to build models. Contract/task-based work, variable hours and project gaps are common at entry level; no honest guide can promise a job in a few weeks. |
| Coding level | Low (spreadsheets, JSON/CSV; light Python/SQL is a differentiator, not the gate) |
| Maths level | Low (agreement statistics, sampling intuition) |
| Difficulty | Easy–Medium to start; Medium–Hard to do well at senior/QA-lead level |
| Realistic time to job-ready | 1–3 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | Very high |
| Salary | **Entry–Mid relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md), [Data Analyst](data-analyst.md), [AI Content & Video Creator](../business-applied/ai-content-video-creator.md), [Prompt Engineer](../product-engineering/prompt-engineer.md) |

**Annotation/AI Trainer vs AI QA/Evaluator, in one line:** the annotator/trainer *creates* the teaching signal (labels, rankings, ideal responses, rationales); the [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md) *tests* a finished or near-finished system against rubrics and attacks it. Overlap is real — preference ranking and rubric scoring sit in both — but hiring, pay bands and day-to-day artefacts differ: dataset + guidelines here, eval report + failure taxonomy there.

## What this role does day to day

- **Working a queue to a guideline:** label/classify/tag/rank items in a platform (text, image, audio, video, code, or model-response pairs), applying a written guideline exactly — including its edge-case rules — at a sustainable pace without quality decay. Artefact: completed tasks with rationales where required.
- **Writing demonstrations (SFT data):** produce the ideal answer a model should imitate: correct, in the target voice/format, with refusal or uncertainty where the guideline demands it. Artefact: prompt/response pairs that pass review first time.
- **Preference ranking (RLHF/DPO data):** compare two or more model outputs on helpfulness, truthfulness, safety and style; pick/rank, score rubric dimensions, and write a rationale a reward-model trainer could learn from. Artefact: ranked pairs with dimension scores.
- **Calibration and adjudication:** label the same gold/overlap items as peers, review disagreements, attend calibration sessions, and escalate genuinely ambiguous cases instead of guessing. Artefact: adjudication notes that become new guideline examples.
- **Guideline feedback:** flag rules that produce systematic disagreement, propose worked examples/counter-examples, and version the change. Senior annotators write the guidelines. Artefact: guideline v-next with a changelog.
- **Quality control:** gold-standard (seeded known-answer) tasks, spot-checks, agreement dashboards, rework queues. Artefact: QA report — agreement by label, error types, annotators needing coaching.
- **Data hygiene and confidentiality:** handle PII/sensitive content per policy, never copy client data into personal tools, report distressing-content exposure through the project's channel. Artefact: incident/escalation log.
- **Stakeholders:** annotation lead/ops manager (throughput, quality), ML engineer or data scientist (what the labels train), domain expert (correctness), vendor/platform (task supply, pay, tooling). Much entry work is via vendors/platforms, not direct employment — verify who employs you, how hours/pay are calculated, and what happens between projects before accepting.

## Skills map

### Must have — and what "good" looks like

- **Guideline fidelity:** you can apply a 20–50 page guideline consistently, find the relevant rule fast, and distinguish "I disagree with the rule" from "the rule says X". "Good" = high gold-task accuracy *and* rationales that cite the rule, not taste.
- **Judgement under ambiguity:** you recognise borderline cases, use the escalation/skip path correctly, and do not force a label to hit throughput. "Good" = your escalations teach the team something; your forced labels are near zero.
- **Domain or language expertise:** the asset employers actually pay a premium for — a profession, subject, dialect/language pair, or coding ability you can demonstrate. "Good" = you catch errors a generalist (or the model) misses, and can explain why.
- **Clear, economical writing:** rationales, ideal responses, guideline examples. "Good" = a new annotator could reproduce your decision from your rationale alone.
- **Consistency and stamina:** stable quality in hour four, keyboard shortcuts, self-checking routine, honest pace reporting. "Good" = agreement with gold/peers does not decay across a shift.
- **Data basics:** CSV/JSON structure, spreadsheets (filter, pivot, dedupe), label taxonomies, train/validation/test intuition, why leakage and duplicate items corrupt a dataset. See [Foundations](../../shared/foundations.md).
- **Quality statistics literacy:** percent agreement vs chance-corrected agreement (Cohen's/Fleiss' kappa, Krippendorff's alpha), gold-task accuracy, confusion between two labels. "Good" = you can explain why 90% agreement can still be poor on a skewed label.

### Should have

- One annotation platform deeply (Label Studio, CVAT, Labelbox, Argilla-style feedback tools) plus export formats (COCO/YOLO for vision; JSONL for text/preference data).
- Rubric design: dimension definitions, anchored scale points, worked examples per score.
- Bias and harm awareness: whose speech/image/dialect the guideline treats as "normal", annotator disagreement as signal rather than noise.
- Light Python/SQL for sampling, agreement calculation and dataset audits.
- Prompt literacy: how demonstrations and preferences change model behaviour, and how your labels will be consumed (SFT, reward model, DPO, eval set).

### Nice to have

- Adjacent-role skills from: [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md), [Data Analyst](data-analyst.md), [Prompt Engineer](../product-engineering/prompt-engineer.md).
- Team-lead craft: training annotators, designing calibration sets, vendor QA, throughput/quality trade-off management.
- Public dataset/guideline portfolio (below) — rare in this field, therefore differentiating.

### Keywords from real job posts

`data annotation, AI trainer, RLHF, human feedback, labelling, preference ranking, SFT data, rubric scoring, gold standard, inter-annotator agreement, annotation QA, domain expert trainer`

## Prerequisites

- Strong reading/writing in the working language of the tasks; a second language or domain credential is an advantage, not a requirement for generalist work.
- Spreadsheet fluency and comfort with CSV/JSON; Python/SQL only for the QA/lead track — see [Foundations](../../shared/foundations.md) (SQL & data basics; LLM & GenAI basics).
- A reliable computer, quiet workspace, and — for platform work — eligibility to contract in your country. Check tax/employment status yourself; platforms differ.
- Content warning: safety/red-team-adjacent queues can involve disturbing material. Ask what content classes a project includes and what support/opt-out exists before joining.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI and Data Scientist roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~6–10 focused hours/week. If you already hold domain expertise, compress Phase 1 and spend the time on portfolio evidence.

### Phase 1 — How human feedback trains models (weeks 1–2)

- Learn: supervised labels vs demonstrations (SFT) vs preference rankings (RLHF/DPO) vs eval sets; taxonomies, guidelines, gold tasks, overlap/adjudication.
- Build: annotate 100 public-domain items (e.g. sentiment or topic) twice, a week apart, and measure your self-agreement.
- [ ] ✅ Checkpoint: You should now be able to explain, without jargon, what each data type teaches a model and why inconsistent labels are worse than fewer labels.

### Phase 2 — One platform, done properly (weeks 2–5)

- Learn: Label Studio or CVAT end to end — project setup, label config, import/export, shortcuts, review mode; vision shapes (box/polygon/keypoint) or text spans, per your track.
- Build: Project 1 below with a second annotator (a peer, not a copy of yourself) on an overlap subset.
- [ ] ✅ Checkpoint: You should now be able to set up a labelling project from raw files, export a clean dataset, and report inter-annotator agreement with a confusion breakdown.

### Phase 3 — Guidelines and rubrics (weeks 5–8)

- Learn: guideline writing (definitions, inclusion/exclusion rules, edge cases, worked examples), rubric anchoring, calibration design, disagreement analysis.
- Build: Project 2 — guidelines someone else can follow to reproduce your labels.
- [ ] ✅ Checkpoint: You should now be able to take a disagreement cluster, decide whether the guideline, the taxonomy, or an annotator is at fault, and fix the right one.

### Phase 4 — RLHF-style preference work (weeks 8–11)

- Learn: pairwise ranking, dimension scoring (helpfulness/truthfulness/safety/style), rationale writing, reward-model intuition, preference-data failure modes (length bias, sycophancy, style over substance).
- Build: Project 3 — a small, documented preference set with quality checks.
- [ ] ✅ Checkpoint: You should now be able to rank model outputs against a rubric, defend each ranking in two sentences, and name the biases your own rankings might teach.

### Phase 5 — QA, lead skills and job readiness (months 3–4, overlapping)

- Learn: gold-set design, sampling for QA, agreement dashboards in a spreadsheet, coaching feedback, dataset documentation (datasheet), confidentiality/PII handling.
- Build: a one-page QA report on your own projects; tailor applications by track (generalist, domain expert, vision, language, code).
- [ ] ✅ Checkpoint: You should now be able to audit someone else's labelled dataset and produce a prioritised fix list — the skill that separates lead/QA roles from task work.

## Three ways to learn this role

- **Free-only path:** CVAT Academy + Label Studio/CVAT/Argilla docs and open-source tools below + [source-bank courses](../../shared/sources/courses.md#courses) for data basics, building all three projects on public data. Cost: your time; no platform fees needed.
- **Fastest path:** One platform deeply, Project 1 with real agreement numbers, then apply for entry queues while building Projects 2–3. Domain experts: lead with the credential and a domain sample, not generic annotation courses.
- **Deep path:** Add the human-in-the-loop book, datasheets/agreement reading below, weak-supervision concepts, and a public guideline+dataset release with a datasheet. Aim at QA-lead/annotation-ops roles, where pay and stability improve.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [data](../../shared/sources/data.md#data), [YouTube](../../shared/sources/youtube.md#youtube) and [governance](../../shared/sources/governance.md#governance) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [CVAT Academy — Professional Data Labeling Course](https://www.cvat.ai/resources/academy) — free · beginner · English · 16 short lectures · the rare course aimed at annotators themselves: what the job is, confidentiality, boxes/polygons/keypoints/tracks, guidelines and quality control, in the tool you will practise in · Phases 1–3.
- [Human-in-the-Loop Machine Learning (Robert (Munro) Monarch, Manning, 2021)](https://www.manning.com/books/human-in-the-loop-machine-learning) — paid book · beginner–intermediate · English · ~424 pages, read selectively · sampling, annotation quality control, interface design and managing annotators; dated on LLM specifics (2021) but the quality craft is durable · Phases 3, 5.

### Platforms & official docs

- [Label Studio — Labeling guide](https://labelstud.io/guide/labeling.html) — free/open source, paid editions · beginner–intermediate · English · an afternoon to first project · multi-type labelling (text/image/audio/time-series), templates, overlap and collaboration; the most transferable free platform to learn · Phase 2.
- [CVAT (GitHub)](https://github.com/cvat-ai/cvat) — free/open source, paid cloud/enterprise · beginner–intermediate · English · quickstart in an hour · the standard open vision-annotation platform: shapes, tracks, AI-assisted labelling, QA/review modes, export formats · Phase 2.
- [Labelbox documentation](https://docs.labelbox.com/) — paid platform, free docs · intermediate · English · reference · a widely used commercial platform; read the docs to learn enterprise ontology/QA vocabulary even if you never buy it · Phases 2, 5.
- [Argilla — Collecting RLHF data (v1 docs)](https://docs.v1.argilla.io/en/latest/conceptual_guides/llm/rlhf.html) — free/open source · intermediate · English · 1–2 hours · clear conceptual map of demonstration vs comparison data for RLHF. Flag: v1 documentation; the project now describes itself as mature/maintenance-mode, so learn the concepts, check current tooling before adopting · Phase 4.
- [Prodigy](https://prodi.gy/) — paid (developer tool) · intermediate (Python) · English · reference · scriptable annotation with active learning and LLM assistance from the spaCy team; study its recipe/workflow design even if your employer chooses another tool · Phases 4–5.

### Quality, agreement & dataset documentation

- [Supervisely — Inter-Annotator Agreement: Metrics and Consensus Labeling](https://supervisely.com/blog/labeling-consensus/) — free · beginner–intermediate · English · ~30 min · percent agreement vs Cohen's/Fleiss' kappa, Krippendorff's alpha and IoU for shapes, with consensus workflow; vendor blog, so treat product claims as marketing and the metrics as the lesson · Phases 2–3, 5.
- [Datasheets for Datasets (Gebru et al., arXiv:1803.09010)](https://arxiv.org/abs/1803.09010) — free paper · intermediate · English · ~1 hour · the standard template for documenting motivation, composition, collection and recommended uses; attach one to every portfolio dataset. First submitted 2018, revised 2021 — a classic, not a news source · Phases 3, 5.
- [Hugging Face — Illustrating Reinforcement Learning from Human Feedback (RLHF)](https://huggingface.co/blog/rlhf) — free · intermediate · English · ~45 min · pretraining → reward model from human rankings → RL fine-tuning, explained with diagrams; older post, so model names are dated but the pipeline your rankings feed is accurate · Phase 4.

### Repos & artefacts to study

- [HumanSignal/label-studio (GitHub)](https://github.com/HumanSignal/label-studio) — free/open source · intermediate · English · browse templates/issues · how labelling interfaces, templates and export formats are structured in a production tool · Phase 2.
- [argilla-io/argilla (GitHub)](https://github.com/argilla-io/argilla) — free/open source · intermediate · English · browse examples · human-feedback dataset workflows for NLP/LLM/RAG preference tuning; note the maintenance-mode notice in its README when judging longevity · Phase 4.
- [doccano (GitHub)](https://github.com/doccano/doccano) — free/open source · beginner–intermediate · English · an hour to run · lightweight text annotation (classification, sequence labelling, seq2seq) you can self-host for portfolio projects · Phase 2.
- [snorkel-team/snorkel (GitHub)](https://github.com/snorkel-team/snorkel) — free/open source · intermediate–advanced (Python) · English · tutorials over days · weak supervision: labelling functions instead of hand-labelling everything. Flag: research repo whose team moved to a commercial platform; learn the concept, do not build a career plan on the repo · Phase 5.

Start with CVAT Academy or Label Studio plus Project 1. Paid "AI trainer certificates" are rarely the bottleneck; measured agreement on real items is.

</details>

## Tools & stack

- **Annotation platforms:** Label Studio, CVAT (vision), Labelbox/Argilla-style feedback tools, employer/vendor platforms you will be trained on.
- **Data handling:** spreadsheets, CSV/JSON/JSONL, export formats (COCO, YOLO, Pascal VOC for vision), deduplication and sampling.
- **Quality:** gold/overlap sets, agreement metrics (kappa/alpha/IoU), confusion breakdowns, adjudication logs, guideline versioning.
- **Writing/docs:** guideline documents with worked examples, rubrics with anchored scales, dataset datasheets.
- **Optional differentiators:** light Python/SQL, prompt/rubric design, one domain's reference sources and terminology.

## Projects to build

Use only public, synthetic, or self-created data — never a client's or platform's tasks. Publish: task, taxonomy, guideline, agreement numbers, disagreement analysis, limits, and a datasheet.

### 1. Beginner — Label a dataset with an inter-rater agreement report

Label 300–500 public items (text classification, NER spans, or image boxes) in Label Studio/CVAT; have a peer independently label an overlap subset of at least 100.

- Acceptance criteria: written label definitions before labelling starts; agreement reported as percent agreement *and* a chance-corrected metric (or IoU for shapes); top three confusion pairs named with example items; exported dataset in a standard format; README states sampling, licence/source of data, and known label noise.
- Proves to an employer: you can follow a guideline, use a real platform, and measure your own consistency instead of asserting it.

### 2. Intermediate — Annotation guidelines + edge-case pack

Write production-style guidelines for a genuinely ambiguous task (e.g. toxicity vs profanity vs reclaimed language; medical-advice boundary; product-image defect severity), then test them on a fresh annotator.

- Acceptance criteria: definitions, inclusion/exclusion rules, decision tree for borderline cases, at least 15 worked examples with rationales; a second person labels 50 items from your guidelines alone and you report where they diverged and what you changed; guideline changelog v1→v2 included.
- Proves: the senior skill — turning tacit judgement into a reproducible process other people can execute.

### 3. Portfolio — RLHF-style ranking set with rationale and bias audit

Create 100+ prompt/response-pair rankings (generate responses with any model you may use, or write both sides) scored on rubric dimensions with rationales.

- Acceptance criteria: rubric with anchored scale points; rankings include ties/cannot-judge handling; a bias audit (e.g. does the longer answer win too often? does style beat correctness in your picks?); inter-rater check on a subset if a peer is available; datasheet covering provenance, intended use, and what the set must *not* be used to claim.
- Proves: job-level AI-trainer judgement — preference data quality, rationale writing, and honesty about the signal you are teaching.

## GitHub repos & public artefacts to study

Study these as workflow artefacts — templates, guideline examples, export formats, issues — not as code to copy. (Links above; not repeated here to keep one canonical listing per source.)

- Label Studio and CVAT: labelling-interface templates, review/QA modes, and how agreement/overlap is modelled.
- Argilla and doccano: feedback/text-annotation dataset structures and guideline fields.
- Snorkel: labelling functions and weak-supervision tutorials (concept study; see the maintenance flag above).
- Public dataset cards with datasheets: how provenance, annotator process and limitations are documented — imitate that documentation standard.

## Certifications: worth it or skip?

Mostly skip. There is no widely recognised annotator certification that substitutes for measured quality; employers screen with task tests, gold-task accuracy, language/domain tests and trial queues. Worth it only when: (a) a target employer/vendor explicitly requires a named credential, (b) it certifies your *domain* (the premium asset), or (c) a platform's own training unlocks better-paid queues. Skip generic paid "AI trainer" certificates with no assessed labelling work, and never pay a third party for access to annotation jobs — legitimate platforms do not charge workers for tasks.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI trainer, data annotator, RLHF, human feedback, preference ranking, annotation QA, [your domain] expert trainer`. Read 20 postings and tally: employee vs contractor, hourly vs per-task, domain required, language, content classes, and who the actual employer is.
- **Entry reality, plainly:** generalist queues are competitive, often contract-based, and pay is at the low end of AI work; domain-expert, coding, safety and rare-language queues are where rates and stability improve. Judge offers on effective hourly pay (including unpaid training, calibration and rework), hour guarantees, and project-gap policy — not the headline rate.
- **CV/LinkedIn keywords (only ones you can defend):** data annotation, RLHF/preference ranking, SFT demonstrations, rubric scoring, annotation guidelines, inter-annotator agreement (kappa/alpha), gold-standard QA, Label Studio/CVAT/Labelbox, taxonomy design, adjudication, dataset documentation, plus your domain/language.
- CV bullets should carry your measured numbers: items labelled, gold accuracy, agreement achieved, guideline versions shipped, error categories reduced. Never disclose client data or inflate volumes.
- **Interview/assessment types:**
  - Task test: label/rank a sample set to a guideline under time pressure — accuracy and rationale quality decide.
  - Judgement: "These two responses disagree in style and correctness. Rank and justify." / "The guideline and your judgement conflict. What do you do?"
  - Quality: "Agreement dropped this week. How do you find out why?" (Label confusion, guideline change, annotator drift, harder item mix.)
  - Domain probe: credential/knowledge questions in your claimed specialism.
  - Reliability: availability, throughput at quality, confidentiality and content-boundary questions. Answer honestly; overclaiming hours is the fastest way to fail probation.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell quality systems, not raw labelling hours, wherever possible:

- **Guideline + calibration pack (fixed scope):** taxonomy, guidelines with worked examples, gold set, calibration session and agreement baseline for a team's labelling project.
- **Dataset QA audit:** sample an existing labelled dataset; deliver agreement/confusion analysis, label-noise estimate, and a prioritised relabel/fix list.
- **Domain preference set:** a small, documented SFT/preference dataset in your specialism, with datasheet and bias audit.
- **Annotation-ops setup:** platform configuration, overlap/gold design, QA dashboard and annotator training for a small team.
- Put confidentiality, data ownership, content classes, and revision/rework terms in writing. Per-item pricing without a quality definition invites disputes; price against measured agreement.

</details>

## Career progression

Typical growth: annotator/trainer → senior annotator / adjudicator → QA lead or annotation-ops lead → dataset/programme manager, or sideways into [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md) (testing systems), [Data Analyst](data-analyst.md) (analysing the data), [Prompt Engineer](../product-engineering/prompt-engineer.md) (rubrics/prompts) or domain-AI roles. The compounding assets are domain depth, guideline/QA craft, and a reputation for measured quality — generalist task volume alone does not compound.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Guessing on ambiguous items to protect throughput, instead of escalating — poisoned labels cost more than slow labels.
- Treating disagreement as annotator failure when the guideline/taxonomy is underspecified.
- Reporting percent agreement only, on skewed labels, and calling the dataset "high quality".
- Writing rationales from taste ("sounds better") instead of the rubric/guideline rule.
- Length/style bias in preference ranking: teaching the model to be verbose and confident rather than correct.
- Paying for job access or generic certificates, or accepting per-task work without computing effective hourly pay and gap policy.
- Copying client/platform data into a portfolio. Use public/synthetic data; confidentiality breaches end careers in this niche.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
