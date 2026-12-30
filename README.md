---
title: FasalBima Sathi
emoji: 🌾
colorFrom: green
colorTo: yellow
sdk: docker
app_port: 7860
pinned: false
---

<p align="center">
  <img src="ui/assets/logo.svg" alt="FasalBima Sathi" width="320" />
</p>

<h3 align="center">Clear, source-grounded crop insurance guidance in English, Marathi, and Hindi</h3>

<p align="center">
  <a href="https://github.com/Omkadam01/FasalBima-Sathi/actions/workflows/ci.yml"><img src="https://github.com/Omkadam01/FasalBima-Sathi/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI" /></a>
  <img src="https://img.shields.io/badge/release-v1.0.0-166534" alt="Release v1.0.0" />
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT License" />
  <img src="https://img.shields.io/badge/languages-EN%20%7C%20MR%20%7C%20HI-2e7d32" alt="English, Marathi, Hindi" />
</p>

<p align="center">
  <a href="https://fasalbima-sathi.onrender.com/">Live App</a> ·
  <a href="docs/demo.md">Demo Walkthrough</a> ·
  <a href="docs/TECHNICAL_REPORT.md">Technical Report</a> ·
  <a href="SECURITY.md">Security</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

---

**FasalBima Sathi** is an independent, farmer-focused crop insurance assistant
built around official Pradhan Mantri Fasal Bima Yojana (PMFBY) guidelines. It
helps Indian farmers understand crop cover rules, estimate statutory maximum
premiums with explicit human confirmation, track applicable 72-hour reporting
deadlines in IST, and prepare offline-ready claim checklists.

> **Independent guidance notice:** FasalBima Sathi is **not** a government
> service or insurer portal. It does not buy policies, check personal claim
> status, handle payments, or submit claims. Coverage and claim decisions rest
> with your insurer and state government. Verify active notifications on
> [pmfby.gov.in](https://pmfby.gov.in/) or call **Krishi Rakshak Helpline 14447** (24/7 toll-free).

---

## Screenshots

| English Interface | Marathi Interface | Premium Estimator (Marathi) |
| :---: | :---: | :---: |
| ![English UI](docs/images/day11-english.jpg) | ![Marathi UI](docs/images/day11-marathi.jpg) | ![Premium UI](docs/images/day11-premium.jpg) |

## Demo Walkthrough

[![Watch the FasalBima Sathi Demo](docs/images/day11-english.jpg)](docs/demo.mp4)

- [Repository video (`docs/demo.mp4`)](docs/demo.mp4) · [Narration transcript](docs/demo-narration.txt) · [Walkthrough notes](docs/demo.md)

---

## Key Features

- **Source-grounded Q&A (`en` / `mr` / `hi`)** — Retrieves passages from indexed official PMFBY documents with clickable PDF page citations and strict refusal for personal claim/bank queries.
- **Deterministic premium estimator** — Pure-Python `Decimal` arithmetic (`ROUND_HALF_UP`) with unit isolation (`ha` / `acre`), statutory caps (Kharif 2%, Rabi 1.5%, commercial/horticultural 5%), and mandatory human-in-the-loop approval bound to an immutable `calculation_id`.
- **Reporting deadline clock & offline claim packet** — Live `Asia/Kolkata` countdown for applicable localized-calamity and post-harvest cases, document completeness checklist (including Maharashtra 7/12 & 8A guidance), safe field photo tips, printable offline HTML packet, and WhatsApp/SMS shareable text summary.
- **Source freshness & farmer glossary** — Displays retrieval/verification dates, historical vs current guideline tags, local Maharashtra applicability warnings, and plain-language explanations of insurance terms.
- **Optional voice input & read-aloud** — Browser Web Speech API integration (`en-IN`, `mr-IN`, `hi-IN`) with explicit consent, visible microphone state, stop control, vendor-processing disclosure, and graceful fallback to text input.
- **Production safeguards** — Configurable per-client rate limiting, 16 KiB body / 2,000-char input limits, prompt-injection & output-leakage checks, bounded conversation-scoped LRU cache (128 entries, 300 s TTL), and structured metrics logs without PII.

---

## Architecture

```mermaid
flowchart TD
    F["Farmer (English / Marathi / Hindi)"] --> U["Streamlit UI (Q&A, Estimate, Report Loss, Glossary, Voice)"]
    U --> A["FastAPI Gateway (Rate Limit, Input Guards, Cache, Metrics)"]
    A --> G["LangGraph Agent (MemorySaver + Native interrupt Approval)"]
    G --> R["Chroma Retrieval (Top-5, 750-char chunks) + Source Freshness"]
    R --> C["Conversation-Scoped LRU Cache"]
    C -->|miss| L["Groq Primary / Gemini Fallback"]
    L --> V["Output Checks & Official Citations"]
    C -->|hit| V
    G --> P["Pure-Python Decimal Premium Tool"]
    G --> D["IST 72-Hour Deadline & Offline Claim Packet"]
    V --> U
    P --> U
    D --> U
```

---

## Measured Performance & Evaluation

### Live Groq Cache Benchmark (Local `TestClient`, 5 exact-repeat pairs)

| Metric | Measured Value |
|---|---:|
| Passing repeat pairs | 5 / 5 |
| Median initial request | 1,747.70 ms |
| Median cached repeat | 376.53 ms |
| Median latency reduction | 78.46% |
| Initial reported tokens | 12,184 |
| Cached repeat provider calls / tokens | 0 / 0 |

Source: [`eval/production_benchmark.json`](eval/production_benchmark.json) (unsuccessful first trial retained at [`eval/production_benchmark_first_attempt.json`](eval/production_benchmark_first_attempt.json)). These are local measurements, not public Render SLAs or adoption claims.

### RAG Evaluation: 2 Configurations Comparison (`eval/eval_set.json`, 15 scenarios)

| Config | Chunk Size | Top-K | Evidence Support | Refusal Accuracy | Overall Accuracy | Result |
|---|---:|---:|---:|---:|---:|---|
| Config A | 400 chars | 3 | 69.2% | 100.0% | 60.0% | Alternative |
| Config B | 750 chars | 5 | 84.6% | 100.0% | 73.3% | **Selected** |

---

## Quick Start

### Local Development

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
Copy-Item .env.example .env  # Add GROQ_API_KEY privately; never commit .env
python run.py
```

Open **http://127.0.0.1:8501** (API docs: **http://127.0.0.1:8000/docs**).

### Docker Compose

```powershell
Copy-Item .env.example .env
docker compose up --build
```

### Quality & Tests

```powershell
python -m ruff check .
python -m ruff format --check .
python -m pytest -q
```

---

## Official Data Sources

- [PMFBY Revamped Operational Guidelines (Kharif 2020 onwards)](https://pmfby.gov.in/pdf/Revamped%20OGs_Final.pdf) — *Current framework* (retrieved 2026-11-12, reviewed 2026-12-30)
- [PMFBY Revised Operational Guidelines (2016)](https://pmfby.gov.in/pdf/Revised_Operational_Guidelines.pdf) — *Historical reference*
- [PMFBY Official FAQ Portal](https://pmfby.gov.in/faq) — *Rolling portal; contains historical entries*

---

## Documentation

- [Technical Report (`docs/TECHNICAL_REPORT.md`)](docs/TECHNICAL_REPORT.md) · [PDF (`docs/TECHNICAL_REPORT.pdf`)](docs/TECHNICAL_REPORT.pdf)
- [Presentation (`docs/FasalBima-Sathi-Presentation.pptx`)](docs/FasalBima-Sathi-Presentation.pptx) · [PDF (`docs/FasalBima-Sathi-Presentation.pdf`)](docs/FasalBima-Sathi-Presentation.pdf)
- [Engineering Defense & Evidence (`docs/engineering_defense.md`)](docs/engineering_defense.md)
- [Production Notes (`docs/production_notes.md`)](docs/production_notes.md)
- [Deployment Guide (`docs/deployment.md`)](docs/deployment.md)
- [Security Policy (`SECURITY.md`)](SECURITY.md)
- [Third-Party Notices (`THIRD_PARTY_NOTICES.md`)](THIRD_PARTY_NOTICES.md)
- [Contributing (`CONTRIBUTING.md`)](CONTRIBUTING.md)
- [Changelog (`CHANGELOG.md`)](CHANGELOG.md)

---

## License

Original software and documentation are released under the **MIT License** — see [`LICENSE`](LICENSE). Third-party dependencies and government publications remain under their respective terms — see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
