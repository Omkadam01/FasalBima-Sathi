"""Tests for standalone product features: claim prep, glossary, freshness, voice, rate limit."""

from __future__ import annotations

from app.claim_prep import (
    DOCUMENT_CHECKLIST,
    GLOSSARY,
    PHOTO_GUIDANCE,
    VERIFIED_HELPLINE,
    VERIFIED_SOURCES,
    build_printable_html_packet,
    build_shareable_text_summary,
)
from app.production import RateLimiter, resource_snapshot
from ui.i18n import STRINGS, translate
from ui.voice import build_voice_widget_html


def test_verified_sources_have_required_metadata():
    assert len(VERIFIED_SOURCES) >= 3
    required_keys = {
        "filename",
        "title",
        "url",
        "publication_period",
        "retrieved_date",
        "verified_date",
        "scope",
        "is_historical",
        "limitation",
    }
    for src in VERIFIED_SOURCES:
        assert required_keys.issubset(src.keys())
        assert src["url"].startswith("https://pmfby.gov.in/")
    assert any(not s["is_historical"] for s in VERIFIED_SOURCES)
    assert any(s["is_historical"] for s in VERIFIED_SOURCES)


def test_glossary_complete_in_all_languages():
    assert len(GLOSSARY) >= 6
    for entry in GLOSSARY:
        for lang in ("en", "mr", "hi"):
            assert lang in entry
            assert entry[lang]["term"].strip()
            assert entry[lang]["definition"].strip()


def test_printable_html_packet_is_offline_safe():
    for lang in ("en", "mr", "hi"):
        html = build_printable_html_packet(
            language=lang,
            loss_timestamp="2026-12-29 18:00 IST",
            deadline_timestamp="2026-12-31 18:00 IST",
            checked_docs=[DOCUMENT_CHECKLIST[0]],
            translate_fn=translate,
        )
        assert html.startswith("<!doctype html>")
        assert "<script" not in html.lower()
        assert VERIFIED_HELPLINE in html
        assert "&#9745;" in html
        assert "&#9744;" in html


def test_shareable_text_summary_includes_helpline_and_checklist():
    text = build_shareable_text_summary(
        language="mr",
        loss_timestamp="2026-12-29 18:00 IST",
        deadline_timestamp="2026-12-31 18:00 IST",
        checked_docs=[DOCUMENT_CHECKLIST[0], DOCUMENT_CHECKLIST[1]],
        translate_fn=translate,
    )
    assert VERIFIED_HELPLINE in text
    assert "[x]" in text
    assert "[ ]" in text
    assert "72" in text or "७२" in text


def test_all_document_and_photo_items_have_translations():
    for item in DOCUMENT_CHECKLIST + PHOTO_GUIDANCE:
        assert item in STRINGS, f"Missing translation key: {item}"
        mr, hi = STRINGS[item]
        assert mr.strip() and hi.strip()


def test_voice_widget_exposes_controls_and_fallback():
    for lang in ("en", "mr", "hi"):
        html = build_voice_widget_html(lang, "Sample answer.")
        assert "SpeechRecognition" in html
        assert "speechSynthesis" in html
        assert "stopBtn" in html
        assert "stateBadge" in html
        assert "unsupported" in html


def test_rate_limiter_enforces_and_resets():
    now = [100.0]
    limiter = RateLimiter(max_requests=2, window_seconds=10, clock=lambda: now[0])
    assert limiter.allow("1.2.3.4")[0] is True
    assert limiter.allow("1.2.3.4")[0] is True
    allowed, retry_after = limiter.allow("1.2.3.4")
    assert allowed is False
    assert retry_after >= 1
    assert limiter.allow("5.6.7.8")[0] is True
    now[0] = 111.0
    assert limiter.allow("1.2.3.4")[0] is True


def test_rate_limiter_disabled_when_zero():
    limiter = RateLimiter(max_requests=0, window_seconds=60)
    for _ in range(20):
        assert limiter.allow("1.2.3.4") == (True, 0)


def test_resource_snapshot_contains_safe_metrics():
    snap = resource_snapshot()
    assert snap["uptime_seconds"] >= 0
    assert snap["cache_max_entries"] >= 1
    assert "rate_limit_requests" in snap
