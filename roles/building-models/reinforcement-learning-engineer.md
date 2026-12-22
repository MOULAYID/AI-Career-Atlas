# Reinforcement Learning Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-22
> [Atlas index](../../README.md) › [Building models](README.md) › **Reinforcement Learning Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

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

Trains agents that learn by trial and reward — games, robotics, optimisation, recommendations and post-training of LLMs. The craft is framing a sequential decision problem (states, actions, rewards, horizon), building or adapting an environment/simulator, choosing an algorithm family that fits the data regime, and proving — with seeded, multi-run evaluation — that the learned policy beats strong baselines without exploiting loopholes in the reward.

| Question | Answer |
|---|---|
| Best for | People who enjoy probability, optimisation and experimental science, and want medium demand with medium–high remote potential. |
| Not for you if | You need a guaranteed job in a few weeks, dislike debugging non-deterministic training, or mainly want supervised prediction on a fixed dataset — see [Deep Learning Engineer](deep-learning-engineer.md). |
| Coding level | High |
| Maths level | High |
| Difficulty | Very hard |
| Realistic time to job-ready | 9–18 months of consistent, project-based study (faster with relevant prior experience) |
| Demand | Medium |
| Remote potential | Medium–High |
| Salary | **High relative to other AI roles.** Broad label only — pay varies widely by country, city, industry and experience. Check current listings for your market and see [how we handle salary evidence](../../docs/how-we-curate.md#salary-and-demand-evidence). |
| Similar / next roles | [Robotics AI Engineer](robotics-ai-engineer.md), [AI Research Scientist](ai-research-scientist.md), [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md) |

**RL Engineer vs Deep Learning Engineer, in one line:** deep learning learns from a fixed labelled dataset where the right answer is given; RL learns from consequences of its own actions, so the data distribution shifts as the policy improves and the reward definition *is* part of the product spec. If your problem has no sequential decisions or feedback loop, it is probably not an RL problem.

## What this role does day to day

- **Framing the decision problem with stakeholders:** agree the objective in business/physical terms, then translate it into state, action space, reward, episode horizon and constraints. Artifact: an MDP spec naming what the agent may observe and do, what it is rewarded for, and what must never happen (safety constraints are not just negative rewards).
- **Building the environment:** simulator integration, Gymnasium-style wrappers, observation/action normalisation, domain randomisation, fast vectorised rollouts. Often half the job — a slow or wrong simulator caps everything downstream. Artifact: versioned environment with unit tests (deterministic seeding, known-answer transitions).
- **Reward design and auditing:** shaping terms, penalties, curriculum stages — then deliberately hunting reward hacking (scoring well by doing something useless or dangerous). Artifact: reward changelog with the exploit each change closed.
- **Baselines before algorithms:** random, heuristic/rule-based, supervised/imitation and classical-control baselines, evaluated identically. Artifact: baseline table the RL result must beat to justify itself.
- **Training runs as experiments:** algorithm choice (PPO/SAC/DQN-family/offline RL), hyperparameter sweeps, seed variance, checkpoint selection on held-out evaluation episodes — never on training return. Artifact: experiment log with configs, seeds, learning curves and compute cost per run.
- **Evaluation and failure analysis:** success rate, return distribution (not just the mean), worst-case episodes, behaviour videos/trajectories, sensitivity to initial conditions and simulator parameters. Artifact: failure taxonomy with counts.
- **Sim-to-real / offline-to-online transfer:** domain randomisation, system identification, offline RL from logged data with off-policy evaluation, staged real-world trials with guardrails where hardware or users are involved.
- **LLM post-training variant:** reward modelling from preferences, PPO/GRPO-style optimisation, KL control, over-optimisation checks against held-out human judgement. Same discipline, different environment: the "simulator" is a reward model, and it can be hacked too.
- **Communication:** explain variance honestly ("mean return improved, but 1 run in 5 collapses"), show failure videos, negotiate scope when the reward stakeholders asked for is not the behaviour they want.

Typical collaborators: simulation/robotics engineers, ML platform engineers (training infra), product/domain experts (what "good" means), safety reviewers, and data engineers for logged trajectories.

## Skills map

### Must have — and what "good" looks like

- **Python + PyTorch in anger:** vectorised environments, replay buffers, profiling rollout vs learner bottlenecks. "Good" = your training script is seeded, config-driven, resumable, and a stranger can reproduce your curve from the README.
- **Probability and MDP theory:** Markov decision processes, Bellman equations, value/policy functions, temporal-difference learning, exploration–exploitation. "Good" = you can derive why Q-learning is off-policy, what the discount factor does to behaviour, and when function approximation breaks convergence guarantees.
- **Core algorithm families:** value-based (DQN and fixes), policy gradient (REINFORCE → actor-critic → PPO), off-policy actor-critic (SAC/TD3), model-based and offline RL at least conceptually. "Good" = you pick by action space, sample budget and data regime, not fashion, and can state each family's characteristic failure mode.
- **Environment engineering:** Gymnasium API, wrappers, observation design, reward shaping, curriculum, domain randomisation. "Good" = you test the environment like software and can prove a bug is in the env, the reward or the algorithm — separately.
- **Experiment design for noisy results:** multiple seeds, confidence intervals on returns, held-out evaluation, checkpoint-selection discipline, compute accounting. "Good" = you never report a single-seed best checkpoint as "the result".
- **Debugging RL specifically:** learning-curve reading (collapse, plateau, entropy crash), value-loss and KL diagnostics, gradient norms, advantage-normalisation checks. "Good" = you have a checklist and use it before touching hyperparameters at random.

### Should have

- Imitation learning and offline RL (behaviour cloning, DAgger, conservative methods, off-policy evaluation) — most real deployments cannot explore freely.
- Distributed/parallel training: vectorised rollouts, asynchronous actors, GPU/CPU placement; RLlib-style scaling when one machine is not enough.
- Multi-agent basics: self-play, opponent modelling, PettingZoo-style APIs, non-stationarity.
- RLHF/RLVR literacy if targeting LLM post-training: preference data, reward models, KL penalties, direct alignment alternatives (DPO) and when RL still wins.
- Simulation literacy for your domain (physics engines, latency, sensor noise) and safety thinking: constraints, shielding, human override.

### Nice to have

- Adjacent-role skills from: [Robotics AI Engineer](robotics-ai-engineer.md), [AI Research Scientist](ai-research-scientist.md), [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md).
- Public writing, open-source contributions, or community teaching in this niche; reproduced papers with honest deltas from the original.

### Keywords from real job posts

`reinforcement learning, RL engineer, PPO, SAC, policy optimisation, Gymnasium, Stable Baselines3, offline RL, imitation learning, RLHF, reward modelling, simulation, sim-to-real, multi-agent`

## Prerequisites

- Strong Python and comfort training neural networks in PyTorch — see [Foundations](../../shared/foundations.md) (Python, Git, maths for ML, ML basics).
- Probability at working level: expectation, variance, conditional probability, sampling; linear algebra and calculus enough for gradients.
- Supervised deep learning first: if you cannot train, validate and debug a classifier, RL will hide that gap behind noise.
- No robotics hardware required to start; simulation is the entry point.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

Timings assume ~8–12 focused hours/week and prior deep-learning ability. Extend Phase 1 if probability is new.

### Phase 1 — MDPs and tabular RL (weeks 1–6)

- Learn: bandits, MDPs, Bellman equations, dynamic programming, Monte Carlo, TD learning, Q-learning/SARSA — Sutton & Barto chapters 1–8 with David Silver's lectures alongside (sources below).
- Build: tabular agents on gridworld/FrozenLake-style tasks; value iteration and Q-learning from scratch in NumPy.
- [ ] ✅ Checkpoint: You should now be able to write the Bellman optimality equation from memory, explain exploration vs exploitation with an example, and show a tabular agent converging — averaged over seeds.

### Phase 2 — Deep RL core: value-based and policy gradient (months 2–4)

- Learn: DQN and its fixes (replay, target networks, Double/Dueling), REINFORCE, actor-critic, advantage estimation, PPO's clipped objective. Work through Spinning Up and the Hugging Face Deep RL Course hands-ons.
- Build: DQN on a discrete Gymnasium task and PPO (via Stable Baselines3, then read CleanRL's single-file version) on a continuous-control task, both against random/heuristic baselines.
- [ ] ✅ Checkpoint: You should now be able to explain why PPO clips, diagnose a collapsed run from its curves, and report results as mean ± spread over at least 5 seeds with held-out evaluation.

### Phase 3 — Off-policy, continuous control and environment craft (months 4–7)

- Learn: SAC/TD3, replay-buffer design, observation/reward engineering, curriculum and domain randomisation, hyperparameter sensitivity (learning rate, batch/rollout size, discount, entropy).
- Build: Project 2 below — a custom environment wrapper with tests, reward-hacking audit, and an algorithm comparison under equal compute.
- [ ] ✅ Checkpoint: You should now be able to take a new Gymnasium-style problem, choose an algorithm family with reasons, and find at least one reward exploit before your stakeholders do.

### Phase 4 — Offline RL, imitation and real-data regimes (months 6–10)

- Learn: behaviour cloning, offline RL conservatism, off-policy evaluation and its limits, dataset quality/coverage diagnostics (Minari/D4RL-style data), when logged data cannot support the policy you want.
- Build: train from a fixed logged dataset only, evaluate honestly, and write up what the data does not cover.
- [ ] ✅ Checkpoint: You should now be able to explain distribution shift in offline RL, why naive Q-learning on logged data overestimates, and what evidence would make you trust a policy before any live trial.

### Phase 5 — Specialise: robotics, games/multi-agent, or LLM post-training (months 8–14)

- Learn: one track deeply — sim-to-real and control, self-play/multi-agent, or RLHF/RLVR with reward modelling (RLHF book below). Read 3–5 papers end to end and reproduce one result or ablation.
- Build: Project 3 below in your chosen track, with failure videos/trajectories and a safety/constraints note.
- [ ] ✅ Checkpoint: You should now be able to defend your specialisation choices in an interview: data regime, algorithm, evaluation protocol, known failure modes, and what you would do with 10× compute or real-world access.

### Phase 6 — Portfolio and job readiness (months 12–18, overlapping)

- Polish the three projects, publish learning curves with seed variance and compute cost, practise theory + debugging interviews, tailor CV bullets with measured results.
- [ ] ✅ Checkpoint: A stranger can re-run each project, see baselines and failure cases, and understand your trade-offs in 10 minutes.

## Three ways to learn this role

- **Free-only path:** Sutton & Barto + David Silver + Spinning Up + Hugging Face Deep RL Course + Gymnasium/Stable Baselines3/CleanRL docs (all free below), plus the [shared source bank](../../shared/sources/courses.md#courses) for deep-learning foundations. Cost: your time and modest compute — most early work runs on CPU or a single consumer GPU.
- **Fastest path:** Hugging Face course hands-ons → Spinning Up key concepts → Stable Baselines3 PPO/SAC projects with proper multi-seed evaluation → one specialisation track. Skip tabular theory beyond Phase 1 essentials only if you already know it; interviews will still probe it.
- **Deep path:** Full Sutton & Barto, CS234/CS285 lectures, reproduce a paper, contribute to CleanRL/Stable Baselines3/TorchRL, and publish failure analyses. This is the research-leaning route.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

Shared foundations are curated once in the [source bank](../../shared/source-bank.md) — start with [courses](../../shared/sources/courses.md#courses), [books](../../shared/sources/books.md#books), [official docs](../../shared/sources/docs.md#official-docs) and [YouTube](../../shared/sources/youtube.md#youtube) there. The role-specific sources below were verified on 2026-12-22. Format: cost · level · language · estimated time · why chosen · roadmap phase.

### Courses & structured learning

- [Hugging Face Deep Reinforcement Learning Course](https://huggingface.co/learn/deep-rl-course/unit0/introduction.md) — free · beginner–intermediate · English · ~8 units, 3–4 hours/week each · theory plus hands-ons with Stable Baselines3, CleanRL and Sample Factory; the friendliest structured on-ramp. Note: the course page states it is in low-maintenance mode, so expect some dated details · Phases 1–3.
- [David Silver — UCL Reinforcement Learning course](https://davidstarsilver.wordpress.com/teaching/) — free · intermediate · English · 10 lectures · classic tabular-to-function-approximation series tracking Sutton & Barto. Dated (2015, stops around DQN) — use for foundations, not state of the art · Phase 1.
- [Stanford CS234 — Reinforcement Learning](https://web.stanford.edu/class/cs234/index.html) — free materials (paid Stanford Online version exists) · advanced · English · one term · rigorous path from MDPs through policy search, offline RL, exploration and RLHF; check the site for the current offering's public materials · Phases 1, 4–5.
- [UC Berkeley CS285 — Deep Reinforcement Learning](https://rail.eecs.berkeley.edu/deeprlcourse/) — free materials · advanced · English · one term · Sergey Levine's deep RL course: imitation, policy gradients, actor-critic, model-based and offline RL, exploration; the deep-track backbone · Phases 3–5.

### Books & long-form references

- [Sutton & Barto — Reinforcement Learning: An Introduction, 2nd edition](http://incompleteideas.net/book/the-book-2nd.html) — free PDF from the authors (paid print) · intermediate–advanced · English · one term, read selectively · the field's textbook: MDPs, TD learning, function approximation, policy gradients, planning. 2018 edition — pair with newer material for deep RL practice · Phases 1–4.
- [OpenAI Spinning Up in Deep RL](https://spinningup.openai.com/en/latest/) — free · intermediate · English · days to weeks · precise key-concepts and algorithm pages (VPG, TRPO, PPO, DDPG, TD3, SAC) with code; frozen/maintenance-era material, still the clearest bridge from theory to implementations · Phase 2.
- [Nathan Lambert — Reinforcement Learning from Human Feedback (RLHF book)](https://rlhfbook.com/) — free online (paid print) · intermediate–advanced · English · weeks, read selectively · the full LLM post-training pipeline: instruction tuning, reward models, PPO and direct alignment, over-optimisation; essential for the LLM track · Phase 5.

### Official docs, libraries & environments

- [Gymnasium documentation](https://gymnasium.farama.org/) — free/open source · beginner–advanced · English · reference + tutorials · the standard environment API (`reset`/`step`, spaces, wrappers) every RL library speaks; learn it before any algorithm library · Phases 1–3.
- [Stable Baselines3 documentation](https://stable-baselines3.readthedocs.io/) — free/open source · intermediate · English · reference · reliable PyTorch implementations of PPO, SAC, DQN and friends; the pragmatic first library for projects (root URL serves current docs) · Phases 2–3.
- [CleanRL (GitHub)](https://github.com/vwxyzjn/cleanrl) — free/open source · intermediate–advanced · English · per-file study · single-file, readable implementations built for learning and reproduction; read the PPO file after using SB3 so the algorithm stops being a black box · Phases 2–4.
- [PettingZoo — RLlib tutorial](https://pettingzoo.farama.org/tutorials/rllib/holdem/) — free/open source · intermediate–advanced · English · an afternoon · entry point to the multi-agent environment API (the Gymnasium analogue for many agents) with a worked training example · Phase 5 (multi-agent track).
- [Ray RLlib documentation](https://docs.ray.io/en/latest/rllib/) — free/open source · advanced · English · reference · scalable/distributed RL (multi-agent, offline, external simulators) for when single-machine training is the bottleneck · Phase 5.
- [TorchRL (GitHub)](https://github.com/pytorch/rl) — free/open source · advanced · English · reference + tutorials · PyTorch-native, modular RL components and environment wrappers; study its design even if you ship with SB3 · Phases 3–5.
- [Minari (GitHub)](https://github.com/Farama-Foundation/Minari) — free/open source · intermediate–advanced · English · days · standard format/hosting for offline RL datasets (including regenerated D4RL), so Phase 4 work uses maintained data instead of deprecated benchmarks · Phase 4.

Start with one course, Sutton & Barto alongside, and Project 1. Reading a second algorithm survey is rarely the bottleneck; evaluated training runs are.

</details>

## Tools & stack

Learn concepts first, then the current tool; names change faster than concepts.

- **Core:** Python, PyTorch (see [source bank](../../shared/sources/docs.md#official-docs)), NumPy, experiment tracking with configs/seeds/curves.
- **Environments:** Gymnasium API and wrappers; domain simulators for your track (physics, games, or a reward model for LLM post-training); vectorised rollouts.
- **Algorithms:** Stable Baselines3 for reliable baselines, CleanRL for readable implementations, RLlib/TorchRL when scaling or customising.
- **Data:** logged trajectories with coverage diagnostics (Minari-style), replay buffers, preference datasets for RLHF.
- **Evaluation:** held-out episodes, multi-seed reporting, behaviour videos, failure taxonomies, compute-cost accounting per result.

## Projects to build

For every project publish: MDP spec, baselines, algorithm and hyperparameters, seeds, learning curves with spread, held-out evaluation, failure cases, compute cost, and how to re-run it. A single best-seed curve is marketing, not evidence.

### 1. Beginner — Tabular-to-deep comparison on one task family

Solve the same small task (e.g. gridworld or a discrete Gymnasium control task) with tabular Q-learning and with DQN, under identical evaluation.

- Acceptance criteria: both agents seeded and run at least 5 times; random and heuristic baselines reported; learning curves show mean and spread; written note on where function approximation helped or hurt; environment/reward choices justified in an MDP spec.
- Proves to an employer: you understand the theory-to-deep-RL transition and evaluate honestly instead of cherry-picking runs.

### 2. Intermediate — Custom environment with reward-hacking audit

Build or substantially wrap an environment for a plausible applied problem (inventory, energy scheduling, traffic signal, warehouse routing in simulation), train PPO and SAC (or DQN if discrete) under equal compute, and audit the reward.

- Acceptance criteria: environment has unit tests and deterministic seeding; at least two reward exploits found and closed (documented before/after); algorithm comparison uses held-out scenarios, not training return; sensitivity check over initial conditions or simulator parameters; failure taxonomy with counts and example trajectories.
- Proves: environment craft, reward design and experimental discipline — the skills that separate RL engineers from tutorial followers.

### 3. Portfolio — Specialisation project with transfer or safety story

One track, done deeply: sim-to-real-style robustness (domain randomisation + parameter-shift evaluation), multi-agent self-play, offline RL from logged data with off-policy evaluation, or RLHF-style post-training of a small model with over-optimisation checks.

- Acceptance criteria: strong non-RL baseline beaten or honestly not beaten (with analysis); evaluation protocol stated before results; robustness/safety evaluation (distribution shift, constraints, worst-case episodes); compute budget reported; design doc covering alternatives considered (algorithm family, reward design, data regime) and what real-world deployment would still require.
- Proves: job-level judgement in a specialisation — framing, evaluation, safety and communication, not just training curves.

## GitHub repos to study

Study these as engineering artefacts — structure, tests, evaluation protocol, issues — not as copy-paste sources. (Links above; not repeated here to keep one canonical listing per source.)

- CleanRL: how single-file implementations stay readable, and how its benchmark reporting handles seeds.
- Stable Baselines3 and TorchRL: library design, algorithm configuration, and test coverage for stochastic code.
- Gymnasium, PettingZoo and Minari: environment/dataset APIs, wrappers, versioning and reproducibility metadata.
- Contribute a small fix, test or docs improvement to one of them; maintainers' review teaches professional standards fast.

## Certifications: worth it or skip?

Skip generic RL certificates. There is no widely recognised proctored RL exam that employers screen for; hiring probes MDP theory, algorithm trade-offs, debugging and your evaluated projects live. A cloud ML certification is worth it only when target employers explicitly ask for it and only on the stack you will use. Spend the money on compute for multi-seed project runs instead.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

- Search with: `reinforcement learning engineer, RL engineer, policy optimisation, offline RL, RLHF, robot learning`. Read 20 real postings and tally repeated requirements — robotics, games, optimisation and LLM post-training are different jobs under one title; apply to the flavour your projects evidence.
- **CV/LinkedIn keywords (only ones you can defend):** reinforcement learning, MDPs, PPO, SAC, DQN, actor-critic, offline RL, imitation learning, Gymnasium, Stable Baselines3, PyTorch, reward design, sim-to-real, multi-agent, RLHF, experiment design, multi-seed evaluation.
- CV bullets should carry measured results: return/success-rate vs named baselines, seed count, evaluation protocol, compute cost, failure modes closed. Never present a single-seed best checkpoint as production impact.
- **Interview topics and example question types:**
  - Theory: "Derive the Bellman optimality equation." / "Why is Q-learning off-policy and SARSA on-policy?" / "What does the discount factor do to the optimal policy?"
  - Algorithm choice: "Discrete actions, expensive simulator, logged data only — what do you run and why?" / "PPO vs SAC for this control task?"
  - Debugging: "Training return rises, evaluation collapses. Walk me through your checklist." (Reward hacking, checkpoint selection, observation leakage, entropy collapse, env bugs.)
  - Evaluation: "Your agent beats the baseline on mean return. Convince me it's real." (Seeds, intervals, held-out scenarios, worst cases.)
  - Reward design: "Design a reward for X. How will the agent cheat, and how do you catch it?"
  - Coding: implement Q-learning, a replay buffer, or a PPO loss term live, with tests.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Sell a measured decision improvement, not an agent. Productised offers that fit this role:

- **RL feasibility audit:** assess whether a client's sequential decision problem suits RL at all vs rules/optimisation/supervised learning; deliver an MDP spec, baseline results and a go/no-go with compute estimate. Often the most valuable deliverable is "don't use RL here".
- **Simulator + baseline sprint:** build/wrap the environment, implement heuristic and imitation baselines, and report headroom before any RL training is sold.
- **Policy optimisation pilot:** fixed-scope training against an agreed evaluation protocol (held-out scenarios, seed count, safety constraints) with a failure-mode report.
- **RLHF/post-training evaluation review:** audit reward-model over-optimisation, KL control and held-out human evaluation for an LLM feature.
- Price against evaluation rigour and risk: simulation-only work is cheaper to guarantee than anything touching hardware or live users; put safety constraints and trial boundaries in writing first.

</details>

## Career progression

Typical growth: junior/associate RL or ML engineer → RL engineer owning an environment + policy end to end → senior/staff (algorithm strategy, simulation platform, safety evaluation) → research scientist, robotics/AV specialist, or founder. Natural adjacent moves: [Robotics AI Engineer](robotics-ai-engineer.md), [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md), [AI Research Scientist](ai-research-scientist.md), [Deep Learning Engineer](deep-learning-engineer.md), [Machine Learning Engineer](machine-learning-engineer.md). Seniority here is mostly judgement: framing, reward design, evaluation honesty and knowing when RL is the wrong tool.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Using RL where supervised learning, planning or a heuristic would win — no baseline, no comparison, no justification.
- Reward hacking discovered by stakeholders instead of by you: no exploit hunt, no held-out scenarios, constraints encoded as soft penalties.
- Single-seed reporting and best-checkpoint cherry-picking; training return presented as evaluation.
- Tuning hyperparameters randomly before checking environment bugs, observation leakage, reward scale and evaluation protocol.
- Ignoring sample/compute cost: an algorithm that needs 100× the simulator budget is a different product, not a better one.
- Offline RL naivety: training on logged data as if exploration were free, with no coverage or off-policy-evaluation analysis.
- Portfolio of Atari/CartPole screenshots with no MDP spec, baselines, curves or failure cases — indistinguishable from a tutorial.

</details>

## Status & contributing

- Status: **v2 — deepened 2026-12-22, sources verified.** Shared sources live in the [shared source bank](../../shared/source-bank.md); role-specific sources above were checked on the date shown, with dated material flagged in place.
- Last reviewed: 2026-12-22. Salary/demand labels are broad and dated — see [How we curate](../../docs/how-we-curate.md).
- Improve this page: [Contributing](../../CONTRIBUTING.md) · [Suggest a resource](../../.github/ISSUE_TEMPLATE/suggest-resource.md) · [Report a broken link](../../.github/ISSUE_TEMPLATE/broken-link.md)
