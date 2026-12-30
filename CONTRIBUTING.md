# Contributing to FasalBima Sathi

Thank you for helping make crop insurance guidance clearer and more reliable
for Indian farmers.

## Local Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
Copy-Item .env.example .env  # Optional; never commit .env
```

## Quality Checks

Run these before opening a pull request:

```powershell
python -m ruff check .
python -m ruff format --check .
python -m pytest -q
```

## Contribution Guidelines

1. **Preserve farmer safety and accuracy:** Never fabricate scheme rules,
   promise payouts, present estimates as official decisions, or imply government
   affiliation.
2. **Ground policy changes:** Include an official `pmfby.gov.in` URL,
   publication/effective period, and known limitations for any guideline edit.
3. **Keep calculations deterministic:** Premium and deadline arithmetic must
   stay in pure Python (`Decimal` / `zoneinfo`), never delegated to an LLM.
4. **Maintain multilingual parity:** New farmer-facing UI strings must include
   reviewed English, Marathi, and Hindi entries in `ui/i18n.py`.
5. **Protect secrets and PII:** Never commit `.env` files, API keys, personal
   claim details, or feedback logs.
