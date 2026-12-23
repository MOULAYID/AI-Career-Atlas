# Robotics AI Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **Robotics AI Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Combines perception, planning and control so physical robots can sense, decide and act safely in the real world. The craft is closing the loop under latency, noise and hardware failure: state estimation from imperfect sensors, motion planning under constraints, controllers that stay stable, and system integration in ROS 2 — proven in simulation first, then on hardware with a safety case.

| Question | Answer |
|---|---|
| Best for | People who love maths, physics and building physical systems, and accept medium–high demand with low–medium remote potential (hardware pulls you on-site). |
| Not for you if | You want fully remote screen-only work, dislike debugging timing/sensor/driver issues, or only want to train models offline — see [Computer Vision Engineer](computer-vision-engineer.md). |
| Coding level | High |
| Maths level | High |
| Difficulty | Very hard |
| Realistic time to job-ready | 12–24 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium–High |
| Remote potential | Low–Medium |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Computer Vision Engineer](computer-vision-engineer.md), [Reinforcement Learning Engineer](reinforcement-learning-engineer.md), [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md) |

**Robotics vs Autonomous Vehicles, in one line:** robotics is the general embodied-systems discipline — arms, mobile robots, warehouses, drones, humanoids — while AV is one regulated specialisation on public roads with traffic prediction, automotive hardware and a road-safety case. Skills transfer; the operating domain, failure cost and validation burden differ. **Robotics vs Computer Vision:** CV interprets images; robotics must act on that interpretation within milliseconds, through estimation, planning and control, when sensors lie and motors saturate.

## What this role does day to day

- **System architecture with stakeholders:** turn a task ("move totes from A to B", "pick parts from a bin") into sensing, estimation, planning, control and safety subsystems with interfaces and timing budgets. Artifact: architecture diagram + interface specs (topics/services/actions, rates, coordinate frames).
- **ROS 2 integration:** nodes, launch files, parameters, tf2 frame trees, QoS tuning, lifecycle nodes, bag recording/replay for reproducible debugging. Artifact: a robot bring-up that starts deterministically from one launch command, in simulation and on hardware.
- **State estimation and SLAM:** odometry, IMU fusion, Kalman/particle filters, visual/LiDAR SLAM, map management, localisation failure detection and recovery. Artifact: localisation accuracy report against ground truth or surveyed markers, including drift over time.
- **Perception for action:** detection/segmentation/depth, pose estimation, calibration (intrinsic/extrinsic/hand-eye), and — critically — uncertainty and latency budgets for every estimate handed to planning. Artifact: calibration files + perception evaluation on recorded robot data, not just a public dataset.
- **Planning and control:** path/motion planning (Nav2, MoveIt 2), trajectory generation, PID/MPC/learned policies, obstacle avoidance, recovery behaviours. Artifact: success-rate and cycle-time results over a defined scenario suite, with failure videos.
- **Simulation and sim-to-real:** Gazebo/MuJoCo/Isaac Sim scenes, sensor models, domain randomisation, hardware-in-the-loop tests. Artifact: sim scenario suite that runs in CI on every change.
- **Hardware bring-up and field debugging:** drivers, firmware interfaces, power/thermal limits, cable/EMI gremlins, log analysis with Foxglove-style visualisation. Artifact: issue log linking symptom → bag file → root cause → fix → regression test.
- **Safety and validation:** hazard analysis, speed/force limits, e-stop behaviour, watchdogs, degraded modes, staged trials (bench → controlled space → production). Artifact: safety checklist and trial report signed off before each stage.
- **Learning-based components where they earn it:** imitation/RL policies, learned perception, vision-language-action models — integrated behind the same interfaces and safety monitors as classical components, with fallbacks.

Typical collaborators: mechanical/electrical engineers, controls engineers, CV/ML engineers, product and operations teams, safety/compliance reviewers, and the people who will maintain the robot after you leave.

## Skills map

### Must have — and what "good" looks like

- **Python and C++:** Python for prototyping/ML, C++ for real-time nodes and performance-critical paths. "Good" = you profile before optimising, respect real-time constraints (no blocking calls in control loops), and write nodes others can launch and test.
- **Linear algebra, probability and rigid-body geometry:** rotations, quaternions, homogeneous transforms, Jacobians, kinematics/dynamics basics. "Good" = you never guess a frame transform; you draw the tf tree, check units and conventions, and unit-test conversions.
- **ROS 2 fluency:** topics/services/actions, QoS, tf2, launch/parameters, rosbag2, simulation bridges. "Good" = a teammate can bring up your system in simulation from the README, and you can replay a field failure from a bag file.
- **Estimation and filtering:** Kalman filters, sensor fusion, odometry, SLAM concepts and failure modes. "Good" = you report localisation error over time and distance, detect divergence, and have a recovery behaviour — not just a pretty map screenshot.
- **Planning and control:** path planning, trajectory following, PID tuning, MPC concepts, stability and saturation. "Good" = success rate and cycle time over a scenario suite, with tuned parameters and limits documented.
- **Perception under robot constraints:** calibration, depth, pose estimation, latency/uncertainty awareness. "Good" = every perception output carries a timestamp, frame and confidence, and planning degrades gracefully when perception does.
- **Debugging physical systems:** log/bag analysis, timing analysis, fault isolation across software/sensor/actuator. "Good" = you reproduce failures in simulation or replay before changing code.

### Should have

- One stack deeply: Nav2 for mobile robots or MoveIt 2 for manipulation; SLAM Toolbox or a visual-SLAM system; Gazebo, MuJoCo or Isaac Sim for simulation.
- Learned policies: imitation learning, RL for control/manipulation, LeRobot-style datasets and training, evaluation of learned vs classical controllers.
- Embedded/edge deployment: inference optimisation, Jetson-class hardware, power/thermal budgeting.
- Testing discipline: simulation CI, hardware-in-the-loop, regression scenario suites, versioned calibration and maps.
- Safety standards literacy for your domain (collaborative robots, mobile robots, machinery) at awareness level; know when to involve specialists.

### Nice to have

- Adjacent-role skills from: [Computer Vision Engineer](computer-vision-engineer.md), [Reinforcement Learning Engineer](reinforcement-learning-engineer.md), [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md).
- Public writing, open-source contributions, or community teaching in this niche; reproduced papers with honest deltas from the original.

### Keywords from real job posts

`robotics engineer, ROS 2, Nav2, MoveIt, SLAM, state estimation, Kalman filter, motion planning, control, C++, Python, simulation, Gazebo, MuJoCo, Isaac Sim, perception, manipulation, mobile robot, sim-to-real`

## Prerequisites

- Strong Python, working C++, and ML/deep-learning basics — see [Foundations](../../shared/foundations.md) (Python, Git, maths for ML, ML basics).
- Linear algebra and probability at working level; basic physics/mechanics (forces, torque, inertia) helps enormously.
- Linux fluency: shell, networking basics, building C++ projects, reading logs.
- No robot required to start — simulation first — but plan eventual hardware access (a cheap mobile base/arm kit, a makerspace, or a university lab) before job hunting; employers probe hardware debugging.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week. Hardware access accelerates Phases 4–6; without it, go deeper in simulation and say so honestly.

### Phase 1 — Maths, frames and ROS 2 basics (months 1–3)

- Learn: rigid-body transforms, quaternions, kinematics; ROS 2 concepts (nodes, topics, services, actions, tf2, QoS) from the official docs; Modern Robotics opening chapters.
- Build: ROS 2 package with a publisher/subscriber, a service, an action, launch files and parameters; visualise frames and topics; record and replay a bag.
- [ ] ✅ Checkpoint: You should now be able to explain every frame in your tf tree, transform a point between frames by hand and in code, and bring your system up from one launch command.

### Phase 2 — Simulation, sensing and estimation (months 3–6)

- Learn: Gazebo or MuJoCo scene building, sensor models (LiDAR, depth camera, IMU), odometry, Kalman filtering, calibration. Articulated Robotics videos are a practical companion for mobile-robot bring-up.
- Build: simulated differential-drive robot with LiDAR + IMU; fuse odometry/IMU; evaluate localisation error against simulator ground truth over a defined route.
- [ ] ✅ Checkpoint: You should now be able to report localisation drift numerically, show what breaks when a sensor drops out, and reproduce a failure from a recorded bag.

### Phase 3 — SLAM, navigation or manipulation stack (months 5–9)

- Learn: one track — Nav2 + SLAM Toolbox for mobile robots, or MoveIt 2 + pose estimation for manipulation. Costmaps/planning scene, planners, controllers, recovery behaviours.
- Build: Project 2 below in simulation: map an environment, navigate/pick reliably across a scenario suite with obstacles and disturbances.
- [ ] ✅ Checkpoint: You should now be able to hit a stated success rate over at least 20 scenario runs, explain your planner/controller parameters, and list your top three failure modes with counts.

### Phase 4 — Perception for action and learned components (months 8–13)

- Learn: detection/pose estimation under latency budgets, hand-eye calibration, imitation learning and/or RL policy training (LeRobot, MuJoCo), classical-vs-learned comparison discipline.
- Build: replace or augment one classical component with a learned one behind the same interface, with a safety monitor/fallback and an A/B evaluation.
- [ ] ✅ Checkpoint: You should now be able to state where learning beats your classical baseline, where it does not, and what guardrail catches it when it fails.

### Phase 5 — Hardware, safety and field reality (months 12–18)

- Learn: hardware bring-up, drivers, power/thermal limits, hazard analysis, e-stop/watchdog design, staged trial protocol, Foxglove-style log analysis.
- Build: Project 3 on real hardware if accessible (otherwise high-fidelity simulation + hardware-in-the-loop, labelled honestly); sim-to-real gap analysis with numbers.
- [ ] ✅ Checkpoint: You should now be able to run a staged trial safely, diagnose a field failure from logs to root cause, and quantify your sim-to-real gap instead of hand-waving it.

### Phase 6 — Portfolio and job readiness (months 16–24, overlapping)

- Polish projects with videos, scenario-suite results, architecture diagrams and safety notes; practise geometry/estimation/control interviews and system-design questions.
- [ ] ✅ Checkpoint: A stranger can run your simulation, watch your robot succeed and fail, and understand your trade-offs in 10 minutes.

## Three ways to learn this role

- **Free-only path:** ROS 2/Nav2/MoveIt docs, Modern Robotics, Articulated Robotics, Gazebo/MuJoCo simulation, SLAM Toolbox/ORB-SLAM3 code study (all free below), plus the [shared source bank](../../shared/sources/courses.md#courses) for ML/CV foundations. Cost: your time and eventually modest hardware.
- **Fastest path:** ROS 2 docs → Articulated Robotics mobile-robot build in simulation → Nav2 + SLAM Toolbox project → one learned component → hardware kit. Manipulation track: swap Nav2 for MoveIt 2. Pick one robot type and finish it; breadth without a working system does not hire.
- **Deep path:** Modern Robotics in full, estimation/control theory, paper reproduction, contributions to Nav2/MoveIt/SLAM Toolbox, and a hardware project with a written safety case. This is the research-leaning route.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [official docs](../../shared/sources/docs.md#official-docs) (including OpenCV) and [YouTube](../../shared/sources/youtube.md#youtube) there. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Official docs & stacks

- [ROS 2 documentation — Concepts](https://docs.ros.org/en/rolling/Concepts.html) — free/open source · beginner–advanced · English · reference + tutorials · the middleware every robotics job assumes: nodes, topics, services, actions, tf, QoS. Rolling-distro link — switch the docs to the distro you install (e.g. Jazzy/Humble) so APIs match · Phases 1–6.
- [Nav2 documentation](https://docs.nav2.org/) — free/open source · intermediate–advanced · English · reference + tutorials · the ROS 2 navigation stack: costmaps, planners, controllers, behaviour trees, recovery; the mobile-robot track's core · Phase 3.
- [MoveIt 2 documentation](https://moveit.picknik.ai/) — free/open source · intermediate–advanced · English · reference + tutorials · motion planning for manipulation: planning scene, kinematics, grasping pipelines; the arm track's core · Phase 3.
- [Gazebo — ROS installation docs](https://gazebosim.org/docs/harmonic/ros_installation/) — free/open source · intermediate · English · days to set up · physics simulation integrated with ROS 2 for scenario testing before hardware. Release-specific (Harmonic) — match versions across Gazebo/ROS, and note Gazebo Classic is a different, older line · Phases 2–5.
- [MuJoCo Python documentation](https://mujoco.readthedocs.io/en/stable/python.html) — free/open source · intermediate–advanced · English · reference · fast, accurate physics for control/RL/manipulation research; the simulator behind much robot-learning work · Phases 2, 4.
- [NVIDIA Isaac Sim — getting started](https://docs.nvidia.com/learning/physical-ai/getting-started-with-isaac-sim/latest/index.html) — free software (NVIDIA GPU required; check hardware requirements) · intermediate–advanced · English · days · photorealistic simulation, synthetic data and digital twins; powerful but hardware-hungry — Gazebo/MuJoCo first if your machine is modest · Phases 4–5.
- [Foxglove documentation](https://docs.foxglove.dev/docs) — free tier/open-source components (paid cloud plans exist) · intermediate · English · reference · log visualisation and playback for ROS data; the tool that makes field-failure debugging bearable · Phases 2–6.
- [ISO 10218-1/-2:2025 — Industrial robot safety bundle](https://www.iso.org/publication/PUB200102.html) — paid standard · intermediate–advanced · English · reference · current robot-safety standards (design + integration/cells, incl. collaborative applications); scope excludes service/consumer/medical robots · Phase 5.

### Books, courses & video

- [Modern Robotics — Lynch & Park (Northwestern course page)](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) — free preprint/materials via the authors (paid print) · intermediate–advanced · English · one term, read selectively · screw theory, kinematics, dynamics, planning and control in one rigorous text. 2017 book — theory endures, pair with current stack docs · Phases 1–3.
- [Articulated Robotics (YouTube)](https://www.youtube.com/@ArticulatedRobotics) — free · beginner–intermediate · English · video series · build-along mobile robot with ROS 2, SLAM and Nav2; the most practical bridge from docs to a moving robot · Phases 1–3.
- [Kalman and Bayesian Filters in Python (Roger R. Labbe)](https://rlabbe.github.io/Kalman-and-Bayesian-Filters-in-Python/) — free (CC BY 4.0) · beginner–intermediate · English · interactive notebooks · Kalman/EKF/UKF/particle-filter intuition built in code — the estimation source for Phase 2 · Phase 2.
- [Stanford CS 224R — Deep Reinforcement Learning](https://cs224r.stanford.edu) — free course materials · advanced · English · a term of syllabus · imitation, offline/model-based RL and generalist robot policies; theory spine behind robot-learning libraries · Phase 4.

### Codebases & datasets to study

- [SLAM Toolbox (GitHub)](https://github.com/SteveMacenski/slam_toolbox) — free/open source · intermediate–advanced · English · study + use · the standard ROS 2 2D SLAM/localisation package (also from the Nav2 lead); read its parameter and lifecycle design · Phase 3.
- [ORB-SLAM3 (GitHub)](https://github.com/UZ-SLAMLab/ORB_SLAM3) — free/open source (check licence before commercial use) · advanced · English · study · reference visual/inertial SLAM system; excellent for learning feature-based SLAM, but examples and dependencies are dated — expect setup friction and do not copy its build into production blindly · Phases 3–4.
- [LeRobot documentation](https://huggingface.co/docs/lerobot/envhub_isaaclab_arena) — free/open source · intermediate–advanced · English · reference + tutorials · Hugging Face's robot-learning library: datasets, imitation/RL policies, real-robot tooling; entry point for learned manipulation — note this EnvHub/IsaacLab page carries a deprecation banner (written for older LeRobot/Isaac Sim versions), so verify versions before following it literally · Phase 4.

Start with ROS 2 docs, one simulator and Project 1. A second SLAM paper is rarely the bottleneck; a robot that reliably completes a task suite is.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** Python + C++, Linux, Git, ROS 2 (tf2, QoS, launch, rosbag2), Foxglove-style log visualisation.
- **Stacks:** Nav2 (mobile) or MoveIt 2 (manipulation), SLAM Toolbox / visual SLAM, calibration tooling.
- **Simulation:** Gazebo, MuJoCo, Isaac Sim; scenario suites in CI; domain randomisation for learned policies.
- **Perception/learning:** OpenCV and PyTorch via the [source bank](../../shared/sources/docs.md#official-docs), pose estimation, LeRobot-style imitation/RL, edge inference optimisation.
- **Validation:** ground-truth evaluation in sim, staged hardware trials, hazard analysis, watchdogs/e-stop, failure taxonomies with bag-file evidence.

## Projects to build

For every project publish: architecture diagram, frame tree, scenario suite, success rate/cycle time, failure videos with counts, calibration/config versions, and how to re-run it in simulation. A single highlight video is marketing, not evidence.

### 1. Beginner — Simulated mobile robot with honest localisation

ROS 2 differential-drive robot in Gazebo (or arm in MuJoCo) with LiDAR/IMU or camera sensing, odometry/IMU fusion, and a defined route/task.

- Acceptance criteria: one-command bring-up from the README; localisation error vs ground truth reported over the route (mean and worst case); sensor-dropout behaviour demonstrated; bag recording + replay shown; frame tree and timing rates documented.
- Proves to an employer: ROS 2 fluency, geometry/frames, estimation basics and reproducible debugging.

### 2. Intermediate — Navigation or manipulation scenario suite

Nav2 + SLAM Toolbox navigation in a mapped environment with dynamic obstacles, or MoveIt 2 pick-and-place with pose estimation — in simulation, over at least 20 scenario runs.

- Acceptance criteria: stated success rate and cycle time with variance; planner/controller parameters justified; recovery behaviours exercised (blocked path, localisation loss, grasp failure); failure taxonomy with counts and videos; regression suite runnable in CI or one script.
- Proves: stack integration, planning/control tuning and evaluation discipline — the core of the job.

### 3. Portfolio — Learned component + safety case (hardware if possible)

Augment/replace one component with a learned policy (imitation/RL) behind a safety monitor with classical fallback, on real hardware if accessible, otherwise high-fidelity simulation labelled honestly.

- Acceptance criteria: A/B evaluation learned vs classical on the same scenario suite; guardrails demonstrated (speed/force limits, watchdog, e-stop, fallback trigger); sim-to-real gap quantified or simulation limits stated; hazard analysis and staged-trial report; design doc covering alternatives (stack, sensors, algorithm) and maintenance/operations needs.
- Proves: job-level judgement — integration, safety, evaluation honesty and communication with non-ML stakeholders.

## GitHub repos to study

Study these as engineering artefacts — structure, tests, launch/config design, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- SLAM Toolbox and the Nav2/MoveIt ecosystems: lifecycle nodes, parameter design, behaviour-tree recovery logic.
- ORB-SLAM3: feature-based SLAM architecture — and a lesson in dependency/licence debt to avoid in your own code.
- LeRobot: dataset formats, policy training/evaluation tooling for learned manipulation.
- Contribute a small fix, test or docs improvement to one of them; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Skip generic robotics certificates. There is no widely recognised proctored robotics exam employers screen for; hiring probes geometry, estimation, control, ROS 2 system design and your scenario-suite results live, plus hardware debugging stories. Vendor/platform training is worth it only when a target employer runs that platform and asks for it. Spend the money on a hardware kit and compute instead.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `robotics engineer, robot learning, ROS 2, SLAM, motion planning, manipulation, mobile robot, autonomy engineer`. Read 20 real postings and tally repeated requirements — warehouse mobile robots, arms, drones and humanoids are different jobs under one title; apply to the flavour your projects evidence.
- **CV/LinkedIn keywords (only ones you can defend):** ROS 2, Nav2, MoveIt 2, SLAM, state estimation, Kalman filter, motion planning, control, C++, Python, Gazebo, MuJoCo, Isaac Sim, calibration, perception, sim-to-real, safety validation.
- CV bullets should carry measured results: success rate over scenario suites, localisation error, cycle time, latency budgets, failure modes closed. Never present a simulation highlight as field performance.
- **Interview topics and example question types:**
  - Geometry/estimation: "Transform this point between frames." / "Design a Kalman filter for this sensor pair — state, measurement model, noise sources."
  - System design: "Architect a warehouse mobile robot: subsystems, interfaces, rates, failure modes, safety monitors."
  - Planning/control: "Your robot oscillates near the goal / collides in narrow passages. Diagnose from these logs."
  - Debugging: "Localisation drifts after 20 minutes in the field but not in sim. Walk me through your isolation process."
  - Safety: "What must never happen, how do you detect it, and what does the robot do next?"
  - Coding: implement a transform, a PID controller, or a ROS 2 node with tests, live.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a working, validated robot behaviour — not a model. Productised offers that fit this role:

- **Simulation bring-up sprint:** ROS 2 + Gazebo/MuJoCo twin of a client's robot/task with a scenario suite, so they can test changes without hardware time.
- **Navigation/manipulation prototype:** fixed-scope Nav2 or MoveIt 2 integration against an agreed scenario suite and success-rate target, in simulation first.
- **Log-analysis & failure audit:** bag-file forensics on a misbehaving fleet — root-cause taxonomy, regression tests, prioritised fixes.
- **Perception-for-action integration:** calibration, pose estimation and latency/uncertainty budgeting wired into an existing planner, with fallback behaviour.
- Price against validation rigour and risk: simulation-only work is cheaper to guarantee than anything moving near people; put safety scope, trial stages and liability boundaries in writing first, and never freelance safety sign-off beyond your competence.

</details>

## Career progression

Typical growth: junior robotics/controls engineer → robotics AI engineer owning a subsystem end to end → senior/staff (system architecture, safety case, fleet learning) → autonomy lead, research scientist, or founder. Natural adjacent moves: [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md), [Computer Vision Engineer](computer-vision-engineer.md), [Reinforcement Learning Engineer](reinforcement-learning-engineer.md), [Machine Learning Engineer](machine-learning-engineer.md). Seniority here is mostly judgement: integration, failure analysis, safety and knowing when a classical solution beats a learned one.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Model-first thinking: a great detector wired to planning with no timestamps, frames, latency or uncertainty — and no fallback when it fails.
- Frame/unit/convention bugs debugged by trial and error instead of drawing the tf tree and unit-testing transforms.
- Demo-driven development: one highlight run, no scenario suite, no failure counts, no regression tests.
- Simulation naivety: perfect sensors and physics in sim, surprise on hardware; no domain randomisation, dropout tests or sim-to-real measurement.
- Ignoring timing: blocking calls in control loops, untuned QoS, stale transforms — the robot fails at 10 Hz, not in the notebook.
- Safety as an afterthought: constraints as soft penalties, no watchdog/e-stop/degraded mode, trials near people before bench validation.
- Portfolio of tutorial robots with no architecture diagram, metrics or failure videos — indistinguishable from coursework.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown, with dated material flagged in place.
- Last reviewed: 2026-12-23. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
