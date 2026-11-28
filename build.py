#!/usr/bin/env python3
"""The World in One Day - Friday 27 November 2026 (dark edition).

Generates page.html (1024x1024, inline SVG art, real HTML text), renders it
with headless Chromium to entry.png, then reads the page's own layout report
and asserts the layout law.  Python 3 standard library only.
"""

import json
import os
import re
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "page.html")
SHOT = os.path.join(HERE, "entry.png")
CHROME = "/home/hermes/.cache/ms-playwright/chromium-1148/chrome-linux/chrome"

W = H = 1024

# ---------------------------------------------------------------- palette
GROUND = "#0d1526"
TEXT = "#f4ecdc"
GOLD = "#d8a94a"
SLATE = "#16213a"
DEEP = "#08101d"
ROSE = "#e0655d"

# ---------------------------------------------------------------- stories
# num, region, place, headline, dek, label ('' = plain Friday)
STORIES = [
    dict(num=1, region="MIDDLE EAST", place="GULF OF OMAN",
         headline="US disables blockade runner Pacific Archer",
         dek=("US forces disable the Palau-flagged carrier running the Bandar "
              "Abbas blockade: the sixth ship since July, 158 redirected."),
         label="FRIDAY"),
    dict(num=2, region="EUROPE", place="BRUSSELS",
         headline="Summit collapses without a deal",
         dek=("After 12+ hours the summit ends early Friday with no deal on "
              "the 2028-2034 budget or Ukraine financing."),
         label="OPENED THU - COLLAPSED FRI"),
    dict(num=3, region="AMERICAS", place="NEW YORK",
         headline="Wall Street caps its best week since April 2025",
         dek=("Dow +1.18% to 50,774.94, S&P 500 +1.60% to 7,297.49, Nasdaq "
              "+2.31% to 24,129.50 in a shortened Black Friday session. The "
              "week: S&P +5.6%, Nasdaq +6.7%. Nvidia closes +0.8% at $150.49 "
              "after an intraday 3% dip."),
         label="FRIDAY"),
    dict(num=4, region="ASIA", place="SHANGHAI",
         headline="China stocks leap 4.2%, best in two years",
         dek=("The CSI 300 jumps 4.2% after a State Council meeting under Li "
              "Qiang urges state-backed investment; a chip index soars 17.6%."),
         label="FRIDAY"),
    dict(num=5, region="OCEANIA", place="WELLINGTON",
         headline="Coalition falls one seat short",
         dek=("The final count leaves the governing coalition on 65 of 130 "
              "seats, one short of the 66 needed. The Opportunity Party, new "
              "to parliament with 7 seats, holds the balance and has not "
              "chosen a side."),
         label="FRIDAY FINAL COUNT"),
    dict(num=6, region="EUROPE", place="UKRAINE",
         headline="155 drones; Zelensky warns of a bigger strike",
         dek=("83 jet-powered Shaheds; defences down 110 and strikes hit 27 "
              "locations. Estonia warns; NATO jets scramble."),
         label="OVERNIGHT, REPORTED FRI"),
    dict(num=7, region="MIDDLE EAST", place="GAZA",
         headline="Ten killed; third senior Hamas figure",
         dek=("Strikes kill 10 Palestinians, hospital officials say, including "
              "Khaled Abu Nada in Deir al-Balah, the third senior figure since "
              "Tuesday."),
         label="THURSDAY 26 NOV"),
    dict(num=8, region="AFRICA", place="MOMBASA",
         headline="Cult leader guilty over 123 deaths",
         dek=("A Kenyan court finds Paul Mackenzie guilty of the manslaughter "
              "of 123 followers told to starve themselves to meet Jesus."),
         label="FRIDAY VERDICT"),
    dict(num=9, region="AMERICAS", place="OTTAWA",
         headline="Top court upholds Quebec's Bill 21",
         dek=("Canada's Supreme Court upholds the ban on religious symbols for "
              "public servants; rights groups warn it targets minorities."),
         label="FRIDAY"),
    dict(num=10, region="AFRICA", place="GENEVA / UN",
         headline="UN names 16 hunger hotspots",
         dek=("FAO and WFP warn food insecurity will worsen in 16 hotspots "
              "through May, with famine risk in parts of Sudan and South "
              "Sudan."),
         label="FRIDAY REPORT"),
    dict(num=11, region="AFRICA", place="DR CONGO",
         headline="Ebola passes 12,000 cases",
         dek=("12,021 confirmed infections and 5,904 deaths in Thursday's "
              "ministry data, while fighting in Ituri forces responders out "
              "of the field."),
         label="THURSDAY 26 NOV DATA"),
    dict(num=12, region="EUROPE", place="MADRID",
         headline="Campaign ends; Spain votes Sunday",
         dek=("The Socialists vow to defy the polls: PP 29.5%, PSOE 27.2% in "
              "the final poll. Vox could enter government for the first time "
              "since Franco."),
         label="FRIDAY"),
    dict(num=13, region="ASIA", place="KARACHI",
         headline="Collapse toll rises to seven",
         dek=("Rescuers pull more bodies from the Baloch Colony building "
              "collapse; the toll reaches seven, with 14 still missing."),
         label="FRIDAY"),
    dict(num=14, region="AMERICAS", place="US EAST COAST",
         headline="Thanksgiving storm cuts power to 800,000",
         dek=("70 mph winds and flooding cut power to more than 800,000 "
              "customers; 1,700 flights are delayed and 400 cancelled."),
         label="THURSDAY-FRIDAY"),
    dict(num=15, region="ASIA", place="SERANG",
         headline="Compensation set for the 26 families",
         dek=("Families of the 26 Cikande fire dead get at least Rp253m "
              "(~$14,000) each through BPJS. A worker says the alarm failed "
              "two months earlier."),
         label="ANNOUNCED THU 26 NOV"),
]

# 25 briefs: num, place, text, label
BRIEFS = [
    (16, "LONDON", "A cyber incident takes UK benefit and pension sites "
     "offline.", ""),
    (17, "BERLIN", "The Bundestag passes the EUR 556bn 2027 budget, 317-260, "
     "with about EUR 210bn of new borrowing.", ""),
    (18, "TAIPEI", "A Beijing critic makes the mayoral race a cliffhanger as "
     "campaigning closes.", ""),
    (19, "SEOUL", "Six North Korean fishermen found adrift are returned home; "
     "one stays in the South.", ""),
    (20, "WASHINGTON", "Hackers breach a US Air Force cloud system; the "
     "incident is under investigation.", ""),
    (21, "PARIS", "S&P cuts France's credit-rating outlook to negative on the "
     "budget and the politics.", ""),
    (22, "LONDON", "UK net migration falls to 77,000, the lowest since 1997, "
     "from 204,000.", ""),
    (23, "ANKARA", "Erdogan completes Turkey's ratification of the Mecca "
     "Joint Defence Agreement with Pakistan and Saudi Arabia.", ""),
    (24, "CANARY IS.", "Fourteen people are found dead on a migrant boat "
     "rescued off the Canaries.", ""),
    (25, "MEXICO CITY", "Mexico complains to Washington over the DEA's "
     "trafficker tip line, calling it interference.", ""),
    (26, "NEW YORK", "Huang apologises to Nvidia, then defends his return as "
     "CEO; he testifies to the House on 1 December.", ""),
    (27, "LUSAIL", "Antonelli is fastest in Qatar Grand Prix practice, half a "
     "second clear of Russell.", ""),
    (28, "MELBOURNE", "North Melbourne win a third straight AFLW flag, "
     "beating Melbourne 44-18 in the rain.", ""),
    (29, "KAMPALA", "Uganda opens Africa's first mRNA Ebola vaccine trial as "
     "the Congo outbreak grows.", ""),
    (30, "CARACAS", "Venezuela's government weighs lifting restrictions on "
     "opposition politicians.", ""),
    (31, "HORMUZ", "The IRGC says a ship on an \"unauthorised\" route hit its "
     "mines; not independently confirmed.", "CLAIM / UNCONFIRMED"),
    (32, "TOKYO", "Core inflation runs at 2.9% in November; the Nikkei jumps "
     "2.11% to 58,712.", ""),
    (33, "BELGRADE", "Students pick chemist Saicic as their candidate for "
     "president in the 27 December vote.", ""),
    (34, "MARSEILLE", "UEFA and police open inquiries after Levski Sofia and "
     "Marseille fans clash; five in hospital.", ""),
    (35, "WALLDORF", "SAP weighs 10,000+ job cuts in an AI restructuring, "
     "Bloomberg reports.", ""),
    (36, "NORWAY", "Norse Atlantic airline files for bankruptcy.", ""),
    (37, "MARIANA TRENCH", "Scientists find the deepest explosive volcanic "
     "eruption on record, 6.5 km down.", ""),
    (38, "PARIS", "A court orders Gerard Depardieu to stand trial over a 2018 "
     "rape allegation; he denies it.", ""),
    (39, "HONG KONG", "The city marks the tower-fire anniversary with flowers "
     "and prayers for the 168 dead.", ""),
    (40, "GENEVA", "Chess: Gukesh and Sindarov draw Game 3 of their Berlin "
     "match, level at 1.5-1.5.", ""),
]

# ---------------------------------------------------------------- stat strip
STATS = [
    ("65/130", "NZ coalition seats; 66 needed"),
    ("+2.31%", "Nasdaq's Friday close, capping a +6.7% week"),
    ("155", "drones Russia fired overnight; 110 downed"),
    ("123", "deaths in the Kenyan cult verdict"),
    ("12,021", "confirmed Ebola cases in DR Congo (5,904 deaths)"),
    ("$8.8bn", "US Thanksgiving online sales, +5.1% on the year"),
]

TIMELINE = [
    ("01:59", "NZ final count published: coalition one seat short"),
    ("EARLY", "EU summit ends in Brussels without a deal"),
    ("06:24", "China stocks surge on the State Council's call"),
    ("13:53", "UK cyber incident takes benefit sites offline"),
    ("18:00", "Wall Street closes early: S&P 500 +1.60%"),
    ("23:00", "Spain's campaign ends; the country votes Sunday"),
]

DATECHECK = [
    ("Kuwait drone strike that killed two Italian Rheinmetall technicians",
     "THURSDAY 26 Nov"),
    ("Houthi strike on Saudi Aramco's Jazan refinery, one Nepali worker "
     "killed", "THURSDAY 26 Nov"),
    ("Gaza's ten dead", "THURSDAY 26 Nov strikes (carried above, labelled)"),
    ("DR Congo's 12,021-case figure", "THURSDAY 26 Nov ministry data "
     "(labelled)"),
    ("Serang compensation", "announced THURSDAY 26 Nov (labelled)"),
    ("ICJ ruling that Myanmar committed genocide against the Rohingya",
     "THU 19 Nov"),
    ("GTA VI sales claims", "the launch was Thu 19 Nov"),
]

# ---------------------------------------------------------------- regions
REGION_ORDER = ["EUROPE", "MIDDLE EAST", "ASIA", "AMERICAS", "AFRICA",
                "OCEANIA", "LATIN AMERICA"]
REGION_OF_BRIEF = {16: "EUROPE", 17: "EUROPE", 18: "ASIA", 19: "ASIA",
                   20: "AMERICAS", 21: "EUROPE", 22: "EUROPE",
                   23: "MIDDLE EAST", 24: "EUROPE", 25: "AMERICAS",
                   26: "AMERICAS", 27: "MIDDLE EAST", 28: "OCEANIA",
                   29: "AFRICA", 30: "LATIN AMERICA", 31: "MIDDLE EAST",
                   32: "ASIA", 33: "EUROPE", 34: "EUROPE", 35: "EUROPE",
                   36: "EUROPE", 37: "OCEANIA", 38: "EUROPE", 39: "ASIA",
                   40: "EUROPE"}

ALL_STORIES = []
for s in STORIES:
    ALL_STORIES.append(dict(num=s["num"], region=s["region"],
                            place=s["place"], kind="pictured"))
for n, place, text, label in BRIEFS:
    ALL_STORIES.append(dict(num=n, region=REGION_OF_BRIEF[n], place=place,
                            kind="brief"))

assert len(STORIES) == 15, "15 pictured tiles expected"
assert len(BRIEFS) == 25, "25 briefs expected"
assert len(ALL_STORIES) == 40, "40 stories expected"

NUMS = sorted(s["num"] for s in ALL_STORIES)
assert NUMS == list(range(1, 41)), "story numbers must be exactly 1..40"

COUNTS = {r: sum(1 for s in ALL_STORIES if s["region"] == r)
          for r in REGION_ORDER}
EXPECTED = {"EUROPE": 14, "MIDDLE EAST": 5, "ASIA": 7, "AMERICAS": 6,
            "AFRICA": 4, "OCEANIA": 3, "LATIN AMERICA": 1}
assert COUNTS == EXPECTED, ("region counts drifted from the numbering map: "
                            "%r" % COUNTS)
assert sum(COUNTS.values()) == 40
assert sum(COUNTS.values()) == len(ALL_STORIES)

# the three leads, in the swapped order this edition prints them
LEAD_ORDER = [3, 1, 5]
GRID_NUMS = [n for n in range(1, 16) if n not in LEAD_ORDER]
assert GRID_NUMS == [2, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

BY_NUM = {s["num"]: s for s in ALL_STORIES}


# ===================================================================== build
def chrome_args(extra):
    return [CHROME, "--headless", "--no-sandbox", "--disable-gpu",
            "--hide-scrollbars", "--window-size=1024,1024",
            "--force-device-scale-factor=1", "--virtual-time-budget=4000"] + extra


def render_png(path=SHOT):
    subprocess.run(chrome_args(["--screenshot=" + path, "file://" + PAGE]),
                   check=True, capture_output=True)
    return path


def dump_report():
    res = subprocess.run(chrome_args(["--dump-dom", "file://" + PAGE]),
                         check=True, capture_output=True, text=True)
    m = re.search(r'<pre id="layout-report">LAYOUT_JSON_BEGIN(.*?)LAYOUT_JSON_END</pre>',
                  res.stdout, re.S)
    if not m:
        raise SystemExit("layout report missing from dumped DOM")
    import html as _h
    return json.loads(_h.unescape(m.group(1)))


def png_header(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    w, h = struct.unpack(">II", head[16:24])
    size = os.path.getsize(path)
    return w, h, size


def check(rep):
    fails = []

    def ok(cond, msg):
        if not cond:
            fails.append(msg)

    # page canvas
    ok(rep["page"]["w"] == 1024 and rep["page"]["h"] == 1024,
       "page not 1024x1024: %r" % rep["page"])
    ok(rep["page"]["scrollW"] <= 1024 and rep["page"]["scrollH"] <= 1024,
       "page scrolls: %r" % rep["page"])

    # every rect inside the canvas
    for r in rep["roles"]:
        if r["w"] == 0 and r["h"] == 0:
            continue
        if r["x"] < -0.5 or r["y"] < -0.5 or r["x"] + r["w"] > 1024.5 \
                or r["y"] + r["h"] > 1024.5:
            fails.append("out of canvas: %s %r" % (r["role"], r))

    # overflow warnings
    for w in rep["warnings"]:
        fails.append("overflow: " + w)

    # numerals 1..40 exactly once
    ok(rep["numerals"] == list(range(1, 41)),
       "numerals not 1..40 exactly once: %r" % rep["numerals"])

    # pins
    ok(rep["pinCount"] == 15, "pin count %d != 15" % rep["pinCount"])
    pin_rects = [r for r in rep["roles"] if r["role"].startswith("pin-")]
    ok(len(pin_rects) == 15, "pin role count %d != 15" % len(pin_rects))
    for i in range(len(pin_rects)):
        for j in range(i + 1, len(pin_rects)):
            a, b = pin_rects[i], pin_rects[j]
            ax, ay = a["x"] + a["w"] / 2, a["y"] + a["h"] / 2
            bx, by = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
            d = ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5
            if d < 13:
                fails.append("pins %s/%s only %.1f px apart"
                             % (a["role"], b["role"], d))

    # date present
    ok(rep["hasDate"], "giant date string missing")
    ok("40 STORIES" in rep["mastCount"], "masthead does not say 40 STORIES")

    # type sizes: HTML text and every painted SVG/caption text
    for t in rep["texts"]:
        if t["fs"] < 8:
            fails.append("type below 8px: %s %.1fpx" % (t["role"], t["fs"]))
    for t in rep["painted"]:
        if t["fs"] < 7.5:
            fails.append("painted type below 7.5px: %s %.1fpx %r"
                         % (t["role"], t["fs"], t["text"]))

    # painted text geometry: inside the safe canvas and no real collisions
    for t in rep["painted"]:
        if t["x"] < 0 or t["y"] < 0 or t["x"] + t["w"] > 1018 \
                or t["y"] + t["h"] > 1018:
            fails.append("painted text out of canvas: %s %r %r"
                         % (t["role"], t["text"],
                            (t["x"], t["y"], t["w"], t["h"])))
        if "sx" in t and (t["x"] < t["sx"] - 0.5 or t["y"] < t["sy"] - 0.5
                          or t["x"] + t["w"] > t["sx"] + t["sw"] + 0.5
                          or t["y"] + t["h"] > t["sy"] + t["sh"] + 0.5):
            fails.append("painted text outside scene: %s %r"
                         % (t["role"], t["text"]))
    pt = [t for t in rep["painted"] if t["w"] > 0 and t["h"] > 0]
    for i in range(len(pt)):
        for j in range(i + 1, len(pt)):
            a, b = pt[i], pt[j]
            ox = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"])
            oy = min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"])
            if ox > 1 and oy > 1:
                fails.append("painted text overlap %s/%s (%.1fx%.1f)"
                             % (a["role"], b["role"], ox, oy))

    # text rect overlap (both axes > 1px), ignoring nesting by containment
    ts = [t for t in rep["texts"] if t["w"] > 0 and t["h"] > 0]
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            a, b = ts[i], ts[j]
            ox = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"])
            oy = min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"])
            if ox > 1 and oy > 1:
                # allow identical rects from nested wrappers
                if abs(a["x"] - b["x"]) < 0.6 and abs(a["y"] - b["y"]) < 0.6:
                    continue
                fails.append("text overlap %s/%s (%.1fx%.1f)"
                             % (a["role"], b["role"], ox, oy))
    return fails


def main():
    import bands
    html = bands.build_html()
    with open(PAGE, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote page.html (%d bytes)" % len(html))

    render_png()
    w, h, size = png_header(SHOT)
    print("entry.png: %d bytes, IHDR %dx%d" % (size, w, h))
    if (w, h) != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, not 1024x1024" % (w, h))
    if size > 1048576:
        raise SystemExit("entry.png is %d bytes, over 1 MiB" % size)

    rep = dump_report()
    print("report: %d roles, %d text boxes, %d pins, numerals=%d..%d"
          % (len(rep["roles"]), len(rep["texts"]), rep["pinCount"],
             rep["numerals"][0], rep["numerals"][-1]))
    print("warnings:", len(rep["warnings"]))
    for wmsg in rep["warnings"]:
        print("  !", wmsg)

    fails = check(rep)
    if fails:
        print("\nFAIL (%d):" % len(fails))
        for f_ in fails[:40]:
            print("  -", f_)
        raise SystemExit(1)
    print("\nall layout asserts passed")


if __name__ == "__main__":
    main()