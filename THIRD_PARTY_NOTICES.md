# Third-Party Notices

The MIT License in [`LICENSE`](LICENSE) applies **only** to original software
and documentation authored by Om Kiran Kadam for FasalBima Sathi. It does not
re-license government publications, external datasets, AI models, or third-party
libraries listed below.

## Official Public Guidelines (Data Sources)

These documents are published by the Ministry of Agriculture & Farmers Welfare,
Government of India, via the Pradhan Mantri Fasal Bima Yojana (PMFBY) portal.
They remain subject to their publisher's terms and are retained strictly for
grounded informational reference:

- **PMFBY Revamped Operational Guidelines (Kharif 2020 onwards)** — https://pmfby.gov.in/pdf/Revamped%20OGs_Final.pdf
- **PMFBY Revised Operational Guidelines (2016)** — https://pmfby.gov.in/pdf/Revised_Operational_Guidelines.pdf
- **PMFBY Official FAQ Portal** — https://pmfby.gov.in/faq

FasalBima Sathi is an **independent guidance tool** and is **not** affiliated
with, endorsed by, or an official service of the Government of India, PMFBY, or
any insurance company.

## Open-Source Software Dependencies

| Package | Purpose | License |
|---|---|---|
| FastAPI | REST API backend | MIT |
| Uvicorn | ASGI server | BSD-3-Clause |
| Streamlit | Farmer web interface | Apache-2.0 |
| LangGraph / LangChain | Stateful agent orchestration | MIT |
| ChromaDB | Local vector store | Apache-2.0 |
| Sentence-Transformers | Dense text embeddings | Apache-2.0 |
| PyTorch (CPU) | Embedding runtime | BSD-3-Clause |
| scikit-learn | TF-IDF fallback retrieval | BSD-3-Clause |
| pandas | Dataset analysis | BSD-3-Clause |
| pypdf / BeautifulSoup4 | Document ingestion | BSD-3-Clause / MIT |
| requests / httpx | HTTP client | Apache-2.0 / BSD-3-Clause |
| python-dotenv | Local environment loading | BSD-3-Clause |
| pytest / Ruff | Testing & linting | MIT |

## Optional External Services

- **Groq API** / **Google Gemini API** (optional live LLM synthesis) — governed by their respective terms of service and free-tier quotas.
- **Browser Web Speech API** (optional voice input & read-aloud) — implemented by the user's web browser; audio processing terms are governed by the browser vendor.
