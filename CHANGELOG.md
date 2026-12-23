# Changelog

All notable changes to AI Career Atlas are recorded here.

## Role 39: Forward Deployed Engineer — 2026-12-23

- Added [Forward Deployed Engineer](roles/product-engineering/forward-deployed-engineer.md) under Product & engineering (now 10 roles there, 39 total), closing a reader-identified gap: the Palantir-origin, customer-embedded engineering role now hired by AI labs, cloud and platform companies. Full v2 guide at the same standard as the other 38: decision card, day-to-day, proficiency-barred skills map, checkpoint roadmap, projects with acceptance criteria, interview question types, freelance offers, and explicit differentiation from AI Solutions Architect, AI Consultant, AI Sales Engineer and AI Engineer.
- 13 new verified sources (Palantir careers/docs, a16z services-led-growth essay, FDE Council comparison, dated employer postings from OpenAI, Anthropic, Google Cloud, Databricks and Microsoft, one course, one book, and its exact roadmap.sh map, verified live with matching title): 587 unique external sources, 0 duplicates. Employer postings are flagged in-page as rotating evidence.
- Counts updated everywhere they mean the current total: README (39 roles, Product & engineering 10, 587 sources), category landing pages, comparison tables (new row), `data/roles.json` (39 entries), `docs/repo-settings.md`, and the website regenerated via `scripts/build-site.py` (new guide page + index card). Historical dated entries keep their original counts.
- GitHub About description still says 38 until a maintainer updates the repository metadata (see `docs/repo-settings.md` for the exact new text).

## Weekly perfection check 1 — 2026-12-23

- Rotating external-link slice A (Building models, 11 guides): 142 unique external URLs checked live — 139 returned HTTP 200; 3 bot-blocked (403: LearnOpenCV, MIT Press Bookstore, ISO) verified alive on their official pages and kept. No dead links in the slice.
- Canonicalised 7 moved/redirected URLs to their current official homes: Weights & Biases docs (now under CoreWeave Forge), torchtune (meta-pytorch.org), Vercel AI SDK, spaCy course, Foxglove, Kornia, Deepgram.
- Fixed 3 source entries on the Machine Learning Engineer page that were formatted as bold text + bare URL instead of clickable links (Made With ML, BentoML, Evidently).
- Computer Vision and Speech & Audio guides gained the standard category/status/breadcrumb header the other 36 guides already carry; all 11 Building models guides now show Last reviewed: 2026-12-23.
- Checks: 574 unique external sources, 0 duplicates; internal links re-checked clean; `data/roles.json` parses, 38 entries matching 38 role files, all `v2-deepened`; no salary figures or affiliate links. Next slice: Data + Product & engineering.

## Website is now a full docs site — 2026-12-22

- The website no longer sends readers to GitHub after the first page: `scripts/build-site.py` now also generates an HTML page for every content Markdown file — all 38 role guides, the 6 category landing pages, shared foundations, the source bank and its 10 sections, the comparison and curation pages, and Contributing (59 pages + the home page). Internal links are rewritten to the local pages with anchors preserved (GitHub-style heading ids); GitHub remains only as a secondary "edit / view source" link and for files with no page (templates, issue templates, licence).
- Home page cards, category cards, header links and the compare tray now point to the local guide pages; search, filters, sort and compare are unchanged. Each content page carries the site header/nav, a breadcrumb, and the CC BY footer; same inline CSS family, dark/light, responsive, no external assets.
- The generator is dependency-free (its own Markdown converter for this repo's Markdown: headings, tables, nested/task lists, blockquotes, collapsible sections, fenced code) and deterministic: one command, `python3 scripts/build-site.py`, rebuilds the home page and all 59 content pages.
- Verified locally: 2,622 internal links/anchors crawled across the 60 HTML files, 0 broken; all 38 role pages render their decision card and roadmap (195 checkpoint checkboxes, matching the Markdown); no Markdown content changed and the 574 verified external sources are untouched.

## Website (GitHub Pages) — 2026-12-22

- Added a public website at https://moulayid.github.io/AI-Career-Atlas/ : a single self-contained `index.html` at the repo root (inline CSS/JS only, no external assets, works offline), generated from `data/roles.json` by `scripts/build-site.py` so weekly maintenance can regenerate it after data changes.
- Features: search, filters (category, coding level, time to job-ready, demand), sorting, and a compare tray for up to 3 roles side by side; every card links to its guide on GitHub, category cards link to the category landing pages. Dark/light friendly, responsive, accessible labels and focus states.
- README: website link added near the top; removed a duplicated "Not sure?" line left over from the reorganization (kept the version linking the comparison tables).
- No source content changed: the 574 verified external sources are untouched; the only new Markdown URL is the Atlas website itself.

## Readability reorganization — 2026-12-22

- Roles moved from a flat `roles/` folder into 6 category folders (`roles/building-models/`, `roles/data/`, `roles/product-engineering/`, `roles/business-applied/`, `roles/safety-governance/`, `roles/industry-specialists/`), each with a landing page: who the category is for, how its roles relate, role table, suggested entry role.
- README slimmed into a front door (category map with counts, start-here paths, contents); the 6 full comparison tables moved unchanged to `docs/compare-all-roles.md`; curation, status and FAQ kept in collapsible sections.
- Every role page: breadcrumb (Atlas › Category › Role), contents list, roadmap checkpoints as tickable checkboxes, and long secondary sections (learning sources, jobs/CV/interviews, freelance, common mistakes) collapsed behind expanders so the decision card, day-to-day, skills and roadmap read first.
- Source bank split by type into `shared/sources/` (courses, YouTube, books, docs, data, research, governance, blogs & newsletters, roadmaps, communities); `shared/source-bank.md` is now the index. Each external source still listed exactly once.
- No content removed: external URL set identical before/after (574 unique, 0 duplicates); 2,176 internal links re-checked clean after the move.

## Perfection audit 1 — 2026-12-22

- Re-checked all 532 external URLs live: 482 returned HTTP 200; 25 bot-blocked (403/429), 8 timeouts and several apparent 404s were verified alive via official search/fetch evidence (FDA, NIST, FTC, Kaggle, Edutopia, McKinsey, UNESCO and others) and kept. Only 2 links were truly dead and were replaced with verified official equivalents: Guardrails AI docs → official GitHub repo; BDD100K download portal → official toolkit repo (portal retired, noted in-page). Papers With Code now redirects to Hugging Face Papers, so that entry was rewritten; Exponent → Aced rebrand updated.
- Canonicalised 17 redirected URLs (OpenAI Cookbook, Dagster, DeepEval, Delta Lake, LangSmith, Mistral, OpenBB org rename, PyTorch tutorials, Weaviate, Anthropic research, CourtListener wiki, David Silver teaching, OHDSI, Gemini prompting docs, .git suffixes).
- Versioned/awkward entry points updated to current canonical docs: LeRobot (with deprecation-banner warning), Stable Baselines3, Ray RLlib/Serve `latest`, Prometheus `latest`; Stanford AI Index 2025 → 2026 edition; UK Judiciary AI guidance April 2025 → October 2025 edition.
- Added 26 verified sources to the thinnest/leanest roles (Finance +3 incl. CFPB/BIS primary sources, Cybersecurity +3, Robotics +3, Data Engineer +3, Consultant/Transformation/Marketing/Content/Speech/Computer Vision/Prompt Engineer +2 each); no padding, zero duplicates.
- Roadmaps strengthened against roadmap.sh: source bank gained a Roadmaps section; 8 roles link their exact roadmap.sh map, 7 link a clearly labelled closest match, 23 state honestly that no dedicated map exists (naming the closest where one genuinely helps). 14 roadmaps gained a "Detail check" subsection with concrete additions from the topic-map comparison, in our own words. Our roadmaps deliberately keep timings, build tasks and measurable checkpoints that a topic map cannot provide.
- Checks: 574 unique external URLs, 0 duplicates; 1,396 internal links, 0 errors; `data/roles.json` parses, 38 entries matching 38 role files, all `v2-deepened`; no salary figures or affiliate links.

## Completion pass — 2026-12-22

- Deepened the remaining 32 role guides to v2, completing the deepening programme: **all 38 roles** now carry role-specific day-to-day work, proficiency-barred skills maps, checkpoint roadmaps, projects with acceptance criteria and employer signal, interview question types, productised freelance offers, and roughly 12–14 verified role-specific sources each (422 new verified sources in this pass; 532 unique external URLs repo-wide, zero duplicate listings).
- Explicit near-neighbour differentiation on every page (e.g. Data Analyst vs Data Scientist, MLOps vs AI Platform, Prompt Engineer vs AI Automation, Safety vs Ethics/Policy vs QA/Red Teaming).
- Dated or versioned sources flagged in-page; certifications named only where verified current; no invented salary figures, statistics, or affiliate links.
- `data/roles.json`: all 38 roles now `status: v2-deepened`.
- From here the cadence is weekly perfection maintenance: link checks, stale/missing content, new sources, refinement.

## Refinement pass 1 — 2026-12-22

- Deepened six flagship role guides to v2 (AI Engineer, LLM Engineer, Machine Learning Engineer, Generative AI Engineer, AI Agent Developer, Data Scientist): role-specific day-to-day, proficiency-barred skills, checkpoint roadmaps, projects with acceptance criteria, interview question types, freelance offers, and 14 verified role-specific sources each.
- Full link audit: every external URL verified against its official page; fixed 17 broken `#blogs-newsletters` anchors; zero duplicate source listings repo-wide.
- Promoted 9 cross-role sources into the shared source bank (AI Engineering book, OpenAI Cookbook, PEFT, TRL, DSPy, Ragas, lm-evaluation-harness, Ahead of AI, Eugene Yan); role pages now link to the bank instead of re-listing them.
- `data/roles.json`: added per-role `status` field (`v2-deepened` / `v1`).

## v1 — 2026-12-22

- Launched with 38 role guides across 6 categories.
- Added shared foundations and a shared, tagged source bank (no duplicate listings).
- Added role template, curation rules, contribution system, issue/PR templates and structured data (`data/roles.json`).
- Content licensed CC BY 4.0.
