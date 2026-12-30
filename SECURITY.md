# Security Policy

## Reporting a Vulnerability

If you discover a security issue in FasalBima Sathi, please **do not** open a
public GitHub issue with exploit details. Report it privately through GitHub
Security Advisories on `Omkadam01/FasalBima-Sathi` or by contacting the
maintainer directly.

## Data Privacy & Safety Boundaries

- **Never enter personal identifiers:** Do not submit Aadhaar numbers, bank
  account numbers, OTPs, policy passwords, or API keys in the application or in
  GitHub issues.
- **No claim submission or status access:** FasalBima Sathi provides general
  guideline explanations, deterministic estimates, and preparation checklists.
  It does not file claims or access individual claim/bank records.
- **Client-side claim preparation:** Document checklists, safe photo guidance,
  and downloadable HTML/text packets are generated locally. Crop photos and
  personal documents are never uploaded or stored on the server.
- **Optional voice input:** Microphone access requires explicit user consent.
  Browser speech recognition (`SpeechRecognition` / `webkitSpeechRecognition`)
  may transmit audio to the browser vendor's servers and is **not** offline.
- **Defense-in-depth controls:**
  - Request body limit: 16 KiB (`HTTP 413`)
  - Question length limit: 2,000 characters (`HTTP 422`)
  - Configurable sliding-window per-client rate limiting (`FASALBIMA_RATE_LIMIT_REQUESTS`)
  - Prompt-injection pattern checks, poisoned-evidence filtering, and output credential-leakage checks
  - Pure-Python `Decimal` arithmetic with explicit human confirmation bound to `calculation_id`
  - Structured request logs omit raw questions, evidence, conversation IDs, and credentials

## Known Limitations

- Free-tier hosting uses ephemeral storage; in-memory conversation checkpoints,
  caches, and feedback logs reset on restart.
- Pattern-based injection guards reduce risk but are not a guarantee against
  novel or paraphrased attacks.
- Conversation IDs isolate sessions in memory but do not authenticate users.
  Add authentication and durable encrypted storage before handling personal data.
