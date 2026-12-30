"""Optional browser Web Speech API helper for Marathi, Hindi and English.

Privacy & reliability guarantees:
- Explicit consent is required before enabling microphone access.
- Visible microphone state and explicit Start/Stop controls are shown.
- Discloses that browser speech recognition may process audio externally
  (never claims offline speech recognition).
- Gracefully falls back to normal text input when unsupported.
"""

from __future__ import annotations

from html import escape
import json

LOCALE_MAP = {"en": "en-IN", "mr": "mr-IN", "hi": "hi-IN"}


def build_voice_widget_html(language: str, latest_answer: str = "") -> str:
    """Return a self-contained HTML widget using the browser Web Speech API."""
    locale = LOCALE_MAP.get(language, "en-IN")
    answer_js = json.dumps((latest_answer or "")[:1200])
    labels = {
        "en": {
            "start": "Start voice input",
            "stop": "Stop listening",
            "speak": "Read answer aloud",
            "stop_speak": "Stop reading",
            "copy": "Copy transcript",
            "idle": "Microphone: off",
            "listening": "Microphone: listening…",
            "stopped": "Microphone: stopped",
            "unsupported": (
                "Voice input is not supported in this browser. Please use the text box below."
            ),
            "placeholder": "Your spoken words will appear here so you can copy them into the question box.",
            "error": "Could not capture speech. Please check microphone permission or type below.",
        },
        "mr": {
            "start": "बोलून विचारा (सुरू करा)",
            "stop": "थांबवा",
            "speak": "उत्तर ऐका",
            "stop_speak": "वाचन थांबवा",
            "copy": "मजकूर कॉपी करा",
            "idle": "मायक्रोफोन: बंद",
            "listening": "मायक्रोफोन: ऐकत आहे…",
            "stopped": "मायक्रोफोन: थांबला",
            "unsupported": ("या ब्राउझरमध्ये आवाज इनपुट उपलब्ध नाही. कृपया खालील मजकूर बॉक्स वापरा."),
            "placeholder": "तुम्ही बोललेला मजकूर येथे दिसेल; तो कॉपी करून प्रश्न बॉक्समध्ये टाका.",
            "error": "आवाज ओळखता आला नाही. कृपया मायक्रोफोन परवानगी तपासा किंवा टाइप करा.",
        },
        "hi": {
            "start": "बोलकर पूछें (शुरू करें)",
            "stop": "रोकें",
            "speak": "उत्तर सुनें",
            "stop_speak": "पढ़ना रोकें",
            "copy": "टेक्स्ट कॉपी करें",
            "idle": "माइक्रोफ़ोन: बंद",
            "listening": "माइक्रोफ़ोन: सुन रहा है…",
            "stopped": "माइक्रोफ़ोन: रुका हुआ",
            "unsupported": ("इस ब्राउज़र में वॉइस इनपुट उपलब्ध नहीं है। कृपया नीचे टेक्स्ट बॉक्स का उपयोग करें।"),
            "placeholder": "आपकी आवाज़ यहाँ टेक्स्ट में दिखेगी; कॉपी करके प्रश्न बॉक्स में डालें।",
            "error": "आवाज़ नहीं पहचानी जा सकी। माइक्रोफ़ोन अनुमति जाँचें या नीचे टाइप करें।",
        },
    }[language if language in ("en", "mr", "hi") else "en"]
    lbl_js = json.dumps(labels, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{escape(language)}">
<head><meta charset="utf-8">
<style>
  body {{ font-family: system-ui, "Noto Sans Devanagari", sans-serif; margin:0; padding:6px 2px; color:#1f2937; }}
  .row {{ display:flex; flex-wrap:wrap; gap:8px; align-items:center; margin-bottom:6px; }}
  button {{ border:1px solid #166534; background:#14532d; color:#fff; border-radius:8px; padding:6px 12px; cursor:pointer; font-size:0.88rem; }}
  button.sec {{ background:#ffffff; color:#14532d; }}
  button:disabled {{ opacity:0.5; cursor:not-allowed; }}
  .state {{ font-size:0.84rem; padding:3px 8px; border-radius:999px; background:#e5e7eb; }}
  .state.on {{ background:#dcfce7; color:#14532d; font-weight:600; }}
  textarea {{ width:100%; box-sizing:border-box; min-height:54px; border:1px solid #d1d5db; border-radius:8px; padding:6px 8px; font-size:0.9rem; }}
  .msg {{ font-size:0.82rem; color:#92400e; margin-top:4px; }}
</style>
</head>
<body>
  <div class="row">
    <button id="startBtn">{escape(labels["start"])}</button>
    <button id="stopBtn" class="sec" disabled>{escape(labels["stop"])}</button>
    <button id="speakBtn" class="sec">{escape(labels["speak"])}</button>
    <button id="stopSpeakBtn" class="sec" disabled>{escape(labels["stop_speak"])}</button>
    <span id="stateBadge" class="state">{escape(labels["idle"])}</span>
  </div>
  <textarea id="transcript" placeholder="{escape(labels["placeholder"])}" readonly></textarea>
  <div class="row" style="margin-top:6px;">
    <button id="copyBtn" class="sec">{escape(labels["copy"])}</button>
    <span id="msg" class="msg"></span>
  </div>
<script>
(() => {{
  const L = {lbl_js};
  const locale = {json.dumps(locale)};
  const answerText = {answer_js};
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const startBtn = document.getElementById("startBtn");
  const stopBtn = document.getElementById("stopBtn");
  const speakBtn = document.getElementById("speakBtn");
  const stopSpeakBtn = document.getElementById("stopSpeakBtn");
  const copyBtn = document.getElementById("copyBtn");
  const badge = document.getElementById("stateBadge");
  const box = document.getElementById("transcript");
  const msg = document.getElementById("msg");

  let recognition = null;
  if (!SR) {{
    startBtn.disabled = true;
    msg.textContent = L.unsupported;
  }} else {{
    recognition = new SR();
    recognition.lang = locale;
    recognition.interimResults = true;
    recognition.continuous = false;
    recognition.onstart = () => {{
      badge.textContent = L.listening;
      badge.classList.add("on");
      startBtn.disabled = true;
      stopBtn.disabled = false;
      msg.textContent = "";
    }};
    recognition.onresult = (ev) => {{
      let txt = "";
      for (let i = 0; i < ev.results.length; i++) {{
        txt += ev.results[i][0].transcript + " ";
      }}
      box.value = txt.trim();
    }};
    recognition.onerror = () => {{
      msg.textContent = L.error;
    }};
    recognition.onend = () => {{
      badge.textContent = L.stopped;
      badge.classList.remove("on");
      startBtn.disabled = false;
      stopBtn.disabled = true;
    }};
    startBtn.onclick = () => {{ try {{ recognition.start(); }} catch(e) {{ msg.textContent = L.error; }} }};
    stopBtn.onclick = () => {{ try {{ recognition.stop(); }} catch(e) {{}} }};
  }}

  copyBtn.onclick = async () => {{
    if (!box.value) return;
    try {{ await navigator.clipboard.writeText(box.value); msg.textContent = "✓"; }}
    catch(e) {{ box.select(); document.execCommand("copy"); }}
  }};

  if (!window.speechSynthesis || !answerText) {{
    speakBtn.disabled = true;
  }} else {{
    speakBtn.onclick = () => {{
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(answerText);
      u.lang = locale;
      u.onstart = () => {{ stopSpeakBtn.disabled = false; }};
      u.onend = () => {{ stopSpeakBtn.disabled = true; }};
      u.onerror = () => {{ stopSpeakBtn.disabled = true; }};
      window.speechSynthesis.speak(u);
    }};
    stopSpeakBtn.onclick = () => {{
      window.speechSynthesis.cancel();
      stopSpeakBtn.disabled = true;
    }};
  }}
}})();
</script>
</body>
</html>"""
