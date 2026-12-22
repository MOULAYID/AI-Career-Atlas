# Cybersecurity AI Engineer

> Category: **Industry specialists** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Industry specialists](README.md) › **Cybersecurity AI Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Uses AI to detect threats and automates defence, and secures AI systems themselves against prompt injection, data leakage and model abuse.

| Question | Answer |
|---|---|
| Best for | Engineers who like adversarial thinking on both sides: building detection that survives attacker adaptation, and hardening AI systems whose inputs are attacker-controlled by design. |
| Not for you if | You want ML without security operations, or security without ML evaluation discipline, or you treat a scanner score as proof of safety. See [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md) or [Data Scientist](../data/data-scientist.md) instead. |
| Coding level | High |
| Maths level | Medium |
| Difficulty | Hard |
| Realistic time to job-ready | 9–18 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | High |
| Remote potential | High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md), [Data Scientist](../data/data-scientist.md) |

**Industry specialist vs generalist, in one line:** a generalist [AI Engineer](../building-models/ai-engineer.md) or [AI Consultant](../business-applied/ai-consultant.md) optimises a feature; this specialist must also answer *what can an attacker make this system do, what will detection miss at operational alert volume, and how do we know?* Domain depth, regulation and validation burden are the job, not overhead on the job. Note the two halves: **AI for security** (detection, triage, automation) and **security for AI** (prompt injection, data leakage, model/supply-chain abuse). Strong candidates can do both; job posts often mean one — check which.

## What this role does day to day

- **Threat modelling AI systems:** assets (data, tools, credentials, model behaviour), attacker entry points (prompts, retrieved documents, tool outputs, training/feedback data), and the capability you remove to make each attack fail. Artifact: threat model with abuse cases mapped to controls and tests.
- **Detection engineering with ML:** features from logs/telemetry, anomaly and classifier models, detection-as-code with tests, coverage mapped to adversary techniques. Artifact: versioned detections with precision/alert-volume evidence.
- **Alert triage and SOC automation:** enrichment, deduplication, summarisation and routing that reduce analyst load without hiding true positives; human approval for containment actions.
- **AI-system hardening:** least-privilege tool design, permission-aware retrieval, output handling, sandboxing, rate/abuse controls, secrets management, supply-chain checks for models/data/dependencies.
- **Adversarial testing:** prompt-injection and jailbreak suites, data-poisoning/extraction tests, evasion tests for detectors — run in CI, tracked as regressions, reported with reproduction steps and severity.
- **Incident response support:** log/trace analysis, blast-radius assessment when an AI system is abused, post-incident control changes.
- **Stakeholders:** SOC/detection teams, platform/ML engineers, product (capability vs risk trade-offs), GRC/compliance, red teams, and customers asking how their data is protected.

> **Scope honesty:** test only systems you own or are explicitly authorised to test, in scope, with rules of engagement agreed in writing. This guide teaches defensive engineering and authorised evaluation; unauthorised access or abuse of third-party systems is out of scope and unlawful in most jurisdictions.

## Skills map

### Must have — and what "good" looks like

- **Security fundamentals:** identity/access, network and endpoint telemetry, logging, least privilege, secrets, supply-chain risk. "Good" = you design the AI feature so a successful prompt injection still cannot reach data or tools it should not.
- **ML evaluation under adversarial conditions:** precision at operational alert volume, time-based splits, drift and attacker adaptation, evasion testing. "Good" = you report detection performance at the threshold the SOC can staff, with missed-attack analysis.
- **LLM/agent attack literacy:** direct/indirect prompt injection, tool misuse, data exfiltration, excessive agency, insecure output handling. Start from the OWASP GenAI material in the [source bank — governance](../../shared/sources/governance.md#governance). "Good" = your mitigations are architectural (permissions, sandboxing, approval), not only prompt wording.
- **Detection engineering:** log schemas, Sigma-style portable rules, SIEM queries, detection tests with synthetic/benign data. "Good" = detections are code: versioned, tested, tuned with false-positive budgets.
- **Adversarial ML basics:** poisoning, evasion, extraction, privacy attacks — taxonomy, mitigations and their limits.
- **Incident-grade documentation:** reproduction steps, severity, affected data/tools, control changes. "Good" = another engineer can re-run your attack test and confirm the fix.

### Should have

- Secure SDLC for AI: data/model provenance, dependency scanning, signed artefacts, deployment guardrails.
- Privacy engineering: PII handling in prompts/logs, retention, redaction.
- Automation with restraint: approval gates, rollback, audit logs for agent actions.
- Regulatory awareness: security obligations that stack on AI duties in your sector (verify current requirements).

### Nice to have

- Adjacent-role skills from: [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md), [Data Scientist](../data/data-scientist.md).
- Red-team or SOC experience; CTF/lab practice on authorised targets.
- Public detection rules, eval suites or write-ups with responsible disclosure where relevant.

### Keywords from real job posts

`AI security engineer, ML security, detection engineering, LLM security, prompt injection, AI red team, security ML, GenAI security, adversarial ML`

## Prerequisites

- Strong Python and systems basics ([Foundations](../../shared/foundations.md)); networking, Linux, identity and logging fundamentals.
- ML evaluation basics ([source bank courses](../../shared/sources/courses.md#courses)) — especially precision/recall at operating thresholds.
- A home lab / authorised practice environment; never practise attacks on systems you do not own or have written permission to test.
- No single certificate is a universal gate; evidence of detections, hardening and adversarial tests carries the weight.

## Roadmap with checkpoints

> 🗺️ **Visual companion (closest match, not exact):** [roadmap.sh — Cyber Security](https://roadmap.sh/cyber-security) — an interactive topic map with progress tracking; it general security foundations; ML-specific attacks/defences are in our phases below. (Why both: see the [source bank](../../shared/sources/roadmaps.md#roadmaps).)

Timings assume ~8–12 focused hours/week and prior engineering competence.

### Phase 1 — Security and telemetry foundations (months 1–3)

- Learn: identity/access, logging and log schemas, network/endpoint telemetry, adversary technique taxonomies, least privilege.
- Build: a small lab pipeline — collect logs from systems you own, normalise them, write and test three detections.
- [ ] ✅ Checkpoint: You should now be able to explain what telemetry a detection needs, what it misses, and what false-positive volume it creates.

### Phase 2 — Detection ML with operational evaluation (months 3–6)

- Learn: anomaly detection and classification for security data, time-based splits, class imbalance, drift, alert economics.
- Build: a detector evaluated at SOC-realistic thresholds, with missed-attack and false-positive analysis.
- [ ] ✅ Checkpoint: You should now be able to state precision and alert volume at your operating threshold — and what an adaptive attacker does to both.

### Phase 3 — Securing LLM/agent systems (months 5–8)

- Learn: prompt injection (direct/indirect), tool-permission design, permission-aware retrieval, output handling, sandboxing, approval gates.
- Build: harden a tool-using assistant you built: threat model, injection test suite in CI, least-privilege tools, audit logs.
- [ ] ✅ Checkpoint: You should now be able to demonstrate an attack that worked before, the architectural change that stops it, and the test that proves it stays stopped.

### Phase 4 — Adversarial ML and AI red-teaming (months 7–10)

- Learn: poisoning/evasion/extraction/privacy attack taxonomy, scanner/eval tooling and its limits, severity reporting.
- Build: an adversarial evaluation of a model/detector with reproduction steps, severity ratings and mitigation verification.
- [ ] ✅ Checkpoint: You should now be able to distinguish a scanner finding from a demonstrated, exploitable weakness — and report only the latter as such.

### Phase 5 — Secure AI lifecycle and operations (months 9–13)

- Learn: secure design/development/deployment for AI systems, model/data supply chain, monitoring for abuse and drift, incident playbooks.
- Build: a lifecycle pack for your Phase 3 system: design review, deployment controls, abuse monitoring, incident runbook.
- [ ] ✅ Checkpoint: You should now be able to walk an auditor from threat model to controls to tests to monitoring without gaps you have to hand-wave.

### Phase 6 — Portfolio and job readiness (months 12–18, overlapping)

- Polish the three projects, publish detection/eval artefacts, practise threat-modelling and detection-design interviews.
- [ ] ✅ Checkpoint: You should now be able to present a portfolio that a SOC lead and an ML hiring manager can both read and find their questions answered.


### Detail check (added after comparing with the roadmap.sh topic map)

- Prerequisite diagnostic (networking, OS, identity) with remediation paths — do not silently assume general-security foundations.
- SIEM/SOAR/EDR-style lab: ingest, correlate, triage, and measure analyst time saved or wasted.
- Forensics/incident-response tabletop for an AI compromise. Certifications are employer-signal options, not a collection to complete.

## Three ways to learn this role

- **Free-only path:** [Source bank courses](../../shared/sources/courses.md#courses) + [governance](../../shared/sources/governance.md#governance) + the free official/tooling sources below, in your own lab. Cost: your time and modest compute.
- **Fastest path:** Phase 3 hardening project first (most GenAI-security demand), then detection evaluation, then adversarial testing. Skip scanner-only demos.
- **Deep path:** Add the taxonomy/guidance literature below, a second detection data source, and a public detection-as-code repository with tests.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [governance](../../shared/sources/governance.md#governance) (including OWASP GenAI), [courses](../../shared/sources/courses.md#courses) and [official docs](../../shared/sources/docs.md#official-docs) there rather than repeating them here. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Official guidance & taxonomies

- [NCSC — Guidelines for secure AI system development: Introduction](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development/introduction) — free · intermediate · English · 1 hour plus sections · UK national guidance framing secure design/development/deployment/operation for AI systems; the structure below follows its sections · Phases 3, 5.
- [NCSC — Secure design](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development/guidelines/secure-design) — free · intermediate · English · 1–2 hours · threat modelling and risk decisions before building; where least-privilege tool design starts · Phase 3.
- [NCSC — Secure development](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development/guidelines/secure-development) — free · intermediate · English · 1–2 hours · supply-chain, data and model provenance during build · Phase 5.
- [NCSC — Secure deployment](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development/guidelines/secure-deployment) — free · intermediate · English · 1–2 hours · deployment hardening, access control and monitoring expectations · Phase 5.
- [NIST AI 100-2e2025 — Adversarial Machine Learning taxonomy (PDF)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf) — free · intermediate–advanced · English · reference, read by section · shared vocabulary for evasion/poisoning/privacy/misuse attacks and mitigation limits (March 2025 edition); a taxonomy, not a control standard · Phase 4.
- [MITRE ATT&CK — example technique page (T1003.001)](https://attack.mitre.org/techniques/T1003/001/) — free · intermediate · English · 30 min · one concrete technique page showing how ATT&CK documents procedure, detection and mitigation; learn the format, then map your detections to techniques · Phases 1–2.
- [Cloud Security Alliance — Five Eyes agentic AI guidance analysis (PDF)](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/05/CSA_whitepaper_five_eyes_agentic_AI_guidance_analysis_20260504_v2.pdf) — free · intermediate · English · 1–2 hours · analysis of joint-agency agentic-AI guidance (privilege, design, behavioural, structural, accountability risks). Caution: the document states it was AI-assisted and not through official CSA review — verify claims against the underlying agency guidance before relying on them · Phase 5.
- [NSA/CISA/FBI — AI Data Security best practices (May 2025)](https://www.ic3.gov/CSA/2025/250522.pdf) — free · intermediate · English · an afternoon · joint-agency guidance on data supply chain, poisoning and drift across the AI lifecycle · Phases 4–5.
- [NIST SP 800-218A — Secure software development practices for generative AI (SSDF profile)](https://www.nist.gov/publications/secure-software-development-practices-generative-ai-and-dual-use-foundation-models-ssdf) — free · intermediate–advanced · English · reference · auditable SSDF practices/tasks for model producers and acquirers · Phase 5.

### Adversarial testing tooling

- [PyRIT — Python Risk Identification Tool (GitHub)](https://github.com/Azure/PyRIT) — free/open source · intermediate–advanced · English · hours to explore · red-teaming automation framework for generative AI; note the project home has moved in the past — verify the current canonical repository before depending on it · Phase 4.
- [Adversarial Robustness Toolbox (GitHub)](https://github.com/Trusted-AI/adversarial-robustness-toolbox) — free/open source · advanced · English · reference plus examples · evasion/poisoning/extraction attacks and defences for ML models; use to learn attack mechanics on your own models · Phase 4.
- [DeepLearning.AI — Red Teaming LLM Applications](https://www.deeplearning.ai/courses/red-teaming-llm-applications) — free for a limited time · beginner · English · ~1.5 hours · manual + automated LLM red-teaming with a full assessment walkthrough, bridging guidance to tooling · Phases 3–4.

### Detection engineering

- [Sigma rules repository (GitHub)](https://github.com/SigmaHQ/sigma) — free/open source · intermediate · English · browse per rule · community portable detection rules in Sigma format; study rule structure, ATT&CK tagging and false-positive notes · Phases 1–2.
- [Wazuh — Sigma rules documentation](https://documentation.wazuh.com/5.0/user-manual/wazuh-indexer/wazuh-sigma-rules.html) — free · intermediate · English · 1–2 hours · how Sigma rules are used in an open SIEM/XDR stack; versioned docs — check they match your Wazuh version · Phase 2.
- [Wazuh — Rules documentation](https://documentation.wazuh.com/5.0/user-manual/data-analysis/rules.html) — free · intermediate · English · 1–2 hours · native detection-rule structure and tuning in the same stack; pair with the Sigma material above · Phase 2.

Start with one threat model, one hardened system, and one detector evaluated at operational volume. A scanner report is rarely the bottleneck; architectural controls and honest evaluation are.

</details>

## Tools & stack

- **Detection:** SIEM/log platform, Sigma-style portable rules, detection tests in CI, ATT&CK coverage mapping (ATLAS for AI-specific techniques — see the QA/Red Teamer guide).
- **ML:** Python, scikit-learn/PyTorch via the [source bank — official docs](../../shared/sources/docs.md#official-docs); time-based evaluation harnesses.
- **LLM/agent security:** permission-aware retrieval, tool sandboxing/approval, injection test suites, trace/audit logging, abuse rate controls.
- **Adversarial testing:** PyRIT-style red-teaming tooling plus your own targeted tests; ART-style attacks on your own models.
- **Lifecycle:** dependency/model/data provenance, signed artefacts, secrets management, incident runbooks.

## Projects to build

For every project publish: threat model or detection goal, data/telemetry, evaluation design, operating-point results, limitations, and reproduction steps. Test only systems you own or are authorised to test. That pack is your evidence.

### 1. Beginner — Detection-as-code lab

Build a log pipeline from systems you own, write versioned detections mapped to adversary techniques, and test them with benign and synthetic-attack data.

- Acceptance criteria: detections in Git with tests; false-positive volume measured on benign data; coverage map with explicit gaps; tuning changes justified by data.
- Proves to an employer: detection engineering discipline, not only model training.

### 2. Intermediate — Hardened tool-using AI assistant

Build an assistant with retrieval and tools, then harden it: threat model, least-privilege tools, permission-aware retrieval, injection suite in CI, approval for irreversible actions, audit logs.

- Acceptance criteria: at least three demonstrated attacks (including indirect injection via retrieved content) fixed architecturally and regression-tested; secrets/data boundaries tested; abuse monitoring and incident runbook included.
- Proves: security-for-AI engineering — the fastest-growing half of this role.

### 3. Portfolio — Detector plus adversarial evaluation

Combine both halves: an ML detector evaluated at operational alert volume, plus an adversarial evaluation (evasion/poisoning/extraction or LLM abuse, as fits) with severity-rated findings and verified mitigations.

- Acceptance criteria: time-based evaluation with drift/adaptation analysis; attack reproduction steps another engineer can run; mitigations re-tested, residual risk stated; lifecycle pack (design, deployment, monitoring) included.
- Proves: job-level judgement across AI-for-security and security-for-AI.

## GitHub repos to study

Study these as engineering artefacts — structure, tests, documentation — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- Sigma rules: portable detection format, tagging and false-positive documentation.
- PyRIT: how adversarial orchestration is structured — and what they cannot prove.
- Adversarial Robustness Toolbox: attack/defence implementations to run against your own models.
- Contribute a detection rule, probe or documentation fix to one of them; review teaches domain standards fast.

## Certifications: worth it or skip?

Mostly skip generic "AI security" certificates — none is named here because none was verified as a hiring gate for this role. Employers screen on detections, hardening evidence and adversarial-test rigour. A security credential is worth it only where a target employer explicitly requires it for the seat — verify current requirements with that employer before paying, and never let a badge substitute for a demonstrated, regression-tested fix.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `AI security engineer, LLM security, detection engineering ML, AI red team`. Read 20 real postings and tally repeated requirements — and note whether each post means AI-for-security or security-for-AI.
- **CV/LinkedIn keywords (only ones you can defend):** prompt injection, indirect prompt injection, MITRE ATLAS/ATT&CK, Sigma, detection engineering, adversarial ML, LLM red-teaming, permission-aware retrieval, tool sandboxing, SIEM, drift monitoring.
- CV bullets should carry operating evidence: precision at alert volume, attacks demonstrated and fixed, coverage added with false-positive cost — never scanner counts as achievements.
- **Interview topics and example question types:**
  - Threat modelling: "This agent reads email and can issue refunds. Walk me through the attacks and the controls."
  - Detection design: "Design detection for credential dumping; what telemetry, what false positives, how do you test it?"
  - Evaluation: "Your detector is 99% accurate. Why might the SOC still reject it?"
  - Incident: "A retrieved document instructed the assistant to exfiltrate data and it complied. First hour: what do you do?"
  - Trade-offs: "Product wants the agent to act without approval. What capability do you remove, gate or log instead?"

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell demonstrated risk reduction, not scanner output. Productised offers that fit this role — always under written authorisation and scope:

- **LLM/agent security review:** threat model, injection/tool-abuse testing, architectural fix list with regression tests.
- **Detection engineering sprint:** versioned detections for agreed techniques, tuned to a false-positive budget, with coverage map.
- **AI-system hardening implementation:** least-privilege tools, permission-aware retrieval, approval gates, audit logging.
- **Adversarial evaluation:** severity-rated findings with reproduction steps and mitigation verification for a model/detector.
- Put authorisation, scope, data handling, disclosure and incident boundaries in writing before any testing.

</details>

## Career progression

Typical growth: security/ML engineer → cybersecurity AI engineer (owns detections or AI-system hardening for an area) → senior/lead (owns AI security strategy and red-team/detection programmes) → head of AI security, detection-and-response leadership, or independent AI-security adviser. Natural adjacent moves: [AI QA, Evaluation & Red Teamer](../safety-governance/ai-qa-evaluation-red-teamer.md) (product testing), [MLOps Engineer](../product-engineering/mlops-engineer.md) (platform), [Data Scientist](../data/data-scientist.md) (broader analytics). Seniority here is judgement about attacker capability and operational cost.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Prompt-only defences: telling the model not to leak, while tools and retrieval still allow it.
- Scanner theatre: reporting probe counts without demonstrating exploitable impact or verifying fixes.
- Accuracy without alert volume: a detector the SOC cannot staff detects nothing in practice.
- Random splits on time-ordered security data, hiding drift and attacker adaptation.
- Excessive agency: agents with broad tools, no approval gates and no audit trail.
- Testing systems without authorisation, or practising on production data outside approved scope.
- Treating taxonomy/guidance documents as proof of compliance or safety.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
