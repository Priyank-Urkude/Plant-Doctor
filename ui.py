"""Look & feel of Plant Doctor: CSS and HTML builders (pure Python, no Streamlit imports)."""
import html
from datetime import datetime

FONT = ('"Inter","Segoe UI","Noto Sans Devanagari","Nirmala UI","Mangal",'
        '-apple-system,BlinkMacSystemFont,system-ui,sans-serif')

CSS = """
<style>
:root{--ink:#12372a;--green:#2c6b4f;--mint:#8fd9b0;--line:#e1ede6;}
html,body,.stApp,[class*="css"],button,input,label{font-family:%(font)s !important;}
.stApp{background:#f3faf5;}
header[data-testid="stHeader"],#MainMenu,footer,[data-testid="stToolbar"]{display:none !important;}
.block-container{max-width:820px;padding:1.2rem 1rem 3rem !important;}
.pd-hero{position:relative;overflow:hidden;border-radius:28px;padding:34px 32px 30px;color:#fff;
 background:radial-gradient(circle at 88%% 8%%,rgba(125,214,165,.75),transparent 42%%),
 linear-gradient(135deg,#0c261d 0%%,#12392b 55%%,#2a7f5b 100%%);
 box-shadow:0 14px 34px rgba(12,38,29,.28);}
.pd-hero:after{content:"🍃";position:absolute;right:26px;bottom:-26px;font-size:150px;opacity:.16;}
.pd-kicker{font-size:12px;font-weight:700;letter-spacing:.22em;color:#cfeedd;}
.pd-title{font-size:46px;font-weight:800;line-height:1.1;margin:8px 0 6px;letter-spacing:-.01em;}
.pd-title span{color:var(--mint);}
.pd-tag{font-size:16px;color:#e6f7ed;margin-bottom:18px;}
.pd-badges{display:flex;flex-wrap:wrap;gap:10px;position:relative;z-index:1;}
.pd-badge{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);color:#ecfff4;
 border-radius:999px;padding:7px 14px;font-size:13px;font-weight:600;}
.pd-sec{font-size:14px;font-weight:800;letter-spacing:.04em;color:var(--green);margin:28px 0 12px;text-transform:uppercase;}
.pd-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;}
.pd-step{position:relative;background:#fff;border-radius:18px;padding:20px 14px 18px;text-align:center;
 box-shadow:0 2px 12px rgba(20,60,40,.08);font-weight:600;font-size:15px;color:#1d3d31;}
.pd-num{position:absolute;left:12px;top:12px;width:26px;height:26px;border-radius:50%%;background:var(--green);
 color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;}
.pd-ico{font-size:38px;margin:4px 0 8px;}
.pd-crops{display:flex;flex-wrap:wrap;gap:10px;}
.pd-crop{background:#fff;border:1.5px solid #cfe9da;border-radius:999px;padding:8px 18px;font-size:15px;font-weight:700;color:#1d3d31;}
.pd-crop b{font-size:22px;margin-right:6px;vertical-align:-2px;font-weight:400;}
.pd-more{color:#5d6f65;font-size:14px;margin-top:12px;}
.pd-photo{width:100%%;max-height:360px;object-fit:cover;border-radius:22px;display:block;box-shadow:0 2px 12px rgba(20,60,40,.12);}
.pd-card{display:flex;align-items:center;gap:26px;border-radius:22px;padding:24px 26px;margin-top:16px;
 background:var(--bg);border:1.5px solid var(--bd);}
.pd-ring{flex:none;width:122px;height:122px;border-radius:50%%;
 background:conic-gradient(var(--fg) calc(var(--p)*1%%),#eceeed 0);display:flex;align-items:center;justify-content:center;}
.pd-ring div{width:92px;height:92px;border-radius:50%%;background:#fff;display:flex;flex-direction:column;
 align-items:center;justify-content:center;}
.pd-ring b{font-size:27px;font-weight:800;color:#1c2b24;line-height:1.1;}
.pd-ring small{font-size:9.5px;letter-spacing:.12em;color:#5d6f65;margin-top:2px;}
.pd-state{font-size:13px;font-weight:800;letter-spacing:.05em;color:var(--fg);}
.pd-name{font-size:34px;font-weight:800;color:#12261d;line-height:1.15;margin:4px 0 10px;}
.pd-chips{display:flex;flex-wrap:wrap;gap:8px;}
.pd-chip{background:#fff;border:1px solid var(--bd);border-radius:999px;padding:5px 12px;font-size:13px;color:#2a3a32;}
.pd-chip b{font-weight:800;}
.pd-box{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 20px;margin-top:14px;
 font-size:16px;line-height:1.5;color:#26352d;}
.pd-box h4{margin:0 0 4px;font-size:16px;font-weight:800;color:var(--green);}
.pd-todo{display:flex;align-items:center;gap:16px;background:#fff;border:1px solid var(--line);border-radius:16px;
 padding:18px 20px;margin-bottom:12px;font-size:16px;color:#26352d;box-shadow:0 2px 10px rgba(20,60,40,.05);}
.pd-todo i{flex:none;width:34px;height:34px;border-radius:50%%;background:var(--green);color:#fff;font-style:normal;
 font-weight:700;display:flex;align-items:center;justify-content:center;}
.pd-note{font-size:13px;color:#5d6f65;line-height:1.45;margin:4px 0 12px;}
.pd-alt{display:flex;justify-content:space-between;padding:9px 2px;border-bottom:1px solid var(--line);font-size:15px;color:#1b2a22;}
.pd-alt b{font-weight:800;}
.pd-ms{text-align:center;color:var(--green);font-size:13px;font-weight:700;margin:26px 0 14px;}
.pd-foot{text-align:center;color:#7d8c84;font-size:12px;margin-bottom:6px;}
div[data-testid="stRadio"] [role="radiogroup"]{gap:10px;flex-wrap:wrap;}
div[data-testid="stRadio"] label{background:#fff;border:1.5px solid #cfe9da;border-radius:999px;padding:6px 16px;}
.stDownloadButton button{background:#fff;border:1.5px solid #cfe0d6;border-radius:12px;color:#14291f;font-weight:600;padding:.5rem 1.1rem;}
.stDownloadButton button:hover{border-color:var(--green);color:var(--green);}
[data-testid="stFileUploader"] section,[data-testid="stCameraInput"] > div{border-radius:16px;}
@media (max-width:640px){
 .pd-steps{grid-template-columns:1fr;}
 .pd-title{font-size:38px;}
 .pd-card{flex-direction:column;text-align:center;}
 .pd-chips{justify-content:center;}
 .pd-name{font-size:28px;}
}
</style>
""" % {"font": FONT}

THEMES = {  # card background, border, strong colour (ring + label)
    "disease": ("#fde8e2", "#f3b9aa", "#e0603f"),
    "healthy": ("#e3f5ea", "#b6e2c5", "#23964f"),
    "unsure":  ("#fff4d9", "#f0d58a", "#c07f12"),
}


def h(s: str) -> str:
    """Collapse HTML to a single line (Markdown would turn indented lines into code blocks)."""
    return "".join(line.strip() for line in s.splitlines())


def e(s) -> str:
    return html.escape(str(s))


def hero(ui: dict) -> str:
    badges = "".join(f'<span class="pd-badge">{e(b)}</span>' for b in ui["badges"])
    return h(f"""
    <div class="pd-hero">
      <div class="pd-kicker">{e(ui['kicker'])}</div>
      <div class="pd-title">Plant <span>Doctor</span></div>
      <div class="pd-tag">{e(ui['tagline'])}</div>
      <div class="pd-badges">{badges}</div>
    </div>""")


def how_it_works(ui: dict) -> str:
    icons = ["📸", "🧠", "💊"]
    cards = "".join(
        f'<div class="pd-step"><div class="pd-num">{i + 1}</div><div class="pd-ico">{icons[i]}</div>{e(t)}</div>'
        for i, t in enumerate(ui["steps"]))
    return h(f'<div class="pd-sec">{e(ui["how"])}</div><div class="pd-steps">{cards}</div>')


def supported_crops(ui: dict, crops: dict, lang: str) -> str:
    pills = "".join(f'<span class="pd-crop"><b>{c["emoji"]}</b>{e(c[lang])}</span>' for c in crops.values())
    return h(f'<div class="pd-sec">{e(ui["crops"])}</div><div class="pd-crops">{pills}</div>'
             f'<div class="pd-more">{e(ui["more"])}</div>')


def section(title: str) -> str:
    return f'<div class="pd-sec">{e(title)}</div>'


def result_top(ui, img_b64, state, pct, title, crop_label, crop_emoji, cause, symptoms, steps):
    """Photo, result card, symptoms and remedy steps. state = disease | healthy | unsure."""
    bg, bd, fg = THEMES[state]
    label = {"disease": ui["detected"], "healthy": ui["healthy"], "unsure": ui["unsure"]}[state]
    chips = ""
    if crop_label:
        chips += f'<span class="pd-chip">{crop_emoji} <b>{e(ui["crop"])}:</b> {e(crop_label)}</span>'
    if cause:
        chips += f'<span class="pd-chip">🦠 <b>{e(ui["cause"])}:</b> {e(cause)}</span>'
    out = f'<img class="pd-photo" src="data:image/jpeg;base64,{img_b64}" alt="leaf">'
    out += f"""
    <div class="pd-card" style="--bg:{bg};--bd:{bd};--fg:{fg};--p:{pct:.0f}">
      <div class="pd-ring"><div><b>{pct:.0f}%</b><small>{e(ui['confidence'])}</small></div></div>
      <div>
        <div class="pd-state">{e(label)}</div>
        <div class="pd-name">{e(title)}</div>
        <div class="pd-chips">{chips}</div>
      </div>
    </div>"""
    out += f'<div class="pd-box"><h4>{e(ui["symptoms"])}</h4>{e(symptoms)}</div>'
    out += section(ui["todo"])
    out += "".join(f'<div class="pd-todo"><i>{i + 1}</i><span>{e(s)}</span></div>' for i, s in enumerate(steps))
    out += f'<div class="pd-note">{e(ui["disclaimer"])}</div>'
    return h(out)


def result_bottom(ui, alts, ms):
    rows = "".join(f'<div class="pd-alt"><span>{e(n)}</span><b>{p:.1f}%</b></div>' for n, p in alts)
    return h(f'<div style="margin-top:14px">{rows}</div>'
             f'<div class="pd-ms">{e(ui["analysed"].format(ms=ms))}</div>'
             f'<div class="pd-foot">{e(ui["footer"])}</div>')


def unsure_top(ui, img_b64, best_name, pct):
    bg, bd, fg = THEMES["unsure"]
    out = f'<img class="pd-photo" src="data:image/jpeg;base64,{img_b64}" alt="leaf">'
    out += f"""
    <div class="pd-card" style="--bg:{bg};--bd:{bd};--fg:{fg};--p:{pct:.0f}">
      <div class="pd-ring"><div><b>{pct:.0f}%</b><small>{e(ui['confidence'])}</small></div></div>
      <div>
        <div class="pd-state">{e(ui['unsure'])}</div>
        <div class="pd-name">{e(ui['unsure_title'])}</div>
        <div class="pd-chips"><span class="pd-chip"><b>{e(ui['best_guess'])}:</b> {e(best_name)}</span></div>
      </div>
    </div>
    <div class="pd-box">{e(ui['unsure_text'])}</div>"""
    return h(out)


def report_html(ui, img_b64, title, crop_label, cause, pct, symptoms, steps, ms):
    steps_li = "".join(f"<li>{e(s)}</li>" for s in steps)
    when = datetime.now().strftime("%d %b %Y, %H:%M")
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{e(ui['report_title'])}</title>
<style>body{{font-family:{FONT};max-width:720px;margin:32px auto;padding:0 20px;color:#1d2b24}}
h1{{color:#12392b;margin-bottom:0}} .m{{color:#5d6f65;font-size:13px}}
img{{width:100%;max-height:340px;object-fit:cover;border-radius:14px;margin:16px 0}}
.k{{background:#f1f8f3;border-radius:12px;padding:14px 18px;margin:12px 0}}
li{{margin:6px 0}} .n{{font-size:12px;color:#5d6f65;margin-top:24px}}</style></head><body>
<h1>🌿 {e(ui['report_title'])}</h1><div class="m">{when}</div>
<img src="data:image/jpeg;base64,{img_b64}" alt="leaf">
<div class="k"><b>{e(title)}</b> &nbsp;·&nbsp; {e(ui['confidence'].title())}: {pct:.0f}%<br>
{e(ui['crop'])}: {e(crop_label)} &nbsp;·&nbsp; {e(ui['cause'])}: {e(cause)}</div>
<h3>{e(ui['symptoms'])}</h3><p>{e(symptoms)}</p>
<h3>{e(ui['todo'])}</h3><ol>{steps_li}</ol>
<p class="n">{e(ui['disclaimer'])}<br>{e(ui['analysed'].format(ms=ms))} · {e(ui['footer'])}</p>
</body></html>"""
