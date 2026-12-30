"""Offline-ready claim preparation, verified source registry, and farmer glossary.

All document checklists, photo guidance, and downloadable packets are generated
purely locally. Personal IDs, bank account numbers, OTPs, and crop photographs
are never uploaded, stored on a server, or submitted automatically.
"""

from __future__ import annotations

from html import escape

VERIFIED_HELPLINE = "14447"
VERIFIED_PORTAL_URL = "https://pmfby.gov.in/"
VERIFIED_LAST_CHECKED = "2026-12-30"

VERIFIED_SOURCES: list[dict] = [
    {
        "filename": "revamped_ogs_final.pdf",
        "title": "PMFBY Revamped Operational Guidelines",
        "url": "https://pmfby.gov.in/pdf/Revamped%20OGs_Final.pdf",
        "publication_period": "Effective from Kharif 2020 onwards",
        "retrieved_date": "2026-11-12",
        "verified_date": VERIFIED_LAST_CHECKED,
        "scope": "National framework; states issue season/district crop notifications.",
        "is_historical": False,
        "limitation": (
            "Does not contain district-wise Maharashtra actuarial tender rates or "
            "season-specific enrolment cut-off dates. Verify current notifications on pmfby.gov.in."
        ),
    },
    {
        "filename": "revised_operational_guidelines.pdf",
        "title": "PMFBY Revised Operational Guidelines (2016)",
        "url": "https://pmfby.gov.in/pdf/Revised_Operational_Guidelines.pdf",
        "publication_period": "2016 (superseded where Revamped OG applies)",
        "retrieved_date": "2026-11-12",
        "verified_date": VERIFIED_LAST_CHECKED,
        "scope": "Historical reference for pre-Kharif-2020 provisions.",
        "is_historical": True,
        "limitation": (
            "Historical guideline. Do not rely on superseded clauses without checking "
            "the Revamped Operational Guidelines and latest state notification."
        ),
    },
    {
        "filename": "pmfby_faq.html",
        "title": "PMFBY Official FAQ Portal",
        "url": "https://pmfby.gov.in/faq",
        "publication_period": "Rolling portal (contains some historical entries)",
        "retrieved_date": "2026-11-12",
        "verified_date": VERIFIED_LAST_CHECKED,
        "scope": "General scheme FAQ; some items reference older seasons.",
        "is_historical": True,
        "limitation": (
            "Contains historical dates (e.g., Kharif 2016 examples). Never treat FAQ "
            "example dates as active deadlines."
        ),
    },
]

DOCUMENT_CHECKLIST: list[str] = [
    "Crop and field location (village, taluka, district, survey/gat number)",
    "Date, approximate time and cause of loss (e.g., hailstorm, unseasonal rain, inundation)",
    "Policy or application receipt number, if available (do not share publicly)",
    "Land record copy — 7/12 (Satbara) and 8A extract in Maharashtra (or state RoR elsewhere)",
    "Sowing or crop declaration certificate, if requested by the insurer or state",
    "Bank passbook front page copy (keep private until official submission)",
    "Photographs of damaged crop (only if safe to capture; keep on your own phone)",
    "Official reporting acknowledgement or docket number (from 14447, App, bank or office)",
]

PHOTO_GUIDANCE: list[str] = [
    "Safety first: never enter flooded fields, damaged structures, or storm areas for photos.",
    "Wide field shot: show the overall affected area and a visible landmark or field boundary.",
    "Close-up damage shot: clearly show broken stems, fallen grain, waterlogging, or hail marks.",
    "Date, time & location note: keep phone timestamp/location on when capturing for official inspection.",
]

REPORTING_CHANNELS: list[dict] = [
    {
        "name": "Krishi Rakshak Portal & Helpline (Toll-Free)",
        "contact": "14447 (24/7 multilingual)",
        "url": "https://pmfby.gov.in/",
        "note": "Primary official toll-free number for crop-loss intimation and grievances.",
    },
    {
        "name": "Crop Insurance Mobile App",
        "contact": "Official PMFBY app on Android",
        "url": "https://pmfby.gov.in/",
        "note": "Supports direct loss intimation with geo-tagged field photos.",
    },
    {
        "name": "Bank / KCC Branch / CSC",
        "contact": "Enrolling branch or nearest Common Service Centre",
        "url": None,
        "note": "Keep a dated receipt or written acknowledgement of your intimation.",
    },
    {
        "name": "Local Agriculture Office (Maharashtra: Krishi Sahayak / Taluka Office)",
        "contact": "Block / Taluka Agriculture Officer or Gram Sevak",
        "url": None,
        "note": "Can guide field inspection and state-specific documentation.",
    },
]

GLOSSARY: list[dict[str, dict[str, str]]] = [
    {
        "en": {
            "term": "Sum Insured",
            "definition": (
                "Maximum insurance cover amount for your crop, usually calculated from "
                "the district scale of finance multiplied by insured land area."
            ),
        },
        "mr": {
            "term": "विम्याची रक्कम (Sum Insured)",
            "definition": (
                "तुमच्या पिकाला मिळणारी कमाल विमा सुरक्षा रक्कम. ही सामान्यतः जिल्ह्याचे "
                "वित्तमान × विमित क्षेत्र यावरून ठरते."
            ),
        },
        "hi": {
            "term": "बीमित राशि (Sum Insured)",
            "definition": (
                "आपकी फसल के लिए अधिकतम बीमा सुरक्षा राशि। यह आमतौर पर जिले के "
                "वित्तमान × बीमित क्षेत्रफल से तय होती है।"
            ),
        },
    },
    {
        "en": {
            "term": "Scale of Finance",
            "definition": (
                "Standard per-hectare (or per-acre) cultivation loan amount fixed by "
                "the district technical committee for each notified crop and season."
            ),
        },
        "mr": {
            "term": "पीक कर्ज वित्तमान (Scale of Finance)",
            "definition": (
                "प्रत्येक अधिसूचित पीक आणि हंगामासाठी जिल्हा स्तरीय समितीने ठरवलेली "
                "प्रति हेक्टर (किंवा एकर) प्रमाणित पीक कर्ज रक्कम."
            ),
        },
        "hi": {
            "term": "वित्तमान दर (Scale of Finance)",
            "definition": (
                "प्रत्येक अधिसूचित फसल और मौसम के लिए जिला समिति द्वारा तय की गई "
                "प्रति हेक्टेयर (या एकड़) मानक फसल ऋण राशि।"
            ),
        },
    },
    {
        "en": {
            "term": "Farmer Share vs Actuarial Rate",
            "definition": (
                "Under PMFBY caps, farmers pay at most 2% (Kharif food/oilseeds), "
                "1.5% (Rabi food/oilseeds), or 5% (annual commercial/horticultural) "
                "of Sum Insured. The balance of the insurer's bid (actuarial) rate is "
                "subsidized by the government per applicable rules."
            ),
        },
        "mr": {
            "term": "शेतकरी हप्ता दर व विमा कंपनीचा दर",
            "definition": (
                "PMFBY मर्यादेनुसार शेतकरी जास्तीत जास्त २% (खरीप अन्नधान्य/तेलबिया), "
                "१.५% (रब्बी अन्नधान्य/तेलबिया), किंवा ५% (वार्षिक व्यापारी/फळबाग पिके) "
                "भरतो. उर्वरित दर सरकार नियमांनुसार अनुदान म्हणून भरते."
            ),
        },
        "hi": {
            "term": "किसान प्रीमियम दर बनाम बीमा कंपनी की दर",
            "definition": (
                "PMFBY सीमा के अनुसार किसान अधिकतम 2% (खरीफ अनाज/तिलहन), "
                "1.5% (रबी अनाज/तिलहन), या 5% (वार्षिक वाणिज्यिक/बागवानी फसलें) "
                "देता है। शेष दर सरकार नियमों के अनुसार सब्सिडी के रूप में देती है।"
            ),
        },
    },
    {
        "en": {
            "term": "Localized Calamity",
            "definition": (
                "Sudden weather/natural damage affecting isolated insured farms — such as "
                "hailstorm, landslide, inundation, cloudburst, or lightning fire. "
                "Individual farm loss intimation is generally required within 72 hours."
            ),
        },
        "mr": {
            "term": "स्थानिक नैसर्गिक आपत्ती (Localized Calamity)",
            "definition": (
                "काही ठराविक शेतांवर अचानक आलेली आपत्ती — जसे गारपीट, भूस्खलन, "
                "पाणी साचणे (जलप्रलय), ढगफुटी किंवा वीज पडून नैसर्गिक आग. "
                "अशा लागू प्रकरणांत ७२ तासांच्या आत कळवणे आवश्यक असते."
            ),
        },
        "hi": {
            "term": "स्थानीय प्राकृतिक आपदा (Localized Calamity)",
            "definition": (
                "चुनिंदा खेतों पर अचानक आई आपदा — जैसे ओलावृष्टि, भूस्खलन, जलभराव, "
                "बादल फटना या बिजली गिरने से प्राकृतिक आग। लागू मामलों में 72 घंटे में "
                "सूचना देना आवश्यक होता है।"
            ),
        },
    },
    {
        "en": {
            "term": "Post-Harvest Loss",
            "definition": (
                "Damage to harvested crops kept in the field in cut-and-spread or small "
                "bundled condition for drying (up to 14 days after harvest) due to "
                "unseasonal rain, cyclone, cyclonic rain, or hailstorm."
            ),
        },
        "mr": {
            "term": "कापणीपश्चात नुकसान (Post-Harvest Loss)",
            "definition": (
                "कापणीनंतर शेतात सुकविण्यासाठी ठेवलेल्या (कापून पसरलेल्या किंवा लहान "
                "पेंढ्यांत बांधलेल्या) पिकाला १४ दिवसांपर्यंत अवकाळी पाऊस, चक्रीवादळ "
                "किंवा गारपिटीने झालेले नुकसान."
            ),
        },
        "hi": {
            "term": "कटाई के बाद नुकसान (Post-Harvest Loss)",
            "definition": (
                "कटाई के बाद खेत में सुखाने के लिए रखी गई फसल को (कटाई से 14 दिन तक) "
                "बेमौसम बारिश, चक्रवात या ओलावृष्टि से होने वाला नुकसान।"
            ),
        },
    },
    {
        "en": {
            "term": "Prevented Sowing",
            "definition": (
                "When adverse weather or deficit rainfall prevents farmers in a notified "
                "area from sowing or planting. Subject to state notification and thresholds."
            ),
        },
        "mr": {
            "term": "पेरणी न होणे (Prevented Sowing)",
            "definition": (
                "कमी पाऊस किंवा प्रतिकूल हवामानामुळे अधिसूचित भागात पेरणी/लागवड "
                "करता न येणे. हे राज्य अधिसूचना व नियमांनुसार लागू होते."
            ),
        },
        "hi": {
            "term": "बुवाई न हो पाना (Prevented Sowing)",
            "definition": (
                "कम बारिश या प्रतिकूल मौसम के कारण अधिसूचित क्षेत्र में बुवाई/रोपाई "
                "न कर पाना। यह राज्य अधिसूचना और शर्तों पर निर्भर करता है।"
            ),
        },
    },
    {
        "en": {
            "term": "Crop Cutting Experiment (CCE)",
            "definition": (
                "Government-supervised sample harvesting used to measure average yield "
                "in an insurance unit for area-based claim calculations."
            ),
        },
        "mr": {
            "term": "पीक कापणी प्रयोग (CCE)",
            "definition": (
                "क्षेत्र आधारित दाव्यांसाठी विमा क्षेत्रातील सरासरी उत्पन्न मोजण्यासाठी "
                "सरकारी देखरेखीखाली घेतलेली नमुना कापणी."
            ),
        },
        "hi": {
            "term": "फसल कटाई प्रयोग (CCE)",
            "definition": (
                "क्षेत्र-आधारित दावों के लिए बीमा इकाई में औसत उपज मापने हेतु "
                "सरकारी निगरानी में की जाने वाली नमूना कटाई।"
            ),
        },
    },
]


def _headings(language: str) -> dict[str, str]:
    if language == "mr":
        return {
            "title": "फसलबीमा साथी — नुकसान कळवण्याची पूर्वतयारी यादी",
            "banner": (
                "ही वैयक्तिक पूर्वतयारी यादी आहे; हा सादर केलेला विमा दावा नाही. "
                "आधार, बँक खाते क्रमांक किंवा OTP येथे कधीही देऊ नका."
            ),
            "loss_time": "नुकसानीची वेळ",
            "deadline": "अंदाजित ७२ तासांची अंतिम वेळ (IST)",
            "deadline_note": (
                "लागू स्थानिक आपत्ती / कापणीपश्चात प्रकरणांसाठी ७२ तासांचा नियम. "
                "सर्वच विमा प्रकरणांसाठी हा एकच नियम लागू होतो असे नाही."
            ),
            "docs": "कागदपत्रांची तयारी यादी (ऑफलाइन वापरासाठी)",
            "photos": "शेतातील फोटो काढताना काळजी",
            "channels": "अधिकृत तक्रार व सूचना मार्ग",
            "footer": (
                "स्वतंत्र माहिती मार्गदर्शक — सरकारी सेवा नाही. अंतिम निर्णय विमा कंपनी "
                "आणि राज्य शासनाचा असतो. स्रोत तपासणी दिनांक: " + VERIFIED_LAST_CHECKED
            ),
        }
    if language == "hi":
        return {
            "title": "फसलबीमा साथी — फसल नुकसान सूचना तैयारी सूची",
            "banner": (
                "यह व्यक्तिगत तैयारी सूची है; यह जमा किया गया बीमा दावा नहीं है। "
                "आधार, बैंक खाता संख्या या OTP कभी साझा न करें।"
            ),
            "loss_time": "नुकसान का समय",
            "deadline": "अनुमानित 72 घंटे की अंतिम समय-सीमा (IST)",
            "deadline_note": (
                "लागू स्थानीय आपदा / कटाई-पश्चात मामलों के लिए 72 घंटे का नियम। "
                "यह हर बीमा स्थिति में एक समान लागू नहीं होता।"
            ),
            "docs": "दस्तावेज़ तैयारी सूची (ऑफ़लाइन उपयोग हेतु)",
            "photos": "खेत की फोटो लेते समय ध्यान रखें",
            "channels": "आधिकारिक सूचना व सहायता माध्यम",
            "footer": (
                "स्वतंत्र जानकारी मार्गदर्शक — सरकारी सेवा नहीं। अंतिम निर्णय बीमा कंपनी "
                "और राज्य सरकार का होता है। स्रोत सत्यापन तिथि: " + VERIFIED_LAST_CHECKED
            ),
        }
    return {
        "title": "FasalBima Sathi — Crop Loss Preparation Packet",
        "banner": (
            "Personal preparation checklist only — NOT a submitted insurance claim. "
            "Never include Aadhaar, bank account numbers, or OTPs when sharing."
        ),
        "loss_time": "Recorded loss timestamp",
        "deadline": "Calculated 72-hour window ends (IST)",
        "deadline_note": (
            "The 72-hour window applies to individual localized-calamity and "
            "post-harvest cases covered by the cited guidelines — not universally "
            "to every crop-insurance situation."
        ),
        "docs": "Document Completeness Checklist (offline-ready)",
        "photos": "Safe Field Photograph Guidance",
        "channels": "Verified Official Reporting Channels",
        "footer": (
            "Independent guidance, not a government service. Coverage and claims are "
            "decided by your insurer and state government. Sources reviewed: "
            + VERIFIED_LAST_CHECKED
        ),
    }


def build_shareable_text_summary(
    *,
    language: str = "en",
    loss_timestamp: str = "",
    deadline_timestamp: str = "",
    checked_docs: list[str] | None = None,
    translate_fn=None,
) -> str:
    """Create a concise plain-text summary suitable for WhatsApp or SMS."""
    tr = translate_fn if callable(translate_fn) else (lambda s, _lang="en": s)
    h = _headings(language)
    lines = [
        h["title"],
        h["banner"],
        "",
    ]
    if loss_timestamp:
        lines.append(f"{h['loss_time']}: {loss_timestamp}")
    if deadline_timestamp:
        lines.append(f"{h['deadline']}: {deadline_timestamp}")
    if loss_timestamp or deadline_timestamp:
        lines.append(h["deadline_note"])
        lines.append("")
    lines.append(h["docs"] + ":")
    checked_set = set(checked_docs or [])
    for item in DOCUMENT_CHECKLIST:
        mark = "[x]" if item in checked_set else "[ ]"
        lines.append(f"{mark} {tr(item, language)}")
    lines.extend(
        [
            "",
            h["channels"] + ":",
            f"- Krishi Rakshak Helpline: {VERIFIED_HELPLINE} (24/7 toll-free)",
            f"- Official PMFBY Portal: {VERIFIED_PORTAL_URL}",
            "- Crop Insurance Mobile App / Bank Branch / CSC / Taluka Agriculture Office",
            "",
            h["footer"],
        ]
    )
    return "\n".join(lines)


def build_printable_html_packet(
    *,
    language: str = "en",
    loss_timestamp: str = "",
    deadline_timestamp: str = "",
    checked_docs: list[str] | None = None,
    translate_fn=None,
) -> str:
    """Generate a self-contained offline-ready printable HTML checklist."""
    tr = translate_fn if callable(translate_fn) else (lambda s, _lang="en": s)
    h = _headings(language)
    checked_set = set(checked_docs or [])
    doc_items = "\n".join(
        f"<li>{'&#9745;' if item in checked_set else '&#9744;'} {escape(tr(item, language))}</li>"
        for item in DOCUMENT_CHECKLIST
    )
    photo_items = "\n".join(f"<li>{escape(tr(tip, language))}</li>" for tip in PHOTO_GUIDANCE)
    channel_items = "\n".join(
        f"<li><strong>{escape(ch['name'])}</strong>: {escape(ch['contact'])}"
        + (f" — {escape(ch['url'])}" if ch.get("url") else "")
        + f"<br><small>{escape(ch['note'])}</small></li>"
        for ch in REPORTING_CHANNELS
    )
    timing_html = ""
    if loss_timestamp or deadline_timestamp:
        timing_html = (
            "<section class='box'>"
            + (
                f"<p><strong>{escape(h['loss_time'])}:</strong> {escape(loss_timestamp)}</p>"
                if loss_timestamp
                else ""
            )
            + (
                f"<p><strong>{escape(h['deadline'])}:</strong> {escape(deadline_timestamp)}</p>"
                if deadline_timestamp
                else ""
            )
            + f"<p class='note'>{escape(h['deadline_note'])}</p></section>"
        )
    return f"""<!doctype html>
<html lang="{escape(language)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(h["title"])}</title>
<style>
  body {{ font-family: system-ui, "Noto Sans Devanagari", sans-serif; color:#1f2937; margin:24px auto; max-width:760px; padding:0 16px; line-height:1.5; background:#f8faf6; }}
  h1 {{ color:#14532d; font-size:1.5rem; margin-bottom:8px; }}
  h2 {{ color:#166534; font-size:1.1rem; margin-top:20px; border-bottom:1px solid #d1d5db; padding-bottom:4px; }}
  .banner {{ background:#fef3c7; border-left:4px solid #d97706; padding:10px 12px; border-radius:4px; font-size:0.95rem; }}
  .box {{ background:#ffffff; border:1px solid #d1d5db; border-radius:8px; padding:12px 16px; margin-top:16px; }}
  .note {{ color:#4b5563; font-size:0.88rem; }}
  ul {{ padding-left:20px; }}
  li {{ margin-bottom:6px; }}
  footer {{ margin-top:28px; font-size:0.82rem; color:#4b5563; border-top:1px solid #d1d5db; padding-top:10px; }}
  @media print {{ body {{ background:#fff; margin:0; max-width:none; }} }}
</style>
</head>
<body>
  <h1>{escape(h["title"])}</h1>
  <div class="banner">{escape(h["banner"])}</div>
  {timing_html}
  <h2>{escape(h["docs"])}</h2>
  <ul style="list-style:none;padding-left:4px;">{doc_items}</ul>
  <h2>{escape(h["photos"])}</h2>
  <ul>{photo_items}</ul>
  <h2>{escape(h["channels"])}</h2>
  <ul>{channel_items}</ul>
  <footer>{escape(h["footer"])}</footer>
</body>
</html>
"""
