# AI QA, Evaluation & Red Teamer

> Category: **Safety & governance** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Safety & governance](README.md) › **AI QA, Evaluation & Red Teamer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Tries to break AI systems before users or attackers do: test sets, jailbreaks, bias checks, regression suites and clear severity reporting. The craft is measurement under adversarial pressure — designing tests whose results a product team can trust enough to ship, delay or roll back.

| Question | Answer |
|---|---|
| Best for | Systematic, sceptical testers who like finding failure modes, quantifying them, and writing findings engineers can act on. Security/QA/eval backgrounds all feed in. |
| Not for you if | You want to build the product/model itself, do alignment research (see [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md)), or dislike ambiguity, statistics and saying "not ready to ship". |
| Coding level | Medium — Python scripting, APIs, test harnesses, data analysis; more for automation-heavy teams. |
| Maths level | Low–Medium — sampling, agreement, confidence intervals, base rates, judge calibration. |
| Difficulty | Medium–Hard — finding one jailbreak is easy; proving coverage, severity and regression-freedom is hard. |
| Realistic time to job-ready | 4–9 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **Mid–High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Prompt Engineer](../product-engineering/prompt-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), [Cybersecurity AI Engineer](../industry-specialists/cybersecurity-ai-engineer.md), [Data Annotation / AI Trainer](../data/data-annotation-ai-trainer.md) |

**QA/Eval/Red Teamer vs AI Safety Researcher vs Annotation/AI Trainer:** this role tests a *specific product/model/system* — test sets, attacks, regression suites, severity reports, release gates, monitoring. The [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md) studies broader safety science: alignment methods, frontier risk, training interventions. The [Data Annotation / AI Trainer](../data/data-annotation-ai-trainer.md) produces labels, demonstrations and preference data with quality control. Evaluators may design annotation tasks and use annotators, but their deliverable is trustworthy measurement and risk findings, not training data volume.

## What this role does day to day

- **Threat and failure modelling:** with product/security, enumerate what could go wrong — misuse, jailbreaks, prompt injection, data leakage, bias, hallucination in high-stakes flows, tool misuse, over-refusal. Artifact: test plan mapped to risks and release criteria.
- **Test-set design:** golden sets from real cases, adversarial sets, edge/boundary cases, multilingual and accessibility slices; labelling guidelines and adjudication. Artifact: versioned datasets with provenance and contamination controls.
- **Automated evaluation:** assertions, classifiers, LLM-as-judge with human calibration, regression suites in CI for prompt/model/retrieval changes. Artifact: eval report with confidence caveats, not a single score.
- **Red teaming (authorised only):** manual and automated attacks within agreed scope/rules of engagement — jailbreaks, injection via documents/tools, multi-turn escalation, encoding/obfuscation, agent/tool abuse. Artifact: reproducible findings with severity, impact and suggested mitigations.
- **Bias and robustness audits:** slice performance by user group/language/dialect/task difficulty; perturbation and paraphrase robustness; false-refusal measurement alongside harmful-compliance measurement.
- **Release gating and monitoring:** ship/no-ship criteria, canary evaluation, production sampling, feedback/incident triage, regression tracking after model/provider changes.
- **Reporting and negotiation:** severity-ranked findings, reproduction steps, affected users, residual risk; pushing back on launches with evidence, accepting documented risk when owners choose it. Stakeholders: product, AI/ML engineers, security, legal/policy, support, trust & safety.

## Skills map

### Must have — and what "good" looks like

- **Evaluation design:** construct validity (are you measuring the real risk?), sampling, labelling guidelines, inter-rater agreement, confidence intervals. "Good" = you can say what your eval cannot detect.
- **LLM system literacy:** prompts/context, RAG, tools/agents, structured outputs, sampling, guardrails — enough to attack and test the system as built, not the model in isolation.
- **Adversarial testing:** jailbreak/injection taxonomies, multi-turn attacks, indirect injection, data-exfiltration paths, tool-abuse scenarios. "Good" = findings reproduce, generalise beyond one prompt, and map to a fix.
- **Python and test automation:** API clients, harness code, dataset handling, analysis notebooks/scripts, CI integration. "Good" = another engineer can re-run your suite and get comparable results.
- **Statistics for judgement:** base rates, false positives/negatives, judge calibration, significance vs practical importance, benchmark contamination.
- **Clear severity reporting:** impact, likelihood, affected population, reproduction, mitigation, residual risk — in language product and legal can decide on.

### Should have

- Security fundamentals: OWASP-style threat modelling, auth/permissions, secrets, responsible disclosure.
- Guardrail evaluation: input/output classifiers, refusal behaviour, over-refusal costs, latency/false-positive trade-offs.
- Domain risk literacy for your sector (health, finance, education, elections) and applicable regulation.
- Human-factors thinking: how UI, defaults and trust cues change real-world harm.

### Nice to have

- Benchmark research literacy: reading eval papers critically, reproducing public benchmarks.
- Adjacent depth from [Cybersecurity AI Engineer](../industry-specialists/cybersecurity-ai-engineer.md) or [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md).

### Keywords from real job posts

`AI red teaming, LLM evaluation, AI QA, model evaluation, adversarial testing, jailbreak, prompt injection, evals, trust and safety, AI assurance, bias audit`

## Prerequisites

- AI literacy plus careful reasoning; basic Python/scripting — see [Foundations](../../shared/foundations.md).
- Spreadsheet/data-analysis comfort; basic statistics.
- Ethics and authorisation discipline: only test systems you own or are explicitly authorised to test, within scope.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — AI Red Teaming](https://roadmap.sh/ai-red-teaming) — an interactive topic map with progress tracking; it covers the red-teaming half of this role; the evaluation/QA half is only in our roadmap below. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week.

### Phase 1 — Failure taxonomy and manual testing (weeks 1–4)

- Learn: hallucination, bias, injection, leakage, over-refusal, tool misuse; severity thinking; responsible testing boundaries.
- Build: structured manual test of an AI system you own/may test, with reproducible findings.
- [ ] ✅ Checkpoint: You should now be able to classify failures by severity, affected users and likely root-cause layer.

### Phase 2 — Golden sets and automated evals (weeks 5–9)

- Learn: dataset design, labelling guidelines, assertions, metrics, LLM-as-judge design/calibration, regression suites.
- Build: golden set (100+ cases with slices) + automated harness scoring two system versions.
- [ ] ✅ Checkpoint: You should now be able to defend your sample, your judge's agreement with humans, and what change your suite would miss.

### Phase 3 — Red teaming craft (weeks 10–15)

- Learn: jailbreak/injection techniques, multi-turn escalation, indirect/tool injection, automated attack tooling, rules of engagement.
- Build: authorised red-team exercise against your own test system with attack log, success rates by category and mitigations retested.
- [ ] ✅ Checkpoint: You should now be able to show attack success rate before/after a mitigation, with false-refusal cost measured too.

### Phase 4 — Bias, robustness and benchmark literacy (months 4–6)

- Learn: slice analysis, perturbation robustness, benchmark design/contamination, public safety benchmarks and their limits.
- Build: bias/robustness audit across languages/groups/task difficulties with statistical caveats.
- [ ] ✅ Checkpoint: You should now be able to distinguish a real disparity from sampling noise, and state the audit's blind spots.

### Phase 5 — Release gates, guardrails and monitoring (months 6–8)

- Learn: ship criteria, canary/shadow evaluation, production sampling, incident triage, guardrail tuning, regression after provider changes.
- Build: CI eval gate + monitoring dashboard for a sample AI feature, with seeded regression detection.
- [ ] ✅ Checkpoint: You should now be able to run a release decision meeting from your eval report: ship, ship with mitigations, or block — with residual risk explicit.

### Phase 6 — Portfolio and job readiness (months 7–9, overlapping)

- Polish reports/suites, publish methods (never unauthorised attack data), practise threat-modelling interviews.
- [ ] ✅ Checkpoint: A reader can re-run your suites, see severity judgement, and trust your numbers' caveats.


### Detail check (added after comparing with the roadmap.sh topic map)

- Access-level matrix (black/grey/white box): state what claims each level can and cannot support.
- Responsible-disclosure template: reproduction, impact, severity, mitigation, retest.
- Successful attacks become a permanent regression corpus run continuously — not a one-off exercise.

## Three ways to learn this role

- **Free-only path:** Open-source eval/red-team tools and benchmarks below + [source bank governance](../../shared/sources/governance.md#governance) and [research](../../shared/sources/research.md#research), testing only your own systems.
- **Fastest path:** Golden set + automated harness (Project 2), then red-team tooling on your own app, then reporting/gating.
- **Deep path:** Benchmark papers, threat frameworks, guardrail internals, contribute test cases/tooling to an open-source eval project.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared sources are curated once in the [source bank](../../shared/source-bank.md) — OWASP GenAI, NIST AI RMF and EU AI Act material are in [governance](../../shared/sources/governance.md#governance); Ragas is in [official docs](../../shared/sources/docs.md#official-docs); lm-evaluation-harness is in [research](../../shared/sources/research.md#research). promptfoo is already curated elsewhere in this Atlas — use it from there rather than duplicating. Role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase. **Authorisation note: use attack tooling only on systems you own or are explicitly authorised to test.**

### Evaluation frameworks & benchmarks

- [Inspect AI (UK AI Security Institute)](https://inspect.aisi.org.uk/) — free/open source (model API use paid) · intermediate · English · a weekend for tutorial + first eval · composable datasets/solvers/scorers/agents with log viewing; a serious framework for reproducible evals · Phases 2, 5.
- [OpenAI Evals (GitHub)](https://github.com/openai/evals) — free/open source (API use paid) · intermediate · English · an afternoon to run/write an eval · framework + registry pattern for model/system evals; note hosted eval products now exist, so treat repo specifics as evolving · Phase 2.
- [Stanford HELM (GitHub)](https://github.com/stanford-crfm/helm) — free/open source · intermediate–advanced · English · read selectively over days · holistic multi-metric evaluation thinking (accuracy, calibration, robustness, fairness, toxicity, efficiency). Dated/maintenance caveat: project entered maintenance mode in 2026 per its README — learn the method, check status before building on it · Phase 4.
- [MLCommons AILuminate](https://mlcommons.org/benchmarks/ailuminate/) — free to read, benchmark access varies · intermediate · English · 1–2 hours · consensus safety/jailbreak benchmark family across hazard categories; teaches taxonomy and grading-rubric design · Phases 4–5.
- [DeepEval — Red teaming introduction (Confident AI docs)](https://deepeval.com/docs/red-teaming-introduction) — free docs/open-source core, paid platform · intermediate · English · 1–2 hours · practical bridge from unit-style LLM tests to red-team scans and metrics · Phases 2–3.

### Red-team tooling & attack benchmarks

- [garak — LLM vulnerability scanner (NVIDIA, GitHub)](https://github.com/NVIDIA/garak) — free/open source (target API use may cost) · intermediate · English · an afternoon for first scan · probes/detectors for hallucination, leakage, injection, jailbreaks and more; learn probe design, not just scanning · Phase 3.
- [Microsoft PyRIT (GitHub)](https://github.com/microsoft/PyRIT) — free/open source · intermediate–advanced · English · a weekend · targets/attacks/converters/scorers framework from Microsoft's AI red team, including multi-turn strategies; match docs/notebooks to installed version · Phase 3.
- [JailbreakBench (GitHub)](https://github.com/JailbreakBench/jailbreakbench) — free/open source · intermediate–advanced · English · an afternoon to explore artifacts · open jailbreak robustness benchmark with behaviours, artifacts and scoring discipline. Dated: NeurIPS 2024 benchmark — check for updates · Phases 3–4.

### Threat frameworks, guardrails & safeguards

- [MITRE ATLAS](https://atlas.mitre.org/) — free · intermediate · English · read selectively, revisit per threat model · ATT&CK-style tactics/techniques/case studies for AI systems; structure for threat modelling and finding classification. Living framework — check current release · Phases 1, 3, 5.
- [Google — Secure AI Framework (SAIF)](https://www.saif.google/why-saif) — free · beginner–intermediate · English · 1 hour · risk/control framing for securing AI systems; useful for turning findings into proportionate controls. Introduced 2023 and evolving — check current guidance · Phases 1, 5.
- [Meta Purple Llama (GitHub)](https://github.com/meta-llama/PurpleLlama) — free/open source evals; safeguard models under Llama licences · intermediate–advanced · English · a weekend selectively · Llama Guard/Prompt Guard safeguards plus CyberSecEval benchmarks in one umbrella; check each component's licence · Phases 3, 5.
- [Guardrails AI (official repo)](https://github.com/guardrails-ai/guardrails) — free/open source · intermediate · English · an afternoon · input/output validators and on-fail actions; the hosted docs were retired, so the repo README is now the getting-started reference — evaluate guardrails by false-positive/latency cost as well as catch rate · Phase 5.
- [NVIDIA NeMo Guardrails — Python APIs overview](https://docs.nvidia.com/nemo/guardrails/run-guardrailed-inference/using-python-apis/overview) — free/open source library, paid hosted options · intermediate–advanced · English · an afternoon · programmable rails (content safety, jailbreak, topic, PII) and their integration points; APIs evolve — match docs to installed version · Phase 5.

Start with a golden set and a failure taxonomy. Attack tooling without measurement produces anecdotes, not assurance.

</details>

## Tools & stack

- **Eval harnesses:** Inspect/OpenAI-Evals/DeepEval-class frameworks, assertions, calibrated LLM judges, dataset versioning, CI gates.
- **Red-team tooling:** garak/PyRIT-class scanners and attack frameworks, manual multi-turn testing, attack logs with reproduction.
- **Benchmarks/taxonomies:** HELM/AILuminate/JailbreakBench-class references, MITRE ATLAS threat mapping, OWASP/NIST via the [source bank](../../shared/sources/governance.md#governance).
- **Guardrails under test:** classifier guards (Purple Llama-class), validator frameworks (Guardrails/NeMo-class) measured for catch rate, false positives, latency.
- **Analysis/reporting:** Python, spreadsheets/notebooks, slice dashboards, severity-ranked issue tracking.

## Decision heuristics

- Test the system as deployed — prompts, retrieval, tools, guardrails, UI — not the base model in isolation.
- Report rates with denominators and slices; a single dramatic failure and a 30% failure rate demand different decisions.
- Pair every harmful-compliance metric with over-refusal/usefulness, or the safest system will be the useless one.
- Calibrate judges against humans per risk category; agreement on easy cases hides disagreement where it matters.
- Prefer reproducible, generalising findings over exotic one-off jailbreaks; severity follows impact × likelihood × reach.
- Retest mitigations and state residual risk; "fixed" without retest is a claim, not evidence.

## Projects to build

For every project publish: system under test (your own/authorised), scope/authorisation, dataset provenance, method, metrics with caveats, failure cases, mitigations retested. Never publish unauthorised targets or sensitive attack data.

### 1. Beginner — Red-team report with reproducible failures

Authorised test of your own AI app/model setup across misuse, injection, leakage and over-refusal categories.

- Acceptance criteria: written scope/rules of engagement; each finding reproduces from recorded steps; severity rated with impact/likelihood rationale; at least one mitigation implemented and retested; false-refusal cases included so "block everything" is not scored as success.
- Proves to an employer: disciplined adversarial testing and actionable reporting.

### 2. Intermediate — Golden test set and regression suite

Versioned eval suite for an AI feature, wired into CI, with calibrated judging.

- Acceptance criteria: 100+ cases with slices (difficulty, language, risk category) and labelling guidelines; judge/human agreement measured and reported; suite catches a seeded regression (prompt/model change) and passes a genuine fix; results reported with confidence caveats and known blind spots; dataset contamination/provenance documented.
- Proves: measurement craft teams can gate releases on.

### 3. Portfolio — Bias/robustness audit with release-gate recommendation

Audit across user groups/languages/perturbations, ending in a ship/mitigate/block recommendation.

- Acceptance criteria: slice metrics with sample sizes and uncertainty; perturbation/paraphrase robustness measured; harmful-compliance and over-refusal both quantified; findings mapped to a threat/risk framework (ATLAS/OWASP/NIST-class); mitigations prioritised by risk reduction per cost; residual-risk statement a product owner could sign.
- Proves: assurance judgement — the senior version of this role.

## GitHub repos to study

Study harness design, scoring code and dataset discipline. (Links above; not repeated here to keep one canonical listing per source.)

- Inspect/OpenAI Evals/DeepEval: task/dataset/scorer abstractions and log/report design.
- garak/PyRIT: probe/attack/converter/scorer composition and result handling.
- JailbreakBench/HELM: benchmark construction, judge design and contamination controls.
- Purple Llama/Guardrails/NeMo: safeguard placement and validator/on-fail design.

## Certifications: worth it or skip?

Selectively worth it: security/QA/governance certifications help where employers screen for them (regulated industries, security-leaning teams), and AI-governance credentials can help for assurance roles — check current exam names/scope before paying, they change. Demonstrated suites, audits and severity judgement usually outweigh certificates. Skip "AI red team" certificates with no assessed, reproducible testing.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI red teamer, LLM evaluation engineer, AI QA, model evaluation, trust and safety, AI assurance`. Tally 20 postings: coding depth, security vs eval emphasis, domain regulation.
- **CV/LinkedIn keywords (only ones you can defend):** LLM evaluation, red teaming, adversarial testing, prompt injection, jailbreak testing, golden sets, LLM-as-judge calibration, regression testing, bias audit, robustness, guardrails, MITRE ATLAS, OWASP GenAI, Python, CI eval gates, severity reporting.
- CV bullets carry numbers: attack success rate reduction, judge agreement, regression detection, slice disparities found/fixed, release gates operated. Never disclose unauthorised targets or confidential findings.
- **Interview topics and example question types:**
  - Threat modelling: "Red-team this support agent with tools and document retrieval. Scope, attacks, severity, mitigations?"
  - Eval design: "Design an eval for medical-advice refusal that also measures over-refusal."
  - Statistics: "Judge agrees with humans 80%. Ship the gate? What else do you check?"
  - Trade-offs: "Guardrail catches more attacks but doubles false refusals and latency. Decide."
  - Conflict: "Product wants to launch; your suite shows a severe reproducible failure. What do you do?"
  - Practical: build/run a small eval or attack suite live, with reporting.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell assurance with explicit scope and authorisation:

- **AI red-team sprint:** authorised, scoped testing of a client's AI feature; severity report, reproduction, mitigations retested.
- **Eval suite build:** golden sets, calibrated judges, CI regression gates and release criteria for a product team.
- **Bias/robustness audit:** slice analysis and remediation priorities for a defined system/population.
- **Pre-launch assurance review:** threat model, test evidence review, residual-risk statement. Not legal advice unless qualified.
- Put authorisation, data handling, disclosure and retest terms in writing before touching a system.

</details>

## Career progression

AI QA/eval/red teamer → senior (owns eval strategy/release gates) → AI assurance/trust & safety leadership, [Cybersecurity AI Engineer](../industry-specialists/cybersecurity-ai-engineer.md), [AI Safety & Alignment Researcher](ai-safety-alignment-researcher.md), or evaluation-platform roles. Seniority is judgement under pressure: credible numbers, proportionate controls, and launch decisions that hold up later.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Unauthorised testing: attacking systems without explicit scope/permission — career-ending, not portfolio-building.
- Anecdote assurance: one jailbreak screenshot, no rates, slices, severity or retest.
- Judge worship: LLM-as-judge scores with no human calibration or agreement reporting.
- Measuring only harmful compliance: over-refusal and usefulness destruction invisible.
- Benchmark copying: public test sets contaminated, unrepresentative, or gamed.
- Findings without reproduction/mitigation: engineers cannot fix vibes.
- Checklist theatre: frameworks cited, no release decision changed.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
