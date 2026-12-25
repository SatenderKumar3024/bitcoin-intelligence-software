"""Draw a sample six-page BIS-06 report from the walkthrough's made-up data.

Rows without data stay UNAVAILABLE, as BIS-06 requires.
"""

from datetime import timedelta
from zoneinfo import ZoneInfo

from bis_walkthrough import models, scenarios
from bis_walkthrough.organization import VIEW
from bis_walkthrough.session import run_session
from build_visuals import S, Svg

NAVY, DEEP, GOLD, LGOLD, WHITE, TEXT = "#0B1F35", "#101A2C", "#C9A44C", "#E8D08A", "#FFFFFF", "#14243A"
GREEN, RED, BLUE, AMBER, GRAY = "#087F5B", "#C62828", "#245A81", "#8A5510", "#556276"
LG, LR, LB, LA, ROW = "#E8F5EE", "#FCEBEC", "#EEF3F8", "#FFF4D8", "#F2F5F8"
TONE = {"BULLISH": (GREEN, LG), "BEARISH": (RED, LR), "SIDEWAYS": (BLUE, LB), "UNAVAILABLE": (GRAY, "#E9ECF1")}
W, H = 794, 1123

for RUN, _, _ in run_session("default"):
    pass
BARS = scenarios.bars()
for i, b in enumerate(BARS):  # hourly bars; the last one closes at the cutoff
    b["open_time"] = scenarios.CUTOFF - timedelta(hours=len(BARS) - i)
PRICE = RUN.snapshot.accepted["spot_price"].value
ATR = RUN.features["atr"]
SETUP = RUN.ceo["setup"]
WORD = {1: "BULLISH", 0: "SIDEWAYS", -1: "BEARISH", None: "UNAVAILABLE"}


def clock(t):
    ny, india = t.astimezone(ZoneInfo("America/New_York")), t.astimezone(ZoneInfo("Asia/Kolkata"))
    return f"{ny:%d %b %Y, %H:%M} {ny.tzname()}", f"{india:%d %b %Y, %H:%M} IST"


def swings(bars, k=2):
    """Confirmed pivots: two completed candles on each side."""
    highs, lows = [], []
    for i in range(k, len(bars) - k):
        near = bars[i - k:i] + bars[i + 1:i + k + 1]
        if all(bars[i]["high"] > n["high"] for n in near):
            highs.append((i, bars[i]["high"]))
        if all(bars[i]["low"] < n["low"] for n in near):
            lows.append((i, bars[i]["low"]))
    return highs, lows


HIGHS, LOWS = swings(BARS)
today = scenarios.CUTOFF.date()
PREV = [b for b in BARS if b["open_time"].date() == today - timedelta(days=1)]
CUR = [b for b in BARS if b["open_time"].date() == today]
ZONE = (SETUP["entry"] - .25 * ATR, SETUP["entry"] + .25 * ATR)  # placeholder width
TP2 = SETUP["entry"] + 5 * ATR                                     # placeholder multiple


def levels():
    base = [("PDH", max(b["high"] for b in PREV), "Previous day high", "Resistance"), ("PDL", min(b["low"] for b in PREV), "Previous day low", "Support"),
            ("PDC", PREV[-1]["close"], "Previous day close", "Reference"), ("CDH", max(b["high"] for b in CUR), "Current day high", "Resistance"),
            ("CDL", min(b["low"] for b in CUR), "Current day low", "Support"), ("H1SH", HIGHS[-1][1], "Last H1 swing high", "Resistance"),
            ("H1SL", LOWS[-1][1], "Last H1 swing low", "Support"), ("VWAP", models.vwap(BARS[-24:]), "24-hour candle VWAP", "Reference")]
    out = []
    for code, price, name, kind in base:
        gap = price - PRICE
        tests = (code[:2] in ("PD", "H1"), abs(gap) <= 3 * ATR, any(c != code and abs(p - price) <= .25 * ATR for c, p, _, _ in base),
                 abs(gap) <= 1.5 * ATR, abs(price - SETUP["invalidation"]) <= .5 * ATR or abs(price - SETUP["target"]) <= .5 * ATR)
        role = kind if kind == "Reference" else "Resistance" if gap > 0 else "Support"
        out.append((code, price, gap, name, role, sum(tests)))
    return sorted(out, key=lambda r: -r[1])


LEVELS = levels()


class Page(Svg):
    FOOT = 0  # A4 pages have their own footer

    def __init__(self, n, title, dark=False):
        super().__init__(f"page-{n}", W, H, f"Sample report page {n}: {title}", "Sample layout with made-up data. Not a market report.")
        self.n, self.on = n, WHITE if dark else TEXT
        self.soft = "#C5D0E0" if dark else GRAY
        self.rect(0, 0, W, H, NAVY if dark else WHITE, "none", 0)
        if n > 1:
            self.rect(0, 0, W, 78, DEEP if dark else NAVY, "none", 0)
            self.rect(0, 78, W, 3, GOLD, "none", 0)
            self.text(44, 36, title, 21, WHITE, 700)
            self.text(44, 60, "BTC/USD · Bitcoin Intelligence Software", 12, LGOLD)
        self.rect(W - 262, 22 if n > 1 else 44, 218, 26, LA, GOLD, 13)
        self.text(W - 153, 40 if n > 1 else 62, "SAMPLE · MADE-UP DATA", 12, "#6B430B", 750, "middle")
        self.rect(44, H - 52, W - 88, 1, GOLD, "none", 0)
        self.text(44, H - 32, "Bitcoin Intelligence Software — BIS · Prepared by Satender Kumar", 10, self.soft)
        self.text(W - 44, H - 32, f"{RUN.session_id} · Page {n} of 6", 10, self.soft, 600, "end")
        self.text(44, H - 17, "© 2026 Satender Kumar. All rights reserved. Conditional research; final trading authority remains with the System Owner.", 10, self.soft)

    def section(self, y, title, note=""):
        self.rect(44, y, 4, 17, GOLD, "none", 0)
        self.text(56, y + 14, title, 14, self.on, 700)
        self.text(W - 44, y + 14, note, 10.5, self.soft, 400, "end")

    def tag(self, x, y, word, w=92):
        ink, fill = TONE[word]
        self.rect(x, y, w, 19, fill, ink, 9, .8)
        self.text(x + w / 2, y + 13.5, word, 10, ink, 700, "middle")

    def stars(self, x, y, n):
        self.text(x, y, "★" * n + "☆" * (5 - n), 13, "#9A7418")

    def row(self, y, h, i, x=44, w=W - 88):
        if i % 2 == 0:
            self.rect(x, y, w, h, ROW, "none", 0)

    def thead(self, y, cols, x=44, w=W - 88):
        self.rect(x, y, w, 21, NAVY, "none", 0)
        for cx, label in cols:
            self.text(cx, y + 14.5, label, 10, WHITE, 700)

    def done(self):
        self.save("sample-report")


def candles(v, bars, x, y, w, h, lo, hi, offset=0):
    """Real scale: price maps linearly to height, time to width."""
    def py(p):
        return y + h - (p - lo) / (hi - lo) * h
    step = w / len(bars)
    for i, b in enumerate(bars):
        cx, up = x + (i + .5) * step, b["close"] >= b["open"]
        color = GREEN if up else RED
        v.parts.append(f'<path d="M{cx:.1f} {py(b["high"]):.1f}V{py(b["low"]):.1f}" stroke="{color}" stroke-width="1"/>')
        top, bottom = py(max(b["open"], b["close"])), py(min(b["open"], b["close"]))
        v.parts.append(f'<rect x="{cx - step * .33:.1f}" y="{top:.1f}" width="{step * .66:.1f}" height="{max(bottom - top, 1):.1f}" fill="{color}"/>')
    return py, step


def grid(v, x, y, w, h, lo, hi, gap):
    p = int(lo // gap + 1) * gap
    while p < hi:
        yy = y + h - (p - lo) / (hi - lo) * h
        v.parts.append(f'<path d="M{x} {yy:.1f}H{x + w}" stroke="#DDE3EB" stroke-width="1"/>')
        v.text(x - 6, yy + 3.5, f"{p:,.0f}", 9.5, GRAY, 400, "end")
        p += gap


def page1():
    v = Page(1, "Title page", True)
    v.rect(26, 26, W - 52, H - 96, "none", GOLD, 0, 1)
    v.parts.append(f'<circle cx="{W / 2}" cy="180" r="56" fill="#E8851A"/><g transform="translate({W / 2} 180) rotate(12)" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">'
                   '<path d="M-14 -25V25M-22 -25H5a12 12 0 0 1 0 24H-14M-22 25H8a13 13 0 0 0 0 -26M-5 -35V-25M7 -35V-25M-5 25V35M7 25V35"/></g>')
    v.text(W / 2, 300, "BTC/USD", 46, WHITE, 750, "middle")
    v.text(W / 2, 330, "BITCOIN INTELLIGENCE SOFTWARE", 14, LGOLD, 600, "middle")
    v.text(W / 2, 384, "Bitcoin Institutional Research", 27, WHITE, 650, "middle")
    v.text(W / 2, 418, "& Trading Intelligence", 27, WHITE, 650, "middle")
    v.text(W / 2, 462, "Prepared by", 12, "#C5D0E0", 400, "middle")
    v.text(W / 2, 486, "Satender Kumar", 20, LGOLD, 700, "middle")
    v.text(W / 2, 507, "System Owner & CEO", 13, WHITE, 400, "middle")
    day = BARS[-24:]
    change = models.percent_change(day[-1]["close"], day[0]["open"])
    v.rect(74, 540, 270, 118, DEEP, GOLD, 8)
    v.text(209, 566, "Reference price", 12, "#C5D0E0", 400, "middle")
    v.text(209, 606, f"${PRICE:,.0f}", 34, WHITE, 750, "middle")
    v.text(209, 640, f"{change:+.2f}% in 24 hours", 14, "#6FD3A8" if change >= 0 else "#FF9A9A", 700, "middle")
    hi, lo = max(b["high"] for b in day), min(b["low"] for b in day)
    for i, (a, b) in enumerate((("24h high", f"${hi:,.0f}"), ("24h low", f"${lo:,.0f}"), ("24h range", f"${hi - lo:,.0f}"), ("Market cap", "UNAVAILABLE"))):
        x, y = 364 + (i % 2) * 180, 540 + (i // 2) * 62
        v.rect(x, y, 172, 56, DEEP, "#40536F", 6, 1)
        v.text(x + 12, y + 21, a, 11, "#C5D0E0")
        v.text(x + 12, y + 43, b, 16, WHITE, 700)
    cut, gen = clock(scenarios.CUTOFF), clock(scenarios.CUTOFF + timedelta(minutes=6))
    for i, (a, t) in enumerate((("Data cutoff", cut), ("Report generated", gen))):
        x = 74 + i * 327
        v.rect(x, 684, 319, 66, DEEP, "#40536F", 6, 1)
        v.text(x + 14, 705, a, 11, LGOLD, 600)
        v.text(x + 14, 724, t[0], 13, WHITE, 600)
        v.text(x + 14, 741, t[1], 12, "#C5D0E0")
    v.text(74, 786, "Research coverage", 14, LGOLD, 700)
    s = RUN.snapshot
    facts = (f"{len(s.accepted)} qualified metrics", f"{len(RUN.manual)} manual observations", f"{len(RUN.external)} outside observations", "9 specialist reports", "3 manager reviews", "Roles simulated by simple rules")
    for i, f in enumerate(facts):
        v.text(74 + (i % 3) * 218, 812 + (i // 3) * 24, "• " + f, 12.5, WHITE)
    v.text(74, 884, "Inside this report", 14, LGOLD, 700)
    for i, p in enumerate(S["report_pages"][1:]):
        v.text(74, 911 + i * 24, f"{p['id']:02}", 13, LGOLD, 700)
        v.text(108, 911 + i * 24, p["name"], 13, WHITE)
    v.done()


NOTE = {1: ("Dollar index -0.60% in five days", "Friday's close, not live"), 2: ("Stablecoin supply +0.80% in 7 days", "Supply is not confirmed demand"),
        3: ("Event score 0.0: no clear effect", "One manual score only"), 4: ("4,000 BTC net left exchanges", "Wallet labels may be incomplete"),
        5: ("Basis +0.05%, open interest +4.0%", "One venue only"), 6: ("Order-book imbalance +0.300", "Orders can be cancelled"),
        7: ("Return Z-score {return_z:+.2f}", "No validated model"), 8: ("Price {trend_pct:+.2f}% against 48h average", "Hourly data only"),
        9: ("Price {vwap_gap_pct:+.2f}% against 24h VWAP", "Built from candles, not trades")}


def page2():
    v = Page(2, "Analyst Review & Departmental Intelligence", True)
    colors = ("#6FA8DC", "#5FC0B0", "#B49AE8")
    for i, a in enumerate(x for d in S["departments"] for x in d["analysts"]):
        r = RUN.reports[i]
        x, y = 44 + (i % 3) * 238, 98 + (i // 3) * 148
        v.rect(x, y, 230, 138, DEEP, "#40536F", 7, 1)
        v.rect(x, y, 4, 138, colors[i // 3], "none", 2)
        v.text(x + 14, y + 22, a["code"], 13, LGOLD, 750)
        v.tag(x + 128, y + 9, WORD[r["view"]])
        v.lines(x + 14, y + 47, a["name"].replace(" Analyst", ""), 32, 13, WHITE, 16, 700)
        fact, limit = NOTE[a["id"]]
        v.lines(x + 14, y + 84, fact.format(**RUN.features), 38, 11.5, "#DDE5F0", 15)
        v.text(x + 14, y + 110, "Limit: " + limit, 10.5, "#AFBDD0")
        v.text(x + 14, y + 127, f"Evidence: S-R00{a['id']}", 9.5, "#8FA0B8")
    v.section(556, "Directional matrix", "One mark for each analyst")
    names = ["BULLISH", "BEARISH", "SIDEWAYS", "UNAVAILABLE"]
    v.thead(582, [(56, "SPECIALIST")] + [(340 + j * 98, n) for j, n in enumerate(names)])
    for i, r in enumerate(RUN.reports):
        y = 603 + i * 20
        v.rect(44, y, W - 88, 20, DEEP if i % 2 else "#152A45", "none", 0)
        v.text(56, y + 14, f"{r['code']}  {r['name'].replace(' Analyst', '')}", 11, WHITE)
        j = names.index(WORD[r["view"]])
        v.parts.append(f'<circle cx="{366 + j * 98}" cy="{y + 10}" r="5" fill="{("#6FD3A8", "#FF9A9A", "#8FBDE8", "#AFBDD0")[j]}"/>')
    n = [sum(WORD[r["view"]] == w for r in RUN.reports) for w in names]
    x = 44
    for count, c in zip(n, (GREEN, RED, BLUE, GRAY)):
        if count:
            w = (W - 88) * count / 9
            v.rect(x, 796, w, 22, c, "none", 0)
            x += w
    v.text(56, 811, f"{n[0]} of 9 bullish", 12, WHITE, 700)
    v.text(W - 44, 836, "Analyst support is agreement, not a win probability.", 11, LGOLD, 600, "end")
    v.section(852, "Three department managers")
    for i, (m, d) in enumerate(zip(RUN.managers, S["departments"])):
        x = 44 + i * 238
        v.rect(x, 878, 230, 92, DEEP, GOLD, 7, 1)
        v.text(x + 14, 900, d["manager_code"], 14, LGOLD, 750)
        v.tag(x + 128, 887, WORD[m["view"]])
        v.lines(x + 14, 924, d["name"], 32, 12.5, WHITE, 16, 650)
        v.text(x + 14, 958, "Two or more agree, none opposes", 10.5, "#AFBDD0")
    v.rect(44, 984, 349, 70, "#123A33", GREEN, 6, 1)
    v.text(58, 1005, "Key agreement", 12, "#8BE0BD", 700)
    v.lines(58, 1024, "All three departments lean the same way over the next day.", 52, 11.5, WHITE, 15)
    v.rect(401, 984, 349, 70, "#40301A", GOLD, 6, 1)
    v.text(415, 1005, "Key limitation", 12, LGOLD, 700)
    v.lines(415, 1024, "A03 sees no event support, and analysts 8 and 9 use the same candles.", 52, 11.5, WHITE, 15)
    v.done()


def page3():
    v = Page(3, "Market Bias & Priority Price Levels")
    for i, (a, b) in enumerate((("Reference price", f"${PRICE:,.0f}"), ("Strategic bias", "BULLISH"), ("Horizon", "24 hours"), ("Readiness", "AWAITING"))):
        x = 44 + i * 178
        v.rect(x, 96, 172, 52, LA if i in (0, 3) else LG if i == 1 else LB, GOLD if i == 0 else "#CDD6E1", 6, 1.2)
        v.text(x + 12, 115, a, 10.5, GRAY)
        v.text(x + 12, 137, b, 16, GREEN if i == 1 else AMBER if i == 3 else TEXT, 750)
    v.section(164, "Direction by timeframe", "Only hourly candles exist in this sample")
    v.thead(188, [(56, "TIMEFRAME"), (190, "DIRECTION"), (330, "STRUCTURE"), (560, "KEY LEVEL")])
    h4 = [BARS[i:i + 4] for i in range(0, 60, 4)]
    h4c = [g[-1]["close"] for g in h4]
    known = {"H4": (h4c[-1], sum(h4c[-10:]) / 10), "H1": (BARS[-1]["close"], sum(b["close"] for b in BARS[-24:]) / 24)}
    for i, tf in enumerate("MN W1 D1 H4 H1 M30 M15 M10 M5 M3 M1".split()):
        y = 209 + i * 20
        v.row(y, 20, i)
        v.text(56, y + 14, tf, 11.5, TEXT, 700)
        if tf in known:
            now, avg = known[tf]
            v.tag(190, y + .5, "BULLISH" if now > avg * 1.001 else "BEARISH" if now < avg * .999 else "SIDEWAYS")
            v.text(330, y + 14, f"Close {'above' if now > avg else 'below'} its {'10' if tf == 'H4' else '24'}-bar average", 11)
            v.text(560, y + 14, f"{avg:,.0f}", 11, TEXT, 600)
        else:
            v.tag(190, y + .5, "UNAVAILABLE")
            v.text(330, y + 14, "—", 11, GRAY)
    v.section(444, "Ten-domain direction", "Equal weights. Description only, not a probability")
    v.thead(468, [(56, "ID"), (92, "DOMAIN"), (330, "DIRECTION"), (452, "SCORE"), (510, "FROM")])
    src = [2, 0, 1, 3, 4, None, 7, None, 8, 6]
    views = [RUN.reports[s]["view"] if s is not None else None for s in src]
    for i, (name, s, view) in enumerate(zip(S["domains"], src, views)):
        y = 489 + i * 20
        v.row(y, 20, i)
        v.text(56, y + 14, f"D{i + 1:02}", 11, GRAY, 700)
        v.text(92, y + 14, name, 11)
        v.tag(330, y + .5, WORD[view])
        v.text(462, y + 14, "—" if view is None else f"{view:+d}" if view else "0", 11.5, TEXT, 700)
        v.text(510, y + 14, "No qualified data" if s is None else f"{RUN.reports[s]['code']}: {', '.join(RUN.reports[s]['evidence'])}".replace("_", " "), 10.5, GRAY)
    score = models.alignment_score(views)
    assessed = sum(x is not None for x in views)
    v.rect(44, 698, W - 88, 46, LB, "#CDD6E1", 6, 1)
    v.text(58, 726, f"Alignment score {score:+.1f}", 16, BLUE, 750)
    v.text(W - 58, 719, f"{assessed} domains assessed, {10 - assessed} unavailable", 11, TEXT, 600, "end")
    v.text(W - 58, 735, "+87.5 does not mean an 87.5% chance of rising", 11, RED, 600, "end")
    v.section(760, "Priority price levels", "Day boundary: 00:00 UTC. Weekly and monthly levels: UNAVAILABLE")
    v.thead(784, [(56, "CODE"), (116, "LEVEL"), (300, "PRICE"), (390, "GAP"), (470, "GAP %"), (540, "ATR"), (610, "PRIORITY")])
    for i, (code, price, gap, name, kind, n) in enumerate(LEVELS):
        y = 805 + i * 23
        v.row(y, 23, i)
        v.text(56, y + 16, code, 11.5, TEXT, 700)
        v.text(116, y + 16, name, 11)
        v.text(300, y + 16, f"{price:,.0f}", 11.5, TEXT, 700)
        color = GREEN if gap > 0 else RED
        v.text(390, y + 16, f"{gap:+,.0f}", 11, color, 600)
        v.text(470, y + 16, f"{gap / PRICE * 100:+.2f}%", 11, color)
        v.text(540, y + 16, f"{abs(gap) / ATR:.1f}", 11)
        v.stars(610, y + 17, n)
    v.lines(44, 1010, "Stars count how many of five documented tests a level passes: structure, horizon, confluence, distance and use in the plan. They show reading priority, not the chance of price reaching the level. A gap above zero only means the level is above the price.", 118, 10.5, GRAY, 15)
    v.done()


def page4():
    v = Page(4, "Liquidity Map & Swing Structure")
    lo, hi = SETUP["invalidation"] - .6 * ATR, TP2 + .6 * ATR

    def y_of(p):
        return 388 - (p - lo) / (hi - lo) * 254
    v.rect(44, 98, 349, 316, WHITE, GREEN, 8)
    v.rect(44, 98, 349, 30, GREEN, "none", 8)
    v.text(58, 118, "BUY-SIDE MAP", 13, WHITE, 750)
    v.text(379, 118, "PRIMARY PLAN · CONDITIONAL", 10.5, WHITE, 600, "end")
    v.rect(110, y_of(TP2), 170, y_of(SETUP["target"]) - y_of(TP2), LG, "none", 0)
    v.rect(110, y_of(ZONE[1]), 170, y_of(ZONE[0]) - y_of(ZONE[1]), "#CFE9FB", BLUE, 0, .8)
    v.rect(110, y_of(ZONE[0]), 170, y_of(SETUP["invalidation"]) - y_of(ZONE[0]), LR, "none", 0)
    for p, label, c in ((TP2, "Target 2", GREEN), (SETUP["target"], "Target 1", GREEN), (SETUP["entry"], "Entry", BLUE), (SETUP["invalidation"], "Stop reference", RED)):
        y = y_of(p)
        v.parts.append(f'<path d="M110 {y:.1f}H280" stroke="{c}" stroke-width="1.6"/>')
        v.text(104, y + 4, f"{p:,.0f}", 11, c, 700, "end")
        v.text(287, y + 4, label, 11, c, 650)
    path = f"M130 {y_of(SETUP['entry'] + .8 * ATR):.0f}L165 {y_of(SETUP['entry']):.0f}L215 {y_of(SETUP['target']):.0f}L235 {y_of(SETUP['target'] - .8 * ATR):.0f}L268 {y_of(TP2):.0f}"
    v.arrow(path, True, GREEN)
    v.text(218, 404, "Conditional path. Not a forecast or real candles.", 10, GRAY, 400, "middle")
    v.rect(401, 98, 349, 316, WHITE, RED, 8)
    v.rect(401, 98, 349, 30, RED, "none", 8)
    v.text(415, 118, "SELL-SIDE MAP", 13, WHITE, 750)
    v.text(736, 118, "NOT QUALIFIED", 10.5, WHITE, 600, "end")
    v.text(575, 216, "NOT QUALIFIED", 20, RED, 750, "middle")
    v.lines(575, 246, "No department is bearish, so there is no qualified SELL plan. No prices are invented to fill this panel.", 42, 12, TEXT, 18, 400, "middle")
    v.text(575, 330, "Look again if", 12, GRAY, 600, "middle")
    v.lines(575, 350, f"an hourly candle closes below {SETUP['invalidation']:,.0f} and at least two departments turn bearish.", 42, 12, TEXT, 18, 400, "middle")
    v.section(430, "Swing structure, H1", "Sample candles, New York time. A pivot needs two closed candles on each side")
    x, y, w, h = 94, 460, 590, 210
    lo = min(b["low"] for b in BARS) - 200
    hi = max(b["high"] for b in BARS) + 200
    grid(v, x, y, w, h, lo, hi, 1000)
    py, step = candles(v, BARS, x, y, w, h, lo, hi)
    for i, p in HIGHS:
        v.text(x + (i + .5) * step, py(p) - 5, "▾", 11, BLUE, 700, "middle")
    for i, p in LOWS:
        v.text(x + (i + .5) * step, py(p) + 13, "▴", 11, AMBER, 700, "middle")
    last = -99
    for code, p, *_ in sorted((r for r in LEVELS if r[0] in ("PDH", "PDL", "CDH")), key=lambda r: -r[1]):
        yy = max(py(p) + 4, last + 13)
        last = yy
        v.parts.append(f'<path d="M{x} {py(p):.1f}H{x + w}" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="5 4"/>')
        v.text(x + w + 6, yy, code, 10.5, "#7A5B12", 700)
    for i in range(0, 60, 12):
        v.text(x + (i + .5) * step, y + h + 15, f"{BARS[i]['open_time'].astimezone(ZoneInfo('America/New_York')):%d %b %H:%M}", 9.5, GRAY, 400, "middle")
    v.section(700, "Level register", "Highest price first")
    v.thead(724, [(56, "CODE"), (116, "PRICE"), (196, "GAP"), (280, "ROLE"), (380, "ORIGIN"), (530, "STATE"), (640, "PRIORITY")])
    rows = LEVELS + [("PRICE", PRICE, 0, "Reference price", "Now", None)]
    for i, (code, price, gap, name, kind, n) in enumerate(sorted(rows, key=lambda r: -r[1])):
        yy = 745 + i * 21
        if n is None:
            v.rect(44, yy, W - 88, 21, LA, GOLD, 0, 1)
        else:
            v.row(yy, 21, i)
        v.text(56, yy + 15, code, 11, TEXT, 700)
        v.text(116, yy + 15, f"{price:,.0f}", 11, TEXT, 700)
        v.text(196, yy + 15, f"{gap:+,.0f}" if gap else "—", 11, GREEN if gap > 0 else RED if gap < 0 else GRAY)
        v.text(280, yy + 15, kind, 11)
        v.text(380, yy + 15, name, 11)
        v.text(530, yy + 15, "—" if n is None else "DEVELOPING" if code[0] == "C" else "UNVERIFIED", 10.5, GRAY, 600)
        if n is not None:
            v.stars(640, yy + 15, n)
    for xx, c, fill, title, items in ((44, GREEN, LG, "Evidence for higher prices", ("Bids larger than asks: +0.300", "Open interest up 4% with positive basis", "Coins leaving exchanges")),
                                     (401, RED, LR, "Evidence for lower prices", ("No event support from A03", "Price already above its VWAP", "Nothing stronger was found"))):
        v.rect(xx, 952, 349, 98, fill, c, 7, 1.2)
        v.text(xx + 14, 974, title, 13, c, 700)
        for j, t in enumerate(items):
            v.text(xx + 14, 996 + j * 18, "• " + t, 11.5)
    v.done()


def page5():
    v = Page(5, "CEO Trading Decision & Trade Cards")
    v.rect(44, 98, W - 88, 92, LG, GREEN, 8, 2)
    v.text(64, 128, "Final executive recommendation", 12, GREEN, 600)
    v.text(64, 168, RUN.decision, 34, GREEN, 750)
    v.text(150, 166, "CONDITIONAL", 16, GREEN, 700)
    v.lines(420, 126, "Research, not an order. The entry is not confirmed yet, and no model has validated its probability, so gate G06 is LIMITED.", 50, 12.5, TEXT, 18)
    e, st, t1 = SETUP["entry"], SETUP["invalidation"], SETUP["target"]
    for x, name, c, fill in ((44, "BUY", GREEN, LG), (401, "SELL", RED, LR)):
        v.rect(x, 208, 349, 440, WHITE, c, 9, 1.8)
        v.rect(x, 208, 349, 38, c, "none", 9)
        v.text(x + 16, 234, name, 20, WHITE, 750)
        v.text(x + 333, 232, "PRIMARY PLAN · CONDITIONAL" if name == "BUY" else "NOT QUALIFIED", 11, WHITE, 650, "end")
    v.text(60, 274, "Preferred entry", 11.5, GRAY)
    v.text(60, 306, f"{e:,.0f}", 30, TEXT, 750)
    v.text(377, 274, "Entry zone", 11.5, GRAY, 400, "end")
    v.text(377, 296, f"{ZONE[0]:,.0f} to {ZONE[1]:,.0f}", 15, TEXT, 700, "end")
    v.text(377, 314, f"Width {ZONE[1] - ZONE[0]:,.0f}", 11, GRAY, 400, "end")
    for i, (a, p, c, fill) in enumerate((("STOP", st, RED, LR), ("TP1", t1, GREEN, LG), ("TP2", TP2, GREEN, LG))):
        x = 60 + i * 108
        v.rect(x, 330, 100, 56, fill, c, 6, 1.2)
        v.text(x + 50, 350, a, 11, c, 700, "middle")
        v.text(x + 50, 374, f"{p:,.0f}", 16, c, 750, "middle")
    v.text(60, 414, "Confirmation", 11.5, GRAY)
    v.text(60, 431, "The next hourly close inside or above the zone", 12, TEXT, 600)
    v.text(60, 457, "Invalidation", 11.5, GRAY)
    v.text(60, 474, f"An hourly close below {st:,.0f}", 12, TEXT, 600)
    v.text(60, 500, "Expiry", 11.5, GRAY)
    v.text(60, 517, "24 hours after the data cutoff", 12, TEXT, 600)
    n = sum(r["view"] == 1 for r in RUN.reports)
    r, circ = 34, 213.6
    for x, k, c in ((104, n, GREEN), (461, 0, RED)):
        v.parts.append(f'<circle cx="{x}" cy="588" r="{r}" fill="none" stroke="#E3E8EF" stroke-width="10"/>')
        if k:
            v.parts.append(f'<circle cx="{x}" cy="588" r="{r}" fill="none" stroke="{c}" stroke-width="10" stroke-dasharray="{circ * k / 9:.1f} {circ}" transform="rotate(-90 {x} 588)"/>')
        v.text(x, 594, f"{k}/9", 16, TEXT, 750, "middle")
        v.text(x + 52, 574, "ANALYST SUPPORT", 11.5, TEXT, 700)
        v.text(x + 52, 591, "Not a win probability", 11, GRAY)
        v.text(x + 52, 614, "PROBABILITY: NOT VALIDATED", 11.5, AMBER, 700)
    v.text(417, 274, "Preferred entry", 11.5, GRAY)
    v.text(417, 306, "N/A", 30, GRAY, 700)
    for i, a in enumerate(("STOP", "TP1", "TP2")):
        x = 417 + i * 108
        v.rect(x, 330, 100, 56, "#F1F3F6", "#CDD6E1", 6, 1.2)
        v.text(x + 50, 350, a, 11, GRAY, 700, "middle")
        v.text(x + 50, 374, "—", 16, GRAY, 750, "middle")
    v.text(417, 414, "Reason", 11.5, GRAY)
    v.text(417, 431, "No department reached a bearish view", 12, TEXT, 600)
    v.text(417, 457, "Look again if", 11.5, GRAY)
    v.text(417, 474, "Two departments turn bearish", 12, TEXT, 600)
    v.section(668, "BUY reward-to-risk", "US dollars for each BTC, before costs")
    v.thead(692, [(56, "FILL"), (160, "ENTRY"), (260, "RISK"), (350, "TP1 REWARD"), (450, "TP1 R"), (540, "TP2 REWARD"), (650, "TP2 R")])
    for i, (name, p) in enumerate((("Worst", ZONE[1]), ("Preferred", e), ("Best", ZONE[0]))):
        y = 713 + i * 26
        v.row(y, 26, i)
        for x, t, w in ((56, name, 700), (160, f"{p:,.0f}", 600), (260, f"{p - st:,.0f}", 400), (350, f"{t1 - p:,.0f}", 400),
                        (450, f"{models.reward_to_risk(1, p, st, t1):.2f}R", 700), (540, f"{TP2 - p:,.0f}", 400), (650, f"{models.reward_to_risk(1, p, st, TP2):.2f}R", 700)):
            v.text(x, y + 18, t, 12, TEXT, w)
    v.section(812, "Five things kept apart", "BIS-05 never mixes these into one percentage")
    for i, (a, b, c) in enumerate((("Probability", "Not validated", AMBER), ("Evidence quality", "Sample only", GRAY), ("Conviction", "Not assessed", GRAY), ("Model uncertainty", "Not measured", GRAY), ("Readiness", "Awaiting trigger", AMBER))):
        x = 44 + i * 142.5
        v.rect(x, 838, 136, 58, LB, "#CDD6E1", 6, 1)
        v.text(x + 68, 860, a, 11, GRAY, 400, "middle")
        v.text(x + 68, 882, b, 13.5, c, 700, "middle")
    v.lines(44, 928, "The entry zone, stop and targets use fixed ATR multiples as placeholders: 0.25 for the zone, 1.5 for the stop, 3 and 5 for the targets. They show how the page works and are not tested trading settings. BIS does not calculate position size, leverage or margin.", 118, 11, GRAY, 16)
    v.done()


def page6():
    v = Page(6, "Executive Chart & Final Trading Terminal")
    x, y, w, h = 98, 128, 520, 440
    lo, hi = min(min(b["low"] for b in BARS), SETUP["invalidation"]) - 300, TP2 + 300
    v.text(44, 112, "BTC/USD · H1 · 60 closed sample candles · New York time", 12, TEXT, 650)
    v.rect(x, y, w, h, WHITE, "#CDD6E1", 0, 1)
    grid(v, x, y, w, h, lo, hi, 1000)

    def py(p):
        return y + h - (p - lo) / (hi - lo) * h
    v.rect(x, py(ZONE[1]), w, py(ZONE[0]) - py(ZONE[1]), "#CFE9FB", "none", 0)
    candles(v, BARS, x, y, w * .86, h, lo, hi)
    tags = [(TP2, "TP2", GREEN), (SETUP["target"], "TP1", GREEN), (ZONE[1], "ENTRY ZONE", BLUE), (SETUP["invalidation"], "STOP", RED)]
    tags += [(r[1], r[0], "#7A5B12") for r in LEVELS if r[0] in ("PDH", "PDL")]
    last = 0
    for p, label, c in sorted(tags, key=lambda t: -t[0]):
        yy = max(py(p) + 4, last + 15)
        last = yy
        v.parts.append(f'<path d="M{x} {py(p):.1f}H{x + w}L{x + w + 10} {yy - 4:.1f}" fill="none" stroke="{c}" stroke-width="{1 if label[0] == "P" else 1.8}"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if label[0] == "P" else ""}/>')
        v.text(x + w + 14, yy, f"{label} {p:,.0f}" if label != "ENTRY ZONE" else "ENTRY ZONE", 11, c, 700)
    top = max(b["volume"] for b in BARS)
    step = w * .86 / 60
    for i, b in enumerate(BARS):
        hh = b["volume"] / top * 56
        v.parts.append(f'<rect x="{x + (i + .17) * step:.1f}" y="{646 - hh:.1f}" width="{step * .66:.1f}" height="{hh:.1f}" fill="{"#7DBFA8" if b["close"] >= b["open"] else "#E29A9A"}"/>')
    v.text(x - 6, 640, "Volume", 9.5, GRAY, 400, "end")
    for i in range(0, 60, 12):
        v.text(x + (i + .5) * step, 662, f"{BARS[i]['open_time'].astimezone(ZoneInfo('America/New_York')):%d %b %H:%M}", 9.5, GRAY, 400, "middle")
    v.section(686, "Eight validation gates", "Real results from the walkthrough")
    for i, g in enumerate(RUN.gates):
        gx, gy = 44 + (i % 4) * 178, 712 + (i // 4) * 58
        c, fill = {"PASS": (GREEN, LG), "LIMITED": (AMBER, LA)}.get(g["status"], (RED, LR))
        v.rect(gx, gy, 172, 50, fill, c, 6, 1.2 if g["passed"] else 2.4)
        v.text(gx + 10, gy + 20, f"{g['code']} {S['gates'][i]['short']}", 12, TEXT, 700)
        v.text(gx + 10, gy + 39, g["status"], 11.5, c, 750)
    v.rect(44, 842, W - 88, 206, NAVY, GOLD, 9, 2)
    v.text(64, 874, "Final executive decision", 12, LGOLD, 600)
    v.text(64, 914, RUN.decision, 34, WHITE, 750)
    v.text(150, 912, "CONDITIONAL · AWAITING CONFIRMATION", 15, LGOLD, 650)
    left = (("Reason", "Bullish evidence in 3 departments"), ("Horizon", "24 hours"), ("Reference price", f"{PRICE:,.0f}"), ("Confirmation", "Pending, not yet an entry"))
    right = (("Conditional zone", f"{ZONE[0]:,.0f} to {ZONE[1]:,.0f}"), ("Stop reference", f"{SETUP['invalidation']:,.0f}"), ("TP1 and TP2", f"{SETUP['target']:,.0f} and {TP2:,.0f}"), ("Probability", "NOT VALIDATED"))
    for xx, rows in ((64, left), (420, right)):
        for j, (a, b) in enumerate(rows):
            v.text(xx, 948 + j * 24, a, 11.5, "#C5D0E0")
            v.text(xx + 108, 948 + j * 24, b, 12, WHITE, 650)
    v.done()


def build():
    for p in (page1, page2, page3, page4, page5, page6):
        p()
