# Autonomous Vehicles Engineer

> Category: **Industry specialists** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Industry specialists](README.md) › **Autonomous Vehicles Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Builds perception, prediction, planning and simulation for self-driving systems, where safety validation is as important as model accuracy. The craft is a closed loop on public roads: multi-sensor perception, localisation, prediction of human road users, behaviour/trajectory planning under traffic rules, vehicle control — and evidence, from datasets, simulation and staged testing, that rare safety-critical scenarios are handled.

| Question | Answer |
|---|---|
| Best for | People who want very high relative pay and medium–high demand, love systems + ML, and accept low–medium remote potential and long validation cycles. |
| Not for you if | You want fast shipping and full remote work, dislike safety process and regulation, or only want image models offline — see [Computer Vision Engineer](../building-models/computer-vision-engineer.md). |
| Coding level | High |
| Maths level | High |
| Difficulty | Very hard |
| Realistic time to job-ready | 12–24 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium–High |
| Remote potential | Low–Medium |
| Salary | **Very high relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Computer Vision Engineer](../building-models/computer-vision-engineer.md), [Robotics AI Engineer](../building-models/robotics-ai-engineer.md), [Reinforcement Learning Engineer](../building-models/reinforcement-learning-engineer.md) |

**AV vs Computer Vision, in one line:** CV detects, segments and tracks; AV must fuse sensors, localise, predict other road users, plan behaviour and trajectory, control a vehicle, and validate rare safety-critical scenarios within an operational design domain (ODD) — an offline mAP gain that breaks closed-loop behaviour is a regression, not progress. **AV vs Robotics:** same estimation/planning/control roots, but road traffic rules, high-speed dynamics, human-driver prediction, automotive hardware/standards and a public-road safety case dominate.

## What this role does day to day

- **Perception:** camera/LiDAR/radar detection, tracking, segmentation, sensor fusion, calibration and synchronisation. Artifact: evaluation sliced by range, weather, lighting, occlusion and object class — aggregate metrics hide the failures that matter.
- **Localisation and mapping:** GNSS/IMU/wheel odometry fusion, LiDAR/visual localisation against HD maps, map-change detection. Artifact: localisation error distribution over routes, including degraded-GNSS segments and recovery behaviour.
- **Prediction:** forecasting trajectories/intent of vehicles, cyclists and pedestrians with uncertainty. Artifact: displacement-error metrics *plus* downstream planning impact — a prediction that is accurate on average but overconfident at intersections is dangerous.
- **Planning and control:** behaviour planning (lane change, yield, unprotected turns), trajectory optimisation under comfort/safety constraints, vehicle controllers, fallback/minimal-risk manoeuvres. Artifact: closed-loop scenario results, not just open-loop log replay.
- **Simulation and scenario engineering:** CARLA-style simulation, log replay, synthetic edge cases, scenario catalogues derived from real disengagements/incidents. Artifact: versioned scenario suite with pass criteria, run in CI on every stack change.
- **Data engine:** fleet data mining for rare cases, auto-labelling, dataset versioning, train/validation splits that respect geography/time to avoid leakage. Artifact: data cards with coverage by scenario type, weather, geography and sensor configuration.
- **Safety validation:** hazard analysis, ODD definition, safety-case evidence, staged testing (sim → closed course → supervised public roads where legal), incident review. Artifact: validation report mapping each hazard to evidence and residual risk.
- **Systems and platform:** latency budgets end to end, compute/thermal limits on vehicle hardware, logging/telemetry, OTA update discipline. Artifact: timing budget showing perception-to-actuation latency under load.
- **Communication:** explain residual risk honestly to product, safety and regulatory stakeholders; "the model improved" is not an answer to "is it safe to expand the ODD?"

Typical collaborators: robotics/controls engineers, CV/ML engineers, mapping and data-platform teams, safety/regulatory specialists, vehicle/test operations, and product managers defining the ODD.

## Skills map

### Must have — and what "good" looks like

- **Python and C++:** Python for ML/data, C++ for real-time vehicle software. "Good" = latency-aware code, deterministic interfaces between stack modules, tests that run in simulation CI.
- **Geometry, probability and vehicle dynamics:** camera/LiDAR geometry, transforms, Kalman/particle filtering, bicycle-model dynamics, coordinate frames. "Good" = you never guess a frame or timestamp; sensor sync and calibration errors are in your error budget.
- **Perception and fusion:** 2D/3D detection, tracking, segmentation, multi-sensor fusion, evaluation slicing. "Good" = you report performance by range/weather/occlusion/class and know your false-negative profile, not just headline mAP.
- **Prediction and planning:** trajectory forecasting with uncertainty, behaviour planning, trajectory optimisation, rule/traffic-law constraints. "Good" = closed-loop scenario results with comfort and safety metrics, and explicit fallback behaviour.
- **Simulation and scenario testing:** CARLA/Autoware-style stacks, log replay, synthetic edge-case generation, scenario catalogues. "Good" = every field failure becomes a regression scenario; open-loop metrics never stand alone.
- **Data discipline:** leakage-safe splits (geography/time/sensor), dataset versioning, rare-case mining, label-quality auditing. "Good" = you can state what your data does not cover.
- **Safety thinking:** ODD, hazard analysis, minimal-risk manoeuvres, staged validation, incident review. "Good" = you ask "what is the evidence and residual risk?" before "what is the metric?"

### Should have

- One open stack deeply: Autoware (full AV stack) or Apollo; openpilot as a driver-assistance (ADAS) reference — studied, not road-tested by you.
- 3D perception tooling: OpenPCDet/MMDetection3D-style LiDAR detection, BEV representations, occupancy approaches at literacy level.
- Mapping/localisation: HD maps, LiDAR localisation, map-change detection.
- ML platform skills: training at scale, model compression/edge deployment, telemetry and fleet learning loops.
- Regulatory/standards awareness for your market (safety frameworks, data recording, testing permits) — know when specialists must lead.

### Nice to have

- Adjacent-role skills from: [Computer Vision Engineer](../building-models/computer-vision-engineer.md), [Robotics AI Engineer](../building-models/robotics-ai-engineer.md), [Reinforcement Learning Engineer](../building-models/reinforcement-learning-engineer.md).
- Public writing, open-source contributions, or community teaching in this niche; reproduced papers with honest deltas from the original.

### Keywords from real job posts

`autonomous vehicles, self-driving, perception, sensor fusion, LiDAR, prediction, motion planning, localisation, SLAM, CARLA, Autoware, simulation, scenario testing, safety validation, ADAS, C++, Python, PyTorch`

## Prerequisites

- Strong Python, working C++, deep learning for perception — see [Foundations](../../shared/foundations.md) (Python, Git, maths for ML, ML basics).
- Linear algebra, probability and geometry at working level; basic vehicle dynamics.
- [Robotics AI Engineer](../building-models/robotics-ai-engineer.md) foundations (ROS 2, estimation, planning/control) transfer directly and are the fastest on-ramp.
- No vehicle required — and no unsupervised road experimentation, ever. Simulation, datasets and closed-course work through an employer are the legitimate path.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week and prior ML ability. Add the robotics foundations first if estimation/control are new.

### Phase 1 — Stack literacy and simulation setup (months 1–3)

- Learn: AV stack architecture (perception → prediction → planning → control), ODD/safety vocabulary, CARLA setup, Autoware overview. Toronto specialisation concepts are a structured companion (dated tooling — see sources).
- Build: CARLA ego vehicle with camera/LiDAR, synchronous mode, ground-truth logging; a simple rule-based lane-following/ACC controller.
- [ ] ✅ Checkpoint: You should now be able to draw the full stack with interfaces and latency budgets, run a deterministic CARLA scenario, and explain open-loop vs closed-loop evaluation.

### Phase 2 — Perception on real AV data (months 3–7)

- Learn: 3D detection and tracking, sensor fusion, calibration/sync, evaluation slicing. Work with nuScenes/Waymo/KITTI under their licences; study OpenPCDet/MMDetection3D code.
- Build: Project 1/2 perception pipeline with per-slice metrics (range, weather, class, occlusion) and failure gallery.
- [ ] ✅ Checkpoint: You should now be able to report false-negative/false-positive profiles by slice, explain your train/val split leakage controls, and name your dataset's coverage gaps.

### Phase 3 — Prediction and planning in closed loop (months 6–11)

- Learn: trajectory prediction with uncertainty (nuPlan/Argoverse-style benchmarks), behaviour planning, trajectory optimisation, traffic-rule constraints, minimal-risk manoeuvres.
- Build: planner + controller in CARLA (or Autoware-in-CARLA) over a scenario suite: unprotected turns, cut-ins, occluded pedestrians, degraded localisation.
- [ ] ✅ Checkpoint: You should now be able to show closed-loop success/safety/comfort metrics over at least 20 scenarios, with failure videos and a taxonomy — not a single demo drive.

### Phase 4 — Data engine and scenario engineering (months 10–15)

- Learn: rare-case mining, auto-labelling, synthetic edge cases, scenario catalogues from failures, dataset versioning and data cards.
- Build: turn your Phase 2–3 failures into a versioned regression scenario suite that runs in CI; mine a public dataset for a defined rare case and measure coverage before/after.
- [ ] ✅ Checkpoint: You should now be able to prove a stack change does not regress known edge cases, and state residual uncovered scenario space honestly.

### Phase 5 — Safety validation and systems (months 13–20)

- Learn: hazard analysis, ODD expansion criteria, safety-case structure, staged testing, latency/compute budgeting on vehicle-class hardware, incident-review practice. Dated guidance (below) teaches vocabulary, not current regulation — check current rules for your market.
- Build: Project 3 with a written safety/validation report mapping hazards → evidence → residual risk.
- [ ] ✅ Checkpoint: You should now be able to defend an ODD expansion decision with evidence, and explain what simulation cannot prove.

### Phase 6 — Portfolio and job readiness (months 18–24, overlapping)

- Polish projects with scenario-suite results, failure galleries and validation reports; practise perception/planning/safety system-design interviews.
- [ ] ✅ Checkpoint: A stranger can re-run your simulation suite, see where the system fails, and understand your safety reasoning in 10 minutes.

## Three ways to learn this role

- **Free-only path:** CARLA + Autoware docs, public datasets under their licences (nuScenes, Waymo, KITTI, Argoverse, BDD100K), OpenPCDet/MMDetection3D code study, Apollo/openpilot reading (all free below), plus the [shared source bank](../../shared/sources/courses.md#courses) for ML/CV foundations. Cost: your time and a GPU-capable machine for simulation/perception.
- **Fastest path:** CARLA closed-loop project → nuScenes perception project with sliced evaluation → prediction/planning scenario suite → safety/validation write-up. Skip building a full stack from scratch; integrate open components and prove judgement.
- **Deep path:** Autoware/Apollo internals, paper reproduction in perception/prediction/planning, contributions to open AV tooling, and a rigorous scenario-engineering + safety-case portfolio. This is the research-leaning route.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [official docs](../../shared/sources/docs.md#official-docs) (including OpenCV) and [YouTube](../../shared/sources/youtube.md#youtube) there. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase. Dataset licences restrict use — read them before downloading; several require registration and forbid commercial use.

### Simulation & open stacks

- [CARLA Simulator — introduction](https://carla-ue5.readthedocs.io/en/latest/start_introduction/) — free/open source · intermediate–advanced · English · days to set up · the standard open AV simulator: sensors, traffic, scenarios, synchronous deterministic mode. Current docs cover the UE5 line; older 0.9.x/UE4 material is obsolete — match versions and check GPU requirements · Phases 1, 3–5.
- [Autoware — CARLA simulation tutorial](https://docs.autoware.org/main/simulation/digital-twin-simulation/carla-tutorial/) — free/open source · advanced · English · days–weeks · run a full open AV stack (perception/planning/control) against CARLA; the closest free analogue to industry architecture · Phases 3–5.
- [Baidu Apollo (GitHub)](https://github.com/ApolloAuto/apollo) — free/open source · advanced · English/Chinese · study · full-stack AV platform code; read module interfaces and planning/control design, expect a steep build · Phase 5.
- [comma.ai openpilot (GitHub)](https://github.com/commaai/openpilot) — free/open source · advanced · English · study · production driver-assistance (ADAS) system; superb for learning real deployment constraints. Study only — do not road-test modified driver-assistance software; legality and safety are on you · Phase 5.

### Datasets & benchmarks

- [nuScenes](https://www.nuscenes.org/nuscenes) — free with registration (non-commercial terms; check licence) · intermediate–advanced · English · project-scale · full sensor suite (camera/LiDAR/radar) with 3D annotations and tracking/prediction tasks; the default perception/prediction benchmark · Phase 2.
- [Waymo Open Dataset](https://waymo.com/open/) — free with registration (custom non-commercial licence; check terms) · advanced · English · project-scale · large-scale, high-quality perception/motion data; motion dataset underpins prediction research · Phases 2–3.
- [KITTI Vision Benchmark Suite](https://www.cvlibs.net/datasets/kitti/) — free (check terms) · intermediate · English · project-scale · the pioneering AV dataset: stereo, LiDAR, odometry, tracking. Dated sensor setup and geography — learn from it, do not treat KITTI scores as modern readiness · Phase 2.
- [Argoverse 2](https://www.argoverse.org/av2.html) — free (check current availability/licence) · advanced · English · project-scale · sensor, lidar and motion-forecasting datasets with strong map context; note the original company shut down, so verify download/licence status before depending on it · Phases 2–3.
- [BDD100K toolkit (official repo)](https://github.com/bdd100k/bdd100k) — free/open source toolkit · intermediate · English · project-scale · diverse driving video with detection/segmentation/drivable-area labels; useful for weather/lighting/geography slicing. Note: the original Berkeley download portal is retired — check the repo for current data-access terms before planning a download · Phase 2.
- [Motional nuPlan — dataset announcement](https://motional.com/news/motionals-nuplan-dataset-set-usher-next-generation-autonomous-vehicles) — free to read · intermediate · English · an hour · entry point to the nuPlan planning benchmark (closed-loop planning evaluation at scale); follow through to the official dataset/devkit and licence from there · Phases 3–4.

### Courses, codebases & safety references

- [University of Toronto — Self-Driving Cars Specialization (Coursera)](https://www.coursera.org/specializations/self-driving-cars) — paid certificate (audit terms vary; check current pricing) · intermediate · English · ~4 courses · structured perception/localisation/planning/control with CARLA projects. Launched in 2019 — concepts endure, tooling and market claims are dated; verify syllabus currency before paying · Phases 1–3.
- [OpenPCDet (GitHub)](https://github.com/open-mmlab/OpenPCDet) — free/open source · advanced · English · study + use · widely used LiDAR 3D-detection codebase (PointPillars/SECOND/PV-RCNN family); check maintenance/version compatibility before building on it · Phase 2.
- [MMDetection3D documentation](https://mmdetection3d.readthedocs.io/) — free/open source · advanced · English · reference · 3D detection/segmentation toolbox with AV dataset support; verify version/PyTorch compatibility and maintenance status at install time · Phase 2.
- [NHTSA — Automated Driving Systems 2.0 (PDF)](https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/documents/13069a-ads2.0_090617_v9a_tag.pdf) — free · intermediate · English · an afternoon · safety-element vocabulary (ODD, fallback, validation) from the US regulator. Dated 2017 voluntary guidance, not current regulation — use for concepts, then check current rules for your market · Phase 5.

Start with CARLA, one dataset and Project 1. A second detection architecture is rarely the bottleneck; closed-loop scenario evidence is.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** Python + C++, PyTorch/OpenCV via the [source bank](../../shared/sources/docs.md#official-docs), ROS 2 concepts from [Robotics AI Engineer](../building-models/robotics-ai-engineer.md).
- **Simulation/stacks:** CARLA, Autoware, Apollo/openpilot as study references; log replay and scenario suites in CI.
- **Data:** nuScenes/Waymo/KITTI/Argoverse/BDD100K under licence, leakage-safe splits, rare-case mining, dataset versioning and data cards.
- **Perception/prediction/planning:** 3D detection tooling (OpenPCDet/MMDetection3D), tracking/fusion, trajectory forecasting, behaviour/trajectory planning with fallbacks.
- **Validation:** sliced metrics, closed-loop scenario catalogues, hazard analysis, ODD definition, staged testing, incident review.

## Projects to build

For every project publish: ODD/scenario definitions, dataset licence and splits, sliced metrics, closed-loop results, failure gallery with counts, latency budget, and how to re-run it. A single demo drive video is marketing, not evidence. Simulation/dataset work only — no public-road experimentation.

### 1. Beginner — Deterministic CARLA driving with ground-truth analysis

Ego vehicle in CARLA synchronous mode with camera/LiDAR logging, rule-based lane following/ACC, and a defined route with traffic.

- Acceptance criteria: deterministic re-runs from seed/config; ground-truth vs estimated state compared numerically; latency budget measured; at least three failure scenarios reproduced on demand (cut-in, occluded pedestrian, sensor dropout); README lets a stranger re-run it.
- Proves to an employer: simulation fluency, stack literacy, timing/frame discipline and honest failure analysis.

### 2. Intermediate — Perception + prediction on a public AV dataset

3D detection/tracking (and trajectory prediction if scope allows) on nuScenes/Waymo/KITTI/Argoverse under licence, with leakage-safe splits.

- Acceptance criteria: metrics sliced by range, class, weather/lighting and occlusion; false-negative/false-positive failure gallery with counts; split design justified (geography/time); dataset coverage gaps stated; baseline comparison (published or simple) under identical evaluation.
- Proves: perception engineering and evaluation discipline — not just a headline score.

### 3. Portfolio — Closed-loop planning with safety/validation report

Behaviour/trajectory planning + control in CARLA or Autoware-in-CARLA over a versioned scenario suite, with scenario engineering from your own failures.

- Acceptance criteria: at least 20 scenarios with pass criteria (collision, rule violation, comfort, progress); minimal-risk fallback demonstrated; regression suite runnable in CI/one script; written safety/validation report (hazards → evidence → residual risk, ODD limits); design doc covering alternatives (stack, sensors, planning approach) and what real deployment would still require.
- Proves: job-level judgement — closed-loop evidence, safety reasoning and communication with non-ML stakeholders.

## GitHub repos to study

Study these as engineering artefacts — architecture, interfaces, tests, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- Autoware and Apollo: full-stack module boundaries, planning/control interfaces, safety monitors.
- openpilot: production ADAS constraints — latency, hardware, update discipline (study only; no road testing).
- OpenPCDet/MMDetection3D: 3D perception training/evaluation design and dataset adapters.
- Contribute a small fix, test or docs improvement to one of them; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Skip generic AV/self-driving certificates. There is no widely recognised proctored AV exam employers screen for; hiring probes perception/prediction/planning depth, closed-loop evaluation and safety reasoning live. A course certificate (e.g. the Toronto specialisation above) is worth it only as structured learning, not as a hiring signal — and check syllabus currency before paying. Spend the money on GPU compute for simulation/perception projects instead.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `autonomous vehicle engineer, self-driving, perception engineer, prediction, motion planning, ADAS, autonomy engineer, simulation engineer`. Read 20 real postings and tally repeated requirements — robotaxis, trucking, ADAS suppliers and simulation teams are different jobs under one title; apply to the flavour your projects evidence.
- **CV/LinkedIn keywords (only ones you can defend):** autonomous vehicles, perception, sensor fusion, LiDAR, 3D detection, tracking, prediction, motion planning, localisation, CARLA, Autoware, simulation, scenario testing, safety validation, ADAS, C++, Python, PyTorch.
- CV bullets should carry measured results: sliced perception metrics, closed-loop scenario pass rates, latency budgets, failure modes closed. Never present open-loop or simulation results as road performance.
- **Interview topics and example question types:**
  - Perception: "Your detector's mAP rose but closed-loop collisions rose too. Explain and diagnose." / "Slice this evaluation so we can see the dangerous failures."
  - Prediction/planning: "Design behaviour planning for an unprotected left turn with occluded oncoming traffic."
  - System design: "Architect the stack for a low-speed robotaxi ODD: modules, interfaces, latency, fallbacks, validation evidence."
  - Safety: "Define the ODD, top hazards, and what evidence would justify expanding it."
  - Data: "Your validation score jumped after adding fleet data. What leakage do you check first?"
  - Coding: implement tracking association, a Kalman filter step, or a trajectory-scoring function with tests, live.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell evaluation and simulation evidence — never unsupervised road deployment. Productised offers that fit this role:

- **Perception evaluation audit:** sliced metrics, failure gallery and coverage-gap analysis on a client's dataset/model, with prioritised data-collection recommendations.
- **CARLA scenario-suite build:** versioned closed-loop regression scenarios derived from a client's ODD and known failures, wired into CI.
- **Prediction/planning benchmark:** fixed-scope comparison of approaches on public benchmarks (nuPlan-style) with downstream closed-loop impact, not just displacement error.
- **Safety-case evidence review support:** map hazards to existing evidence, identify gaps, draft validation plans — with specialist/regulatory sign-off explicitly out of scope unless you hold that competence.
- Price against validation rigour and liability: put ODD limits, simulation-vs-road boundaries and sign-off responsibilities in writing first.

</details>

## Career progression

Typical growth: junior perception/planning/simulation engineer → AV engineer owning a stack module end to end → senior/staff (system architecture, safety case, data engine) → autonomy lead, robotics specialist, or founder. Natural adjacent moves: [Robotics AI Engineer](../building-models/robotics-ai-engineer.md), [Computer Vision Engineer](../building-models/computer-vision-engineer.md), [Reinforcement Learning Engineer](../building-models/reinforcement-learning-engineer.md), [Machine Learning Engineer](../building-models/machine-learning-engineer.md). Seniority here is mostly judgement: closed-loop evidence, safety reasoning and knowing what simulation cannot prove.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Open-loop thinking: celebrating offline metric gains that degrade closed-loop behaviour; no scenario suite, no regression tests.
- Aggregate metrics only: no slicing by range/weather/occlusion/class, so the dangerous false negatives stay invisible.
- Data leakage: random splits across geography/time/sensor rigs, near-duplicate frames in train and validation, inflated scores.
- Ignoring latency, sync and calibration: perfect models on stale, misaligned sensor data.
- Dataset licence blindness: commercial use of non-commercial data, or portfolio claims the licence does not allow.
- Safety as a slide: no ODD, no hazard analysis, no fallback/minimal-risk manoeuvre, simulation results presented as road readiness.
- Portfolio of demo-drive videos with no metrics, failures or validation report — indistinguishable from a tutorial.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown, with dated material flagged in place.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
