# Computer Vision Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **Computer Vision Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

> **One-line summary:** Build systems that see — detection, segmentation, tracking, OCR, visual inspection and search — that survive real cameras, real lighting and real latency budgets.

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

| Factor | Reality |
|---|---|
| Coding needed | High |
| Maths needed | Medium–High |
| Difficulty | Hard |
| Typical time to job-ready | 6–12 months |
| Demand | High |
| Remote-friendliness | Medium–High |
| Salary potential | High (broad band; see [how we curate](../../docs/how-we-curate.md#salary-and-demand-evidence)) |
| Best for | People who like geometry, images, hardware constraints and measurable accuracy |

**Choose this role if** you want to ship perception: cameras that count, inspect, read, track and measure. **Choose a neighbour instead if** you mainly want to *generate* images/video — that is [Generative AI Engineer](generative-ai-engineer.md). Computer vision and GenAI share backbones (ViTs, CLIP-style models, diffusion features) but differ in the job: CV is judged by mAP/IoU, false-negative cost, latency and robustness to a new camera; GenAI is judged by output quality, consistency and controllability. A vision-language model demo is not a deployed detector.

Other neighbours: [Deep Learning Engineer](deep-learning-engineer.md) for model-training craft in general, [Autonomous Vehicles Engineer](../industry-specialists/autonomous-vehicles-engineer.md) for vehicle perception stacks, [Robotics AI Engineer](robotics-ai-engineer.md) when vision drives a robot, and [Data Annotation / AI Trainer](../data/data-annotation-ai-trainer.md) for the labelling operation your models depend on.

## What this role does day to day

- **Framing with stakeholders:** turn "spot defects / count people / read plates" into a task definition, label schema, metric, operating threshold and latency ceiling — plus a classical baseline that must be beaten. Artifact: one-page spec with example frames, edge cases and the ship/no-ship metric.
- **Becoming one with the images:** look at hundreds of raw frames before modelling; check blur, exposure, compression, camera angles, object sizes in pixels. Artifact: data card with size/brightness distributions per camera and site.
- **Annotation design:** write guidelines with borderline examples, measure annotator agreement, hunt label errors. Artifact: guideline + agreement report; most "model problems" are label problems.
- **Training and tuning:** fine-tune detectors/segmenters, choose input resolution, augmentation that matches real nuisance variation, class-imbalance handling. Artifact: tracked experiments where each run answers one question.
- **Error analysis:** slice by class, object size, lighting, camera, site, occlusion; read the worst failures; decide if the fix is data, labels, augmentation, architecture or threshold. Artifact: failure taxonomy with counts and example images.
- **Threshold and operating-point work:** trade false negatives against false alarms using the client's real costs (a missed defect vs a stopped line). Artifact: precision/recall curve with the chosen point justified in money or safety terms.
- **Deployment:** export (ONNX/TensorRT-style), quantise, verify preprocessing parity between training and serving, measure end-to-end FPS including decode and post-processing on the target device.
- **Monitoring:** drift detection when cameras move, seasons change or a new product variant appears; retraining triggers and rollback plan.

Typical collaborators: operations/quality managers who own the line or site, camera/hardware installers, annotation vendors, product managers, safety/compliance where people are filmed, and MLOps for serving.

## Skills map

### Must have — and what "good" looks like

- **Image fundamentals:** colour spaces, resizing/interpolation effects, noise, blur, exposure, compression artefacts. "Good" = you can explain why a model trained on pristine images fails on a cheap CCTV feed, and reproduce that failure on demand.
- **Detection/segmentation evaluation:** IoU, precision/recall, AP/mAP (and which IoU thresholds), NMS, confidence thresholds, panoptic/instance vs semantic distinctions. "Good" = you choose a threshold from an operating-cost argument, not the default 0.5, and report per-class and per-size slices.
- **Transfer learning:** pretrained backbones, freezing schedules, input-resolution trade-offs, fine-tune vs from-scratch judgement. "Good" = a fine-tuned small model beats your from-scratch model and you can say why, with ablations.
- **Data craft:** annotation quality, augmentation policy design, leakage-safe splits (same scene/video/site never in both train and test), hard-example mining. "Good" = your split is by site/camera/time, and you can defend it in an interview.
- **PyTorch + OpenCV fluency:** datasets/dataloaders, transforms, custom losses where needed, classical preprocessing. "Good" = you debug shape/channel-order/normalisation bugs by inspection, not by trial and error.
- **Deployment realism:** export formats, quantisation, batching, preprocessing parity, latency budgets. "Good" = end-to-end FPS/latency measured on target hardware, including decode and NMS.

### Should have

- Tracking (association, ID switches, track fragmentation) and video-level evaluation, not just per-frame metrics.
- OCR/document layout, pose/keypoints, depth estimation and camera calibration/geometry.
- Open-vocabulary models (SAM/CLIP-style) and VLMs used as labellers/triagers — always evaluated against a measured test set.
- Active learning and labelling-budget strategy; synthetic data where it genuinely helps, with domain-gap checks.

### Nice to have

- 3D vision, SLAM, stereo geometry; embedded C++ or GPU kernel work for a measured bottleneck.
- Privacy-preserving on-device inference and face/people-data handling under regulation.
- Adjacent-role skills from: [Generative AI Engineer](generative-ai-engineer.md), [Deep Learning Engineer](deep-learning-engineer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md).

### Keywords from real job posts

`computer vision engineer, PyTorch, OpenCV, object detection, segmentation, YOLO, Detectron2, tracking, OCR, TensorRT, ONNX, edge AI, mAP, Albumentations, data annotation`

## Prerequisites

- Python, Git, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md), especially its maths-for-ML and ML-basics blocks.
- Comfort reading an image as an array: shapes, channels, dtype ranges, plotting histograms of box sizes and brightness.
- One classical ML model end to end, so a neural net is a choice, not a reflex; probability at the level of thresholds and calibration.
- Access to a GPU (cloud or local) from Phase 3 onward; Phases 1–2 run on CPU/free tiers.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

### Phase 1 — Images and classical CV (weeks 1–4)

Learn: arrays, colour spaces, filtering, edges, contours, template matching, morphology, camera basics; OpenCV via the [source bank](../../shared/sources/docs.md#official-docs).

**You should now be able to:** build a classical pipeline (document-scan cleanup, colour-based counting, barcode/plate region finding) and state exactly where and why it breaks.

### Phase 2 — Classification and transfer learning (weeks 5–10)

Learn: CNNs, augmentation, fine-tuning, calibration, error analysis, class imbalance.

**You should now be able to:** fine-tune a pretrained classifier that beats a classical baseline, with sliced evaluation (lighting, distance, device) and a confusion analysis you can explain to a non-specialist.

### Phase 3 — Detection and segmentation (months 3–5)

Learn: anchor/anchor-free detectors, YOLO-family and two-stage models, instance/semantic segmentation, mAP properly (IoU thresholds, per-class AP, small-object AP).

**You should now be able to:** train a detector/segmenter on your own annotated set, report mAP and per-class AP, choose an operating threshold from error costs, and produce a failure taxonomy with example images.

### Phase 4 — Data at scale (months 5–7)

Learn: annotation guidelines and agreement, label-error hunting, augmentation policy design, dataset versioning, hard-example mining, leakage-safe splitting.

**You should now be able to:** show a measured improvement from data fixes alone (no architecture change) and defend your split strategy against leakage challenges.

### Phase 5 — Foundation models and open vocabulary (months 7–9)

Learn: SAM-style promptable segmentation, CLIP-style zero-shot classification, VLMs as labellers/triagers, open-vocabulary detection — evaluated, not trusted.

**You should now be able to:** compare a fine-tuned detector against an open-vocabulary approach on the same held-out set with latency and cost, and pick based on evidence rather than demo quality.

### Phase 6 — Edge deployment and portfolio (months 9–12)

Learn: export, quantisation, tracking, drift monitoring, privacy review for filming people, model cards.

**You should now be able to:** demo a real-time system on constrained hardware with an FPS/latency budget, preprocessing-parity tests, a model card with limits, and a monitoring plan.

## Three ways to learn this role

- **Free-only path:** CS231n notes + torchvision/timm + Ultralytics/Detectron2 docs + COCO/Open Images data (below), plus the [shared source bank](../../shared/sources/courses.md#courses) for deep-learning foundations. Cost: your time and GPU access (free tiers suffice early).
- **Fastest path:** A structured deep-learning course from the source bank, then straight into a YOLO-family project on a real dataset with FiftyOne-style error analysis; learn theory only where your failures demand it.
- **Deep path:** CS231n in full, geometry/calibration (Kornia), MMDetection/Detectron2 code study, and a second specialism (tracking, OCR or 3D). Aim at perception/platform roles, where depth is paid for.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

### Courses & structured learning

- [Stanford CS231n](https://cs231n.github.io/) — free · intermediate–advanced · English · a term of lectures/assignments · the canonical deep-vision course; the current site includes transformers, self-supervised learning and diffusion/CLIP/DINO material alongside CNNs · Phases 2–5.
- [LearnOpenCV](https://learnopencv.com/) — free tutorials (paid courses exist) · beginner–advanced · English · per-tutorial hours · practical OpenCV/YOLO/deployment walkthroughs; check each post's date, quality varies by topic · Phases 1–6.

### Official docs & tools

- [torchvision documentation](https://docs.pytorch.org/vision/stable/index.html) — free/open source · intermediate · English · reference · transforms, pretrained models/weights, datasets and detection/segmentation/keypoint operators in the PyTorch ecosystem · Phases 2–3.
- [Ultralytics documentation](https://docs.ultralytics.com/) — free docs; check model licence terms before commercial use · beginner–intermediate · English · reference + guides · the fastest route to a working YOLO-family detector/segmenter/tracker; know its limits before relying on it in production · Phase 3.
- [Albumentations documentation](https://albumentations.ai/docs/) — free/open source (check current licence options on the site) · intermediate · English · reference · target-aware augmentation for classification, detection, segmentation, keypoints and OCR, with guidance on choosing policies · Phases 2–4.
- [FiftyOne documentation](https://docs.voxel51.com/) — free/open source core · intermediate · English · reference + guides · visualise datasets, mine hard samples, find label mistakes, evaluate by slice — the error-analysis habit that separates engineers from notebook demos · Phase 4.
- [Kornia](https://www.kornia.org/) — free/open source · advanced · English · reference · differentiable geometry, camera models, homographies and feature matching in PyTorch; for calibration/3D-leaning work · Phases 5–6.
- [NVIDIA TensorRT documentation](https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html) — free docs · advanced · English · reference · engine building and quantisation (FP16/INT8) for edge deployment and latency budgets · Phase 6.

### Data

- [COCO dataset](https://cocodataset.org/) — free for research use (check terms) · intermediate · English · reference · the standard detection/segmentation benchmark and format; learn its annotation schema and evaluation protocol · Phase 3.
- [Open Images](https://storage.googleapis.com/openimages/web/index.html) — free (check per-image licences) · intermediate · English · reference · very large box/segmentation/relationship annotations, useful for pretraining and rare classes · Phase 4.

Annotation tooling is covered on the [Data Annotation / AI Trainer](../data/data-annotation-ai-trainer.md) page; OpenCV itself is in the [shared source bank](../../shared/sources/docs.md#official-docs), and general deep-learning courses/books are in the [source bank](../../shared/sources/courses.md#courses) rather than repeated here.

</details>

## Tools & stack

- **Core:** Python, PyTorch + torchvision/timm, OpenCV, Albumentations.
- **Detection/segmentation:** Ultralytics for speed of iteration; Detectron2 or MMDetection when you need control, unusual heads or research-grade configs — learn one deeply rather than five superficially.
- **Data QA:** FiftyOne-style dataset visualisation and slice evaluation; versioned datasets with datasheets.
- **Deployment:** ONNX Runtime / TensorRT-style export, quantisation, Docker for reproducible serving, monitoring for drift and threshold decay.

## Projects to build

### 1. Beginner — Robust classifier with sliced evaluation

Fine-tune a pretrained model on a messy real dataset; evaluate by lighting/device/distance slices; include a classical baseline.

**Acceptance criteria:** leakage-safe split documented; per-slice metrics; failure gallery with causes; augmentation policy justified by observed nuisance variation.

**Employer signal:** you evaluate like an engineer, not a leaderboard chaser.

### 2. Intermediate — Detector/segmenter for a real use case

Annotate your own data (guideline included), train, and iterate via error analysis.

**Acceptance criteria:** mAP + per-class AP; threshold chosen from miss/false-alarm costs; small-object and occlusion slices; at least one data-only improvement measured; annotation agreement or label-error check reported.

**Employer signal:** end-to-end ownership of data, model and operating point.

### 3. Portfolio — Deployed real-time vision system

Tracking, counting or inspection on constrained hardware or in-browser, with monitoring.

**Acceptance criteria:** end-to-end FPS/latency on named hardware; preprocessing-parity tests; drift/failure monitoring plan; privacy note if people are filmed; model card with limits.

**Employer signal:** you can ship perception that survives contact with a real camera.

## GitHub repos to study

- [huggingface/pytorch-image-models (timm)](https://github.com/huggingface/pytorch-image-models) — free/open source · intermediate–advanced · English · ongoing reference · huge backbone zoo with pretrained weights and train/eval/export scripts; study how backbones are compared fairly · Phase 2.
- [facebookresearch/detectron2](https://github.com/facebookresearch/detectron2) — free/open source (Apache-2.0) · advanced · English · days to study · reference detection/segmentation platform (Mask R-CNN, Cascade R-CNN, panoptic, ViTDet); an older codebase (2019–), still the clearest production-grade design to read · Phase 3.
- [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection) — free/open source (Apache-2.0) · advanced · English (Chinese docs too) · days to study · modular detection toolbox and model zoo; check version/PyTorch compatibility at install time · Phase 3.
- [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything) — free/open source (Apache-2.0) · intermediate–advanced · English · hours–days · promptable segmentation (SAM, 2023; SAM 2 linked from the repo) for annotation assistance and zero-shot masks — evaluate before trusting · Phase 5.
- [roboflow/supervision](https://github.com/roboflow/supervision) — free/open source (MIT) · beginner–intermediate · English · hours · model-agnostic detections object, annotators, zones/counting, tracking glue and metrics; the "around the model" layer most demos skip · Phases 3–6.
- [openai/CLIP](https://github.com/openai/CLIP) — free/open source (MIT) · intermediate–advanced · English · study the model card · the original zero-shot image–text model behind open-vocabulary work (2021; evaluate against newer successors before shipping) · Phase 5.

## Certifications: worth it or skip?

Worth it only when a target employer or regulated industry requires a named credential (vendor edge-AI or cloud-vision certs, for example) — verify the current exam name/version on the provider's official page before paying; they change. Skip generic "computer vision certificates" that test definitions; a deployed system with honest metrics outweighs them. Selection criteria: proctored, hands-on, current version, recognised by employers you actually want.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

**Where the jobs are:** manufacturing inspection, retail analytics, logistics/warehousing, security/safety monitoring, agriculture, medical imaging (extra regulation), automotive/robotics perception, document/OCR processing.

**CV:** lead with deployed outcomes (accuracy at a stated operating point, FPS on named hardware, cameras/sites covered), link the failure analysis, name your evaluation protocol and split strategy.

**Interview question types:**

- IoU/mAP/NMS mechanics, and why mAP can rise while the deployed system gets worse.
- Anchor vs anchor-free trade-offs; small-object failure modes and fixes (resolution, tiling, feature pyramids).
- Why random frame splits leak, and how you would split video/site data instead.
- Threshold choice under asymmetric costs; calibration of detector confidence.
- Augmentation that hurts (flipping text, colour-jittering a colour-coded defect) and how you would detect it.
- Camera geometry/calibration basics; rolling shutter, motion blur, compression effects.
- Edge optimisation ladder: resolution, pruning, quantisation, distillation, hardware accelerators.
- When a VLM/open-vocabulary model beats a fine-tuned detector, and when it must not be trusted.
- Privacy handling for face/people data, retention and on-device processing.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Productised offers that clients actually buy:

- **Visual-inspection feasibility sprint:** fixed-scope dataset audit + baseline detector + go/no-go report with sliced metrics, before the client commits to a full build.
- **Detection/OCR extraction system:** annotated dataset, trained model, API/edge package, threshold tuned to the client's error costs, handover docs.
- **Camera-system audit:** evaluate an existing deployment for domain shift, label errors and threshold drift; deliver a prioritised remediation backlog.
- **Edge optimisation package:** export/quantise an existing model to a named device with measured FPS/latency before/after.

Price on the operating outcome (miss rate at a false-alarm budget, lines/cameras covered), not on model architecture; include a data-quality clause — most failed CV projects fail on images and labels, not models.

</details>

## Career progression

Junior CV Engineer → CV Engineer → Senior/Perception Lead → Staff (platform/geometry) or CV Architect; sideways into robotics, autonomous vehicles, medical imaging (extra regulation and domain study), or GenAI with a perception advantage. Depth in one industry (inspection, retail, agriculture) often pays more than breadth across all of them.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Random frame splits that leak near-duplicates and inflate every metric.
- Reporting mAP with no operating threshold, per-class slice or failure gallery.
- Augmenting away the signal (flipping text, colour-jittering a colour-coded defect).
- Trusting SAM/VLM zero-shot output in production without a measured test set.
- Benchmarking model-only FPS and forgetting decode, preprocessing and NMS.
- Ignoring licence terms of models and datasets before commercial use.
- Filming people without a privacy/consent review, retention policy and access control.
- Tuning architecture for weeks when the labels are wrong.

</details>

## Status & contributing

Status: v2 — deepened 2026-12-22, sources verified. Last reviewed: 2026-12-23.
Corrections and better sources welcome via the repo's contribution process; please include evidence (official docs or measured results) rather than opinions.
