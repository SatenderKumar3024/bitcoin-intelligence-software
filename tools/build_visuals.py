"""Draw docs/images/*.svg and docs/index.html from config/system.json.

Run from the repository root:  python tools/build_visuals.py
"""

import json
import re
import sys
from html import escape, unescape
from pathlib import Path
from textwrap import wrap

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from bis_walkthrough import load_config  # noqa: E402
from bis_walkthrough.formulas import FORMULAS, example  # noqa: E402
from bis_walkthrough.organization import VIEW  # noqa: E402
from bis_walkthrough.scenarios import SCENARIOS  # noqa: E402
from bis_walkthrough.session import run_session  # noqa: E402

S = load_config("system")
FONT = "Inter, Segoe UI, Helvetica, Arial, sans-serif"
PAPER, INK, MUTED, LINE, WHITE, NAVY = "#fbfbfd", "#16203a", "#56607a", "#d5dae6", "#ffffff", "#182643"
PALE = "#c3cce2"  # secondary text on navy
COLOR = {"blue": "#2f5be0", "purple": "#6d38d6", "teal": "#23796f", "orange": "#b4610f",
         "indigo": "#312e81", "slate": "#4a5670", "green": "#23803d", "red": "#bd2c2c"}
TINT = {"blue": "#eaf0ff", "purple": "#f2ecff", "teal": "#e6f4f2", "orange": "#fdf1e3",
        "indigo": "#ebebfa", "slate": "#eef1f6", "green": "#e7f5ea", "red": "#fdecec"}
COPYRIGHT = "© 2026 Satender Kumar · Bitcoin Intelligence Software · All rights reserved"
STATUS = {"done": ("green", "Done"), "partial": ("orange", "Partly built"),
          "designed": ("blue", "Designed"), "pending": ("slate", "Pending")}
ICON = {
    "power": "M12 3v9M7 6a8 8 0 1 0 10 0", "folder": "M3 6h6l2 3h10v10H3zM12 12v5M9.500 14.500L12 12l2.500 2.500",
    "globe": "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M3 12h18M12 3c-5 5-5 13 0 18c5-5 5-13 0-18",
    "shield": "M12 3l8 3v6c0 5-4 8-8 9c-4-1-8-4-8-9V6zM8.500 12l2.500 2.500l4.500-5",
    "calc": "M5 3h14v18H5zM8 7h8M8 12h1M12 12h1M16 12h.1M8 16h1M12 16h1M16 16h.1",
    "people": "M12 4a4 4 0 1 0 0 8a4 4 0 0 0 0-8M4 21c0-5 4-7 8-7s8 2 8 7",
    "badge": "M10 4a4 4 0 1 0 0 8a4 4 0 0 0 0-8M3 21c0-5 3-7 7-7M14 18l2.500 2.500L21 15",
    "brain": "M12 3v18M3 12h18M6 6l12 12M18 6L6 18", "gate": "M4 21V5h16v16M9 21V10h6v11M2 21h20",
    "doc": "M6 3h9l4 4v14H6zM9 11h7M9 15h7", "db": "M5 6c0-4 14-4 14 0v12c0 4-14 4-14 0zM5 6c0 4 14 4 14 0M5 12c0 4 14 4 14 0",
    "up": "M3 17l6-6l4 4l8-9M15 6h6v6", "down": "M3 7l6 6l4-4l8 9M15 18h6v-6", "flat": "M6 12h12",
}


class Svg:
    FOOT = 26  # strip for the copyright line

    def __init__(self, name, w, h, title, desc, dark=False):
        h += self.FOOT
        self.name, self.dark, self.w, self.h = name, dark, w, h
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d" font-family="{FONT}">',
            f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>',
            "<style>.flow{animation:f 1.1s linear infinite}@keyframes f{to{stroke-dashoffset:-16}}"
            ".lit{opacity:0;animation:g 9s linear infinite}@keyframes g{0%,3%{opacity:1}13%,100%{opacity:0}}"
            ".beat{animation:b 2.4s ease-in-out infinite}@keyframes b{50%{opacity:.35}}"
            "@media (prefers-reduced-motion:reduce){.pulse,.flow,.lit{display:none}.beat{animation:none}}</style>",
            f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker></defs>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{NAVY if dark else PAPER}" stroke="{NAVY if dark else LINE}"/>']

    def rect(self, x, y, w, h, fill=WHITE, stroke=LINE, rx=10, sw=1.5):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=15, fill=INK, weight=400, anchor="start"):
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')

    def lines(self, x, y, s, chars, size=14, fill=MUTED, step=19, weight=400, anchor="start"):
        for i, line in enumerate(wrap(s, chars)):
            self.text(x, y + i * step, line, size, fill, weight, anchor)

    def head(self, title, sub):
        self.text(32, 46, title, 25, INK, 750)
        self.text(32, 74, sub, 15, MUTED)

    def icon(self, name, x, y, color, size=24):
        self.parts.append(f'<path d="{ICON[name]}" transform="translate({x} {y}) scale({size / 24})" fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>')

    def tile(self, name, x, y, color, size=40):
        self.rect(x, y, size, size, COLOR[color], COLOR[color], 9)
        self.icon(name, x + size * .2, y + size * .2, WHITE, size * .6)

    def arrow(self, d, dash=False, color=MUTED, head=True, live=True):
        dashes = ' stroke-dasharray="6 5"' if dash else ""
        mark = ' marker-end="url(#a)"' if head else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8"{mark}{dashes}/>')
        if live:  # an amber dash runs along the line
            self.parts.append(f'<path class="flow" d="{d}" fill="none" stroke="#f0a030" stroke-width="2.6" stroke-dasharray="5 11" stroke-linecap="round"/>')

    def pulse(self, d, color, seconds=3, begin=0):
        self.parts.append(f'<circle class="pulse" r="5" fill="{color}"><animateMotion dur="{seconds}s" begin="{begin % seconds - seconds:.2f}s" repeatCount="indefinite" path="{d}"/></circle>')

    def status(self, x, y, key):
        color, label = STATUS[key]
        w = 32 + len(label) * 7.6
        self.rect(x - w, y - 17, w, 24, TINT[color], TINT[color], 12)
        self.parts.append(f'<circle cx="{x - w + 12}" cy="{y - 5}" r="4" fill="{COLOR[color]}"/>')
        self.text(x - w + 21, y, label, 13, COLOR[color], 650)

    def save(self, folder="images"):
        if self.FOOT:
            self.text(self.w / 2, self.h - 12, COPYRIGHT, 12, PALE if self.dark else MUTED, 500, "middle")
        path = ROOT / "docs" / folder / f"{self.name}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join([*self.parts, "</svg>"]) + "\n", encoding="utf-8")


def glance():
    v = Svg("00-dashboard", 1000, 610, "Bitcoin Intelligence Software at a glance",
            "Seven modules, nine analysts, three managers, 80 instruments, eight engines, 23 workflow steps, two repositories, six report pages and a market open 24/7. The answer is always BUY, SELL or STAND ASIDE.", True)
    v.text(36, 54, "BITCOIN INTELLIGENCE SOFTWARE", 27, WHITE, 750)
    v.text(36, 82, "SATENDER KUMAR · SYSTEM OWNER & CEO", 14, PALE, 600)
    v.text(964, 54, "V1.0 architecture", 15, "#f7c98b", 650, "end")
    v.text(964, 78, "Not deployed · No trading accuracy established", 13, PALE, 400, "end")
    stats = [(7, "Master modules"), (9, "Specialist analysts"), (3, "Department managers"), (80, "Unique instruments"), (8, "Quant engines"),
             (23, "Workflow steps"), (2, "Repositories"), (6, "Report pages"), ("24/7", "Market framework")]
    for i, (n, label) in enumerate(stats):
        x, y = 36 + (i % 3) * 154, 110 + (i // 3) * 104
        v.rect(x, y, 142, 92, "#22335a", "#34487a")
        v.text(x + 71, y + 46, n, 32, WHITE, 750, "middle")
        v.text(x + 71, y + 72, label, 12, PALE, 500, "middle")
    v.rect(510, 110, 454, 300, "#22335a", "#34487a")
    rows = [("COLLECT", "VALIDATE", "COMPUTE"), ("ANALYZE", "REVIEW", "SYNTHESIZE"), ("DECIDE", "REPORT", "EVALUATE")]
    fills = ("teal", "purple", "blue")
    path = "M580 160H894V212H580V260H894V312H580V360H894"
    v.arrow(path, color="#7f93c4", head=False)
    for r, row in enumerate(rows):
        for c, word in enumerate(row):
            x, y = 528 + c * 144, 138 + r * 100
            v.rect(x, y, 130, 44, COLOR[fills[r]], "#8ea2d6")
            when = (r * 728 + 13 + c * 144) / 1770 * 9 - .5  # when the moving ball arrives
            v.parts.append(f'<rect class="lit" style="animation-delay:{when - 9:.2f}s" x="{x - 3}" y="{y - 3}" width="136" height="50" rx="12" fill="none" stroke="#ffd089" stroke-width="4"/>')
            v.text(x + 65, y + 28, word, 14, WHITE, 700, "middle")
    v.pulse(path, "#ffd089", 9)
    for x, name, icon, color, stroke in ((36, "BUY", "up", "#1d5a35", "#3f9a5f"), (350, "STAND ASIDE", "flat", "#4a5670", "#8ea2d6"), (664, "SELL", "down", "#7a2424", "#c35555")):
        v.rect(x, 434, 300, 62, color, stroke)
        v.icon(icon, x + 22, 453, WHITE)
        v.text(x + 58, 471, name, 17, WHITE, 700)
    v.text(500, 528, "One critical gate failure is enough to turn any proposal into STAND ASIDE.", 15, WHITE, 500, "middle")
    v.text(500, 576, "Evidence-driven · Mathematically supported · Human-controlled", 14, PALE, 500, "middle")
    v.save()


def architecture():
    v = Svg("01-architecture", 1000, 1500, "BIS complete ten-layer architecture",
            "The system owner authorizes ten layers in sequence: initialization, ingestion, research, validation, computing, nine analysts, three managers, CEO intelligence, eight gates and the report, followed by a learning loop back to the computing engine.")
    v.head("The complete BIS architecture", "Moving dots show the direction of the evidence. Labels on the right show the command and build status.")
    X, W, C = 84, 640, 404

    def link(y, color="blue", n=0):
        v.arrow(f"M{C} {y}V{y + 23}")
        v.pulse(f"M{C} {y}V{y + 22}", COLOR[color], 1.8, n * .18)

    def side(layer, y):
        cmds = [c for c in S["commands"] if c["layer"] == layer["id"]]
        for j, c in enumerate(cmds):
            v.text(748, y + j * 20, f"{c['id']}. {c['command']}", 13, INK, 650)
        color, label = STATUS[layer["status"]]
        v.status(748 + 32 + len(label) * 7.6, y + len(cmds) * 20 + 9, layer["status"])

    v.rect(X, 96, W, 78, NAVY, NAVY)
    v.tile("shield", X + 18, 115, "blue")
    v.text(X + 76, 129, "SATENDER KUMAR · SYSTEM OWNER & CEO", 17, WHITE, 700)
    v.text(X + 76, 153, "Authorization · Control · Final human authority", 14, PALE)
    v.text(748, 131, "You type each command.", 14, INK, 650)
    v.text(748, 152, "Nothing starts by itself.", 14, MUTED)
    link(174)
    y = 198
    for layer in S["layers"][:5]:
        c = layer["color"]
        v.rect(X, y, W, 68, WHITE, COLOR[c])
        v.tile(layer["icon"], X + 16, y + 14, c)
        v.text(X + 72, y + 22, f"LAYER {layer['id']:02}", 12, COLOR[c], 700)
        v.text(X + 72, y + 42, layer["name"], 17, INK, 700)
        v.text(X + 72, y + 60, layer["summary"], 13, MUTED)
        side(layer, y + 26)
        link(y + 68, c, layer["id"])
        y += 92
    # Layer 06
    v.rect(X, y, W, 192, TINT["purple"], COLOR["purple"])
    v.text(C, y + 25, "LAYER 06 · NINE SPECIALIST ANALYSTS", 14, COLOR["purple"], 700, "middle")
    short = [("Macro & Capital", "Macro", "Capital flows", "News"), ("Crypto Intelligence", "On-chain", "Derivatives", "Order flow"),
             ("Quant & Technical", "Quantitative", "Price action", "Volume profile")]
    for i, (dept, *people) in enumerate(short):
        x = X + 14 + i * 206
        v.rect(x, y + 38, 200, 142)
        v.text(x + 100, y + 61, dept, 14, INK, 700, "middle")
        for j, who in enumerate(people):
            v.icon("people", x + 22, y + 72 + j * 34, COLOR["purple"], 22)
            v.text(x + 54, y + 89 + j * 34, f"{S['analyst_codes'][i * 3 + j]}  {who}", 14)
    side(S["layers"][5], y + 88)
    link(y + 192, "purple", 6)
    y += 216
    # Layer 07
    v.rect(X, y, W, 100, TINT["orange"], COLOR["orange"])
    v.text(C, y + 25, "LAYER 07 · THREE DEPARTMENT MANAGERS", 14, COLOR["orange"], 700, "middle")
    for i, (a, b) in enumerate((("Global Macro", "Strategist"), ("Crypto Intelligence", "Strategist"), ("Quantitative Trading", "Strategist"))):
        x = X + 14 + i * 206
        v.rect(x, y + 38, 200, 50)
        v.icon("badge", x + 12, y + 51, COLOR["orange"])
        v.text(x + 46, y + 59, a, 14, INK, 650)
        v.text(x + 46, y + 77, b, 13, MUTED)
    side(S["layers"][6], y + 44)
    link(y + 100, "orange", 7)
    y += 124
    # Layer 08
    v.rect(X, y, W, 74, COLOR["indigo"], COLOR["indigo"])
    v.tile("brain", X + 16, y + 17, "purple")
    v.text(X + 72, y + 24, "LAYER 08", 12, "#cfcdfb", 700)
    v.text(X + 72, y + 45, "CEO Decision Intelligence", 17, WHITE, 700)
    v.text(X + 72, y + 63, S["layers"][7]["summary"], 13, "#dbdaf8")
    side(S["layers"][7], y + 32)
    link(y + 74, "indigo", 8)
    y += 98
    # Layer 09
    v.rect(X, y, W, 122, WHITE, COLOR["slate"])
    v.text(C, y + 25, "LAYER 09 · FINAL DECISION VALIDATION", 14, COLOR["slate"], 700, "middle")
    for i, g in enumerate(S["gates"]):
        x, gy = X + 14 + (i % 4) * 154, y + 38 + (i // 4) * 38
        locked = g["id"] == 6
        v.rect(x, gy, 148, 31, TINT["orange" if locked else "slate"], COLOR["orange"] if locked else LINE, 7)
        v.text(x + 74, gy + 21, f"{g['code']} {g['short']}", 13, COLOR["orange"] if locked else INK, 650, "middle")
    side(S["layers"][8], y + 44)
    v.text(748, y + 98, "No model: G06 is LIMITED", 13, COLOR["orange"], 650)
    link(y + 122, "slate", 9)
    y += 146
    for i, (name, icon, color) in enumerate((("BUY", "up", "green"), ("STAND ASIDE", "flat", "slate"), ("SELL", "down", "red"))):
        x = X + i * 217
        v.rect(x, y, 206, 54, TINT[color], COLOR[color])
        v.icon(icon, x + 24, y + 15, COLOR[color])
        v.text(x + 60, y + 33, name, 16, COLOR[color], 700)
    link(y + 54, "slate", 10)
    y += 78
    v.rect(X, y, W, 68, WHITE, COLOR["blue"])
    v.tile("doc", X + 16, y + 14, "blue")
    v.text(X + 72, y + 22, "LAYER 10", 12, COLOR["blue"], 700)
    v.text(X + 72, y + 42, "Six-Page Bitcoin Intelligence Report", 17, INK, 700)
    v.text(X + 72, y + 60, "Title · Analysts · Levels · Liquidity · Decision · Chart", 13, MUTED)
    side(S["layers"][9], y + 16)
    link(y + 68, "blue", 11)
    y += 92
    v.rect(X, y, W, 60, TINT["teal"], COLOR["teal"])
    v.tile("db", X + 16, y + 10, "teal")
    v.text(X + 72, y + 26, "Historical Performance & Learning System", 16, INK, 700)
    v.text(X + 72, y + 47, "Archive → Evaluate → Calibrate → Improve", 13, MUTED)
    loop = f"M{X} {y + 30}H44V{198 + 4 * 92 + 34}H{X - 2}"
    v.arrow(loop, True, COLOR["teal"])
    v.pulse(loop, COLOR["teal"], 6)
    v.text(748, y + 28, "Better models return to", 13, MUTED)
    v.text(748, y + 46, "Layer 05 after testing", 13, MUTED)
    v.save()


def session():
    v = Svg("02-session", 1000, 560, "The twelve BIS commands", "Twelve commands run in four stages: collect, check, analyze and decide.")
    v.head("Twelve commands, in this order", "Each command unlocks the next. The walkthrough refuses to skip ahead.")
    stages = (("1 · COLLECT", "blue"), ("2 · CHECK & COMPUTE", "teal"), ("3 · ANALYZE", "purple"), ("4 · DECIDE & KEEP", "orange"))
    groups = ((0, 4), (4, 6), (6, 9), (9, 12))
    for i, ((name, color), (a, b)) in enumerate(zip(stages, groups)):
        x = 32 + i * 238
        v.rect(x, 100, 222, 432, TINT[color], COLOR[color])
        v.text(x + 111, 128, name, 14, COLOR[color], 750, "middle")
        for j, c in enumerate(S["commands"][a:b]):
            y = 144 + j * 96
            v.rect(x + 12, y, 198, 80)
            v.text(x + 26, y + 32, c["id"], 20, COLOR[color], 750)
            v.lines(x + 56, y + 26, c["command"], 17, 13, INK, 17, 700)
            v.text(x + 56, y + 68, f"Layer {c['layer']:02}", 12, MUTED)
            if j < b - a - 1:
                v.arrow(f"M{x + 111} {y + 80}V{y + 95}")
        if i < 3:
            v.arrow(f"M{x + 222} 184H{x + 236}")
    v.save()


def data():
    v = Svg("03-data", 1000, 560, "From raw data to a trusted snapshot", "Manual and external research pass through Bronze, 15 validation gates, Silver and Gold. Rejected data is disclosed and never filled in.")
    v.head("How raw data earns its place", "Nothing reaches an analyst before it passes 15 validation gates.")
    for y, title, sub, color, icon in ((110, "Repository A", "Your own research", "blue", "folder"), (230, "Repository B", "Independent research", "purple", "globe")):
        v.rect(32, y, 212, 92, WHITE, COLOR[color])
        v.tile(icon, 46, y + 26, color)
        v.text(98, y + 42, title, 15, INK, 700)
        v.text(98, y + 63, sub, 13, MUTED)
    v.rect(288, 150, 150, 130, "#f4e6d6", "#9a5b22")
    v.text(363, 200, "BRONZE", 18, "#7a4312", 750, "middle")
    v.lines(363, 226, "Original evidence, unchanged", 18, 13, "#6a4a2c", 17, anchor="middle")
    v.rect(482, 98, 250, 312, NAVY, NAVY)
    v.text(607, 126, "15 VALIDATION GATES", 15, WHITE, 750, "middle")
    for i, c in enumerate(S["firewall"]):
        v.text(500, 146 + i * 18, c["code"], 12, "#7fd6c8", 700)
        v.text(538, 146 + i * 18, c["name"], 13, WHITE)
    for y, name, sub, fill, ink in ((110, "SILVER", "Validated data", "#e8ecf2", "#46536b"), (230, "GOLD", "Computed features", "#fbf0c9", "#765600")):
        v.rect(780, y, 188, 92, fill, ink)
        v.text(874, y + 42, name, 18, ink, 750, "middle")
        v.text(874, y + 66, sub, 13, ink, 400, "middle")
    paths = ["M244 156H266V200H286", "M244 276H266V230H286", "M438 215H480", "M732 156H778", "M874 202V228"]
    for i, p in enumerate(paths):
        v.arrow(p)
        v.pulse(p, COLOR["teal"], 2.2, i * .3)
    v.arrow("M607 410V446")
    v.rect(482, 448, 250, 78, TINT["red"], COLOR["red"])
    v.text(607, 480, "Rejected or disclosed", 16, COLOR["red"], 700, "middle")
    v.text(607, 503, "Missing data stays missing", 13, COLOR["red"], 400, "middle")
    v.text(32, 474, "One bad number is stopped here,", 15, INK, 650)
    v.text(32, 497, "before nine analysts can repeat it.", 15, INK, 650)
    v.text(780, 364, "Together they form Q1", 14, MUTED)
    v.save()


def engines():
    v = Svg("04-engines", 1000, 600, "Eight engines and the triple-barrier outcome", "Eight quantitative engines, and a chart showing three illustrative price paths ending bullish, bearish or neutral.")
    v.head("Eight engines, one set of numbers", "Python calculates everything once. Analysts interpret; they do not recalculate.")
    for i, e in enumerate(S["engines"]):
        x, y = 32 + (i % 4) * 237, 98 + (i // 4) * 104
        color = ("teal", "blue", "purple", "orange")[i % 4]
        v.rect(x, y, 225, 92)
        v.rect(x, y, 6, 92, COLOR[color], COLOR[color], 3)
        v.text(x + 20, y + 29, f"{e['id']}. {e['name']}", 15, COLOR[color], 700)
        v.lines(x + 20, y + 52, e["scope"], 29, 13, MUTED, 18)
    v.rect(32, 318, 936, 254)
    v.text(52, 346, "What a forecast must define: which line is reached first?", 16, INK, 700)
    v.arrow("M170 384H760", True, COLOR["green"], False, False)
    v.arrow("M170 534H760", True, COLOR["red"], False, False)
    v.arrow("M760 368V550", True, COLOR["slate"], False, False)
    v.text(158, 389, "Upper barrier", 13, COLOR["green"], 650, "end")
    v.text(158, 539, "Lower barrier", 13, COLOR["red"], 650, "end")
    v.text(158, 464, "Start", 13, MUTED, 400, "end")
    v.text(760, 565, "Expiry", 13, COLOR["slate"], 650, "middle")
    for color, pts in (("green", "170,460 230,444 280,466 340,424 400,436 460,400 500,384"),
                       ("red", "170,460 220,474 290,458 350,496 420,484 490,518 560,534"),
                       ("slate", "170,460 250,470 330,450 420,466 510,444 600,464 690,450 760,458")):
        v.parts.append(f'<polyline points="{pts}" fill="none" stroke="{COLOR[color]}" stroke-width="2.6" stroke-linejoin="round"/>')
        end = pts.split()[-1].split(",")
        v.parts.append(f'<circle cx="{end[0]}" cy="{end[1]}" r="6" fill="{COLOR[color]}"/>')
        v.pulse("M" + "L".join(pts.split()), COLOR[color], 5)
    for y, label, color in ((389, "Bullish", "green"), (463, "Neutral", "slate"), (539, "Bearish", "red")):
        v.text(786, y, label, 16, COLOR[color], 700)
    v.text(948, 346, "Illustrative paths, not a forecast", 13, MUTED, 400, "end")
    v.save()


def organization():
    v = Svg("05-organization", 1000, 690, "BIS research organization", "Nine analysts report to three managers. The CEO engine reads all twelve reports.")
    v.head("Nine analysts, three managers, one CEO engine", "These are AI research roles. No analyst sees another's conclusion before submitting.")
    v.rect(32, 98, 936, 46, NAVY, NAVY)
    v.text(500, 127, "One validated data snapshot, shared by everyone", 16, WHITE, 650, "middle")
    for i, (d, color) in enumerate(zip(S["departments"], ("blue", "teal", "purple"))):
        x = 32 + i * 318
        m = x + 150
        v.arrow(f"M{m} 144V172")
        v.pulse(f"M{m} 144V171", COLOR[color], 2, i * .3)
        v.rect(x, 174, 300, 276, TINT[color], COLOR[color])
        v.text(x + 16, 200, f"DEPARTMENT {d['id']}", 13, COLOR[color], 750)
        for j, a in enumerate(d["analysts"]):
            y = 214 + j * 76
            v.rect(x + 12, y, 276, 66)
            v.icon("people", x + 24, y + 20, COLOR[color], 26)
            name = f"{a['code']} {a['name']}"
            v.lines(x + 62, y + (29 if len(wrap(name, 27)) > 1 else 39), name, 27, 14, INK, 19, 650)
        v.arrow(f"M{m} 450V478")
        v.pulse(f"M{m} 450V477", COLOR[color], 2, .6 + i * .3)
        v.rect(x, 480, 300, 66, TINT["orange"], COLOR["orange"])
        v.text(m, 506, f"MANAGER {d['manager_code']}", 13, COLOR["orange"], 750, "middle")
        v.text(m, 529, d["manager"], 14, INK, 650, "middle")
        v.arrow(f"M{m} 546V588")
        v.pulse(f"M{m} 546V587", COLOR["orange"], 2, 1.2 + i * .3)
    v.rect(32, 590, 936, 68, COLOR["indigo"], COLOR["indigo"])
    v.text(500, 619, "CEO Intelligence Engine", 18, WHITE, 700, "middle")
    v.text(500, 642, "Reads nine reports and three reviews, then proposes. It cannot approve its own proposal.", 14, "#dbdaf8", 400, "middle")
    v.save()


def gates():
    v = Svg("06-gates", 1000, 540, "The eight decision gates", "A proposal must pass eight gates. Any critical failure leads to stand aside or investigate.")
    v.head("Eight gates between a proposal and a decision", "Agreement between analysts is not enough. The evidence must survive every required gate.")
    v.rect(20, 94, 960, 306, TINT["slate"])
    for i, g in enumerate(S["gates"]):
        x, y = 34 + (i % 4) * 236, 108 + (i // 4) * 150
        lock = g["id"] == 6
        v.rect(x, y, 222, 126, TINT["orange"] if lock else WHITE, COLOR["orange"] if lock else LINE)
        v.text(x + 16, y + 31, f"{g['code']} {g['name']}", 13, COLOR["orange"] if lock else INK, 700)
        v.lines(x + 16, y + 56, g["question"], 27)
        if lock:
            v.text(x + 16, y + 110, "No model yet: LIMITED", 13, COLOR["orange"], 700)
        if i % 4 < 3:
            v.arrow(f"M{x + 222} {y + 63}H{x + 235}")
    v.arrow("M853 234V246H145V256")
    v.pulse("M145 171H853V246H145V321H853", COLOR["blue"], 8)
    for x, color, a, b in ((34, "green", "Required gates pass", "Release BUY, SELL or STAND ASIDE"), (506, "red", "A critical gate fails", "STAND ASIDE or investigate")):
        v.arrow(f"M{x + 230} 400V430")
        v.rect(x, 432, 460, 76, TINT[color], COLOR[color])
        v.text(x + 230, 464, a, 17, COLOR[color], 700, "middle")
        v.text(x + 230, 488, b, 14, COLOR[color], 400, "middle")
    v.save()


def learning():
    v = Svg("07-learning", 1000, 560, "Storage and the learning loop", "Eleven storage folders on the left. On the right, forecasts are archived, evaluated, calibrated and improved in a loop.")
    v.head("How BIS remembers and improves", "Every forecast is kept, then scored after it expires.")
    v.text(32, 116, "Eleven storage folders", 16, INK, 700)
    for i, name in enumerate(S["storage"]):
        y = 130 + i * 36
        v.rect(32, y, 400, 30, TINT["teal"] if i == 10 else WHITE, COLOR["teal"] if i == 10 else LINE, 7)
        v.text(46, y + 20, f"{i:02}", 14, COLOR["teal"], 750)
        v.text(82, y + 20, name, 14)
    boxes = ((490, 130, "ARCHIVE", "Save before the outcome", "blue"), (742, 130, "EVALUATE", "Compare with reality", "purple"),
             (742, 350, "CALIBRATE", "Check the probabilities", "orange"), (490, 350, "IMPROVE", "Only if unseen data agrees", "teal"))
    for x, y, a, b, color in boxes:
        v.rect(x, y, 226, 96, TINT[color], COLOR[color])
        v.text(x + 113, y + 42, a, 17, COLOR[color], 750, "middle")
        v.text(x + 113, y + 67, b, 13, INK, 400, "middle")
    for p in ("M716 178H740", "M855 226V348", "M742 398H718", "M603 350V228"):
        v.arrow(p)
    v.pulse("M603 178H855V398H603Z", COLOR["teal"], 8)
    v.text(729, 282, "Controlled improvement", 15, INK, 700, "middle")
    v.text(729, 304, "BIS never rewrites itself", 13, MUTED, 400, "middle")
    v.text(490, 490, "Measured with Brier score, log loss, balanced accuracy,", 14, MUTED)
    v.text(490, 511, "calibration, coverage and results by market regime.", 14, MUTED)
    v.save()


def readiness():
    v = Svg("08-readiness", 1000, 480, "BIS readiness board", "Twelve components with the status given in the specification.")
    v.head("What is ready, and what is not", "The twelve statuses reported in the original specification.")
    groups = ((("done", "partial"), "Built or nearly built", "green"), (("designed",), "Designed", "blue"), (("pending",), "Still required", "slate"))
    for i, (keys, title, color) in enumerate(groups):
        x = 32 + i * 318
        items = [r for r in S["readiness"] if r["status"] in keys]
        v.rect(x, 98, 300, 352, TINT[color], COLOR[color])
        v.text(x + 18, 128, title, 16, COLOR[color], 750)
        v.text(x + 282, 128, len(items), 18, COLOR[color], 750, "end")
        for j, r in enumerate(items):
            y = 144 + j * 60
            v.rect(x + 12, y, 276, 52)
            v.text(x + 26, y + 22, r["name"], 14, INK, 650)
            v.text(x + 26, y + 41, r["source_wording"], 12, COLOR[STATUS[r["status"]][0]], 600)
    v.save()


def roadmap():
    v = Svg("09-roadmap", 1000, 700, "BIS development roadmap", "Six pieces of groundwork are done or nearly done. Ten steps remain in four phases.")
    v.head("Where BIS is, and what comes next", "Statuses come from the specification. No dates are set.")
    v.text(32, 116, "Groundwork so far", 17, INK, 700)
    for i, item in enumerate(S["completed_work"]):
        x, y = 32 + (i % 3) * 318, 130 + (i // 3) * 84
        color = STATUS[item["status"]][0]
        v.rect(x, y, 300, 72, WHITE, COLOR[color])
        v.text(x + 14, y + 29, item["name"], 15, INK, 700)
        v.text(x + 14, y + 53, item["detail"], 13, MUTED)
        v.status(x + 290, y + 29, item["status"])
    v.text(32, 332, "Ten steps remaining", 17, INK, 700)
    phases = list(dict.fromkeys(s["phase"] for s in S["roadmap"]))
    for i, (phase, color) in enumerate(zip(phases, ("blue", "teal", "purple", "orange"))):
        x = 32 + i * 238
        v.rect(x, 348, 222, 36, COLOR[color], COLOR[color])
        v.text(x + 111, 372, phase, 15, WHITE, 700, "middle")
        if i < 3:
            v.arrow(f"M{x + 222} 366H{x + 236}")
        for j, step in enumerate(s for s in S["roadmap"] if s["phase"] == phase):
            y = 396 + j * 94
            v.rect(x, y, 222, 84, TINT[color], COLOR[color])
            v.text(x + 14, y + 27, step["id"], 17, COLOR[color], 750)
            v.lines(x + 42, y + 26, step["name"], 23, 14, INK, 18, 650)
            v.text(x + 42, y + 70, STATUS[step["status"]][1], 12, COLOR[STATUS[step["status"]][0]], 700)
    v.save()


def gallery():
    """Every picture in docs/, grouped for the dashboard viewer."""
    title = lambda p: unescape(re.search(r"<title[^>]*>(.*?)</title>", p.read_text(encoding="utf-8")).group(1))
    out = {}
    for name, folder in (("Sample report", "sample-report"), ("How it works", "visual-guide"), ("All diagrams", "images")):
        out[name] = [[f"{folder}/{p.name}", title(p)] for p in sorted((ROOT / "docs" / folder).glob("*.svg"))]
    return out


def dashboard():
    """Embed the config and real walkthrough output in one offline page."""
    runs = {}
    cases = [(n, n, a, "qualitative") for n, a in SCENARIOS.items()]
    cases.insert(1, ("strict", "default", "Clean data, but the owner has chosen to require a validated probability", "strict"))
    for name, scenario, about, policy in cases:
        steps = []
        for s, _, lines in run_session(scenario, policy):
            steps.append(lines)
        runs[name] = {"about": about, "steps": steps, "decision": s.decision, "proposal": s.ceo["proposal"],
                      "views": [VIEW[r["view"]] for r in s.reports], "managers": [VIEW[m["view"]] for m in s.managers],
                      "gates": [{"passed": g["passed"], "status": g["status"], "reason": g["reason"]} for g in s.gates]}
    template = (ROOT / "tools" / "dashboard_template.html").read_text(encoding="utf-8")
    for key, value in (("SYSTEM", S), ("RUNS", runs), ("ICONS", ICON),
                       ("FORMULAS", [{k: f[k] for k in ("name", "group", "plain", "means")} | {"example": example(f)} for f in FORMULAS]),
                       ("INSTRUMENTS", load_config("instruments")), ("MODULES", load_config("modules")["modules"]), ("FLOW", load_config("workflow")), ("GALLERY", gallery())):
        template = template.replace(f"/*{key}*/null", json.dumps(value, ensure_ascii=False).replace("</", "<\\/"))
    (ROOT / "docs" / "index.html").write_text(template, encoding="utf-8")


if __name__ == "__main__":
    for build in (glance, architecture, session, data, engines, organization, gates, learning, readiness, roadmap):
        build()
    import build_extras
    import build_report
    build_extras.build()
    build_report.build()
    import build_v1
    build_v1.build()
    dashboard()
    print("Built the diagrams, dashboard, visual guide, sample report and source files")
