# FasalBima Sathi — Technical Report

**Version:** 1.0.0  
**Date:** December 30, 2026  
**Author:** Om Kiran Kadam  
**Live Application:** https://fasalbima-sathi.onrender.com/  
**Primary Repository:** `Omkadam01/FasalBima-Sathi`

---

## 1. Executive Summary

FasalBima Sathi is an independent, farmer-focused crop insurance guidance
application grounded in official Pradhan Mantri Fasal Bima Yojana (PMFBY)
documents. It combines source-cited question answering in **English, Marathi,
and Hindi** with deterministic Python arithmetic, explicit human-in-the-loop
approval gates, a live `Asia/Kolkata` (IST) 72-hour reporting countdown, and
offline-ready claim preparation packets.

Key design principles:

- **Zero fabricated decisions:** Static guidelines never answer personal claim
  approval or bank-payment queries.
- **Deterministic financial math:** Premium and deadline calculations execute
  exclusively in pure Python (`Decimal` with `ROUND_HALF_UP` and `zoneinfo`),
  never inside an LLM.
- **Privacy by default:** Document checklists, photo tips, and downloadable
  claim packets stay local. Personal identifiers, bank documents, OTPs, and
  crop photos are never uploaded or stored on a server.
- **Zero-cost sustainable stack:** Runs entirely on free-tier hosting (Render),
  free-tier LLM inference (Groq / Gemini fallback), local ChromaDB, and local
  Sentence-Transformers embeddings.

---

## 2. System Architecture

```mermaid
flowchart TD
    F["Farmer (English / Marathi / Hindi)"] --> U["Streamlit UI (Q&A, Estimate, Report Loss, Glossary, Voice)"]
    U --> A["FastAPI Gateway (Rate Limit, 16 KiB Body Limit, Metrics, Cache)"]
    A --> G["LangGraph Agent (MemorySaver + Native interrupt Approval)"]
    G --> R["ChromaDB Vector Search (750-char chunks, Top-5) + TF-IDF Fallback"]
    R --> C["Bounded LRU Cache (128 entries, 300s TTL, Conversation-Scoped)"]
    C -->|miss| L["Groq Primary (openai/gpt-oss-20b) / Gemini Fallback"]
    L --> V["Output Credential Checks & Official PDF Citations"]
    C -->|hit| V
    G --> P["Pure-Python Decimal Premium Calculator"]
    G --> D["IST 72-Hour Deadline Tool & Offline Claim Packet"]
    V --> U
    P --> U
    D --> U
```

### Core Components

| Layer | Module(s) | Responsibility |
|---|---|---|
| Presentation | `ui/app.py`, `ui/i18n.py`, `ui/voice.py` | Calm three-workflow UI, complete EN/MR/HI localization, glossary, source freshness expander, optional Web Speech API voice widget. |
| API & Middleware | `app/main.py`, `app/production.py`, `app/security.py` | REST endpoints, per-client sliding-window rate limiter, 16 KiB body / 2,000-char limits, idempotency manager, structured JSON logging without PII. |
| Agent & RAG | `app/graph.py`, `app/agent_loop.py`, `app/rag.py`, `app/vectorstore.py`, `app/llm.py`, `app/language.py` | LangGraph routing, `interrupt()` / `Command(resume=...)` approval binding, Chroma semantic search, Devanagari→English query translation with numeric checks. |
| Deterministic Tools | `app/tools.py`, `app/claim_prep.py` | `Decimal` premium math with unit isolation (`ha`/`acre`), IST deadline clock, verified source registry, offline printable HTML & WhatsApp text packet. |
| Packaging & Hosting | `Dockerfile`, `docker-compose.yml`, `deploy/serve.py`, `render.yaml` | Single-port unprivileged nginx gateway fronting FastAPI (`:8000`) and Streamlit (`:8501`) with pre-baked index and embedding model. |

---

## 3. Authoritative Knowledge Base & Freshness

| Source | Effective Period | Retrieved | Status | Limitation |
|---|---|---|---|---|
| PMFBY Revamped Operational Guidelines (`revamped_ogs_final.pdf`) | Kharif 2020 onwards | 2026-11-12 | Current framework | Excludes district-level Maharashtra tender rates and active cut-off dates. |
| PMFBY Revised Operational Guidelines (`revised_operational_guidelines.pdf`) | 2016 | 2026-11-12 | Historical | Superseded where Revamped OG applies. |
| PMFBY Official FAQ Portal (`pmfby_faq.html`) | Rolling | 2026-11-12 | Historical entries | Contains older example dates (e.g., Kharif 2016). |

Verified official contact: **Krishi Rakshak Portal & Helpline — 14447** (24/7 toll-free multilingual) and **https://pmfby.gov.in/**.

---

## 4. Safety, Privacy & Security Controls

1. **Human-in-the-loop approval:** Premium calculations pause in LangGraph `MemorySaver` until the farmer confirms the exact immutable `calculation_id`. Replay attempts and mismatched IDs are rejected.
2. **Personal-status refusal:** Queries asking for individual claim approval or bank credit return a strict refusal directing the farmer to `pmfby.gov.in` or `14447`.
3. **Input & output defense in depth:** Unicode NFKC normalization, prompt-injection pattern checks, poisoned-evidence dropping, JSON markup escaping, and secret/key leakage checks (`gsk_...`, `AIza...`).
4. **Rate limiting & request budgets:** Configurable sliding-window per-client rate limiter (`FASALBIMA_RATE_LIMIT_REQUESTS`), 16 KiB request bodies (`HTTP 413`), and 2,000-character questions (`HTTP 422`).
5. **Voice privacy disclosure:** Microphone access requires explicit user consent and clearly discloses that browser speech recognition may process audio externally (never claimed as offline).

---

## 5. Evaluation & Measured Performance

### RAG Configuration Comparison (`eval/eval_set.json`, 15 scenarios)

| Configuration | Chunk Size | Top-K | Evidence Support | Refusal Accuracy | Overall Accuracy | Selection |
|---|---:|---:|---:|---:|---:|---|
| Config A | 400 chars | 3 | 69.2% | 100.0% | 60.0% | Alternative |
| Config B | 750 chars | 5 | 84.6% | 100.0% | 73.3% | **Selected** |

### Live Groq Conversation-Scoped Cache Benchmark (`eval/production_benchmark.json`)

Measured locally via FastAPI `TestClient` with real retrieval and Groq `openai/gpt-oss-20b` across 5 exact-repeat question pairs:

| Metric | Value |
|---|---:|
| Passing repeat pairs | 5 / 5 |
| Median initial request | 1,747.70 ms |
| Median cached repeat | 376.53 ms |
| Median latency reduction | 78.46% |
| Initial total reported tokens | 12,184 |
| Cached repeat provider calls / tokens | 0 / 0 |

---

## 6. Known Limitations & Future Work

- **Free-tier cold starts:** Render's free Docker service sleeps after inactivity; initial wake-up takes ~59 seconds (measured on 2026-12-29).
- **Ephemeral state:** In-memory checkpoints, caches, and `/tmp/fasalbima-feedback.jsonl` reset on server restart.
- **No dynamic district notifications:** Maharashtra district-wise actuarial tender rates and seasonal cut-off dates must be verified directly on `pmfby.gov.in` or `14447`.
- **Browser-dependent Marathi voice:** Web Speech API support varies across mobile browsers (strongest on Android Chrome with network access; unavailable on some browsers/iOS WebViews).
- **Unverified Gemini fallback:** Primary Groq inference is live-verified; Gemini fallback requires separate live quota verification.
