"""Draw the V1.0 module, record, history and test visuals, and write their pages."""

from bis_walkthrough import load_config
from build_extras import table, write
from build_visuals import COLOR, INK, LINE, MUTED, NAVY, PALE, ROOT, S, TINT, WHITE, Svg

M = load_config("modules")
MODULES = M["modules"]
REG = load_config("formula_registry")
AMBER = "#f0a030"
FLOW = load_config("workflow")


def workflow():
    v = Svg("20-master-workflow", 1000, 760, "The 23 steps of Stage 03, T00 to T22", "One path runs from the owner's authorization through preparation, analysis, decision, publication and storage, and ends with the owner.")
    v.head("Stage 03, step by step: T00 to T22", "Follow the yellow ball. BIS-07 runs these 23 steps in order and skips none.")
    x = 32
    for p in FLOW["phases"]:
        v.rect(x, 92, 14, 14, COLOR[p["color"]], COLOR[p["color"]], 4)
        n = sum(s["phase"] == p["name"] for s in FLOW["steps"])
        v.text(x + 22, 104, f"{p['name']} ({n})", 14, INK, 650)
        x += 130
    tone = {p["name"]: p["color"] for p in FLOW["phases"]}
    def spot(i):
        row, col = divmod(i, 6)
        return 32 + (col if row % 2 == 0 else 5 - col) * 159, 128 + row * 154
    path = "M" + "L".join(f"{spot(i)[0] + 70} {spot(i)[1] + 56}" for i in range(24))
    v.arrow(path, head=False)
    for i in range(23):
        a, b = spot(i), spot(i + 1)
        if a[1] != b[1]:
            v.arrow(f"M{a[0] + 70} {a[1] + 112}V{b[1] - 2}")
        else:
            v.arrow(f"M{a[0] + 141} {a[1] + 56}H{b[0] - 2}" if b[0] > a[0] else f"M{a[0] - 1} {a[1] + 56}H{b[0] + 143}")
    for i, s in enumerate(FLOW["steps"]):
        x, y = spot(i)
        c = tone[s["phase"]]
        key = s["makes"] in ("I1", "D1", "Q2", "Final PDF")
        v.rect(x, y, 141, 112, COLOR[c] if key else TINT[c], COLOR[c], sw=2.5 if key else 1.5)
        v.text(x + 12, y + 26, s["code"], 16, WHITE if key else COLOR[c], 750)
        v.text(x + 129, y + 25, s["module"], 11, WHITE if key else MUTED, 600, "end")
        v.lines(x + 12, y + 50, s["short"], 16, 14, WHITE if key else INK, 18, 650)
        if s["makes"]:
            v.text(x + 12, y + 99, "Makes " + s["makes"], 12, "#ffe2b0" if key else COLOR[c], 700)
    x, y = spot(23)
    v.rect(x, y, 141, 112, NAVY, NAVY)
    v.lines(x + 70, y + 40, "Satender Kumar makes the real decision", 16, 14, WHITE, 20, 700, "middle")
    v.pulse(path, AMBER, 24)
    v.save()


def recovery():
    v = Svg("21-recovery", 1000, 780, "Repair only what broke", "Nine kinds of failure, the repair for each and the module it returns to, followed by the retry limit and four kinds of market change.")
    v.head("Repair only what broke", "A local fault goes back to one module. It never restarts the whole run.")
    for x, name in ((32, "WHAT WENT WRONG"), (330, "THE REPAIR"), (748, "WHO REPAIRS IT")):
        v.text(x + 14, 112, name, 13, MUTED, 750)
    colors = {"BIS-02": "purple", "BIS-03": "teal", "BIS-04": "orange", "BIS-05": "indigo", "BIS-06": "blue", "BIS-07": "slate"}
    for i, r in enumerate(FLOW["recovery"]):
        y = 124 + i * 44
        c = colors.get(r["to"], "slate")
        v.rect(32, y, 264, 36, TINT["red"], COLOR["red"], 8, 1.2)
        v.text(46, y + 23, r["problem"], 14, INK, 650)
        v.arrow(f"M296 {y + 18}H328")
        v.rect(330, y, 384, 36, WHITE, LINE, 8)
        v.text(344, y + 23, r["fix"], 14)
        v.arrow(f"M714 {y + 18}H746")
        v.rect(748, y, 220, 36, TINT[c], COLOR[c], 8)
        v.text(762, y + 23, r["to"], 14, COLOR[c], 750)
        v.pulse(f"M296 {y + 18}H746", AMBER, 3.6, i * .4)
    v.text(32, 552, "Retries have a limit", 17, INK, 750)
    for i, (a, b) in enumerate((("1. Main method", "Try it"), ("2. One retry", "If it may be a brief fault"), ("3. Backup", "Try an approved alternative"), ("4. Stop", "Record what is missing"))):
        x = 32 + i * 239
        v.rect(x, 564, 219, 62, TINT["blue"], COLOR["blue"])
        v.text(x + 14, 590, a, 15, COLOR["blue"], 750)
        v.text(x + 14, 611, b, 13)
        if i < 3:
            v.arrow(f"M{x + 219} 595H{x + 237}")
    v.text(32, 664, "If the market moves before the report is frozen (T12 and T13)", 17, INK, 750)
    for i, (a, b, d, c) in enumerate(FLOW["changes"]):
        x = 32 + i * 239
        v.rect(x, 676, 219, 86, TINT[c], COLOR[c])
        v.text(x + 14, 701, a, 15, COLOR[c], 750)
        v.text(x + 14, 723, b, 13, MUTED)
        v.text(x + 14, 745, d, 13, INK, 650)
    v.save()


def modules():
    v = Svg("16-modules", 1000, 690, "Seven modules in three stages", "Satender Kumar unlocks three stages. BIS-01 makes Repository A. BIS-02 and BIS-03 make Repository B and Q1. BIS-04 to BIS-07 make I1, D1, Q2 and the PDF.")
    v.head("Seven modules, three stages, one owner", "Nothing moves to the next stage until Satender Kumar unlocks it.")
    v.rect(32, 96, 936, 54, NAVY, NAVY)
    v.text(500, 129, "SATENDER KUMAR · SYSTEM OWNER & CEO", 17, WHITE, 750, "middle")
    for st, (x, w) in zip(S["stages"], ((32, 212), (264, 212), (496, 472))):
        color = ("blue", "teal", "purple")[st["id"] - 1]
        mid = x + w / 2
        v.arrow(f"M{mid} 150V186")
        v.pulse(f"M{mid} 150V185", AMBER, 2, st["id"] * .4)
        v.text(mid + 12, 173, "unlocks", 12, MUTED)
        v.rect(x, 188, w, 372, TINT[color], COLOR[color])
        v.text(mid, 214, f"STAGE 0{st['id']}", 15, COLOR[color], 750, "middle")
        v.lines(mid, 234, st["name"], 30 if w < 300 else 60, 13, INK, 17, 600, "middle")
        for j, m in enumerate(m for m in MODULES if m["stage"] == st["id"]):
            mx = x + 14 + (j % 2) * 226 if w > 300 else x + 14
            my = 276 + (j // 2 if w > 300 else j) * 138
            v.rect(mx, my, 184 if w < 300 else 216, 122, WHITE, COLOR[m["color"]])
            v.text(mx + 14, my + 26, m["code"], 15, COLOR[m["color"]], 750)
            v.lines(mx + 14, my + 48, m["name"], 22 if w < 300 else 27, 14, INK, 18, 650)
            made = {1: "Repository A", 2: "Repository B", 3: "Q1", 4: "I1", 5: "D1", 6: "Six-page PDF", 7: "Q2 and control"}[m["id"]]
            v.text(mx + 14, my + 106, "Makes: " + made, 13, COLOR[m["color"]], 700)
    v.arrow("M136 398V480H262", head=True)
    v.pulse("M136 398V480H262", AMBER, 4)
    v.arrow("M356 398V412")
    v.arrow("M462 475H494")
    v.pulse("M462 475H494", AMBER, 2)
    v.arrow("M726 337H734")
    v.text(136, 512, "Your research and", 13, MUTED, 400, "middle")
    v.text(136, 530, "its sources stay unchanged", 13, MUTED, 400, "middle")
    v.rect(32, 582, 936, 78, TINT["orange"], COLOR["orange"])
    v.text(500, 613, "BUY · SELL · STAND ASIDE is research, not an order.", 17, COLOR["orange"], 750, "middle")
    v.text(500, 638, "BIS never places a trade, sizes a position or uses leverage. The final decision stays with the owner.", 14, INK, 400, "middle")
    v.save()


def records():
    v = Svg("17-evidence-records", 1000, 560, "How evidence becomes a report", "Repository A and Repository B feed Q1. Q1 becomes I1, then D1, then Q2, then the six-page PDF. Later work never changes an earlier record.")
    v.head("Six records carry the evidence", "Each record is sealed before the next one starts. A correction makes a new version.")
    colors = {"A": "blue", "B": "purple", "Q1": "teal", "I1": "orange", "D1": "indigo", "Q2": "slate"}
    spots = {"A": (32, 104), "B": (32, 252), "Q1": (284, 178), "I1": (524, 178), "D1": (764, 178), "Q2": (764, 372)}
    for r in S["records"]:
        x, y = spots[r["code"]]
        c = COLOR[colors[r["code"]]]
        v.rect(x, y, 204, 130, TINT[colors[r["code"]]], c)
        v.text(x + 16, y + 40, r["code"] if len(r["code"]) > 1 else "Repository " + r["code"], 26 if len(r["code"]) > 1 else 19, c, 750)
        v.text(x + 188, y + 28, r["made_by"], 12, MUTED, 600, "end") if len(r["code"]) > 1 else v.text(x + 16, y + 60, "Made by " + r["made_by"], 12, MUTED, 600)
        short = {"A": "Your own research", "B": "Independent research", "Q1": "Checked data, all numbers", "I1": "Nine reports, three reviews", "D1": "One sealed decision", "Q2": "Frozen for publication"}[r["code"]]
        v.lines(x + 16, y + (86 if len(r["code"]) == 1 else 72), short, 20, 14, INK, 19, 600)
    paths = ("M236 169H260V220H282", "M236 317H260V266H282", "M488 243H522", "M728 243H762", "M866 308V370", "M764 437H730")
    for i, p in enumerate(paths):
        v.arrow(p)
        v.pulse(p, AMBER, 2.4, i * .35)
    v.rect(524, 372, 204, 130, NAVY, NAVY)
    v.tile("doc", 540, 388, "blue")
    v.text(592, 414, "PDF", 24, WHITE, 750)
    v.text(540, 456, "Six A4 pages", 15, WHITE, 650)
    v.text(540, 478, "Every number matches Q2", 13, PALE)
    v.text(32, 432, "Why seal each step?", 17, INK, 750)
    v.lines(32, 458, "If a number is ever questioned, you can walk back from the PDF to the exact source and time it came from.", 54, 15, MUTED, 22)
    v.save()


def history():
    v = Svg("18-history", 1000, 600, "BIS version history", "Ten design milestones from V0.1 to V1.0, followed by seven planned versions up to V2.0.")
    v.head("From one prompt to a full system", "Design milestones reported by Satender Kumar, 25 December 2026.")
    path = "M128 160H968V280H128"
    v.arrow(path)
    v.pulse(path, AMBER, 10)
    for i, (n, name) in enumerate(S["versions"]):
        x = 128 + (i if i < 5 else 9 - i) * 184
        y = 160 if i < 5 else 280
        last = i == 9
        v.parts.append(f'<circle cx="{x}" cy="{y}" r="{27 if last else 23}" fill="{COLOR["orange" if last else "blue"]}" stroke="{WHITE}" stroke-width="3"/>')
        v.text(x, y + 5, n, 14, WHITE, 750, "middle")
        v.lines(x, y + 46, name, 21, 13, INK, 16, 650, "middle")
    v.text(32, 376, "Planned next", 17, INK, 750)
    v.arrow("M40 432H960")
    v.pulse("M40 432H960", AMBER, 8)
    for i, (n, name) in enumerate(S["next_versions"]):
        x = 90 + i * 136
        c = "teal" if i < 6 else "purple"
        v.rect(x - 35, 414, 70, 36, TINT[c], COLOR[c], 18)
        v.text(x, 437, n, 14, COLOR[c], 750, "middle")
        v.lines(x, 474, name, 16, 13, INK, 17, 500, "middle")
    v.text(500, 576, "These labels describe design milestones. They are not Git commits, and no dates are set for later versions.", 13, MUTED, 400, "middle")
    v.save()


def tests():
    v = Svg("19-tests", 1000, 640, "Forty-six checks at four points", "15 computing tests, 15 agent tests, 8 decision gates and 8 publication gates.")
    v.head("46 checks at four points", "A check that was not run must say NOT EXECUTED. It never counts as a pass.")
    cols = (("BIS-03", "Computing", [f"T{i:02} {n}" for i, n in enumerate(M["computing_tests"], 1)], "teal"),
            ("BIS-04", "Analysts", [f"AT{i:02} {n}" for i, n in enumerate(M["agent_tests"], 1)], "orange"),
            ("BIS-05", "Decision", [f"{g['code']} {g['name']}" for g in S["gates"]], "indigo"),
            ("BIS-06", "Publication", [f"P{i:02} {n}" for i, n in enumerate(M["publication_gates"], 1)], "blue"))
    for i, (code, name, items, c) in enumerate(cols):
        x = 32 + i * 238
        v.rect(x, 98, 222, 516, TINT[c], COLOR[c])
        v.text(x + 16, 128, f"{code} · {name}", 15, COLOR[c], 750)
        v.text(x + 206, 128, len(items), 17, COLOR[c], 750, "end")
        for j, t in enumerate(items):
            y = 142 + j * 31
            v.rect(x + 10, y, 202, 26, WHITE, LINE, 6, 1)
            v.text(x + 20, y + 18, t, 12, INK, 550)
        if i < 3:
            v.arrow(f"M{x + 222} 124H{x + 236}")
    v.save()


# ---------------------------------------------------------------- pages

def bullets(items):
    return "\n".join(f"- {x}" for x in items)


def slug(m):
    return m["code"].lower() + "-" + "".join(ch if ch.isalnum() else "-" for ch in m["name"].lower().replace("&", "and").replace(" ", "-"))


def module_pages():
    folder = ROOT / "docs" / "modules"
    folder.mkdir(exist_ok=True)
    for i, m in enumerate(MODULES):
        left = f"[← {MODULES[i - 1]['code']}]({slug(MODULES[i - 1])}.md)" if i else "[← All modules](README.md)"
        right = f"[{MODULES[i + 1]['code']} →]({slug(MODULES[i + 1])}.md)" if i < 6 else "[All modules →](README.md)"
        nav = f"{left} · **Module {m['id']} of 7** · {right}"
        extra = ""
        if m["id"] == 1:
            extra = "\n## The 20 evidence families\n\n" + table(["#", "Family", "#", "Family"], [(a + 1, M["evidence_families"][a], a + 11, M["evidence_families"][a + 10]) for a in range(10)]) + "\n\nBIS-02 uses the same 20 families for independent research.\n"
        if m["id"] == 2:
            extra = "\n## Where each kind of data comes from\n\n" + table(["Need", "First choice", "Backup"], M["routes"]) + "\n"
        if m["id"] == 3:
            extra = "\n## The 15 validation gates\n\n" + table(["Code", "Gate", "It rejects", "In the walkthrough"], [(f["code"], f["name"], f["rejects"], "Yes" if f["in_code"] else "Not yet") for f in S["firewall"]]) + "\n\nSee also the [formula registry](../source/12-formula-registry.md).\n"
        if m["id"] == 4:
            extra = "\n## The team\n\n" + table(["Code", "Mandate", "Main formulas", "Reports to"], [(a["code"], a["mandate"], a["formulas"], d["manager_code"] + ", " + d["manager"]) for d in S["departments"] for a in d["analysts"]]) + "\n"
        if m["id"] == 5:
            extra = "\n## The eight gates\n\n" + table(["Code", "Gate", "Question"], [(g["code"], g["name"], g["question"]) for g in S["gates"]]) + "\n"
        if m["id"] == 6:
            extra = "\n## The six pages\n\n" + table(["#", "Page", "Contents"], [(p["id"], p["name"], p["content"]) for p in S["report_pages"]]) + "\n\n[See the finished sample report](../sample-report/README.md).\n"
        if m["id"] == 7:
            extra = ("\n## The 23 steps\n\n![T00 to T22](../images/20-master-workflow.svg)\n\n" + table(["Step", "Module", "What happens", "Makes"], [(f"**{s['code']}**", s["module"], s["detail"], s["makes"]) for s in FLOW["steps"]])
                     + "\n\n## Ten checks before it starts\n\n" + "\n".join(f"{n}. {x}" for n, x in enumerate(FLOW["readiness"], 1))
                     + "\n\nEach one is marked READY, LIMITED, UNAVAILABLE, NOT APPLICABLE or BLOCKED. A missing extra does not stop the work. A missing essential does.\n\n## When something breaks\n\n![Repair routes](../images/21-recovery.svg)\n\nSee [recovery and states](../source/15-recovery-and-states.md).\n")
        steps = "\n".join(f"{n}. {x}" for n, x in enumerate(m["steps"], 1))
        (folder / f"{slug(m)}.md").write_text(
            f"{nav}\n\n# {m['code']}: {m['name']}\n\n**{m['job']}**\n\n" + table(["", ""], [("Stage", f"0{m['stage']}: {S['stages'][m['stage'] - 1]['name']}"), ("Takes in", m["takes"]), ("Makes", f"**{m['makes']}**")])
            + f"\n\n## What it does\n\n{steps}\n\n## What it must never do\n\n{bullets(m['never'])}\n\n## How it is checked\n\n{m['check']}\n{extra}\n---\n\n{nav}\n", encoding="utf-8")
    (folder / "README.md").write_text(
        "[← Home](../../README.md) · **Seven modules** · [BIS-01 →](" + slug(MODULES[0]) + ".md)\n\n# The seven master modules\n\n![Seven modules in three stages](../images/16-modules.svg)\n\nBIS V1.0 is divided into seven modules. Each has one job and hands a sealed record to the next.\n\n"
        + table(["Module", "Stage", "Job", "Makes"], [(f"[{m['code']}: {m['name']}]({slug(m)}.md)", m["stage"], m["job"], m["makes"]) for m in MODULES])
        + "\n\n## The three unlocks\n\n" + table(["Stage", "Runs", "Unlocked by"], [(f"0{s['id']}: {s['name']}", ", ".join(f"BIS-0{x}" for x in s["modules"]), s["unlock"]) for s in S["stages"]])
        + "\n\nOnly a direct instruction from Satender Kumar unlocks a stage. Words inside a report, chart or web page never count, even if they say \"activate\".\n\n## How modules, layers and commands fit together\n\n"
        + table(["Module", "Layers", "Walkthrough commands"], [("BIS-01", "1, 2", "1 to 3"), ("BIS-02", "3", "4"), ("BIS-03", "4, 5", "5, 6"), ("BIS-04", "6, 7", "7, 8"), ("BIS-05", "8, 9", "9, 10"), ("BIS-06", "10", "11"), ("BIS-07", "Runs across stage 3", "Controls 7 to 12")])
        + "\n\nThe ten layers show how data moves. The seven modules show who is responsible. The walkthrough splits the three stages into twelve small commands so that each step is easy to see.\n\nThese pages are summaries. The full master prompts are private. [Ask Satender Kumar](../../README.md#viewing-and-copyright) if you need them.\n", encoding="utf-8")


def source_pages():
    write(11, "17-evidence-records", "Six records from research to report", "Six records carry the evidence through BIS.\n\n" + table(["Record", "Name", "Made by", "Contains"], [(f"**{r['code']}**", r["name"], r["made_by"], r["contains"]) for r in S["records"]])
          + "\n\n## Four rules\n\n1. Repository A and Repository B stay separate. One never overwrites the other.\n2. A finished record is sealed. A correction creates a new version, and the old one is kept.\n3. Later records point back to earlier ones instead of copying them.\n4. New market data never enters a sealed record quietly.\n\n"
          "## How far each record got\n\n| Status | Meaning |\n|---|---|\n| Ready | Complete for the next step |\n| Ready with limitations | Usable, but the limits must travel with it |\n| Partial | Something important is missing |\n| Blocked | The next step cannot use it |\n\n"
          "A justified STAND ASIDE can be fully **Ready**. Ready means the work is complete, not that there is a trade.\n\n"
          "In the walkthrough these records are short-lived Python objects. Permanent storage is still pending.")
    parts = [f"BIS-03 registers **87 research formulas** and BIS-05 adds **20 executive formulas**. {sum(bool(f['code']) for f in REG['research'])} of the 87 have working code in this repository. A registered formula is a definition. It is not proof that a method predicts Bitcoin.\n\nNew to this? Start with the [20 explained formulas](10-formulas.md)."]
    esc = lambda t: t.replace("|", "\\|")
    for g in dict.fromkeys(f["group"] for f in REG["research"]):
        parts.append(f"## {g}\n\n" + table(["ID", "Name", "Formula", "In plain words", "Code"], [(f["id"], f["name"], f"`{esc(f['formula'])}`", f["meaning"], f"`{f['code']}`" if f["code"] else "") for f in REG["research"] if f["group"] == g]))
    parts.append("## Executive formulas\n\nThese are used by the CEO engine. Most repeat a research formula under an executive number.\n\n" + table(["ID", "Name", "Formula", "Same as", "Code"], [(f["id"], f["name"], f"`{esc(f['formula'])}`", f["same_as"] or "New", f"`{f['code']}`" if f["code"] else "") for f in REG["executive"]]))
    parts.append("Functions named under Code are in [`models.py`](../../bis_walkthrough/models.py).")
    write(12, "15-formulas", "Formula groups", "\n\n".join(parts))
    write(13, "19-tests", "46 checks at four points", "V1.0 defines 46 checks. They cover the calculations, the analysts, the decision and the finished PDF. The 15 data gates, V01 to V15, are listed separately in [BIS-03](../modules/" + slug(MODULES[2]) + ".md).\n\n"
          + "## BIS-03: 15 computing tests\n\n" + ", ".join(f"T{i:02} {n}" for i, n in enumerate(M["computing_tests"], 1)) + ".\n\n## BIS-04: 15 analyst tests\n\n" + ", ".join(f"AT{i:02} {n}" for i, n in enumerate(M["agent_tests"], 1))
          + ".\n\n## BIS-05: 8 decision gates\n\nSee [Decision gates](08-decision-gates.md).\n\n## BIS-06: 8 publication gates\n\n" + ", ".join(f"P{i:02} {n}" for i, n in enumerate(M["publication_gates"], 1))
          + ".\n\n## What has been run\n\n| Item | State |\n|---|---|\n| Eight decision gates | Run in the walkthrough with made-up data |\n| This repository's own automatic tests | Run on every update |\n| T01 to T15, AT01 to AT15 and P01 to P08 on the real system | NOT EXECUTED |\n| End-to-end integration test | Pending |\n| Earlier audit of the Quant Terminal, 32 checks | Reported by the owner. The results are not in this repository |")


def flow_pages():
    parts = ["BIS-07 controls Stage 03. It is not an analyst or a manager, and it never changes the decision. It makes each module start in the right order with the right inputs."]
    for p in FLOW["phases"]:
        parts.append(f"## {p['name']}\n\n{p['job']}.\n\n" + table(["Step", "Module", "What happens", "Makes"], [(f"**{s['code']}**", s["module"], s["detail"], f"**{s['makes']}**" if s["makes"] else "") for s in FLOW["steps"] if s["phase"] == p["name"]]))
    parts.append("## How the walkthrough follows it\n\n" + table(["Walkthrough command", "Steps"], [("7. Activate nine specialists", "T06"), ("8. Activate three managers", "T07, T08"), ("9. Activate CEO intelligence", "T09"), ("10. Validate final decision", "T10 to T14, without the market review"), ("11. Generate six-page PDF", "T15 to T20, page outline only"), ("12. Archive session", "T21, T22")])
                 + "\n\nT00 to T05 recover and refresh stored data. The walkthrough has no stored data, so it does not simulate them. The full sequence has not yet been run on real data.")
    write(14, "20-master-workflow", "The 23 steps, T00 to T22", "\n\n".join(parts))
    write(15, "21-recovery", "Nine repair routes, a retry limit and four kinds of change", "One small fault should never restart the whole system. BIS-07 sends it to the one module that can repair it.\n\n## Nine repair routes\n\n"
          + table(["What went wrong", "Repair", "Returns to"], [(r["problem"], r["fix"], r["to"]) for r in FLOW["recovery"]])
          + "\n\nThe last column follows each module's job in BIS-01 to BIS-07.\n\n## When the market moves before publication\n\n" + table(["Change", "Meaning", "Action"], [(f"**{a}**", b, d) for a, b, d, _ in FLOW["changes"]])
          + "\n\nBIS-07 sets no fixed percentage for a material change. It depends on the regime, the horizon and the plan.\n\n## After Q2 is frozen\n\nNothing in the report may change: not the price, the analysts' views, the entry, the stop, the targets or the decision. A serious error goes back to its module, and a new Q2 version is made.\n\n## The 25 system states\n\nBIS always knows where it is. If it stops, it resumes from the last completed state.\n\n"
          + table(["Stage", "States"], [("01", ", ".join(FLOW["states"][:3])), ("02", ", ".join(FLOW["states"][3:8])), ("03", ", ".join(FLOW["states"][8:22])), ("Any", ", ".join(FLOW["states"][22:]))])
          + "\n\nPARTIAL and BLOCKED must name the part that is missing.")


def report_page():
    body = ["[← Home](../../README.md) · **Sample report** · [Report rules →](../source/09-reports.md)\n\n# Sample six-page report\n\nThis is what a finished BIS report looks like. It follows the BIS-06 layout. **Every price and result is made up**, and nothing here is a market view.\n\n"
            "Notice three things:\n\n- The result is a **conditional** BUY. The entry is not confirmed, and the probability is marked NOT VALIDATED.\n- Missing timeframes say UNAVAILABLE. The SELL card has no invented prices.\n- The alignment score and analyst support are never shown as a chance of winning.\n"]
    for p in S["report_pages"]:
        body.append(f"\n## Page {p['id']}: {p['name']}\n\n![Page {p['id']}: {p['name']}](page-{p['id']}.svg)\n")
    body.append("\nThe pages are drawn by [`tools/build_report.py`](../../tools/build_report.py) from the walkthrough's results.\n")
    (ROOT / "docs/sample-report/README.md").write_text("".join(body), encoding="utf-8")


def build():
    for step in (modules, records, history, tests, workflow, recovery, module_pages, source_pages, flow_pages, report_page):
        step()
