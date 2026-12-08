"""Vgenerix PRO v2 design system: shared CSS, chrome, and illustration components."""
import base64, pathlib

HERE = pathlib.Path(__file__).parent
LOGO = "data:image/png;base64," + base64.b64encode((HERE / "logo_rgba.png").read_bytes()).decode()

NAVY, NAVY2, BLUE, SKY, ORANGE, AMBER, SOFT = "#0B1636", "#071131", "#1C60C4", "#3B82F6", "#F08A1E", "#FFB547", "#F4F7FC"

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:WIDTHpx;height:HEIGHTpx;overflow:hidden}
body{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.cv{position:absolute;inset:0;overflow:hidden}
.light{background:#F4F7FC}
.light:before{content:'';position:absolute;inset:0;background-image:radial-gradient(#c9d4ea 1.6px,transparent 1.6px);background-size:34px 34px;opacity:.55}
.light .glow1{position:absolute;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(59,130,246,.22),transparent 65%);right:-260px;top:-200px}
.light .glow2{position:absolute;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(240,138,30,.18),transparent 65%);left:-260px;bottom:-240px}
.dark{background:radial-gradient(1100px 800px at 85% 0%,#1C3F8F 0%,transparent 60%),radial-gradient(900px 700px at 0% 100%,#3a1f5c33 0%,transparent 60%),linear-gradient(160deg,#0B1636,#071131)}
.dark:before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:60px 60px;mask-image:radial-gradient(ellipse at 60% 40%,#000 30%,transparent 80%)}
.dark .glow1{position:absolute;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(240,138,30,.20),transparent 65%);left:-250px;bottom:-250px}
.blue{background:radial-gradient(900px 700px at 90% 10%,#3B82F6 0%,transparent 60%),linear-gradient(150deg,#1C60C4,#123f8c 70%,#0d2c66)}
.blue:before{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.16) 1.6px,transparent 1.6px);background-size:34px 34px;mask-image:linear-gradient(180deg,#000,transparent 70%)}
.orange{background:radial-gradient(900px 700px at 85% 5%,#FFB547 0%,transparent 60%),linear-gradient(155deg,#F08A1E,#e0640c 75%,#c9500a)}
.orange:before{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.2) 1.6px,transparent 1.6px);background-size:34px 34px;mask-image:linear-gradient(0deg,#000,transparent 60%)}
.logo{position:absolute;left:64px;top:56px;z-index:20;height:78px}
.logo img{height:78px;display:block}
.chip{background:#fff;border-radius:22px;padding:12px 22px;box-shadow:0 14px 34px rgba(3,10,40,.25);height:auto}
.chip img{height:58px}
.tag{display:inline-flex;align-items:center;gap:12px;font:700 22px/1 'Inter';letter-spacing:.14em;text-transform:uppercase;padding:14px 22px;border-radius:999px;background:#fff;color:#0B1636;box-shadow:0 8px 24px rgba(11,22,54,.10);white-space:nowrap}
.tag i{width:12px;height:12px;border-radius:50%;background:#F08A1E;display:block}
.dk .tag{background:rgba(255,255,255,.10);color:#fff;box-shadow:none;border:1.5px solid rgba(255,255,255,.18)}
.tagtr{position:absolute;right:64px;top:74px;z-index:20}
h1,.h{font-family:'Inter Display','Inter',sans-serif;font-weight:800;letter-spacing:-.04em;line-height:1.0;color:#0B1636}
.dk h1,.dk .h{color:#fff}
p.b{font:500 33px/1.38 'Inter';color:#55617D}
.dk p.b{color:#C5D2EE}
.hl{background:linear-gradient(95deg,#1C60C4,#3B82F6);-webkit-background-clip:text;background-clip:text;color:transparent;position:relative;display:inline-block;padding-bottom:6px}
.hlo{background:linear-gradient(95deg,#F08A1E,#FFB547);-webkit-background-clip:text;background-clip:text;color:transparent;position:relative;display:inline-block;padding-bottom:6px}
.hln{color:#0B1636;position:relative;display:inline-block}
.hlw{color:#fff;position:relative;display:inline-block}
.sw{position:absolute;left:-2%;bottom:-14px;width:104%;height:26px;overflow:visible}
.foot{position:absolute;left:64px;right:64px;bottom:52px;display:flex;justify-content:space-between;align-items:center;z-index:20;font:700 25px/1 'Inter';color:#0B1636;letter-spacing:.01em}
.dk .foot{color:#fff}
.dots{display:flex;gap:10px;align-items:center}
.dots b{width:14px;height:14px;border-radius:999px;background:rgba(11,22,54,.18);display:block}
.dk .dots b{background:rgba(255,255,255,.3)}
.dots b.on{width:44px;background:#F08A1E}
.or .dots b.on{background:#0B1636}
.btn{display:inline-flex;align-items:center;gap:16px;font:800 32px/1 'Inter';padding:26px 40px;border-radius:999px;background:#F08A1E;color:#fff;box-shadow:0 18px 40px rgba(240,138,30,.35)}
.btn.nv{background:#0B1636;box-shadow:0 18px 40px rgba(11,22,54,.35)}
.btn.wt{background:#fff;color:#0B1636;box-shadow:0 18px 40px rgba(0,0,0,.18)}
.btn svg{width:30px;height:30px}
.card{background:#fff;border-radius:28px;box-shadow:0 30px 70px rgba(11,22,54,.16),0 6px 16px rgba(11,22,54,.06)}
.glass{background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.16);border-radius:28px;backdrop-filter:blur(10px);box-shadow:0 30px 70px rgba(0,0,0,.25)}
.abs{position:absolute}
.flex{display:flex}.col{flex-direction:column}.ac{align-items:center}.jb{justify-content:space-between}
.mono{font-family:'Inter';font-feature-settings:'tnum'}
.pill{display:inline-flex;align-items:center;gap:10px;padding:10px 18px;border-radius:999px;font:700 22px/1 'Inter'}
.ico{width:1em;height:1em;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.emo{font-family:'Noto Color Emoji'}
"""

SWOOSH_B = '<svg class="sw" viewBox="0 0 300 26" preserveAspectRatio="none"><path d="M4 18 C 80 6, 200 4, 296 14" stroke="#F08A1E" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
SWOOSH_W = '<svg class="sw" viewBox="0 0 300 26" preserveAspectRatio="none"><path d="M4 18 C 80 6, 200 4, 296 14" stroke="#FFB547" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
SWOOSH_N = '<svg class="sw" viewBox="0 0 300 26" preserveAspectRatio="none"><path d="M4 18 C 80 6, 200 4, 296 14" stroke="#0B1636" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'


def hl(t, kind="b", swoosh=None):
    """kind: b=blue gradient, o=orange gradient, n=navy text, w=white text. swoosh: colour or '' for none."""
    cls = {"b": "hl", "o": "hlo", "n": "hln", "w": "hlw"}[kind]
    if swoosh is None:
        swoosh = {"b": "#F08A1E", "o": "#3B82F6", "n": "#FFFFFF", "w": "#FFB547"}[kind]
    sw = SWOOSH_B.replace("#F08A1E", swoosh) if swoosh else ""
    return f'<span class="{cls}">{t}{sw}</span>'


ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="M5 12l5 5L20 7"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "bell": '<path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/>',
    "zap": '<path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
    "layers": '<path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>',
    "code": '<path d="M16 18l6-6-6-6M8 6l-6 6 6 6"/>',
    "smartphone": '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
    "pen": '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "cloud": '<path d="M18 10h-1.3A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/>',
    "bar": '<path d="M12 20V10M18 20V4M6 20v-4"/>',
    "box": '<path d="M21 16V8a2 2 0 0 0-1-1.7l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.7l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><path d="M3.3 7L12 12l8.7-5M12 22V12"/>',
    "truck": '<path d="M1 3h15v13H1zM16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
    "refresh": '<path d="M23 4v6h-6M1 20v-6h6"/><path d="M3.5 9a9 9 0 0 1 14.9-3.4L23 10M1 14l4.6 4.4A9 9 0 0 0 20.5 15"/>',
    "star": '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
    "rupee": '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3M9 13c6.7 0 6.7-10 0-10"/>',
    "send": '<path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z"/>',
    "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "plug": '<path d="M12 22v-5M9 8V2M15 8V2M18 8v5a6 6 0 0 1-12 0V8z"/>',
    "activity": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>',
    "map": '<path d="M1 6v16l7-4 8 4 7-4V2l-7 4-8-4-7 4zM8 2v16M16 6v16"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    "gift": '<path d="M20 12v10H4V12M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
    "sparkle": '<path d="M12 3l1.8 5.4L19 10l-5.2 1.6L12 17l-1.8-5.4L5 10l5.2-1.6z"/><path d="M19 3v4M21 5h-4"/>',
}


def ico(name, size=32, color="currentColor", sw=2):
    return f'<svg class="ico" style="width:{size}px;height:{size}px;color:{color};stroke-width:{sw}" viewBox="0 0 24 24">{ICONS[name]}</svg>'


def logo(on_light=True):
    return f'<div class="logo{"" if on_light else " chip"}"><img src="{LOGO}"></div>'


def foot(page=None, total=None, text="vgenerix.com"):
    dots = ""
    if total and total > 1:
        dots = '<div class="dots">' + "".join(f'<b class="{"on" if i == page else ""}"></b>' for i in range(1, total + 1)) + "</div>"
    return f'<div class="foot"><span>{text}</span>{dots}</div>'


def arrow_btn(text, kind=""):
    return f'<span class="btn {kind}">{text}{ico("arrow", 30, sw=2.6)}</span>'


def doc(theme, inner, w=1080, h=1350, page=None, total=None, tag=None, extra_css="", foot_text="vgenerix.com"):
    dk = theme in ("dark", "blue", "orange")
    cls = f"cv {theme}" + (" dk" if dk else "") + (" or" if theme == "orange" else "")
    glows = '<div class="glow1"></div><div class="glow2"></div>' if theme in ("light", "dark") else ""
    t = f'<div class="tagtr"><span class="tag"><i></i>{tag}</span></div>' if tag else ""
    css = CSS.replace("WIDTH", str(w)).replace("HEIGHT", str(h)) + extra_css
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
<body><div class="{cls}">{glows}{logo(theme == 'light')}{t}{inner}{foot(page, total, foot_text)}</div></body></html>"""


# ---------- reusable illustration pieces ----------

def phone(content, w=360, h=720, extra=""):
    return f'''<div style="width:{w}px;height:{h}px;border-radius:56px;background:#0B1636;padding:14px;box-shadow:0 40px 90px rgba(11,22,54,.35),inset 0 0 0 2px #2a3a66;{extra}">
<div style="width:100%;height:100%;border-radius:44px;background:#F4F7FC;overflow:hidden;position:relative">
<div style="position:absolute;top:12px;left:50%;transform:translateX(-50%);width:110px;height:30px;border-radius:20px;background:#0B1636;z-index:5"></div>
{content}</div></div>'''


def browser(content, w=760, h=520, url="yourbusiness.in", extra=""):
    return f'''<div class="card" style="width:{w}px;height:{h}px;overflow:hidden;{extra}">
<div style="height:58px;background:#EEF2F9;display:flex;align-items:center;gap:10px;padding:0 22px;border-bottom:1px solid #e1e7f2">
<b style="width:14px;height:14px;border-radius:50%;background:#ff6b5e"></b><b style="width:14px;height:14px;border-radius:50%;background:#ffbd2e"></b><b style="width:14px;height:14px;border-radius:50%;background:#28c840"></b>
<div style="margin-left:18px;flex:1;height:34px;border-radius:10px;background:#fff;display:flex;align-items:center;padding:0 16px;font:600 18px 'Inter';color:#55617D">{ico('lock',16,'#55617D')}&nbsp; {url}</div></div>
<div style="position:relative;height:{h-58}px">{content}</div></div>'''


def bar(w, h=14, c="#E3E9F4", r=8, extra=""):
    return f'<div style="width:{w}px;height:{h}px;border-radius:{r}px;background:{c};{extra}"></div>'


def avatar(letter, bg="#1C60C4", size=54):
    return f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{bg};color:#fff;display:flex;align-items:center;justify-content:center;font:800 {int(size*0.42)}px Inter;flex:none">{letter}</div>'


def notif(icon, title, sub, accent="#F08A1E", w=470, extra=""):
    return f'''<div class="card" style="width:{w}px;padding:22px 24px;display:flex;gap:18px;align-items:center;border-radius:24px;{extra}">
<div style="width:62px;height:62px;border-radius:18px;background:{accent}1f;display:flex;align-items:center;justify-content:center;flex:none">{ico(icon,32,accent,2.2)}</div>
<div style="min-width:0"><div style="font:800 23px/1.2 Inter;color:#0B1636">{title}</div><div style="font:500 19px/1.3 Inter;color:#55617D;margin-top:4px">{sub}</div></div></div>'''


def bubble(text, me=False, w=None, time="", extra=""):
    bg = "#DCF3E4" if me else "#fff"
    al = "flex-end" if me else "flex-start"
    mw = f"max-width:{w}px;" if w else "max-width:82%;"
    t = f'<div style="font:500 13px Inter;color:#8a96ad;text-align:right;margin-top:4px">{time}</div>' if time else ""
    return f'<div style="align-self:{al};{mw}background:{bg};border-radius:18px;padding:12px 16px;font:500 17px/1.38 Inter;color:#0B1636;box-shadow:0 2px 6px rgba(11,22,54,.08);{extra}">{text}{t}</div>'


def toggle(on=True, w=86):
    h = w // 2 + 4
    return f'<div style="width:{w}px;height:{h}px;border-radius:999px;background:{"#22c55e" if on else "#cbd5e1"};position:relative;flex:none"><div style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:{h-8}px;height:{h-8}px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.2)"></div></div>'
