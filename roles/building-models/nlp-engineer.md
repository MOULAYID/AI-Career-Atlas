# NLP Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **NLP Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds systems that understand and generate human language: classification, extraction, entity recognition, search/retrieval, translation, summarisation, question answering and conversational interfaces — with evaluation on real, messy, multilingual text.

| Question | Answer |
|---|---|
| Best for | People who like language plus code: tokenisation quirks, annotation guidelines, error analysis on real text, and models that must be right about entities, dates and negations. |
| Not for you if | You only want to prompt a hosted LLM into an app (see [AI Engineer](ai-engineer.md)), or dislike data/annotation work — in NLP the dataset is half the product. |
| Coding level | High — Python, PyTorch/transformers, text pipelines, search/retrieval, APIs. |
| Maths level | Medium — probability, linear algebra and statistics for embeddings, classification and evaluation; deep-learning maths at working level. |
| Difficulty | Hard |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [LLM Engineer](llm-engineer.md), [RAG / Search Engineer](../product-engineering/rag-search-engineer.md), [Data Scientist](../data/data-scientist.md), [Deep Learning Engineer](deep-learning-engineer.md), [AI Engineer](ai-engineer.md) |

**NLP Engineer vs LLM Engineer, in one line:** the NLP Engineer owns language tasks end to end — data, annotation, classical and neural models, search, evaluation, multilingual robustness — and chooses the smallest model that clears the bar; the [LLM Engineer](llm-engineer.md) specialises in large language models themselves (fine-tuning, preference tuning, inference/serving). If the job is "extract these fields from 2M documents in 6 languages at this cost/latency", that is NLP engineering even when an LLM is one component.

## What this role does day to day

- **Scoping with stakeholders:** turn "understand our tickets/contracts/reviews" into a task schema: labels/entities, examples and counter-examples, languages, volume, latency/cost ceiling, and what a wrong extraction costs. Artifact: annotation guideline with edge cases (negation, dates, overlapping entities, code-switching).
- **Reading the text:** sample real documents, measure length/language/encoding mess, find duplicates and template leakage, design splits by source/customer/time so evaluation matches deployment. Artifact: data card + split rationale.
- **Baselines first:** regex/rules, TF-IDF + logistic regression, fastText-style classifiers, BM25 for search — often embarrassingly strong, always the bar a neural model must beat on quality, cost or latency.
- **Annotation and data quality:** labelling workflows, inter-annotator agreement, adjudication, label-error detection, active learning to label what the model is unsure about. Artifact: agreement scores + label-quality report.
- **Modelling:** fine-tune encoder transformers for classification/NER, sequence labelling, embeddings for search/clustering, seq2seq/LLM approaches for generation/extraction where justified; handle class imbalance and long documents (chunking, hierarchy).
- **Search/retrieval work:** indexing, hybrid sparse+dense retrieval, reranking, query understanding, relevance evaluation with judged query sets.
- **Evaluation:** per-class/per-language/per-source slices, span-level F1 for extraction, calibration and thresholds, human evaluation rubrics for generation, regression sets that grow from production failures.
- **Production:** batch vs streaming inference, caching, model/version management, drift monitoring (new vocabulary, new templates, new languages), privacy/PII handling in text.
- **Communication:** show failure examples, not just F1; negotiate scope ("we can route tickets reliably; auto-resolving them needs a higher bar").

Typical collaborators: product/domain experts (what labels mean), data annotators, search/platform engineers, LLM/AI engineers for generative components, legal/privacy for text data.

## Skills map

### Must have — and what "good" looks like

- **Python + text pipelines:** Unicode/encoding, tokenisation (word/subword), normalisation trade-offs, regex, document parsing. "Good" = you can explain what your tokeniser does to numbers, URLs, accents and a second language — and why it matters.
- **Classical NLP/ML:** TF-IDF, n-grams, logistic regression/SVM, naive Bayes, topic models; when they beat neural models on cost/latency/data. "Good" = every neural result you report is compared with a tuned classical baseline.
- **Transformers for NLP tasks:** encoder fine-tuning (classification, NER/sequence labelling, QA), embeddings and similarity, seq2seq/decoder use for extraction/generation, context-length strategies. "Good" = you can debug span offsets, label alignment with subwords, and truncation bugs.
- **Evaluation:** precision/recall/F1 (micro/macro, span-level), agreement (kappa), sliced metrics, significance/variance, human-eval design. "Good" = you can say which slice fails, how much data would prove a fix, and what threshold the business cost implies.
- **Data/annotation craft:** guideline writing, agreement measurement, label-error hunting, active learning, weak supervision concepts.
- **Search basics:** inverted indexes/BM25, dense retrieval, hybrid fusion, reranking, relevance judgements and metrics (recall@k, MRR/nDCG at working level).
- **Production engineering:** APIs/batch jobs, caching, monitoring drift, PII redaction, cost/latency per 1,000 documents.

### Should have

- Multilingual NLP: language ID, cross-lingual transfer, tokeniser fertility, per-language evaluation — English-only metrics hide failures.
- LLM integration with restraint: prompting/structured extraction vs fine-tuning vs classical models, evaluated on the same golden set (see [LLM Engineer](llm-engineer.md) for depth).
- Information extraction depth: entity linking, relation extraction, coreference at concept level, document structure (layout, tables).
- Dialogue/conversational NLP: intent/entity design, dialogue state, fallback and escalation design.
- Clear written communication: annotation guidelines, error analyses, explaining limits to non-specialists.

### Nice to have

- Adjacent-role skills from: [RAG / Search Engineer](../product-engineering/rag-search-engineer.md), [Deep Learning Engineer](deep-learning-engineer.md), [Data Annotation / AI Trainer](../data/data-annotation-ai-trainer.md).
- Low-resource language work, speech-text interfaces (see [Speech & Audio AI Engineer](speech-audio-ai-engineer.md)), public datasets/benchmarks contributions.

### Keywords from real job posts

`NLP engineer, natural language processing, transformers, text classification, named entity recognition, information extraction, semantic search, embeddings, BERT, spaCy, PyTorch, multilingual NLP`

## Prerequisites

- Python, Git, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md).
- Classical ML basics (train/test discipline, precision/recall, logistic regression) before transformers.
- Comfort reading real text data and writing precise definitions — annotation guidelines are specifications.
- No linguistics degree required; you will pick up tokenisation, morphology and syntax concepts as tasks demand them.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week and prior Python.

### Phase 1 — Text, tokenisation and classical baselines (weeks 1–5)

- Learn: Unicode, tokenisation/subwords, TF-IDF/n-grams, logistic regression/naive Bayes, precision/recall/F1, leakage-safe splits.
- Build: text classifier (spam, tickets, reviews) with a tuned classical baseline and sliced error analysis.
- [ ] ✅ Checkpoint: You should now be able to beat a majority-class baseline, explain micro vs macro F1 on imbalanced data, and show which examples your model gets wrong and why.

### Phase 2 — Embeddings and neural text models (weeks 6–10)

- Learn: word embeddings, CNN/RNN text models at concept level, attention, transformer encoders, fine-tuning workflow, subword label alignment.
- Build: fine-tuned transformer classifier/NER model compared honestly with your Phase 1 baseline on quality, latency and cost.
- [ ] ✅ Checkpoint: You should now be able to justify classical vs neural for a given dataset size/latency budget with numbers, and debug tokenisation/offset bugs in extraction output.

### Phase 3 — Extraction, annotation and data quality (months 3–5)

- Learn: sequence labelling, entity linking concepts, annotation guidelines/agreement, label-error detection, active learning, weak supervision, long-document strategies.
- Build: information-extraction system over messy documents (invoices, contracts, tickets) with an annotation guideline, agreement measurement and span-level evaluation.
- [ ] ✅ Checkpoint: You should now be able to estimate annotation quality, find likely label errors, and state extraction quality per entity type with failure examples.

### Phase 4 — Search and retrieval (months 5–7)

- Learn: BM25/inverted indexes, dense embeddings, hybrid retrieval, reranking, relevance judgements, recall@k/nDCG, query/document understanding.
- Build: semantic + keyword search over a real corpus with a judged query set (including unanswerable/ambiguous queries) and measured retrieval quality.
- [ ] ✅ Checkpoint: You should now be able to prove whether a search failure is indexing, retrieval, ranking or query understanding — and improve it with a measured change.

### Phase 5 — Generation, LLMs and multilingual robustness (months 7–10)

- Learn: seq2seq/LLM extraction and summarisation, structured outputs, human evaluation rubrics, multilingual evaluation, hallucination/grounding checks, cost/latency routing between small models and LLMs.
- Build: one generative/extraction feature evaluated against your classical/encoder system on the same golden set, in at least two languages or dialects if your target market needs it.
- [ ] ✅ Checkpoint: You should now be able to choose rules/classical/encoder/LLM per task with evidence, and report quality per language/slice rather than one blended score.

### Phase 6 — Production and portfolio (months 9–12, overlapping)

- Deploy one system with monitoring (drift, new templates/languages), polish the three projects, practise NLP system-design and error-analysis interviews.
- [ ] ✅ Checkpoint: A stranger can run each project, see sliced metrics and failures, and you can defend every threshold, split and model choice.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) (Hugging Face Learn, DeepLearning.AI) + the free courses/books below + official docs ([source bank](../../shared/sources/docs.md#official-docs)), building the three projects.
- **Fastest path:** spaCy course + one transformer fine-tuning project with a classical baseline, then extraction or search (whichever your target jobs name), then interview prep.
- **Deep path:** CS224N assignments, Jurafsky & Martin chapters, a multilingual or low-resource project, and a public dataset/evaluation contribution.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs) and [books](../../shared/sources/books.md#books) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & books

- [Stanford CS224N — Natural Language Processing with Deep Learning](https://web.stanford.edu/class/cs224n/) — free slides/assignments (public videos from the 2024 offering; current-term videos are enrolled-only) · intermediate–advanced · English · a university term, part-time over months · the reference course: word vectors, neural nets, attention/transformers, LLM evaluation, with assignments that force implementation · Phases 2–5.
- [Speech and Language Processing (Jurafsky & Martin, 3rd ed. draft)](https://web.stanford.edu/~jurafsky/slp3/) — free online draft (2026 release checked) · intermediate–advanced · English · a textbook, read selectively · tokens, n-grams, classification, embeddings, transformers, IR/RAG, translation, sequence labelling and parsing in one evolving draft; chapters are dated releases, check the version · Phases 1–5, reference.
- [NLP Course For You (Elena Voita)](https://lena-voita.github.io/nlp_course.html) — free · intermediate · English · lecture-blogs plus notebooks, weeks part-time · unusually clear visual lectures on embeddings, classification, language modelling, seq2seq/attention and transfer learning, with research-thinking prompts; material from 2020–2022, concepts durable, model names dated · Phases 1–3.
- [Advanced NLP with spaCy (free course)](https://course.spacy.io/en/) — free · beginner–intermediate · English · 4 chapters, a few evenings · hands-on pipelines, rule+statistical extraction, custom components and training a model; the fastest route to production-shaped NLP code · Phases 1–3.

### Concepts & explainers

- [The Illustrated BERT, ELMo, and co. (Jay Alammar, 2018; video update 2021)](https://jalammar.github.io/illustrated-bert/) — free · beginner–intermediate · English · ~45 min · dated 2018 and still the clearest visual story of transfer learning in NLP: embeddings → contextual embeddings → fine-tuning; pair with CS224N for depth · Phase 2.
- [Sebastian Ruder — blog](https://www.ruder.io/) — free · intermediate–advanced · English · per post, dip in selectively · research synthesis on multilingual NLP, transfer learning, instruction tuning and evaluation, including conference primers; check post dates, the field moves fast · Phases 3–6.

### Libraries, data quality & search tooling

- [spaCy 101 — usage documentation](https://spacy.io/usage/spacy-101) — free/open source · beginner–intermediate · English · an afternoon, then reference · tokenisation, POS/parsing, NER, rule matching and training explained with examples; production-oriented NLP without research-software friction · Phases 1–3.
- [fastText](https://fasttext.cc/) — free/open source · intermediate · English (docs) · an afternoon · lightweight text classification and embeddings that run on CPU/mobile; the baseline that often beats a transformer on cost/latency for routing/classification · Phases 1–2.
- [SentencePiece (GitHub)](https://github.com/google/sentencepiece) — free/open source · intermediate–advanced · English · a day to train/inspect a tokeniser · BPE/unigram subword tokenisation trained from raw text, language-independent; understanding it explains half of multilingual NLP bugs · Phases 2, 5.
- [Gensim — topic modelling](https://radimrehurek.com/gensim/) — free/open source · intermediate · English · a weekend project · LDA/LSA topic modelling and similarity at scale; dated as a frontier tool, still useful for corpus exploration and classical baselines · Phases 1, 4.
- [cleanlab documentation](https://docs.cleanlab.ai/stable/index.html) — free/open source · intermediate · English · an afternoon on your dataset · automated label-error, outlier and duplicate detection from model outputs, including sequence labelling; data quality as a measurable step, not a hope · Phase 3.
- [Pyserini (GitHub)](https://github.com/castorini/pyserini) — free/open source · intermediate–advanced · English · days to reproduce a run · reproducible sparse (BM25/Lucene) and dense retrieval with prebuilt indexes and evaluation scripts; learn search evaluation properly instead of vibes · Phase 4.
- [Rasa documentation](https://rasa.com/docs/) — free/open source core, paid platform · intermediate · English · a weekend prototype · conversational AI with progressive control: natural-language skills plus deterministic guarantees, chat and voice; useful where dialogue state and escalation matter more than free-form chat · Phase 5.

Annotation platforms and embedding benchmarks are covered on the [Data Annotation / AI Trainer](../data/data-annotation-ai-trainer.md) and [RAG / Search Engineer](../product-engineering/rag-search-engineer.md) pages — use those listings rather than duplicates here. Start with the spaCy course, a classical baseline and Project 1.

</details>

## Tools & stack

- **Core:** Python, PyTorch, Hugging Face Transformers/Datasets (see [source bank](../../shared/sources/docs.md#official-docs)), spaCy, scikit-learn ([source bank](../../shared/sources/docs.md#official-docs)).
- **Classical/search:** TF-IDF/fastText baselines, BM25 (Lucene/Elasticsearch-class engines, Pyserini for research), vector stores for dense retrieval, rerankers.
- **Data:** annotation tools with agreement measurement, label-error detection, dataset versioning, PII redaction.
- **Evaluation:** sliced metric reports, golden/regression sets, human-eval rubrics, per-language dashboards.
- **Production:** batch/streaming inference, caching, drift monitoring, cost/latency per 1,000 documents.

## Projects to build

For every project publish: task schema, data/source and licence, splits, classical baseline, metrics sliced by class/language/source, failure examples, cost/latency, and how to run it.

### 1. Beginner — Text classifier with a classical-vs-neural comparison

Classify tickets/reviews/documents with TF-IDF/fastText and a fine-tuned transformer on identical splits.

- Acceptance criteria: leakage-safe splits; macro/micro F1 with per-class slices; latency/cost per 1,000 documents for both systems; error taxonomy with examples (negation, sarcasm, short text, other language); a written recommendation for a stated budget.
- Proves to an employer: you choose models by evidence, not fashion.

### 2. Intermediate — Information extraction with annotation quality

Extract entities/fields from messy documents with a written annotation guideline and measured agreement.

- Acceptance criteria: guideline with edge cases; inter-annotator agreement reported; span-level precision/recall/F1 per entity type; label-error check run and acted on; long-document and OCR/noise handling stated; failure slices (rare entities, overlapping spans, new templates).
- Proves: data craft and extraction rigour — the core of applied NLP hiring.

### 3. Portfolio — Search or multilingual system with judged evaluation

Hybrid sparse+dense search (or a multilingual classifier/extractor) evaluated on a judged set you built, deployed with monitoring.

- Acceptance criteria: judged queries/cases including ambiguous and unanswerable ones; recall@k/nDCG or per-language F1 reported with variance; hybrid vs sparse-only vs dense-only ablation; drift/failure monitoring plan with a regression set; cost/latency budget measured; design doc on alternatives (rules/classical/encoder/LLM).
- Proves: job-level judgement across retrieval, evaluation and production.

## GitHub repos to study

Study these as engineering artefacts — pipelines, tests, evaluation scripts — not as copy-paste sources. (Links above; not repeated here.)

- SentencePiece: tokeniser training, normalisation and language-independence trade-offs.
- Pyserini: reproducible retrieval runs, prebuilt indexes and evaluation discipline.
- cleanlab: how label-quality estimation is implemented and tested.
- spaCy ecosystem examples: pipeline components and training configs; contribute a docs/fix PR to one repo you use.

## Certifications: worth it or skip?

Mostly skip. Employers screen on extraction/search quality, annotation/evaluation rigour and shipped text systems. A cloud-provider AI/NLP certification is worth it only when target employers explicitly ask for it and you will use that stack; verify the exam is current on the provider's official page before paying. Skip generic "NLP certificates" with no assessed project on real text.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `NLP engineer, natural language processing engineer, ML engineer (NLP), search/relevance engineer, applied scientist (NLP)`. Read 20 postings and tally tasks (classification? extraction? search? dialogue?) — specialise accordingly.
- **CV/LinkedIn keywords (only ones you can defend):** NLP, transformers, BERT/encoder fine-tuning, text classification, NER, information extraction, semantic search, embeddings, BM25, hybrid retrieval, reranking, spaCy, PyTorch, annotation/agreement, multilingual NLP, evaluation.
- CV bullets should carry measured numbers: F1 vs baseline with slices, extraction quality per entity, retrieval recall improvement, latency/cost per 1,000 documents, languages covered.
- **Interview topics and example question types:**
  - Design: "Extract structured fields from 2M contracts in 6 languages." (Schema, annotation, chunking, encoder vs LLM, evaluation, drift.)
  - Debugging: "NER F1 dropped after a tokeniser/model change." (Offsets, subword alignment, label schema, slice analysis.)
  - Metrics: "Accuracy is 96% but users complain." (Imbalance, macro F1, thresholds, slice/cost analysis.)
  - Trade-offs: "Rules vs TF-IDF vs encoder vs LLM for ticket routing at this volume/latency?"
  - Search: "Users say search is bad. How do you measure and fix it?" (Judged queries, recall vs ranking, hybrid ablation.)
  - Coding: implement TF-IDF classification, span evaluation, or a tokeniser-aware label alignment, live with tests.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured language outcome, not a model. Productised offers that fit this role:

- **Document extraction sprint:** fields/entities from invoices/contracts/forms with annotation guideline, span-level quality report and human-review queue for low-confidence cases.
- **Ticket/email routing system:** classical-or-encoder classifier with per-class metrics, thresholds and escalation rules; priced against volume and error cost.
- **Search relevance audit:** judged query set, sparse/dense/hybrid ablation, prioritised fix list for an existing search product.
- **Multilingual expansion pack:** evaluate and adapt an existing NLP system to a new language, with per-language quality reporting.
- Put data ownership, PII handling, annotation responsibility and quality thresholds in writing before building.

</details>

## Career progression

Typical growth: junior NLP/ML engineer → NLP engineer (owns language systems) → senior/staff (owns search/extraction platform, evaluation strategy) → ML architect, [LLM Engineer](llm-engineer.md), [RAG / Search Engineer](../product-engineering/rag-search-engineer.md), engineering manager, or founder. Adjacent moves: [Deep Learning Engineer](deep-learning-engineer.md) (training depth), [AI Research Scientist](ai-research-scientist.md) (publishable novelty), [Speech & Audio AI Engineer](speech-audio-ai-engineer.md) (voice interfaces). Seniority here is judgement about data, language coverage and error costs.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Transformer-first, baseline-never: no TF-IDF/fastText/BM25 comparison, so cost/latency/quality trade-offs are unknown.
- Random splits over templated/duplicated documents, leaking the test set into training.
- One blended F1 hiding rare-class, per-language or per-source failures.
- Annotation without guidelines or agreement measurement — inconsistent labels capped as "model error".
- Ignoring tokenisation: numbers, accents, scripts and subword label alignment treated as details.
- English-only evaluation for a multilingual product.
- LLM extraction with no golden set, span checks or grounding — fluent, wrong, and unmeasured.
- Portfolio of sentiment demos with no slices, failures, cost or README.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
