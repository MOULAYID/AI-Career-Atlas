# Speech & Audio AI Engineer

> Category: **Building models** · Status: **v2 — deepened 2026-12-22, sources verified** · Last reviewed: 2026-12-23
> [Atlas index](../../README.md) › [Building models](README.md) › **Speech & Audio AI Engineer** · [Foundations](../../shared/foundations.md) · [Source bank](../../shared/source-bank.md) · [Contribute](../../CONTRIBUTING.md)

> **One-line summary:** Build systems that listen and speak — speech recognition, diarisation, text-to-speech and voice agents — that stay accurate across accents, noise and real-time latency budgets.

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
| Demand | Medium–High |
| Remote-friendliness | High |
| Salary potential | High (broad band; see [how we curate](../../docs/how-we-curate.md#salary-and-demand-evidence)) |
| Best for | People who like signal processing, language and real-time systems |

**Choose this role if** you want machines to understand and produce speech reliably: transcription, call analytics, voice agents, accessibility, dubbing/localisation. **Choose a neighbour instead if** you mainly want to *generate* music or sound effects — that is generative audio under [Generative AI Engineer](generative-ai-engineer.md), judged by quality, controllability and rights. Speech AI is judged by word error rate, diarisation error, latency, intelligibility and robustness to accent/noise/channel. The fields overlap (neural codecs, voice cloning, multimodal models), but a beautiful generated voice that mispronounces names or clones someone without consent is a failure here, not a demo.

Other neighbours: [NLP Engineer](nlp-engineer.md) for the text side after transcription, [LLM Engineer](llm-engineer.md)/[AI Agent Developer](../product-engineering/ai-agent-developer.md) for the reasoning layer of voice agents, [Deep Learning Engineer](deep-learning-engineer.md) for training craft.

## What this role does day to day

- **Framing with stakeholders:** turn "transcribe our calls / answer the phone" into languages, accents, channels (phone 8 kHz vs studio), latency ceiling, privacy constraints and the metric that decides ship/no-ship. Artifact: spec with example audio and failure costs (a wrong digit in an account number is not a wrong filler word).
- **Becoming one with the audio:** listen to raw recordings; check clipping, codecs, background noise, overlapping speech, silence patterns. Artifact: data card sliced by accent, device, noise and language.
- **Evaluation design:** build held-out sets that match deployment; define text normalisation before computing WER; slice by accent/noise/channel. Artifact: evaluation report where every number can be reproduced.
- **Model work:** fine-tune/adapt ASR to domain vocabulary, tune decoding (beam, language-model biasing, hotwords), build diarisation + transcription pipelines, evaluate TTS intelligibility beyond "sounds nice".
- **Real-time engineering:** streaming ASR, voice activity detection, endpointing, barge-in, latency budgeting across ASR → LLM → TTS. Artifact: latency breakdown measured end to end, not per-component marketing numbers.
- **Safety and consent:** voice-cloning consent and provenance, speaker-identification privacy, recording-consent law, redaction of sensitive speech. Artifact: consent/rights checklist signed off before launch.
- **Monitoring:** drift in accents, vocabulary and channels; WER sampling with human review; fallback to human agents.

Typical collaborators: product/contact-centre owners, linguists and annotators, telephony/platform engineers, legal/privacy, and LLM engineers for dialogue logic.

## Skills map

### Must have — and what "good" looks like

- **Audio/DSP basics:** sampling rates, spectrograms/mel features, codecs, loudness, resampling artefacts. "Good" = you can hear a problem, find it in the spectrogram, and fix the pipeline rather than the model.
- **ASR evaluation:** WER/CER, normalisation rules, substitution/deletion/insertion analysis, confidence calibration. "Good" = your WER comparisons are apples-to-apples and sliced by accent/noise/channel, with entity/number accuracy reported separately.
- **Pretrained-model craft:** Whisper-family and hosted ASR/TTS APIs, fine-tuning vs prompting/biasing judgement, vocabulary adaptation. "Good" = you know when a smaller adapted model beats a giant general one on latency, cost and domain terms.
- **Diarisation and segmentation:** VAD, speaker embeddings, overlap handling, diarisation error rate. "Good" = transcripts attribute turns correctly in messy meetings, and you measure where they do not.
- **Streaming/latency engineering:** partial transcripts, endpointing, chunking, jitter, barge-in. "Good" = a measured latency budget with the slowest stage identified and a degradation plan.
- **Privacy/consent literacy:** recording consent, voice-cloning rights, biometric speaker data, retention/redaction. "Good" = you refuse or redesign features that clone or identify people without a lawful basis.

### Should have

- TTS evaluation (intelligibility tests, pronunciation lexicons, prosody control), forced alignment, wake-word/keyword spotting, audio classification/event detection, speech enhancement/separation.
- Telephony basics (SIP/WebRTC concepts, 8 kHz narrowband reality), on-device inference trade-offs.
- Multilingual/low-resource adaptation using community datasets, with honest per-language metrics.

### Nice to have

- Neural codec and speech-to-speech model internals; singing/music generation (the GenAI-audio neighbour).
- Embedded DSP/C++ for hearing-aid/edge constraints; accessibility standards knowledge.
- Adjacent-role skills from: [NLP Engineer](nlp-engineer.md), [AI Agent Developer](../product-engineering/ai-agent-developer.md), [MLOps Engineer](../product-engineering/mlops-engineer.md).

### Keywords from real job posts

`speech recognition, ASR, TTS, Whisper, diarisation, VAD, voice agent, WER, streaming, PyTorch, librosa, torchaudio, speaker identification, wake word, real-time audio`

## Prerequisites

- Python, Git, basic statistics and linear algebra — see [Foundations](../../shared/foundations.md), especially its maths-for-ML and ML-basics blocks.
- Comfort with arrays and plotting: waveforms, spectrograms, distributions of utterance lengths and SNR.
- Basic signal intuition (frequency, sampling) — Phase 1 builds it; you do not need an EE degree.
- Headphones and willingness to listen to your own failures; speech work is unusually audible.

## Roadmap with checkpoints

> 🗺️ **Visual companion:** roadmap.sh has no dedicated map for this role yet; the closest is its Machine Learning roadmap (see the [source bank](../../shared/sources/roadmaps.md#roadmaps) for how we link roadmaps). The phases and checkpoints below are the primary path — a topic map cannot sequence builds or prove readiness.

### Phase 1 — Audio and DSP basics (weeks 1–4)

Learn: sampling, spectrograms/mel features, codecs, loudness, augmentation (noise, reverb, speed); librosa/torchaudio tooling below.

**You should now be able to:** load, inspect, clean and augment audio correctly, and explain why phone audio (8 kHz) breaks models trained on studio recordings.

### Phase 2 — ASR with pretrained models (weeks 5–10)

Learn: Whisper-family models and hosted APIs, decoding options, WER/CER with proper normalisation, timestamping.

**You should now be able to:** benchmark two ASR systems on your own held-out set, sliced by accent/noise/channel, with entity/number accuracy separated from overall WER.

### Phase 3 — Adaptation and diarisation (months 3–5)

Learn: domain fine-tuning/biasing, VAD, diarisation pipelines, forced alignment, human-review workflows.

**You should now be able to:** ship a meeting/call transcription pipeline (who spoke when + what) with diarisation error and WER reported, and a measured improvement from domain adaptation.

### Phase 4 — TTS and voice quality (months 5–7)

Learn: neural TTS (local and hosted), pronunciation control, intelligibility evaluation, voice-cloning consent/provenance.

**You should now be able to:** evaluate a TTS voice with listening tests and error counts (names, numbers, homographs), not just demos, and document consent for any cloned voice.

### Phase 5 — Real-time voice agents (months 7–9)

Learn: streaming ASR/TTS, endpointing, barge-in, latency budgeting, escalation to humans, guardrails for spoken output.

**You should now be able to:** demo a voice agent with a measured end-to-end latency breakdown, interruption handling, and a fallback path when ASR confidence is low.

### Phase 6 — Production and portfolio (months 9–12)

Learn: monitoring WER drift, accent/noise robustness programmes, privacy/redaction, cost optimisation (batching, smaller models, on-device).

**You should now be able to:** present a deployed system with sliced quality metrics, latency/cost numbers, a consent/privacy note and a monitoring plan.

## Three ways to learn this role

- **Free-only path:** Whisper/faster-whisper/whisper.cpp + librosa + Common Voice data + SpeechBrain recipes (below), plus the [shared source bank](../../shared/sources/courses.md#courses) for deep-learning foundations. Cost: your time; CPU inference is viable for small models.
- **Fastest path:** Hosted ASR/TTS APIs first (build the product, measure WER/latency), then learn open models where cost, privacy or latency forces you to. Voice-agent work especially rewards shipping early.
- **Deep path:** SpeechBrain/ESPnet recipes, alignment and diarisation internals, multilingual adaptation, and a second specialism (enhancement, speaker ID, or on-device). Aim at speech-platform roles.

<details>
<summary><strong>Learning sources</strong> — click to expand</summary>

## Learning sources

### Toolkits & official docs

- [SpeechBrain](https://speechbrain.github.io/) — free/open source · intermediate–advanced · English · recipes over days · all-in-one speech toolkit (ASR, TTS, speaker recognition, enhancement, separation) with pretrained models and tutorials · Phases 2–5.
- [ESPnet](https://espnet.github.io/espnet/) — free/open source · advanced · English · recipes over days · end-to-end speech processing toolkit (2018–) with ASR/TTS recipes; research-grade, check recipe maintenance · Phases 3–5.
- [librosa documentation](https://librosa.org/doc/latest/index.html) — free/open source · beginner–intermediate · English · reference · audio/music signal processing: features, spectrograms, effects; the Phase 1 workhorse · Phase 1.
- [torchaudio documentation](https://docs.pytorch.org/audio/stable/index.html) — free/open source · intermediate · English · reference · PyTorch audio processing/models; note the docs state a maintenance phase from v2.8 with decoding consolidated into TorchCodec — check API status before building on it · Phases 1–3.
- [Deepgram developer docs](https://developers.deepgram.com/home) — free docs, paid API · beginner–intermediate · English · reference + guides · representative hosted streaming STT/TTS and voice-agent APIs; use to learn the hosted-API shape and latency trade-offs, compare providers before committing · Phases 2, 5.
- [Montreal Forced Aligner documentation](https://montreal-forced-aligner.readthedocs.io/en/latest/) — free/open source · intermediate–advanced · English · reference · word/phone alignment for TTS training data, pronunciation work and timestamp correction · Phases 3–4.
- [Stanford CS224S — Spoken Language Processing](https://web.stanford.edu/class/cs224s/) — free public materials · intermediate–advanced · English · a term of syllabus · course structure sequencing audio analysis, TTS, neural ASR and fine-tuning; lecture videos are restricted, public value is syllabus/slides/homework design · Phases 1–4.

### Data

- [Mozilla Common Voice](https://commonvoice.mozilla.org/) — free/open datasets (check per-dataset licences) · beginner–intermediate · 330+ languages claimed on site · reference · community speech datasets for ASR evaluation and low-resource adaptation; quality varies by language — measure before trusting · Phases 2–3.
- [LibriSpeech ASR corpus (OpenSLR SLR12)](https://www.openslr.org/12) — free, CC BY 4.0 · intermediate · English · project-scale · ~1,000h read-English with clean/other splits, the standard comparable WER benchmark; read speech, not conversational/telephony · Phases 2–3.

### GitHub repos to study

- [openai/whisper](https://github.com/openai/whisper) — free/open source (MIT) · beginner–intermediate · English · hours · reference ASR implementation and model card (2022–); note its batch, 30-second-window design — streaming needs other tools · Phase 2.
- [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) — free/open source (MIT) · intermediate · English · hours · CTranslate2 reimplementation with quantisation, batched inference, word timestamps and VAD filtering; the production-speed lesson · Phases 2, 6.
- [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) — free/open source (MIT) · intermediate–advanced (C/C++) · English · days to study · on-device/offline Whisper across phones, laptops and Raspberry Pi-class hardware · Phase 6.
- [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) — free/open source (MIT; premium hosted tier exists) · intermediate–advanced · English · hours–days · speaker diarisation toolkit with pretrained pipelines and published benchmarks; some models require accepting conditions/access tokens · Phase 3.
- [snakers4/silero-vad](https://github.com/snakers4/silero-vad) — free/open source (MIT) · beginner–intermediate · English · hours · small, fast voice-activity detection for streaming pipelines and data cleaning · Phases 3, 5.
- [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) — free/open source (GPL-3.0; check voice licences separately) · intermediate · English · hours · fast local neural TTS; successor to the archived rhasspy/piper repo — check maintenance status, the project was seeking maintainers · Phase 4.
- [Vosk offline speech recognition](https://alphacephei.com/vosk/) — free/open source toolkit (check model licences) · beginner–intermediate · 20+ languages claimed on site · hours · lightweight offline/streaming ASR for edge and telephony; older architecture, still instructive for constrained devices · Phase 6.

General deep-learning courses/books and Hugging Face Learn are in the [shared source bank](../../shared/sources/courses.md#courses) rather than repeated here; the text-side textbook coverage is on the [NLP Engineer](nlp-engineer.md) page.

</details>

## Tools & stack

- **Core:** Python, PyTorch, librosa, ffmpeg for audio plumbing (codecs/resampling — learn it properly).
- **ASR:** Whisper-family (faster-whisper/whisper.cpp for speed/edge) and/or hosted streaming APIs; VAD (Silero) and diarisation (pyannote) around them.
- **TTS:** local Piper-class voices for privacy/cost, hosted voices for quality; pronunciation lexicons either way.
- **Real-time:** WebRTC/telephony plumbing, streaming partials, endpointing; latency dashboards from day one.

## Projects to build

### 1. Beginner — ASR benchmark across accents and noise

Compare two ASR systems (e.g. a Whisper size vs a hosted API) on held-out audio you collect or license.

**Acceptance criteria:** documented normalisation; WER/CER sliced by accent/noise/channel; entity/number accuracy separate; latency and cost per hour measured; failure examples listened to and categorised.

**Employer signal:** you measure speech quality like an engineer, not a demo viewer.

### 2. Intermediate — Diarised transcription pipeline with review workflow

Meeting/call transcription: VAD → diarisation → ASR → alignment, with a human-correction loop.

**Acceptance criteria:** diarisation error + WER reported; domain-vocabulary adaptation measured; correction workflow timed (minutes of human effort per audio hour); privacy/redaction handling documented.

**Employer signal:** end-to-end ownership of a product people actually buy.

### 3. Portfolio — Real-time voice agent or TTS system

Deployed voice agent (booking/support) or a TTS/localisation system with consent-cleared voices.

**Acceptance criteria:** end-to-end latency breakdown; barge-in/endpointing behaviour tested; low-confidence fallback and human escalation; intelligibility/quality evaluation beyond demos; consent/provenance note for any cloned voice.

**Employer signal:** you can ship spoken interaction that survives real callers.

## Certifications: worth it or skip?

Worth it only when a target employer/industry requires a named credential (telephony/contact-centre platform certs, accessibility or regulated-sector requirements) — verify the current exam on the provider's official page before paying. Skip generic "speech AI certificates" that test definitions; a benchmarked ASR/TTS system with sliced metrics outweighs them. Selection criteria: proctored, hands-on, current version, recognised by employers you actually want.

<details>
<summary><strong>Jobs, CV & interviews</strong> — click to expand</summary>

## Jobs, CV & interviews

**Where the jobs are:** contact centres/voice agents, meeting/call intelligence, media transcription and dubbing, accessibility, automotive/assistants, healthcare dictation (extra regulation), language-learning products.

**CV:** lead with measured outcomes (WER by slice, diarisation error, latency budget, languages/accents covered, cost per audio hour), link the benchmark, state your normalisation rules.

**Interview question types:**

- WER/CER mechanics and how normalisation choices game comparisons.
- Streaming vs batch ASR; endpointing, partials and barge-in design.
- Accent/domain shift: how you detect it, adapt to it, and prove the adaptation helped.
- Diarisation errors: overlap, short turns, speaker counting; DER components.
- TTS evaluation beyond MOS demos: intelligibility, pronunciation, prosody, listening-test design.
- Voice-cloning consent, provenance and misuse prevention.
- Latency budget breakdown for a voice agent; where the milliseconds actually go.
- On-device vs cloud: privacy, cost, latency and quality trade-offs; narrowband telephony reality.

</details>

<details>
<summary><strong>Freelance & business angle</strong> — click to expand</summary>

## Freelance & business angle

Productised offers that clients actually buy:

- **Transcription pipeline audit:** benchmark the client's current ASR on their own audio (sliced WER, entity accuracy, cost/hour) with a prioritised fix list.
- **Domain ASR adaptation:** vocabulary/fine-tuning package for medical, legal, finance or product terminology, with before/after metrics on held-out audio.
- **Voice-agent pilot:** fixed-scope agent for one call type, latency budget, human escalation, quality dashboard.
- **TTS/voice localisation:** consent-cleared voices in new languages, pronunciation lexicon, intelligibility testing included.

Price on measured quality and coverage (accents, languages, call types), not model names; include consent/recording-law checks in every scope — voice data is biometric data in many jurisdictions.

</details>

## Career progression

Speech/Audio Engineer → Senior (ASR, TTS or voice-agent specialism) → Staff/Principal (speech platform) or Speech Architect; sideways into conversational AI, accessibility tech, media localisation, or GenAI audio with an evaluation advantage. Rare-language and regulated-domain (healthcare, finance) depth is a durable moat.

<details>
<summary><strong>Common mistakes</strong> — click to expand</summary>

## Common mistakes

- Comparing WER numbers computed with different normalisation rules.
- Benchmarking only on clean, native, studio speech and shipping to noisy phone calls.
- Treating Whisper-style batch transcription as a streaming system.
- Reporting TTS quality from demos instead of intelligibility/pronunciation tests.
- Cloning or identifying voices without consent, provenance and a lawful basis.
- Ignoring narrowband telephony, codecs and endpointing until integration week.
- No fallback when ASR confidence collapses — the agent confidently does the wrong thing.
- Storing raw voice recordings indefinitely "just in case".

</details>

## Status & contributing

Status: v2 — deepened 2026-12-22, sources verified. Last reviewed: 2026-12-23.
Corrections and better sources welcome via the repo's contribution process; please include evidence (official docs or measured results) rather than opinions.
