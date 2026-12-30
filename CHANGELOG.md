# Changelog

All notable changes to FasalBima Sathi are documented in this file.

## [1.0.0] — 2026-12-30

### Added
- Standalone product documentation: `README.md`, `LICENSE` (MIT), `THIRD_PARTY_NOTICES.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, and `docs/TECHNICAL_REPORT.md`.
- Offline-ready printable HTML claim-preparation packet (`app/claim_prep.py`) in English, Marathi, and Hindi.
- WhatsApp/SMS-friendly shareable reporting summary with Krishi Rakshak Helpline **14447** and official PMFBY portal links.
- Client-side document completeness checklist (including Maharashtra 7/12 & 8A guidance) and safe field photograph guidance.
- Verified source freshness & applicability registry (`VERIFIED_SOURCES`) flagging current vs historical guidelines and local rate caveats.
- Plain-language farmer glossary (`en`, `mr`, `hi`) explaining Sum Insured, Scale of Finance, Farmer Share vs Actuarial Rate, Localized Calamity, Post-Harvest Loss, Prevented Sowing, and CCE.
- Optional browser Web Speech API voice input & read-aloud (`ui/voice.py`) with explicit consent, visible microphone state, stop control, vendor-processing disclosure, and graceful text fallback.
- Configurable sliding-window per-client rate limiter (`RateLimiter`) and lightweight `/health` runtime metrics snapshot.
- New automated tests in `tests/test_product_features.py`.

### Changed
- Fixed untranslated English strings in Marathi and Hindi UI modes (`ui/app.py`, `ui/i18n.py`).
- Clarified that the 72-hour reporting window applies only to applicable localized-calamity and post-harvest cases, not universally.
- Renamed test modules to descriptive product-oriented names while preserving all existing test coverage.
- Archived course-specific exercises, daily verification logs, and obsolete Day 10 screenshot outside the release repository.
- Cleaned `.github/workflows/ci.yml` branch triggers to `main` and pull requests.

## [0.13.0] — 2026-11-21
- Request metrics, bounded conversation-scoped LRU cache (128 entries, 300 s TTL), input size limits (16 KiB / 2,000 chars), prompt-injection guards, and live Groq benchmark evidence.

## [0.12.0] — 2026-11-20
- Single-port Docker image (nginx + FastAPI + Streamlit), Compose verification, GitHub Actions CI, and live Render deployment.

## [0.11.0] — 2026-11-19
- Farmer-friendly English/Marathi/Hindi Streamlit interface, custom crop-and-shield branding, and deterministic reporting checklist.
