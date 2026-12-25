"""Draw the five-page visual guide and reference visuals, and write docs/source/*.md.

Called by build_visuals.py.
"""

from bis_walkthrough import load_config
from bis_walkthrough.formulas import FORMULAS, example
from bis_walkthrough.organization import VIEW
from bis_walkthrough.session import run_session
from build_visuals import COLOR, INK, LINE, MUTED, NAVY, PALE, ROOT, S, STATUS, TINT, WHITE, Svg

I = load_config("instruments")
VIEW_COLOR = {"bullish": "green", "bearish": "red", "neutral": "slate", "insufficient data": "orange"}
for RUN, _, _ in run_session("default"):
    pass  # RUN ends as the finished default session


def pill(v, x, y, text, color, w=78):
    v.rect(x, y, w, 24, TINT[color], COLOR[color], 12, 1)
    v.text(x + w / 2, y + 17, text, 12, COLOR[color], 700, "middle")


# ---------------------------------------------------------------- reference visuals

def file_map():
    v = Svg("10-file-map", 1000, 874, "BIS file map", "README leads to the visual guide, eight guides, fifteen source files and the working code, plus modules, sample report and history.")
    v.head("File map: main file, then sub-files", "Start at the top. Every page links to the next one.")
    v.rect(350, 96, 300, 60, NAVY, NAVY)
    v.text(500, 122, "README.md", 18, WHITE, 750, "middle")
    v.text(500, 143, "Main file: start here", 13, PALE, 400, "middle")
    v.arrow("M500 156V178", head=False)
    v.arrow("M143 178H857", head=False)
    cols = (
        ("docs/visual-guide/", "See it: five pages", "orange", ["1. The big picture", "2. One number's journey", "3. Inside the team", "4. The eight gates", "5. After the decision"]),
        ("docs/", "Learn it: eight guides", "blue", ["1. Architecture", "2. Session workflow", "3. Data and connectors", "4. Quantitative engine", "5. Analysts and CEO", "6. Gates and report", "7. Storage and learning", "8. Design review"]),
        ("docs/source/", "Look it up: 15 files", "purple", ["1. System layers", "2. Instruments (80)", "3. Integration groups", "4. Quant engines", "5. Specialist analysts", "6. Department managers", "7. CEO", "8. Decision gates", "9. Reports", "10. Formulas (20)", "11. Evidence records", "12. Formula registry (107)", "13. Tests", "14. Master workflow", "15. Recovery and states"]),
        ("bis_walkthrough/", "Behind it: tested code", "teal", ["firewall.py", "models.py", "formulas.py", "organization.py", "gates.py", "session.py", "scenarios.py"]),
    )
    for i, (path, title, color, files) in enumerate(cols):
        x = 32 + i * 238
        v.arrow(f"M{x + 111} 178V200")
        v.rect(x, 202, 222, 58, COLOR[color], COLOR[color])
        v.text(x + 111, 226, path, 15, WHITE, 750, "middle")
        v.text(x + 111, 247, title, 13, WHITE, 400, "middle")
        for j, name in enumerate(files):
            y = 270 + j * 34
            v.arrow(f"M{x + 10} {y - (10 if j == 0 else 17)}V{y + 14}H{x + 22}", head=False, live=False)
            v.rect(x + 24, y, 198, 28, TINT[color], LINE, 6, 1)
            v.text(x + 34, y + 19, name, 13)
    for i, (path, what) in enumerate((("docs/modules/", "The seven master modules explained"), ("docs/sample-report/", "A finished six-page example"), ("docs/development-history.md", "From V0.1 to V1.0"))):
        v.rect(32 + i * 318, 794, 300, 56, TINT["indigo"], COLOR["indigo"])
        v.text(182 + i * 318, 818, path, 14, COLOR["indigo"], 750, "middle")
        v.text(182 + i * 318, 838, what, 13, INK, 400, "middle")
    v.save()


def instruments():
    v = Svg("11-instruments", 1000, 830, "The 80 BIS instruments", "Six Master 60 groups of ten and three Macro 20 groups. A dot marks the Core 20.")
    v.head("80 instruments in nine groups", "An orange dot marks the Core 20, the quick daily scan. Full names are in the table below.")
    core = {s for c in I["core_20"] for s in c["symbols"]}
    groups = [(n, "blue") for n in I["master_60"]] + [(n, "teal") for n in I["macro_20"]]
    y0 = {0: 98, 1: 346, 2: 594}
    for k, (grp, color) in enumerate(groups):
        x, y = 32 + (k % 3) * 318, y0[k // 3]
        v.rect(x, y, 300, 236 if k < 6 else 212, TINT[color], COLOR[color])
        title = {"Relative strength and risk sentiment": "Relative strength and risk", "Crypto capital and market breadth": "Crypto capital and breadth"}.get(grp["name"], grp["name"])
        v.text(x + 14, y + 26, title, 14, COLOR[color], 750)
        v.text(x + 286, y + 26, len(grp["items"]), 15, COLOR[color], 750, "end")
        for j, item in enumerate(grp["items"]):
            cx, cy = x + 14, y + 47 + j * 19
            if item["symbol"] in core:
                v.parts.append(f'<circle cx="{cx + 4}" cy="{cy - 4}" r="4" fill="#e08a1e"/>')
            v.text(cx + 16, cy, item["symbol"], 13, INK, 500)
    v.save()


def integrations():
    v = Svg("12-integrations", 1000, 560, "Ten integration groups feeding BIS", "Ten data and computing integrations send live data into the validation firewall.")
    v.head("Ten integration groups, one entrance", "Every source enters through the same 15 gates. None reaches an analyst directly.")
    v.rect(390, 116, 220, 408, NAVY, NAVY)
    v.tile("shield", 480, 206, "teal")
    v.text(500, 280, "Layer 04", 14, PALE, 600, "middle")
    v.text(500, 306, "Quality firewall", 19, WHITE, 750, "middle")
    v.text(500, 332, "V01 to V15", 14, PALE, 400, "middle")
    v.text(500, 402, "MotherDuck: pending", 13, "#ffd089", 600, "middle")
    v.text(500, 424, "CoinGlass: optional", 13, "#ffd089", 600, "middle")
    colors = ["teal", "purple", "purple", "blue", "blue", "teal", "orange", "purple", "slate", "slate"]
    for i, (g, color) in enumerate(zip(S["integrations"], colors)):
        left = i < 5
        x, y = (32 if left else 678), 104 + (i % 5) * 86
        v.rect(x, y, 290, 74, WHITE, COLOR[color])
        v.text(x + 14, y + 27, f"{g['id']}. {g['name']}", 15, COLOR[color], 700)
        v.lines(x + 14, y + 47, g["role"], 41, 12, MUTED, 16)
        d = f"M322 {y + 37}H388" if left else f"M678 {y + 37}H612"
        v.arrow(d)
        v.pulse(d, "#f0a030", 2.4, i * .24)
    v.save()


def ceo():
    v = Svg("13-ceo", 1000, 520, "What the CEO owner and the CEO engine each do", "Satender Kumar authorizes and keeps final authority. The CEO engine combines twelve reports and only proposes.")
    v.head("Two different CEO roles", "One is a person with authority. The other is software that can only propose.")
    v.rect(32, 98, 936, 104, NAVY, NAVY)
    v.tile("badge", 56, 128, "blue", 46)
    v.text(122, 134, "SATENDER KUMAR", 20, WHITE, 750)
    v.text(122, 158, "System owner and CEO · Final human authority", 14, PALE)
    v.text(122, 181, "Starts sessions, authorizes research, reads the report and makes every real decision", 14, WHITE)
    v.arrow("M250 202V236")
    v.arrow("M750 236V206")
    v.text(266, 225, "Commands", 13, MUTED)
    v.text(766, 225, "Report, after eight gates", 13, MUTED)
    v.rect(32, 238, 936, 250, TINT["indigo"], COLOR["indigo"])
    v.text(500, 266, "CEO INTELLIGENCE ENGINE · LAYER 08 · SOFTWARE", 15, COLOR["indigo"], 750, "middle")
    steps = ("Weigh evidence quality", "Adjust for related signals", "Consider the market regime", "Study contradictions", "Estimate probability", "Set entry and exit levels")
    for i, step in enumerate(steps):
        x, y = 52 + (i % 3) * 306, 286 + (i // 3) * 74
        v.rect(x, y, 284, 56)
        v.text(x + 16, y + 35, i + 1, 18, COLOR["indigo"], 750)
        v.text(x + 42, y + 34, step, 15, INK, 650)
        if i % 3 < 2:
            v.arrow(f"M{x + 284} {y + 28}H{x + 304}")
    v.text(500, 458, "Output: D1, sealed only after gates G01 to G08", 15, COLOR["indigo"], 700, "middle")
    v.save()


def report():
    v = Svg("14-report", 1000, 430, "The six-page intelligence report", "Six report pages in order, from the title page to the final trading terminal.")
    v.head("The six-page report", "The layout defined in BIS-06. See the finished sample in docs/sample-report.")
    colors = ("indigo", "purple", "blue", "teal", "green", "orange")
    for i, (p, color) in enumerate(zip(S["report_pages"], colors)):
        x = 32 + i * 159
        v.rect(x, 98, 144, 300, WHITE, COLOR[color])
        v.rect(x, 98, 144, 44, COLOR[color], COLOR[color])
        v.text(x + 14, 126, f"PAGE {p['id']:02}", 14, WHITE, 750)
        v.lines(x + 14, 168, p["name"], 16, 13, INK, 17, 700)
        v.lines(x + 14, 262, p["content"], 18, 12.5, MUTED, 18)
        for j in range(3):
            v.rect(x + 14, 356 + j * 13, (116, 92, 104)[j], 6, TINT[color], TINT[color], 3)
        if i < 5:
            v.arrow(f"M{x + 144} 248H{x + 157}")
    v.save()


def formula_map():
    v = Svg("15-formulas", 1000, 560, "Twenty formulas in five groups", "Price, volatility, futures and options, order flow, and probability formulas.")
    v.head("20 formulas in five groups", "They run from left to right: measure the market first, estimate the odds last.")
    groups = list(dict.fromkeys(f["group"] for f in FORMULAS))
    for i, (group, color) in enumerate(zip(groups, ("blue", "teal", "purple", "orange", "indigo"))):
        x = 32 + i * 191
        v.rect(x, 98, 172, 430, TINT[color], COLOR[color])
        v.lines(x + 86, 124, group, 18, 14, COLOR[color], 18, 750, "middle")
        items = [(n, f) for n, f in enumerate(FORMULAS, 1) if f["group"] == group]
        for j, (n, f) in enumerate(items):
            y = 158 + j * 72
            v.rect(x + 9, y, 154, 62)
            v.text(x + 18, y + 24, n, 15, COLOR[color], 750)
            v.lines(x + 42, y + 24, f["name"].replace(" (ATR)", ""), 15, 13, INK, 17, 650)
        if i < 4:
            v.arrow(f"M{x + 172} 140H{x + 189}")
    v.save()


# ---------------------------------------------------------------- five-page visual guide

def page(n, title, sub, desc):
    v = Svg(f"page-{n}", 1000, 700, title, desc)
    v.rect(1, 1, 998, 82, NAVY, NAVY, 16)
    v.text(32, 38, title, 24, WHITE, 750)
    v.text(32, 64, sub, 14, PALE)
    v.text(968, 38, f"Page {n} of 5", 14, "#ffd089", 700, "end")
    v.text(968, 64, "Satender Kumar", 13, PALE, 400, "end")
    v.text(500, 684, "Bitcoin Intelligence Software · Made-up data · Not financial advice", 12, MUTED, 400, "middle")
    return v


def page1():
    v = page(1, "The big picture", "Six jobs turn raw market data into one careful answer.", "Collect, validate, compute, analyze, decide and learn, connected in a loop.")
    jobs = (("COLLECT", "folder", "blue", "Your charts and notes, plus ten outside sources", "Layers 1-3"),
            ("VALIDATE", "shield", "teal", "15 gates remove wrong, old or untraceable data", "Layer 4"),
            ("COMPUTE", "calc", "teal", "Python calculates each number once", "Layer 5"),
            ("ANALYZE", "people", "purple", "Nine analysts work alone, then three managers challenge them", "Layers 6-7"),
            ("DECIDE", "gate", "indigo", "The CEO engine proposes. Eight gates can say no", "Layers 8-9"),
            ("LEARN", "db", "orange", "The forecast is saved and scored later", "Layer 10"))
    spots = ((32, 130), (356, 130), (680, 130), (680, 370), (356, 370), (32, 370))
    for (name, icon, color, text, layer), (x, y) in zip(jobs, spots):
        v.rect(x, y, 288, 168, TINT[color], COLOR[color])
        v.tile(icon, x + 18, y + 18, color, 44)
        v.text(x + 76, y + 38, name, 18, COLOR[color], 750)
        v.text(x + 76, y + 59, layer, 13, MUTED)
        v.lines(x + 18, y + 94, text, 31, 15, INK, 21)
    for d in ("M320 214H354", "M644 214H678", "M824 298V368", "M680 454H646", "M356 454H322", "M176 370V300"):
        v.arrow(d)
    v.pulse("M176 214H824V454H176Z", "#f0a030", 12)
    v.rect(32, 566, 936, 86, WHITE, COLOR["slate"])
    v.text(500, 600, "The answer is BUY, SELL or STAND ASIDE.", 19, INK, 750, "middle")
    v.text(500, 628, "When the evidence is not good enough, standing aside is the correct answer.", 15, MUTED, 400, "middle")
    v.save("visual-guide")


def page2():
    v = page(2, "One number's journey", "Follow an order-book reading, and see what happens to a bad one.", "A good reading of 650 bids and 350 asks passes the validation gates, becomes 0.300 and reaches analyst 6. A three-hour-old reading is rejected.")
    v.text(32, 116, "A good reading", 17, COLOR["green"], 750)
    boxes = (("Arrives", "650 BTC of bids", "350 BTC of asks", "blue"), ("15 gates", "20 seconds old", "Correct unit: PASS", "teal"),
             ("Becomes a feature", "(650 - 350) / 1,000", "= +0.300", "purple"), ("Analyst B06", "0.300 is above 0.2", "View: bullish", "green"))
    for i, (a, b, c, color) in enumerate(boxes):
        x = 32 + i * 240
        v.rect(x, 130, 216, 124, TINT[color], COLOR[color])
        v.text(x + 108, 162, a, 16, COLOR[color], 750, "middle")
        v.text(x + 108, 196, b, 15, INK, 500, "middle")
        v.text(x + 108, 222, c, 15, INK, 650, "middle")
        if i < 3:
            v.arrow(f"M{x + 216} 192H{x + 238}")
    v.pulse("M140 242H860", "#f0a030", 6)
    v.text(32, 304, "The same reading, three hours late", 17, COLOR["red"], 750)
    bad = (("Arrives", "650 BTC of bids", "350 BTC of asks", "blue"), ("Freshness check", "3 hours old", "Limit 30 seconds: FAIL", "red"),
           ("No feature", "Left missing", "Never guessed", "slate"), ("Analyst B06", "Has no input", "Insufficient data", "orange"))
    for i, (a, b, c, color) in enumerate(bad):
        x = 32 + i * 240
        v.rect(x, 318, 216, 124, TINT[color], COLOR[color])
        v.text(x + 108, 350, a, 16, COLOR[color], 750, "middle")
        v.text(x + 108, 384, b, 15, INK, 500, "middle")
        v.text(x + 108, 410, c, 15, INK, 650, "middle")
        if i < 3:
            v.arrow(f"M{x + 216} 380H{x + 238}", dash=i > 0)
    v.pulse("M140 430H380", COLOR["red"], 3)
    v.text(32, 484, "The 15 validation gates", 17, INK, 750)
    for i, c in enumerate(S["firewall"]):
        x, y = 32 + (i % 3) * 318, 496 + (i // 3) * 33
        v.rect(x, y, 300, 28, WHITE, COLOR["teal"], 7, 1)
        v.text(x + 14, y + 19, c["code"], 13, COLOR["teal"], 750)
        v.text(x + 52, y + 19, c["name"], 14, INK, 600)
    v.save("visual-guide")


def page3():
    v = page(3, "Inside the team", "Recorded result of the walkthrough with clean, made-up data.", "Eight analysts are bullish and one is neutral. All three managers are bullish, so the CEO engine proposes BUY.")
    for i, (d, color) in enumerate(zip(S["departments"], ("blue", "teal", "purple"))):
        x, mid = 32 + i * 318, 182 + i * 318
        v.rect(x, 104, 300, 276, TINT[color], COLOR[color])
        v.text(x + 14, 130, f"DEPARTMENT {d['id']}", 13, COLOR[color], 750)
        for j, a in enumerate(d["analysts"]):
            y = 142 + j * 78
            view = VIEW[RUN.reports[a["id"] - 1]["view"]]
            v.rect(x + 10, y, 280, 70)
            v.lines(x + 24, y + 25, f"{a['code']} {a['name'].replace(' Analyst', '')}", 30, 14, INK, 18, 650)
            pill(v, x + 202, y + 40, view, VIEW_COLOR[view])
        v.arrow(f"M{mid} 380V414")
        v.pulse(f"M{mid} 380V413", COLOR[color], 2, i * .4)
        view = VIEW[RUN.managers[i]["view"]]
        v.rect(x, 416, 300, 70, TINT["orange"], COLOR["orange"])
        v.text(x + 16, 443, f"MANAGER {d['manager_code']}", 13, COLOR["orange"], 750)
        v.text(x + 16, 467, "At least two agree, none opposes", 12, MUTED)
        pill(v, x + 210, 426, view, VIEW_COLOR[view])
        v.arrow(f"M{mid} 486V520")
        v.pulse(f"M{mid} 486V519", COLOR["orange"], 2, 1 + i * .4)
    v.rect(32, 522, 936, 130, COLOR["indigo"], COLOR["indigo"])
    v.text(500, 556, "CEO INTELLIGENCE ENGINE", 15, "#dbdaf8", 700, "middle")
    v.text(500, 592, f"Proposal: {RUN.ceo['proposal']}", 26, WHITE, 750, "middle")
    v.text(500, 624, "This is only a proposal. The next page shows the eight checks it must face.", 15, "#dbdaf8", 400, "middle")
    v.save("visual-guide")


def page4():
    v = page(4, "The eight gates", "The same proposal meets eight checks. One critical failure is enough to stop it.", "Seven gates pass and G06 is limited because no probability model has been validated. The result is a conditional BUY.")
    v.rect(350, 100, 300, 48, COLOR["indigo"], COLOR["indigo"])
    v.text(500, 130, f"Proposal: {RUN.ceo['proposal']}", 17, WHITE, 750, "middle")
    v.arrow("M500 148V168")
    for i, (g, r) in enumerate(zip(S["gates"], RUN.gates)):
        x, y = 32 + (i % 4) * 238, 170 + (i // 4) * 172
        color = {"PASS": "green", "LIMITED": "orange"}.get(r["status"], "red")
        v.rect(x, y, 222, 152, TINT[color], COLOR[color], sw=1.5 if r["status"] == "PASS" else 3)
        v.text(x + 16, y + 30, f"{g['code']} {g['name']}", 13, INK, 750)
        v.lines(x + 16, y + 55, g["question"], 27, 13, MUTED, 18)
        pill(v, x + 16, y + 116, r["status"], color, 60 if r["status"] == "PASS" else 78)
        if i % 4 < 3:
            v.arrow(f"M{x + 222} {y + 76}H{x + 236}")
    v.arrow("M857 322V332H143V340")
    v.arrow("M381 494V534")
    v.rect(32, 536, 936, 116, COLOR["slate"], COLOR["slate"])
    v.text(500, 576, f"{RUN.decision}, CONDITIONAL", 26, WHITE, 750, "middle")
    v.text(500, 606, "No model has validated a probability, so G06 is LIMITED and no percentage is shown.", 16, WHITE, 500, "middle")
    v.text(500, 633, "With one old order book instead, G02 fails and the same proposal becomes STAND ASIDE.", 15, "#dfe4ee", 400, "middle")
    v.save("visual-guide")


def page5():
    v = page(5, "After the decision", "How a forecast becomes evidence, and what is left to build.", "A forecast is archived, its outcome observed, scored and used for calibration. Below, ten remaining steps in four phases.")
    steps = (("1. Save", "Archive the forecast before the outcome is known", "blue"), ("2. Wait", "See which barrier is reached first, or the time runs out", "slate"),
             ("3. Score", "Compare the forecast with reality using the Brier score", "purple"), ("4. Calibrate", "Do 60% forecasts come true about 60% of the time?", "orange"), ("5. Improve", "Change the model only if it also wins on unseen data", "teal"))
    for i, (a, b, color) in enumerate(steps):
        x = 32 + i * 191
        v.rect(x, 108, 172, 162, TINT[color], COLOR[color])
        v.text(x + 14, 140, a, 17, COLOR[color], 750)
        v.lines(x + 14, 170, b, 20, 14, INK, 20)
        if i < 4:
            v.arrow(f"M{x + 172} 189H{x + 189}")
    v.arrow("M882 270V296H118V272")
    v.pulse("M882 270V296H118V272", "#f0a030", 6)
    v.text(500, 320, "Repeat for every session, including STAND ASIDE", 14, MUTED, 600, "middle")
    v.text(32, 364, "What is left before BIS can run for real", 18, INK, 750)
    phases = list(dict.fromkeys(s["phase"] for s in S["roadmap"]))
    for i, (phase, color) in enumerate(zip(phases, ("blue", "teal", "purple", "orange"))):
        x = 32 + i * 238
        v.rect(x, 380, 222, 34, COLOR[color], COLOR[color])
        v.text(x + 111, 403, phase, 15, WHITE, 750, "middle")
        if i < 3:
            v.arrow(f"M{x + 222} 397H{x + 236}")
        for j, step in enumerate(s for s in S["roadmap"] if s["phase"] == phase):
            y = 424 + j * 64
            v.rect(x, y, 222, 56, TINT[color], COLOR[color])
            v.text(x + 12, y + 24, step["id"], 15, COLOR[color], 750)
            v.lines(x + 38, y + 24, step["name"], 24, 13, INK, 17, 600)
    v.text(500, 650, "Step 9 is the key: it can move G06 from LIMITED to PASS.", 16, COLOR["orange"], 750, "middle")
    v.save("visual-guide")


# ---------------------------------------------------------------- docs/source/*.md

SOURCES = [("01-system-layers", "System layers", "10 layers"), ("02-instruments", "Instruments", "80 instruments"), ("03-integration-groups", "Integration groups", "10 groups"),
           ("04-quant-engines", "Quant engines", "8 engines"), ("05-specialist-analysts", "Specialist analysts", "9 analysts"), ("06-department-managers", "Department managers", "3 managers"),
           ("07-ceo", "CEO", "1 owner, 1 engine"), ("08-decision-gates", "Decision gates", "8 gates"), ("09-reports", "Reports", "6 pages"), ("10-formulas", "Formulas", "20 formulas, explained"),
           ("11-evidence-records", "Evidence records", "6 records"), ("12-formula-registry", "Formula registry", "87 research and 20 executive formulas"), ("13-tests", "Tests", "46 checks and gates"),
           ("14-master-workflow", "Master workflow", "23 steps, T00 to T22"), ("15-recovery-and-states", "Recovery and states", "9 repair routes, 25 system states")]


def anchor(n, name):
    """The heading link GitHub creates for a formula."""
    keep = "".join(c for c in f"{n}. {name}".lower() if c.isalnum() or c in " -")
    return keep.replace(" ", "-")


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---:" if h == "#" else "---" for h in head) + "|"]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def write(n, image, alt, body):
    name, title, _ = SOURCES[n - 1]
    left = f"[← {n - 1}. {SOURCES[n - 2][1]}]({SOURCES[n - 2][0]}.md)" if n > 1 else "[← Source index](README.md)"
    right = f"[{n + 1}. {SOURCES[n][1]} →]({SOURCES[n][0]}.md)" if n < len(SOURCES) else "[Source index →](README.md)"
    nav = f"{left} · **Source {n} of {len(SOURCES)}** · {right}"
    text = f"{nav}\n\n# {n}. {title}\n\n![{alt}](../images/{image}.svg)\n\n{body.strip()}\n\n---\n\n{nav}\n"
    (ROOT / "docs/source" / f"{name}.md").write_text(text, encoding="utf-8")


def sources():
    label = {k: v[1] for k, v in STATUS.items()}
    write(1, "01-architecture", "Ten-layer architecture", "\n\n".join(
        f"## Layer {x['id']:02}: {x['name']}\n\n**Status:** {label[x['status']]} · **Command:** "
        + ", ".join(f"`{c['command']}`" for c in S["commands"] if c["layer"] == x["id"])
        + f"\n\n- **Takes in:** {x['input']}\n- **Does:** {x['process']}\n- **Passes on:** {x['output']}" for x in S["layers"]))

    core = {s for c in I["core_20"] for s in c["symbols"]}
    parts = ["**Master 60 + Macro 20 = 80 unique instruments.** Core 20 is a shortlist taken from Master 60, so it adds no new ones. The symbols come from the BIS watchlists on TradingView."]
    for title, key in (("Master 60: crypto research", "master_60"), ("Macro 20: the wider market", "macro_20")):
        parts.append(f"## {title}")
        for g in I[key]:
            parts.append(f"### {g['name']} ({len(g['items'])})\n\n" + table(["#", "Symbol", "What it is", "Core 20"],
                         [(i, f"`{x['symbol']}`", x["name"], "Yes" if x["symbol"] in core else "") for i, x in enumerate(g["items"], 1)]))
    parts.append("## Core 20: the rapid scan\n\n" + table(["Purpose", "Symbols"], [(c["name"], ", ".join(f"`{s}`" for s in c["symbols"])) for c in I["core_20"]]))
    parts.append("## Good to know\n\n- `.P` marks a perpetual contract, which has no expiry date. `1!` marks a continuous futures chart.\n"
                 "- Bitcoin priced in USD, USDT and USDC are three different instruments. A stablecoin can move away from one dollar.\n"
                 "- `NASDAQ:IBIT` gives the price of one Bitcoin ETF. It does not give ETF inflows and outflows, which still need a source.")
    write(2, "11-instruments", "The 80 instruments in nine groups", "\n\n".join(parts))

    users = {1: "Every layer", 2: "Analyst 5", 3: "Analysts 5 and 6", 4: "Analyst 1", 5: "Analysts 1, 8 and 9", 6: "Analyst 2", 7: "Analyst 4", 8: "Cross-checks", 9: "Analyst 3", 10: "Analyst 3"}
    write(3, "12-integrations", "Ten integration groups", table(["#", "Integration", "What it provides", "Mainly used by"], [(g["id"], f"**{g['name']}**", g["role"], users[g["id"]]) for g in S["integrations"]])
          + "\n\nThe last column is a suggestion based on each analyst's role. The specification does not assign sources one by one.\n\n"
          "## Outside the ten\n\n| Service | State |\n|---|---|\n| MotherDuck | Proposed permanent database, not yet validated |\n| CoinGlass | Optional paid source for wider derivatives data |\n| Google Drive | Planned for configuration and document backups |\n\n"
          "## Rules for every connection\n\n1. Test it at the start of each session. Yesterday's access proves nothing.\n2. Call it only when the research needs it.\n3. Record the source and time of every value.\n4. If it fails, report the gap. Never invent a value.\n5. Keep passwords and API keys out of this repository.\n\n"
          "## Main and backup routes\n\n" + table(["Need", "First choice", "Backup"], load_config("modules")["routes"]) + "\n\nThese routes come from BIS-02. A backup is used only when the first choice fails. **Still weak:** structured access to ETF flows is incomplete, so check each value by hand.")

    num = {f["name"]: i for i, f in enumerate(FORMULAS, 1)}
    write(4, "04-engines", "Eight quantitative engines", "The engines run after validation and before any analyst starts. The full engine is not deployed. The formulas listed here work in the walkthrough code.\n\n" + "\n\n".join(
        f"## Engine {e['id']}: {e['name']}\n\n**Question:** {e['question']}\n\n- **Input:** {e['input']}\n- **Covers:** {e['scope']}\n- **Formulas:** "
        + (", ".join(f"[{num[f['name']]}. {f['name']}](10-formulas.md#{anchor(num[f['name']], f['name'])})" for f in FORMULAS if f["engine"] == e["id"]) or "None yet. Its rules still need to be defined.") for e in S["engines"]))

    parts = ["Each analyst is an AI research role with one clear question. It works alone, sees only validated data and seals its report before anyone else reads it."]
    for d in S["departments"]:
        parts.append(f"## Department {d['id']}: {d['name']}")
        for a in d["analysts"]:
            parts.append(f"### {a['code']} {a['name']}\n\n*{a['mandate']}*\n\n**Question:** {a['question']}\n\n" + table(["", ""], [("Studies", a["scope"]), ("Suggested sources", a["sources"]), ("Delivers", a["delivers"]), ("BIS-04 formulas", a["formulas"]), ("Walkthrough rule", a["walkthrough_rule"] + "; the reverse is bearish")]))
    parts.append("Between them, the nine analysts use all 87 research formulas. The formula codes are listed in the [registry](12-formula-registry.md).")
    parts.append("The walkthrough rules are simple placeholders that show how information moves. They are not trading signals. The question, sources and deliverables are suggestions based on each role in the specification.")
    write(5, "05-organization", "Nine analysts in three departments", "\n\n".join(parts))

    write(6, "05-organization", "Three department managers", "\n\n".join(
        f"## {d['manager_code']}: {d['manager']}\n\nReviews **{d['name']}**: " + ", ".join(f"{a['code']} {a['name']}" for a in d["analysts"]) + "." for d in S["departments"])
        + "\n\n## What every manager checks\n\n| Check | Question |\n|---|---|\n| Evidence | Are the sources and timestamps valid? |\n| Mathematics | Are the calculations and assumptions correct? |\n| Contradictions | Why do two analysts disagree? |\n| Dependency | Is the same evidence counted twice? |\n| Regime | Do these signals suit the current market? |\n| Uncertainty | What is missing or unreliable? |\n| Conclusion | What does the department say as a whole? |\n\n"
        "## How a conclusion is reached in the walkthrough\n\n| Analyst views | Manager's conclusion |\n|---|---|\n| Bullish, bullish, neutral | Bullish |\n| Bullish, neutral, neutral | Neutral |\n| Bullish, bullish, bearish | Neutral, with a contradiction reported |\n| Bullish, bullish, no data | Bullish, marked incomplete |\n\nA manager does not average opinions. One opposing analyst is a reason to investigate.")

    write(7, "13-ceo", "The human CEO and the CEO engine", "## Satender Kumar: system owner and CEO\n\nThe person in charge. Satender Kumar:\n\n- starts every session and authorizes outside research;\n- owns the design and its settings;\n- reads the final report;\n- makes every real decision. BIS places no trades.\n\n"
          "## CEO Intelligence Engine: Layer 08\n\nThe software that reads all nine reports and all three reviews. It then proposes a direction, an entry, an invalidation level and a target.\n\n"
          "| It keeps these apart | Meaning |\n|---|---|\n| Directional probability | How likely is the outcome? |\n| Evidence confidence | How complete and reliable is the data? |\n| Execution readiness | Do the technical conditions support the setup? |\n\n"
          "## Rule in the walkthrough\n\nAt least two departments must agree and none may oppose. Otherwise the proposal is STAND ASIDE. Levels use ATR: invalidation is 1.5 ATR from entry and the target is 3 ATR away. These are placeholders, not tested settings.\n\n"
          "BIS-05 does not allow invented weights. Until a fusion model is validated, evidence is reconciled in words, with each reason written down.")

    fix = {1: "Correct the data and run the session again", 2: "Refresh the data", 3: "Find the calculation error", 4: "Remove the duplicate or repeat the analysis", 5: "Investigate which source is right", 6: "Show no probability, or stand aside if a model is required", 7: "Define the levels, or stand aside", 8: "Correct the report"}
    write(8, "06-gates", "Eight decision gates", "The gates run after the CEO engine proposes and before anything is released.\n\n" + table(["Code", "Gate", "Question", "Clean demo result", "If it fails"],
          [(g["code"], f"**{g['name']}**", g["question"], r["status"].capitalize(), fix[g["id"]]) for g, r in zip(S["gates"], RUN.gates)])
          + "\n\n## The rule\n\n```mermaid\nflowchart LR\n    A[Proposal] --> B{Any critical failure?}\n    B -->|No| C[Release BUY, SELL<br/>or STAND ASIDE]\n    B -->|Yes| D[STAND ASIDE<br/>and state the reason]\n```\n\n"
          "## G06 without a probability model\n\nBIS-07 says a missing model must not block a sound conditional call by itself, unless the owner's approved policy requires one.\n\n| Setting | G06 result | What may be released |\n|---|---|---|\n| V1.0 default | LIMITED | A conditional BUY or SELL marked \"not validated\", or STAND ASIDE |\n| Owner requires a model | FAIL | STAND ASIDE |\n\nNo percentage is ever invented under either setting.\n\n## Possible results\n\nPASS, LIMITED, FAIL, NOT EXECUTED or NOT APPLICABLE. A gate that was not run must never be shown as passed, and gate results are never averaged into one score. BIS-05 writes \"PASS WITH LIMITATIONS\" where BIS-06 and BIS-07 write LIMITED. This repository uses LIMITED.")

    write(9, "14-report", "Six-page intelligence report", "\n\n".join(f"## Page {p['id']}: {p['name']}\n\n{p['content']}." for p in S["report_pages"])
          + "\n\n## Rules for the report\n\n- Show the time of every important number.\n- List missing data. Do not hide it.\n- Label the last close of a closed market.\n- Write \"Probability: unavailable\" until a model is validated.\n- Give the reason whenever the decision is STAND ASIDE.\n\n"
          "## Not included\n\nFTMO account calculations, position sizing, leverage and automated trading.\n\nThe walkthrough prints the page outline. The [sample report](../sample-report/README.md) shows all six finished pages with made-up data.")

    parts = ["Every formula has a plain explanation and a worked example. The answers are calculated by [`formulas.py`](../../bis_walkthrough/formulas.py) using the code in [`models.py`](../../bis_walkthrough/models.py). All example numbers are made up.",
             table(["#", "Formula", "In one line"], [(i, f["name"], f["plain"].replace("|", "\\|")) for i, f in enumerate(FORMULAS, 1)])]
    group = None
    for i, f in enumerate(FORMULAS, 1):
        if f["group"] != group:
            group = f["group"]
            parts.append(f"## {group}")
        parts.append(f"### {i}. {f['name']}\n\n```math\n{f['math']}\n```\n\n{f['means']}\n\n- **Example:** {example(f)}\n- **Used by:** Engine {f['engine']}; {f['used_by'][0].lower() + f['used_by'][1:] if f['used_by'].startswith('Analyst') else f['used_by']}\n- **Watch out:** {f['care']}")
    parts.append("## The rule that joins them\n\nA three-outcome forecast must always add up to 100%:\n\n```math\nP_{bullish}+P_{bearish}+P_{neutral}=1\n```\n\nFormulas 7 and 18 need settings learned from history. Until that is done and tested, BIS reports probability as unavailable.\n\nWant every formula? See the [registry](12-formula-registry.md).")
    write(10, "15-formulas", "Twenty formulas in five groups", "\n\n".join(parts))

    index = ["[← Home](../../README.md) · **Source index** · [1. System layers →](01-system-layers.md)", "# Source files",
             "This is the main file. It lists every part of BIS, with one sub-file for each part. Open them in order or go straight to what you need.",
             "![File map](../images/10-file-map.svg)",
             table(["#", "Sub-file", "What it lists"], [(i, f"[{t}]({n}.md)", c) for i, (n, t, c) in enumerate(SOURCES, 1)]),
             "## Where the information comes from\n\n| File | Purpose |\n|---|---|\n| [`config/system.json`](../../config/system.json) | Layers, commands, roles, engines, gates and statuses |\n| [`config/instruments.json`](../../config/instruments.json) | The 80 instruments |\n| [`bis_walkthrough/formulas.py`](../../bis_walkthrough/formulas.py) | The 20 formulas and their examples |\n| [`config/modules.json`](../../config/modules.json) | Module summaries, data routes and test names |\n| [`config/formula_registry.json`](../../config/formula_registry.json) | All 107 registered formulas |\n| [`config/workflow.json`](../../config/workflow.json) | The 23 steps, repair routes and states |\n| [Original specification](original-specification.md) | The design before V1.0, kept for history. Where it differs, V1.0 wins |\n\nThese 15 sub-files are generated from those sources by `python tools/build_visuals.py`. Edit the sources, not the sub-files."]
    (ROOT / "docs/source/README.md").write_text("\n\n".join(index) + "\n", encoding="utf-8")


def build():
    for step in (file_map, instruments, integrations, ceo, report, formula_map, page1, page2, page3, page4, page5, sources):
        step()
