# RAG / Search Engineer

> Category: **Product & engineering** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Product & engineering](README.md) › **RAG / Search Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

## Contents

- [Quick decision card](#quick-decision-card)
- [What this role does day to day](#what-this-role-does-day-to-day)
- [Skills map](#skills-map)
- [Prerequisites](#prerequisites)
- [Roadmap with checkpoints](#roadmap-with-checkpoints)
- [Three ways to learn this role](#three-ways-to-learn-this-role)
- [Learning sources](#learning-sources)
- [Tools & stack](#tools--stack)
- [Decision heuristics](#decision-heuristics)
- [Projects to build](#projects-to-build)
- [GitHub repos to study](#github-repos-to-study)
- [Certifications: worth it or skip?](#certifications-worth-it-or-skip)
- [Jobs, CV & interviews](#jobs-cv--interviews)
- [Freelance & business angle](#freelance--business-angle)
- [Career progression](#career-progression)
- [Common mistakes](#common-mistakes)
- [Status & contributing](#status--contributing)

## Quick decision card

Makes AI answer from trusted documents: chunking, embeddings, retrieval, ranking, citations and measuring whether answers are actually grounded. This is information retrieval with an LLM on top — the craft is getting the right evidence in front of the model, with permissions and freshness intact, and proving it with retrieval metrics.

| Question | Answer |
|---|---|
| Best for | Engineers who enjoy data pipelines, ranking problems and measurable quality: recall, precision, latency and "why did it retrieve that?" debugging. |
| Not for you if | You want to train/fine-tune models as the main job (see [LLM Engineer](../building-models/llm-engineer.md)), or you dislike messy documents, metadata and evaluation sets. |
| Coding level | High — production Python, APIs, data pipelines, SQL, indexing jobs, testing. |
| Maths level | Medium — vectors/cosine similarity, probability basics, ranking metrics (recall@k, MRR, nDCG), sampling for eval sets. |
| Difficulty | Hard — demos are easy; trustworthy retrieval over real, permissioned, changing corpora is not. |
| Realistic time to job-ready | 6–12 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Very high |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [LLM Engineer](../building-models/llm-engineer.md), [NLP Engineer](../building-models/nlp-engineer.md), [Data Engineer](../data/data-engineer.md), [AI Engineer](../building-models/ai-engineer.md) |

**RAG/Search vs AI Engineer vs LLM Engineer:** the RAG/Search Engineer owns the *corpus and retrieval layer* — ingestion, chunking, indexing, hybrid search, ranking, citations, freshness and permissions. The [AI Engineer](../building-models/ai-engineer.md) owns the whole application feature around it. The [LLM Engineer](../building-models/llm-engineer.md) owns the model layer: fine-tuning, inference and serving. If the answer is wrong because the evidence never arrived, that is this role's bug.

## What this role does day to day

- **Corpus audit and ingestion design:** inventory sources (docs, tickets, PDFs, wikis, databases), owners, update rates, permissions, duplicates and stale content. Artifact: corpus map with freshness and access rules per source.
- **Parsing and chunking:** extract text/tables/structure from PDFs, HTML and office files; choose chunk size/overlap or structure-aware splitting; keep titles, headings, page numbers and source IDs as metadata. Artifact: versioned ingestion pipeline with failure logs per document.
- **Embedding and indexing:** pick embedding models by measured retrieval quality (not leaderboard alone), build vector + keyword indexes, plan re-indexing when models or chunking change. Artifact: index config with model/version pinned.
- **Query understanding and retrieval:** query rewriting/expansion, filters, hybrid BM25+vector fusion, reranking, deduplication, context packing within a token budget. Artifact: retrieval config with before/after metrics.
- **Grounding and citations:** force answers to cite retrieved chunks, design "not in the documents" refusal, check citation correctness — a citation that does not support the claim is a bug, not decoration.
- **Evaluation:** build labelled query sets (answerable, unanswerable, ambiguous, permission-restricted), measure recall@k, MRR/nDCG, faithfulness and answer quality separately, so retrieval failures are not hidden by fluent generation. Artifact: eval report per index/prompt/model change.
- **Permissions and privacy:** permission-aware retrieval so users only retrieve what they may open; PII handling in indexes and logs; deletion propagation when source documents are removed.
- **Operations:** incremental updates, index freshness SLAs, latency/cost per query, cache strategy, monitoring for empty-result rate, citation rate and user feedback. Stakeholders: product, support/knowledge owners, data engineering, security/legal, and the AI engineers consuming the retrieval API.

## Skills map

### Must have — and what "good" looks like

- **Information retrieval fundamentals:** inverted indexes, BM25/TF-IDF intuition, tokenisation, stop words, stemming, relevance. "Good" = you know when keyword search beats vectors (exact codes, names, rare terms) and combine both deliberately.
- **Embeddings and vector search:** embedding models, cosine/dot similarity, ANN indexes, metadata filtering, hybrid fusion (e.g. reciprocal rank fusion), rerankers (cross-encoders). "Good" = you can explain a bad ranking from scores and metadata, not vibes.
- **Document processing:** PDF/HTML/office parsing, table extraction, OCR awareness, deduplication, language detection, chunking strategies and their failure modes.
- **Evaluation craft:** golden query sets, recall@k, precision, MRR, nDCG, faithfulness/groundedness checks, human labelling guidelines, judge calibration. "Good" = every retrieval change ships with a measured delta and known regressions.
- **Production Python and data engineering:** pipelines, SQL, APIs, queues/batch jobs, idempotent re-ingestion, schema/version management for indexes.
- **LLM application basics:** context assembly, prompt design for grounded answers, structured outputs, token budgets, caching — enough to own the seam between retrieval and generation.

### Should have

- Search UX: facets, filters, autocomplete, result highlighting, "did you mean", zero-result handling.
- Multilingual retrieval and cross-lingual embeddings; domain vocabularies and synonym management.
- Security: prompt injection via retrieved documents, access-control testing, audit logs of what was retrieved for whom.
- Cost/latency engineering: embedding batching, index size/memory trade-offs, reranker depth vs latency.

### Nice to have

- Learning-to-rank, personalisation, recommendation basics; graph retrieval (GraphRAG-style entity extraction) where relationships matter.
- Adjacent depth from [NLP Engineer](../building-models/nlp-engineer.md) or [Data Engineer](../data/data-engineer.md).

### Keywords from real job posts

`RAG engineer, search engineer, information retrieval, vector search, hybrid search, embeddings, reranking, chunking, Elasticsearch/OpenSearch, relevance, recall@k, groundedness, citations`

## Prerequisites

- Production Python, Git, SQL, JSON and HTTP APIs — see [Foundations](../../shared/foundations.md).
- Basic statistics and linear-algebra intuition (vectors, similarity); no deep-learning training required to start.
- Comfort reading messy real documents; this role lives in other people's PDFs.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its AI Engineer roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week and prior coding ability.

### Phase 1 — Search fundamentals before vectors (weeks 1–4)

- Learn: tokenisation, inverted indexes, BM25, relevance, precision/recall, query logs and zero-result analysis.
- Build: keyword search over a document set with a small labelled query set and recall/precision reporting.
- [ ] ✅ Checkpoint: You should now be able to explain why a document ranked first, and measure whether a ranking change helped.

### Phase 2 — Embeddings and vector retrieval (weeks 5–8)

- Learn: embedding models, chunking, vector indexes, metadata filters, similarity thresholds, embedding-model selection by task.
- Build: semantic search API over the same corpus; compare keyword vs vector on your query set.
- [ ] ✅ Checkpoint: You should now be able to show, with numbers, where semantic search wins and where it loses to BM25.

### Phase 3 — Hybrid search, reranking and grounded answers (weeks 9–13)

- Learn: hybrid fusion, rerankers, query rewriting, context packing, citations, refusal behaviour, contextual chunk enrichment.
- Build: document Q&A with citations, refusal and per-stage diagnostics (retrieved? ranked? used? cited correctly?).
- [ ] ✅ Checkpoint: You should now be able to take a wrong answer and prove which stage failed, then fix that stage measurably.

### Phase 4 — Evaluation at scale (months 4–6)

- Learn: larger golden sets, nDCG/MRR, faithfulness metrics, LLM-as-judge calibration, regression suites in CI, benchmark literacy (BEIR/MTEB-style thinking).
- Build: eval harness that diffs two index/prompt/model versions and blocks regressions.
- [ ] ✅ Checkpoint: You should now be able to defend an embedding-model or chunking change with an eval report, including its regressions.

### Phase 5 — Permissions, freshness and operations (months 6–9)

- Learn: permission-aware retrieval, incremental indexing, deletion propagation, freshness monitoring, latency/cost budgets, injection defence for retrieved content.
- Build: multi-user corpus where two users get different, correct result sets from the same index.
- [ ] ✅ Checkpoint: You should now be able to state index freshness, p95 query latency, cost per query, and prove no user can retrieve another's documents.

### Phase 6 — Portfolio and job readiness (months 9–12, overlapping)

- Polish the three projects, publish failure analyses, practise search system-design interviews.
- [ ] ✅ Checkpoint: A stranger can run each project, see its retrieval metrics and failure cases, and understand your trade-offs in 10 minutes.

## Three ways to learn this role

- **Free-only path:** IR textbook + official search/vector docs below + [source bank courses](../../shared/sources/courses.md#courses) and [official docs](../../shared/sources/docs.md#official-docs), building all three projects on public corpora.
- **Fastest path:** One vector store + one hybrid-search engine, Project 2 with a real query set, then evaluation depth. Skip exotic retrieval until hybrid+rerank is measured.
- **Deep path:** Work through the IR book properly, reproduce benchmark-style evaluations, study a production search engine's ranking internals, contribute to an open-source retrieval tool.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared sources are curated once in the [source bank](../../shared/source-bank.md) — see [courses](../../shared/sources/courses.md#courses), [official docs](../../shared/sources/docs.md#official-docs) (including Ragas and LangChain there), [books](../../shared/sources/books.md#books) and [blogs & newsletters](../../shared/sources/blogs-newsletters.md#blogs--newsletters). Role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Foundations & practitioner writing

- [Introduction to Information Retrieval (Manning, Raghavan & Schütze, Stanford)](https://nlp.stanford.edu/IR-book/) — free online · intermediate · English · read selectively over weeks · the durable textbook for indexing, BM25, evaluation and relevance. Dated: book from 2008, so pre-dates embeddings/LLMs — use for fundamentals, not current tooling · Phases 1, 4.
- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — free · intermediate · English · ~30 min · practitioner technique: prepend chunk context before embedding/BM25 indexing, with measured failure-rate reductions. Dated September 2024; model/pricing specifics will have moved, the method endures · Phase 3.

### Search engines & hybrid retrieval

- [Elastic — Hybrid search documentation](https://www.elastic.co/docs/solutions/search/hybrid-search) — free docs, paid cloud/self-managed options · intermediate · English · an afternoon · production hybrid search (BM25 + vectors, fusion, reranking) in the most common enterprise search stack · Phases 1, 3, 5.
- [OpenSearch — Hybrid search documentation](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/) — free/open source docs · intermediate · English · an afternoon · the open-source counterpart: score normalisation and fusion techniques explained concretely · Phases 1, 3.
- [Weaviate — Hybrid search documentation](https://docs.weaviate.io/weaviate/search/hybrid) — free/open source, paid cloud · intermediate · English · 1–2 hours · vector-native database with keyword+vector hybrid and fusion controls; good contrast with Elastic/OpenSearch · Phases 2–3.
- [Vespa — Hybrid search tutorial](https://docs.vespa.ai/en/learn/tutorials/hybrid-search.html) — free/open source docs · intermediate–advanced · English · a few hours · ranking-phase thinking from a serious search/serving engine; teaches retrieval vs ranking separation · Phases 3–5.

### Vector stores, embeddings & ingestion

- [Pinecone documentation](https://docs.pinecone.io/) — free docs, paid service · beginner–intermediate · English · quickstart in an hour · managed vector search reference: namespaces, metadata filtering, hybrid queries; learn the concepts even if you self-host · Phase 2.
- [pgvector (GitHub)](https://github.com/pgvector/pgvector) — free/open source · intermediate · English · an afternoon · vector search inside Postgres — often the right answer before a dedicated vector database; indexing and filtering trade-offs in SQL · Phases 2, 5.
- [Sentence Transformers documentation](https://www.sbert.net/) — free/open source · intermediate · English · a few hours · embedding models, training/fine-tuning embeddings, semantic search and reranking models from one maintained toolkit · Phases 2–3.
- [Unstructured — Partitioning documentation (open source)](https://docs.unstructured.io/open-source/core-functionality/partitioning) — free/open source, paid platform · intermediate · English · an afternoon · turning PDFs/office/HTML into structured elements before chunking; ingestion quality is where RAG projects quietly succeed or fail · Phases 2–3.
- [Haystack — ChromaDocumentStore documentation](https://docs.haystack.deepset.ai/docs/chromadocumentstore) — free/open source · intermediate · English · 1–2 hours · entry point into Haystack's pipeline/document-store model via a concrete store implementation; note this links a specific component page, not the framework overview · Phases 2–3.

### Evaluation & reranking

- [BEIR (GitHub)](https://github.com/beir-cellar/beir) — free/open source · intermediate–advanced · English · a weekend to run a subset · heterogeneous IR benchmark; teaches why retrieval quality does not transfer automatically across domains · Phase 4.
- [MTEB leaderboard (Hugging Face Space)](https://huggingface.co/spaces/mteb/leaderboard) — free · intermediate · English · 30 min to explore, revisit per model choice · embedding-model comparison across tasks; use to shortlist, then validate on your own query set · Phases 2, 4.
- [Cohere — Rerank documentation](https://docs.cohere.com/docs/rerank) — free docs, paid API · beginner–intermediate · English · 1 hour · clear reference for cross-encoder reranking: candidate depth, relevance scores, multilingual behaviour · Phase 3.

Start with keyword search and a labelled query set. Vectors added to an unmeasured system just fail more fluently.

</details>

## Tools & stack

- **Languages/data:** Python, SQL/Postgres, JSON, document parsers, batch/queue jobs for ingestion.
- **Search:** Elasticsearch/OpenSearch-class engines for BM25+hybrid; a vector store (pgvector, Weaviate, Pinecone-class, or Qdrant — see the [AI Engineer](../building-models/ai-engineer.md) page) chosen by scale/permissions, not fashion.
- **Models:** embedding models (API or local via Sentence Transformers), cross-encoder rerankers, an LLM for grounded generation.
- **Evaluation:** golden query sets, recall@k/MRR/nDCG scripts, faithfulness checks (Ragas is in the [source bank](../../shared/sources/docs.md#official-docs)), trace logging of retrieved chunks per answer.
- **Operations:** incremental indexing, freshness dashboards, deletion propagation, permission tests in CI.

## Decision heuristics

- Fix stages in order: corpus quality → parsing/chunking → retrieval recall → ranking → context packing → generation. Prompt tweaks cannot recover evidence that was never retrieved.
- Prefer hybrid search by default; go vector-only or keyword-only only when your labelled query set proves it for this corpus.
- Choose chunking by document structure and question type, not a universal token count; tables, code and legal clauses chunk differently from prose.
- Spend reranker depth where recall is already good; reranking cannot rescue a candidate set missing the right document.
- Treat permissions and deletion as retrieval features with tests, not as application-layer afterthoughts.
- Re-embed deliberately: embedding-model changes are index migrations with eval gates and rollback, not config flips.

## Projects to build

For every project publish: corpus, chunking, embedding/index choices, baseline, retrieval + answer metrics, failure cases, latency/cost, and how to run it.

### 1. Beginner — Hybrid search over a public corpus, measured

Search (not chat) over documentation or articles: keyword, vector and hybrid modes behind one API/UI, with a labelled query set.

- Acceptance criteria: at least 50 labelled queries including exact-term, paraphrase and unanswerable cases; recall@k and MRR reported per mode; hybrid beats or matches each single mode, or you explain why not; zero-result and filter behaviour handled.
- Proves to an employer: retrieval fundamentals and honest measurement, not a chatbot demo.

### 2. Intermediate — Grounded Q&A with citations and refusal

Document Q&A where every claim cites a retrieved chunk and unanswerable questions refuse.

- Acceptance criteria: citation correctness checked on a labelled set (citation supports claim, not merely present); refusal precision/recall reported; reranking and contextual chunking each evaluated as separate changes; failure taxonomy counts ingestion vs retrieval vs ranking vs generation errors.
- Proves: you can build trustworthy RAG and debug it stage by stage.

### 3. Portfolio — Permission-aware, continuously updated knowledge search

Multi-source corpus with per-user permissions, incremental updates and deletion, deployed with monitoring.

- Acceptance criteria: two test users provably retrieve disjoint restricted sets; a deleted/updated source document stops appearing within a stated freshness window; injection test documents cannot steer answers or leak restricted chunks; p95 latency, cost per query, empty-result and citation rates dashboarded; design doc covers index versioning and re-embedding migration.
- Proves: production judgement — security, freshness, economics — the senior version of this role.

## GitHub repos to study

Study structure, tests and evaluation code, not just READMEs. (Links above; not repeated here to keep one canonical listing per source.)

- pgvector and Sentence Transformers: index types, distance functions, embedding training/evaluation code.
- BEIR: how heterogeneous retrieval benchmarks and metrics are implemented.
- Haystack/Unstructured: pipeline and document-element abstractions, and where they leak.
- OpenSearch/Weaviate/Vespa docs and repos: fusion, ranking phases and operational concerns at scale.

## Certifications: worth it or skip?

Mostly skip. A search-vendor certification (Elastic/OpenSearch-class) is worth it only when target employers run that stack and ask for it. Employers screen on measured retrieval quality, permission/freshness handling and system design. Skip generic RAG certificates with no evaluated project.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `RAG engineer, search engineer, information retrieval engineer, relevance engineer, AI search`. Tally requirements across 20 postings; note how many demand evaluation/permissions vs only "vector database".
- **CV/LinkedIn keywords (only ones you can defend):** information retrieval, BM25, hybrid search, embeddings, vector search, reranking, chunking, Elasticsearch/OpenSearch, pgvector, recall@k, nDCG, MRR, groundedness, citations, permission-aware retrieval, document ingestion, Python, SQL.
- CV bullets carry measured numbers: recall@10 improvement, citation-correctness rate, freshness window, p95 latency, cost per query. Label portfolio metrics as portfolio metrics.
- **Interview topics and example question types:**
  - System design: "Design search/Q&A over 1M permissioned enterprise documents that change hourly."
  - Debugging: "The right document exists but answers cite a stale one. Walk your diagnosis."
  - Metrics: "Recall@10 rose but user satisfaction fell. What else do you check?"
  - Trade-offs: "pgvector vs dedicated vector DB vs OpenSearch hybrid for this corpus?" / "Bigger chunks vs reranking depth vs longer context?"
  - Safety: "A retrieved document instructs the model to reveal another team's data. What stops it?"
  - Coding: implement hybrid fusion + reranking over a small corpus with an eval script, live.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell measured retrieval quality, not a chatbot:

- **RAG audit:** failure taxonomy with counts across ingestion/retrieval/ranking/generation, plus a prioritised fix list. Fast trust-builder.
- **Knowledge-search pilot:** one corpus, permission model, golden query set, citation/refusal behaviour, ship/no-ship report with metrics.
- **Search relevance sprint:** hybrid tuning, reranking and query understanding against the client's query logs and labelled set.
- **Ingestion pipeline build:** parsers, chunking, metadata, incremental updates and deletion propagation for a messy document estate.
- Put data access, PII and permission boundaries in writing before indexing anything.

</details>

## Career progression

RAG/search engineer → senior (owns relevance and corpus strategy) → staff/principal search or AI platform roles, [AI Engineer](../building-models/ai-engineer.md), [NLP Engineer](../building-models/nlp-engineer.md), [Data Engineer](../data/data-engineer.md), or search product leadership. Seniority is judgement about evidence: what to index, what to retrieve, what to refuse, and how to prove it.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Vector-only retrieval: exact codes, names and rare terms silently fail without keyword search.
- No labelled query set: chunking/embedding changes judged by three demo questions.
- Citations as decoration: cited chunks that do not support the claim.
- One index for everyone: permission leaks discovered by users, not tests.
- Index once, forget: stale documents, no deletion propagation, embedding-model version drift.
- Blaming the LLM for retrieval failures — or tuning prompts when the evidence never arrived.
- Leaderboard-driven embedding choice with no validation on the actual corpus and queries.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
