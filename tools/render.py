#!/usr/bin/env python3
"""Renders the profile cards into ../assets/  ->  python3 tools/render.py

Cards: hero, case-desk, case-erp, duo (Kotib Legal + School Platform), lab: each dark + light;
All text lives in the DATA block.
The hero carries a seasonal particle layer picked from the month (SEASON=... to override);
.github/workflows/season.yml re-renders on the 1st of each month.
Typeface: Geist / Geist Mono (SIL Open Font License 1.1, see tools/OFL.txt), embedded.
"""
import base64, datetime, os, pathlib, random
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
f64 = lambda n: base64.b64encode((ROOT / "tools" / n).read_bytes()).decode()
GEIST, GMONO = f64("Geist-var.woff2"), f64("GeistMono-var.woff2")

# ================================================================== DATA
NAME = "Ahrorbek"
PLACE = "Tashkent, Uzbekistan"
EYEBROW = "FULL-STACK ENGINEER  ·  FOUNDER  ·  AI"
HEAD1, HEAD2a, HEAD2b = "I build the software", "that runs ", "real businesses."
SUB = "ERP systems, legal AI and trading agents — from the database to the last pixel."
METRICS = [("1st", "PLACE · BLOOMBERG CHALLENGE"), ("2", "SYSTEMS IN PRODUCTION"), ("50", "REPOSITORIES")]

CASES = {
    "desk": dict(
        eyebrow="CASE STUDY  ·  FINTECH  ·  AI AGENTS", award=True, badge="Team Fremen  ·  Central Asian University",
        title="Bloomberg Trading Desk",
        sub="The multi-agent research desk behind our winning portfolio in the Bloomberg Global Trading Challenge.",
        award_cell=("1st", "PLACE", ["Bloomberg Global Trading", "Challenge  ·  Oct–Nov 2026"]),
        results=[("+$78K", "GAIN ON $1M PORTFOLIO"), ("45K", "LINES OF PYTHON"), ("6", "AI ANALYST AGENTS")],
        steps=[("SCAN", ["Pre-market scanner grades", "every US stock A / B / X", "before the opening bell."]),
               ("CONFIRM", ["Live check at 10:00 ET:", "VWAP, 30-minute high and", "a sector-rotation gate."]),
               ("DEBATE", ["Six AI analysts argue each", "pick: news, earnings,", "insiders and a bear case."]),
               ("GUARD", ["SEC-filing classifier flags", "new share offerings before", "they hit the price."])],
        stack=["Python", "Claude agents", "vectorbt", "edgartools", "Alpaca SIP", "SEC EDGAR"]),
    "erp": dict(
        eyebrow="CASE STUDY  ·  EDTECH  ·  ERP", award=False, badge="In production",
        title="Education ERP",
        sub="Runs a multi-branch learning center: students, money, staff, attendance and calls in one system.",
        results=[("1,900+", "COMMITS"), ("270+", "DB MIGRATIONS"), ("1,300+", "TEST FILES"), ("~500K", "LINES OF TYPESCRIPT")],
        steps=[("MONEY", ["Billing cycles, transfers,", "teacher-pay rules and a", "nightly reconciliation."]),
               ("FACE ID", ["Hikvision terminals push", "scans; faces enrolled via", "a tunnel out of CGNAT."]),
               ("TELEPHONY", ["SIP phone lines in the", "browser, credentials", "AES-GCM encrypted."]),
               ("OPS", ["Telegram bot, SMS, LMS", "sync and an AI assistant", "built on Gemini."])],
        stack=["TypeScript", "Hono", "Drizzle", "PostgreSQL", "TanStack Start", "Docker", "Caddy"]),
}

DUO = [  # title, eyebrow, status, desc lines, stats, tags
    ("Kotib Legal", "LEGALTECH · AI", "In development",
     ["AI contract assistant for Uzbek companies: reads", "contracts, extracts obligations, tracks deadlines."],
     [("20", "PAYING COMPANIES"), ("3", "LANGUAGES"), ("276", "COMMITS")],
     ["Django", "React", "Gemini", "PostgreSQL"]),
    ("School Platform", "EDTECH · SAAS", "In production",
     ["Full ERP for a private school: payroll engine,", "substitute pay, cash reconciliation, SMS alerts."],
     [("344", "COMMITS"), ("257", "DB MIGRATIONS"), ("319", "TEST FILES")],
     ["TypeScript", "PostgreSQL", "Docker"]),
]

LAB = [  # title, category, status, desc lines, stats, tags
    ("ftagent", "ML · FINE-TUNING", "Research",
     ["Autonomous fine-tuning agent: builds the eval set,", "generates data, QLoRA-trains and scores — fully local."],
     [("31K", "LINES OF CODE"), ("40", "TEST FILES"), ("4", "EVAL TIERS")], ["Python", "MLX", "QLoRA", "Qwen3"]),
    ("Kotib Model", "ML · ON-DEVICE", "Research",
     ["Private contract-extraction model on Apple Silicon,", "benchmarked field by field against Gemini."],
     [("401", "OBLIGATIONS SCORED"), ("13", "REAL CONTRACTS"), ("9B", "PARAMS · 4-BIT")], ["Python", "MLX", "Qwen3.5"]),
    ("Pentest Agents", "SECURITY · RED TEAM", "Lab",
     ["Agent-driven pentesting toolkit with a local red-team", "range: an exploit and write-up for every technique."],
     [("13", "ATTACK MODULES"), ("13", "PLAYBOOKS"), ("11K", "LINES OF PYTHON")], ["Python", "Docker", "OWASP"]),
    ("UZEX Agent", "HACKATHON · DATA", "Hackathon",
     ["Ask in Russian or Uzbek, get exact answers from the", "exchange's deal registry — the LLM writes SQL, DuckDB counts."],
     [("0", "LLM ARITHMETIC"), ("2", "LANGUAGES"), ("5.8K", "LINES OF CODE")], ["Python", "DuckDB", "Gemini"]),
]
STACK = ["TypeScript", "React", "Node.js", "PostgreSQL", "Python", "MLX", "Docker", "AWS"]

# ================================================================== SEASON
# Picked from the month (override: SEASON=spring python3 tools/render.py). A monthly Action re-renders.
SEASON = os.environ.get("SEASON") or {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring",
                                      6: "summer", 7: "summer", 8: "summer"}.get(datetime.date.today().month, "autumn")
SEASONS = {
    "winter": dict(kind="snow",    dark=["#ffffff", "#e0f2fe"],            light=["#93c5fd", "#a5b4fc", "#bae6fd"]),
    "spring": dict(kind="petal",   dark=["#f9a8d4", "#fbcfe8", "#fda4af"], light=["#f472b6", "#f9a8d4", "#fb7185"]),
    "summer": dict(kind="firefly", dark=["#fde68a", "#a5f3fc"],            light=["#f59e0b", "#06b6d4"]),
    "autumn": dict(kind="leaf",    dark=["#fb923c", "#f59e0b", "#f87171"], light=["#ea580c", "#d97706", "#dc2626"]),
}

# ================================================================== THEMES
THEMES = {
    "dark": dict(mode="dark", bg="#09090b", surface="#111113", tile="#0c0c0e", border="#27272a", text="#fafafa", muted="#a1a1aa", dim="#71717a",
                 accent="#a5b4fc", g1="#67e8f9", g2="#a5b4fc", g3="#c4b5fd", glowA="#6366f1", glowA_o=.30,
                 glowB="#06b6d4", glowB_o=.12, dots="#ffffff", dots_o=.09, body="#d4d4d8", tint_o=.055, hl_o=.42, grain=.05, tagbg="#09090b", hi="#ffffff", hi_o=.14,
                 status={"In production": "#4ade80", "In development": "#fbbf24", "Research": "#60a5fa",
                         "Prototype": "#22d3ee", "Lab": "#c084fc", "Hackathon": "#f472b6", "award": "#a5b4fc"}),
    "light": dict(mode="light", bg="#ffffff", surface="#fafafa", tile="#ffffff", border="#e4e4e7", text="#09090b", muted="#52525b", dim="#a1a1aa",
                  accent="#4f46e5", g1="#0891b2", g2="#4f46e5", g3="#7c3aed", glowA="#6366f1", glowA_o=.13,
                  glowB="#06b6d4", glowB_o=.08, dots="#09090b", dots_o=.07, body="#3f3f46", tint_o=.03, hl_o=.30, grain=0, tagbg="#ffffff", hi="#ffffff", hi_o=1,
                  status={"In production": "#16a34a", "In development": "#d97706", "Research": "#2563eb",
                          "Prototype": "#0891b2", "Lab": "#9333ea", "Hackathon": "#db2777", "award": "#4f46e5"}),
}
W = 1200


# ================================================================== PRIMITIVES
def svg_open(h, t, glow=True):
    gA, gAo = t["glowA"], t["glowA_o"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{h}" viewBox="0 0 {W} {h}">
<defs>
<style>
@font-face{{font-family:'Geist';font-weight:100 900;src:url(data:font/woff2;base64,{GEIST}) format('woff2')}}
@font-face{{font-family:'GeistMono';font-weight:100 900;src:url(data:font/woff2;base64,{GMONO}) format('woff2')}}
.g{{font-family:'Geist',-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.mo{{font-family:'GeistMono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
</style>
<clipPath id="card"><rect width="{W}" height="{h}" rx="20"/></clipPath>
<radialGradient id="glowA" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({W-180} -40) scale(560 420)">
  <stop offset="0" stop-color="{gA}" stop-opacity="{gAo}"/><stop offset="1" stop-color="{gA}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(120 {h+60}) scale(520 360)">
  <stop offset="0" stop-color="{t['glowB']}" stop-opacity="{t['glowB_o']}"/><stop offset="1" stop-color="{t['glowB']}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.2" cy="1.2" r="1.2" fill="{t['dots']}" fill-opacity="{t['dots_o']}"/></pattern>
<radialGradient id="dotfade" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({W-150} 60) scale(470 330)">
  <stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="dotmask"><rect width="{W}" height="{h}" fill="url(#dotfade)"/></mask>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
<linearGradient id="headg" x1="0" x2="1"><stop offset="0" stop-color="{t['g1']}"/><stop offset=".55" stop-color="{t['g2']}"/><stop offset="1" stop-color="{t['g3']}"/></linearGradient>
<linearGradient id="hiline" x1="0" x2="1"><stop offset="0" stop-color="{t['hi']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['hi']}" stop-opacity="{t['hi_o']}"/><stop offset="1" stop-color="{t['hi']}" stop-opacity="0"/></linearGradient>
<marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{t['dim']}"/></marker>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{h}" fill="{t['bg']}"/>
""" + (f'<rect width="{W}" height="{h}" fill="url(#glowA)"/><rect width="{W}" height="{h}" fill="url(#glowB)"/>' if glow else "") \
      + (f'<rect width="{W}" height="{h}" filter="url(#grain)" opacity="{t["grain"]}"/>' if t["grain"] else "")


def svg_close(h, t):
    return f'</g><rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="20" fill="none" stroke="{t["border"]}"/></svg>'


def pill(x_right, y, label, t, key=None):
    sc = t["status"][key or label]; pw = len(label) * 7.0 + 36; px = x_right - pw
    return (f'<rect x="{px:.1f}" y="{y}" width="{pw:.1f}" height="26" rx="13" fill="{sc}" fill-opacity=".1" stroke="{sc}" stroke-opacity=".4"/>'
            f'<circle cx="{px+14:.1f}" cy="{y+13}" r="3" fill="{sc}"/>'
            f'<text x="{px+24:.1f}" y="{y+17.5}" class="g" font-size="12.5" font-weight="500" fill="{sc}">{escape(label)}</text>')


def tags_row(x, y, tags, t):
    out = []
    for tag in tags:
        tw = len(tag) * 7.4 + 22
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="28" rx="7" fill="{t["tagbg"]}" stroke="{t["border"]}"/>'
                   f'<text x="{x+tw/2:.1f}" y="{y+18.5}" class="mo" font-size="12" fill="{t["muted"]}" text-anchor="middle">{escape(tag)}</text>')
        x += tw + 8
    return "".join(out)


def metrics_row(x, y, items, t, size=28, grad_first=False):
    out = []
    for i, (num, lab) in enumerate(items):
        if i:
            out.append(f'<line x1="{x-28}" y1="{y-26}" x2="{x-28}" y2="{y+18}" stroke="{t["border"]}"/>')
        out.append(f'<text x="{x}" y="{y}" class="g" font-size="{size}" font-weight="600" fill="{'url(#headg)' if grad_first and not i else t["text"]}" letter-spacing="-.8">{num}</text>'
                   f'<text x="{x}" y="{y+23}" class="mo" font-size="11" fill="{t["dim"]}" letter-spacing="1.4">{lab}</text>')
        x += max(len(lab) * 8.4, len(num) * 17) + 56
    return "".join(out)


def label(x, y, text, t, anchor="start", color=None):
    return (f'<text x="{x}" y="{y}" class="mo" font-size="12" font-weight="500" fill="{color or t["dim"]}" '
            f'letter-spacing="2" text-anchor="{anchor}">{escape(text)}</text>')


def banner_box(x, y, w, h, t, rx=14):
    return (f'<rect x="{x+.5:.1f}" y="{y+.5:.1f}" width="{w-1:.1f}" height="{h-1}" rx="{rx}" fill="{t["tile"]}"/>'
            f'<rect x="{x+.5:.1f}" y="{y+.5:.1f}" width="{w-1:.1f}" height="{h-1}" rx="{rx}" fill="{t["accent"]}" '
            f'fill-opacity="{t["tint_o"]}" stroke="{t["accent"]}" stroke-opacity="{t["hl_o"]}"/>')


def stat_cells(x0, x1, y, h, cells, t, size, ny, ly, pad, lsize=10.5, ls=1.2):
    cw = (x1 - x0) / len(cells); out = []
    for i, (num, lab) in enumerate(cells):
        x = x0 + i * cw
        if i:
            out.append(f'<line x1="{x:.1f}" y1="{y+h*.2:.1f}" x2="{x:.1f}" y2="{y+h*.8:.1f}" stroke="{t["accent"]}" stroke-opacity="{t["hl_o"]*.6:.2f}"/>')
        fill = "url(#headg)" if i == 0 else t["text"]
        out.append(f'<text x="{x+pad:.1f}" y="{y+ny}" class="g" font-size="{size}" font-weight="600" fill="{fill}" letter-spacing="{-size/32:.2f}">{escape(num)}</text>'
                   f'<text x="{x+pad:.1f}" y="{y+ly}" class="mo" font-size="{lsize}" fill="{t["dim"]}" letter-spacing="{ls}">{escape(lab)}</text>')
    return "".join(out)


def particles(t, w, h, n, seed, near):
    """Seasonal particles (SMIL, negative begins so the first frame is already full)."""
    cfg = SEASONS[SEASON]; kind = cfg["kind"]; cols = cfg[t["mode"]]; rnd = random.Random(seed)
    out = ['<g aria-hidden="true">']
    for _ in range(n):
        x = rnd.uniform(0, w); c = rnd.choice(cols)
        size = rnd.uniform(2.4, 4.0) if near else rnd.uniform(.9, 1.9)
        op = rnd.uniform(.55, .9) if near else rnd.uniform(.25, .55)
        if t["mode"] == "light":
            op = min(1, op + .1)
        dur = rnd.uniform(9, 14) if near else rnd.uniform(15, 25)
        if kind == "firefly":
            dur *= 1.2
            pts = [(rnd.uniform(0, w), rnd.uniform(h * .15, h)) for _ in range(4)]
            vals = ";".join(f"{a:.0f} {b:.0f}" for a, b in pts + pts[:1])
            out.append(f'<g><animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur:.1f}s" begin="-{rnd.uniform(0, dur):.1f}s" repeatCount="indefinite"/>'
                       f'<circle r="{size*1.1:.1f}" fill="{c}"><animate attributeName="opacity" values=".05;{op:.2f};.15;{op:.2f};.05" dur="{rnd.uniform(3, 6):.1f}s" begin="-{rnd.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle></g>')
            continue
        sway = rnd.uniform(8, 26) * (1 if kind == "snow" else 2.2)
        drift = rnd.uniform(-20, 20) + (rnd.uniform(30, 90) if kind in ("petal", "leaf") else 0)
        vals = f"{x:.0f} -12;{x+sway:.0f} {h*.33:.0f};{x-sway*.6:.0f} {h*.66:.0f};{x+drift:.0f} {h+12:.0f}"
        mv = f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur:.1f}s" begin="-{rnd.uniform(0, dur):.1f}s" repeatCount="indefinite"/>'
        if kind == "snow":
            shape = (f'<circle r="{size*2.2:.1f}" fill="{c}" opacity="{op*.12:.2f}"/>' if near else '') + f'<circle r="{size:.1f}" fill="{c}" opacity="{op:.2f}"/>'
        else:
            spin = f'<animateTransform attributeName="transform" type="rotate" values="0;{rnd.choice([360, -360])}" dur="{rnd.uniform(4, 8):.1f}s" repeatCount="indefinite"/>'
            k = size * (1.3 if kind == "leaf" else 1.0)
            body = (f'<ellipse rx="{k*1.7:.1f}" ry="{k*.9:.1f}" fill="{c}" opacity="{op:.2f}"/>' if kind == "petal" else
                    f'<path d="M0 {-2*k:.1f}C{1.6*k:.1f} {-1.4*k:.1f} {2*k:.1f} {.6*k:.1f} 0 {2.4*k:.1f}C{-2*k:.1f} {.6*k:.1f} {-1.6*k:.1f} {-1.4*k:.1f} 0 {-2*k:.1f}Z" fill="{c}" opacity="{op:.2f}"/>')
            shape = f'<g>{spin}{body}</g>'
        out.append(f'<g>{mv}{shape}</g>')
    out.append("</g>")
    return "".join(out)


# ================================================================== HERO
def hero(t):
    h = 500
    s = [svg_open(h, t), f'<rect width="{W}" height="{h}" fill="url(#dots)" mask="url(#dotmask)"/>', particles(t, W, h, 70, 11, False)]
    s.append(f'<rect x="72.5" y="48.5" width="36" height="36" rx="9" fill="{t["surface"]}" stroke="{t["border"]}"/>'
             f'<text x="90.5" y="72.5" class="g" font-size="17" font-weight="600" fill="url(#headg)" text-anchor="middle">A</text>'
             f'<text x="122" y="72" class="g" font-size="17" font-weight="600" fill="{t["text"]}" letter-spacing="-.2">{NAME}</text>'
             f'<text x="{W-72}" y="71" class="mo" font-size="13" fill="{t["dim"]}" text-anchor="end">{PLACE}</text>')
    s.append(f'<text x="72" y="178" class="mo" font-size="13" font-weight="500" fill="{t["accent"]}" letter-spacing="2.2">{escape(EYEBROW)}</text>')
    s.append(f'<text x="70" y="252" class="g" font-size="62" font-weight="600" fill="{t["text"]}" letter-spacing="-2.4">{escape(HEAD1)}</text>')
    s.append(f'<text x="70" y="322" class="g" font-size="62" font-weight="600" fill="{t["text"]}" letter-spacing="-2.4">{escape(HEAD2a)}'
             f'<tspan fill="url(#headg)">{escape(HEAD2b)}</tspan></text>')
    s.append(f'<text x="72" y="374" class="g" font-size="19" fill="{t["muted"]}" letter-spacing="-.1">{escape(SUB)}</text>')
    s.append(metrics_row(72, 438, METRICS, t, grad_first=True))
    s.append(particles(t, W, h, 22, 12, True))
    s.append(svg_close(h, t))
    return "\n".join(s)


# ================================================================== CASE STUDY (full width)
def case(t, c):
    h = 640
    award = c["award"]
    acc = t["accent"]
    s = [svg_open(h, t)]
    # header
    s.append(label(64, 70, c["eyebrow"], t, color=acc))
    s.append(pill(W - 64, 52, c["badge"], t, key="award" if award else c["badge"]))
    s.append(f'<text x="62" y="132" class="g" font-size="46" font-weight="600" fill="{t["text"]}" letter-spacing="-1.7">{escape(c["title"])}</text>')
    s.append(f'<text x="64" y="170" class="g" font-size="18" fill="{t["body"]}" letter-spacing="-.1">{escape(c["sub"])}</text>')
    # results banner
    bx, by, bw, bh = 64, 206, W - 128, 136
    s.append(banner_box(bx, by, bw, bh, t, rx=16))
    x0 = bx
    if award:
        num, lab, lines = c["award_cell"]; aw = 430
        s.append(f'<text x="{bx+34}" y="{by+106}" class="g" font-size="104" font-weight="700" fill="url(#headg)" letter-spacing="-5">{num}</text>'
                 f'<text x="{bx+200}" y="{by+50}" class="mo" font-size="13" font-weight="600" fill="{acc}" letter-spacing="3">{lab}</text>')
        for j, line in enumerate(lines):
            s.append(f'<text x="{bx+200}" y="{by+80+j*24}" class="g" font-size="17" font-weight="500" fill="{t["text"]}" xml:space="preserve">{escape(line)}</text>')
        x0 = bx + aw
        s.append(f'<line x1="{x0}" y1="{by+27}" x2="{x0}" y2="{by+bh-27}" stroke="{acc}" stroke-opacity="{t["hl_o"]*.6:.2f}"/>')
    s.append(stat_cells(x0, bx + bw, by, bh, c["results"], t, 38, 76, 102, 28, 11))
    # how it works: numbered pipeline
    s.append(label(64, 392, "HOW IT WORKS", t))
    n = len(c["steps"]); gap = 28; sw = (W - 128 - gap * (n - 1)) / n
    for i, (name, lines) in enumerate(c["steps"]):
        x = 64 + i * (sw + gap); y = 432
        s.append(f'<text x="{x:.1f}" y="{y}" class="mo" font-size="13" letter-spacing="2">'
                 f'<tspan fill="{acc}" font-weight="600">{i+1:02d}</tspan><tspan dx="10" fill="{t["text"]}" font-weight="600">{escape(name)}</tspan></text>')
        ly = y + 20
        if i < n - 1:
            s.append(f'<line x1="{x:.1f}" y1="{ly}" x2="{x+sw+gap-8:.1f}" y2="{ly}" stroke="{t["border"]}" stroke-width="1.5" marker-end="url(#arr)"/>')
        else:
            s.append(f'<line x1="{x:.1f}" y1="{ly}" x2="{x+sw:.1f}" y2="{ly}" stroke="{t["border"]}" stroke-width="1.5"/>')
        s.append(f'<circle cx="{x+3:.1f}" cy="{ly}" r="3.5" fill="{acc}"/>')
        for j, line in enumerate(lines):
            s.append(f'<text x="{x:.1f}" y="{ly+34+j*23}" class="g" font-size="15.5" fill="{t["body"]}">{escape(line)}</text>')
    # stack footer
    fy = h - 44
    s.append(f'<line x1="64" y1="{fy-36}" x2="{W-64}" y2="{fy-36}" stroke="{t["border"]}"/>')
    sep = f'<tspan fill="{t["dim"]}" font-weight="400">   ·   </tspan>'
    s.append(label(64, fy, "BUILT WITH", t)
             + f'<text x="190" y="{fy}" class="g" font-size="15" font-weight="500" fill="{t["text"]}" xml:space="preserve">'
             + sep.join(f'<tspan>{escape(i)}</tspan>' for i in c["stack"]) + '</text>')
    s.append(svg_close(h, t))
    return "\n".join(s)


# ================================================================== CARD GRID (duo + lab)
def card_grid(t, heading, items, right=None, numbered=False, stack=None):
    cw, ch, gap, top = (W - 144 - 24) / 2, 330, 24, 112
    rows = (len(items) + 1) // 2
    h = top + rows * ch + (rows - 1) * gap + (104 if stack else 56)
    s = [svg_open(h, t)]
    s.append(label(72, 66, heading, t) + f'<line x1="72" y1="88" x2="{W-72}" y2="88" stroke="{t["border"]}"/>')
    if right:
        s.append(f'<text x="{W-72}" y="66" class="mo" font-size="12" fill="{t["dim"]}" text-anchor="end" letter-spacing="1">{right}</text>')
    for i, (title, cat, status, desc, stats, tags) in enumerate(items):
        x = 72 + (i % 2) * (cw + gap); y = top + (i // 2) * (ch + gap)
        s.append(f'<rect x="{x+.5:.1f}" y="{y+.5}" width="{cw-1:.1f}" height="{ch-1}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}"/>'
                 f'<rect x="{x+24:.1f}" y="{y}" width="{cw-48:.1f}" height="1" fill="url(#hiline)"/>')
        num = f'<tspan fill="{t["accent"]}">{i+1:02d}</tspan><tspan fill="{t["dim"]}" dx="12">' if numbered else f'<tspan fill="{t["dim"]}">'
        s.append(f'<text x="{x+30:.1f}" y="{y+44}" class="mo" font-size="12" letter-spacing="1.4">{num}{escape(cat)}</tspan></text>')
        s.append(pill(x + cw - 30, y + 25, status, t))
        s.append(f'<text x="{x+30:.1f}" y="{y+96}" class="g" font-size="27" font-weight="600" fill="{t["text"]}" letter-spacing="-.7">{escape(title)}</text>')
        for j, line in enumerate(desc):
            s.append(f'<text x="{x+30:.1f}" y="{y+128+j*23}" class="g" font-size="15.5" fill="{t["body"]}">{escape(line)}</text>')
        s.append(banner_box(x + 30, y + 176, cw - 60, 78, t, rx=12)
                 + stat_cells(x + 30, x + cw - 30, y + 176, 78, stats, t, 24, 38, 60, 20, 10, .8))
        s.append(tags_row(x + 30, y + ch - 54, tags, t))
    if stack:
        fy = h - 46
        sep = f'<tspan fill="{t["dim"]}" font-weight="400">   ·   </tspan>'
        s.append(label(72, fy, "STACK", t)
                 + f'<text x="172" y="{fy}" class="g" font-size="15.5" font-weight="500" fill="{t["text"]}" xml:space="preserve">'
                 + sep.join(f'<tspan>{escape(i)}</tspan>' for i in stack) + '</text>')
    s.append(svg_close(h, t))
    return "\n".join(s)


if __name__ == "__main__":
    out = ROOT / "assets"; out.mkdir(exist_ok=True)
    for old in out.glob("*.svg"):
        old.unlink()
    for name, t in THEMES.items():
        files = {"hero": hero(t), "case-desk": case(t, CASES["desk"]), "case-erp": case(t, CASES["erp"]),
                 "duo": card_grid(t, "MORE PRODUCTS", DUO),
                 "lab": card_grid(t, "AI  ·  SECURITY  ·  RESEARCH", LAB, f"{len(LAB):02d} PROJECTS", True, STACK)}
        for k, v in files.items():
            (out / f"{k}-{name}.svg").write_text(v); print("wrote", f"assets/{k}-{name}.svg")
