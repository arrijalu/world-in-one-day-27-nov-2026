"""Band builders for the dark edition. Imported by build.py.

Every band is a pure function returning HTML. Artwork is inline SVG written
here; all text is real HTML text inside the #page canvas.
"""
import html as _html

from build import (GROUND, TEXT, GOLD, SLATE, DEEP, ROSE,
                   STORIES, BRIEFS, STATS, TIMELINE, DATECHECK,
                   REGION_ORDER, COUNTS, LEAD_ORDER, GRID_NUMS)

BY_NUM = {s["num"]: s for s in STORIES}

e = _html.escape


def num_badge(n, cls="tile-num"):
    return '<span class="%s">%d</span>' % (cls, n)


def label_chip(label):
    if not label:
        return ""
    low = label.lower()
    cls = "chip-day"
    if "thu" in low or "thursday" in low:
        cls = "chip-day chip-thu"
    return '<span class="%s">%s</span>' % (cls, e(label))


# ---------------------------------------------------------------- masthead
def masthead():
    chips = "".join(
        '<span class="rg"><b>%d</b>%s</span>' % (COUNTS[r], e(r))
        for r in REGION_ORDER)
    return f"""
<header id="mast" data-role="masthead">
  <div class="mast-title" data-role="mast-title">THE WORLD IN ONE DAY</div>
  <div class="mast-rule" data-role="mast-rule"></div>
  <div class="mast-meta">
    <div class="mast-strap" data-role="mast-strap">40 STORIES &middot; 7 REGIONS &middot; ONE DAY &mdash; 27 NOVEMBER 2026</div>
    <div class="chips" data-role="chips">{chips}</div>
  </div>
</header>"""


def giant_date():
    return """
<div id="date" data-role="date-band">
  <div class="date-giant" data-role="giant-date">FRIDAY 27<br>NOVEMBER 2026</div>
</div>"""


# ---------------------------------------------------------------- scenes
def scene_ny(w=414, h=74):
    """Wall Street: exchange facade with pediment, rising chart line, ticker."""
    base = h - 8
    bars = []
    vals = [0.10, 0.18, 0.14, 0.26, 0.34, 0.30, 0.44, 0.52, 0.60, 0.72, 0.80]
    span = w - 150
    bw = span / len(vals)
    for i, v in enumerate(vals):
        x = 138 + i * bw
        bh = v * (h - 40)
        bars.append(
            f'<rect x="{x+1:.1f}" y="{base-bh:.1f}" width="{bw-2.5:.1f}" '
            f'height="{bh:.1f}" fill="{"#1d2f4d" if i < len(vals)-1 else GOLD}" '
            f'opacity="{0.5 + 0.045*i:.2f}"/>')
    pts = " ".join(f"{138 + i*bw + bw/2:.1f},{base - v*(h-40):.1f}"
                   for i, v in enumerate(vals))
    ticks = []
    for i, t in enumerate(["DOW +1.18", "S&P +1.60", "NDQ +2.31"]):
        ticks.append(
            f'<rect x="{138+i*90}" y="3" width="86" height="14" fill="{DEEP}" '
            f'stroke="{GOLD}" stroke-width="0.6"/>'
            f'<text x="{181+i*90}" y="13.6" text-anchor="middle" '
            f'font-family="DejaVu Sans Mono,monospace" font-size="8" '
            f'fill="{GOLD}">{t}</text>')
    # exchange facade, left
    facade = (
        f'<rect x="10" y="30" width="112" height="{base-30}" fill="#152441" '
        f'stroke="#2a3d5e" stroke-width="0.7"/>'
        f'<polygon points="10,30 66,12 122,30" fill="#1b2c4c" stroke="#2a3d5e" stroke-width="0.7"/>'
        f'<rect x="16" y="36" width="100" height="6" fill="{DEEP}"/>'
        + "".join(f'<rect x="{x}" y="48" width="8" height="{base-56}" fill="#24395c"/>'
                  for x in range(20, 112, 13))
        + f'<rect x="52" y="{base-16}" width="20" height="16" fill="{DEEP}" '
          f'stroke="{GOLD}" stroke-width="0.6"/>'
    )
    return f"""
<svg class="scene" data-role="scene-ny" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs><linearGradient id="nysky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#101d33"/><stop offset="1" stop-color="{DEEP}"/>
  </linearGradient></defs>
  <rect width="{w}" height="{h}" fill="url(#nysky)"/>
  <path d="M0 {base} L{w} {base-4} L{w} {h} L0 {h} Z" fill="#0a1524"/>
  {facade}
  {''.join(bars)}
  <polyline points="{pts}" fill="none" stroke="{GOLD}" stroke-width="2"
            stroke-linejoin="round" stroke-linecap="round"/>
  {ticks}
</svg>"""


def scene_gulf(w=245, h=74):
    """Gulf of Oman: layered sky and sea, bulk carrier, warship, smoke.

    Drawn in a 245x96 design space and scaled to the box so the art keeps
    its proportions at any height.
    """
    DW, DH = 245, 96
    sea = "".join(
        f'<path d="M0 {66+i*7} Q{DW/2} {62+i*7} {DW} {66+i*7}" fill="none" '
        f'stroke="#22405f" stroke-width="0.9" opacity="{0.65-0.11*i:.2f}"/>'
        for i in range(4))
    return f"""
<svg class="scene" data-role="scene-gulf" width="{w}" height="{h}"
     viewBox="0 0 {DW} {DH}" preserveAspectRatio="xMidYMid slice">
  <defs><linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a1524"/><stop offset="0.62" stop-color="#152441"/>
    <stop offset="1" stop-color="#2a3d5e"/></linearGradient></defs>
  <rect width="{DW}" height="66" fill="url(#gsky)"/>
  <circle cx="{DW-34}" cy="24" r="7" fill="#e9d9b4" opacity="0.7"/>
  <rect y="64" width="{DW}" height="{DH-64}" fill="#0a1826"/>
  {sea}
  <path d="M84 78 L91 88 L176 88 L183 78 Z" fill="#1c2c47" stroke="#3c5478" stroke-width="0.7"/>
  <rect x="98" y="68" width="66" height="11" fill="#22344f"/>
  <rect x="104" y="57" width="7" height="12" fill="#2b4062"/>
  <rect x="115" y="60" width="40" height="9" fill="#26395a"/>
  <rect x="157" y="50" width="12" height="19" fill="#31496d"/>
  <rect x="159" y="53" width="7" height="4" fill="{GOLD}" opacity="0.85"/>
  <rect x="160" y="43" width="4" height="8" fill="#3a5379"/>
  <circle cx="162" cy="40" r="3.4" fill="#4a5f7d" opacity="0.5"/>
  <circle cx="165" cy="35" r="4" fill="#4a5f7d" opacity="0.3"/>
  <rect x="126" y="63" width="3.5" height="5" fill="#0e1a2b"/>
  <rect x="135" y="63" width="3.5" height="5" fill="#0e1a2b"/>
  <rect x="144" y="63" width="3.5" height="5" fill="#0e1a2b"/>
  <g opacity="0.9">
    <path d="M196 82 L203 88 L230 88 L236 82 Z" fill="#132238"/>
    <rect x="208" y="77" width="14" height="6" fill="#1a2c46"/>
    <rect x="213" y="70" width="4" height="8" fill="#1a2c46"/>
    <line x1="215" y1="70" x2="215" y2="63" stroke="#2c4467" stroke-width="0.9"/>
  </g>
  <text x="6" y="33" font-family="DejaVu Sans Mono,monospace" font-size="8"
        fill="{GOLD}" letter-spacing="0">M/V PACIFIC ARCHER</text>
</svg>"""


def scene_nz(w=245, h=74):
    """Parliament arc: 130 seat dots, 65 filled, the 66th outlined in rose."""
    import math
    DW, DH = 245, 96
    cx, cy = DW / 2, DH - 6
    r = DH - 26
    dots = []
    total = 130
    for i in range(total):
        a = math.pi - math.pi * i / (total - 1)
        x = cx + r * math.cos(a)
        y = cy - r * math.sin(a)
        if i < 65:
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{GOLD}"/>')
        elif i == 65:
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.0" fill="none" '
                        f'stroke="{ROSE}" stroke-width="1.5"/>')
        else:
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#2a3d5e"/>')
    return f"""
<svg class="scene" data-role="scene-nz" width="{w}" height="{h}"
     viewBox="0 0 {DW} {DH}" preserveAspectRatio="xMidYMid slice">
  <rect width="{DW}" height="{DH}" fill="{DEEP}"/>
  <path d="M6 {DH-6} A {r+9} {r+9} 0 0 1 {DW-6} {DH-6}" fill="none"
        stroke="#1e2f4a" stroke-width="0.7"/>
  {''.join(dots)}
  <text x="6" y="33" font-family="DejaVu Sans Mono,monospace"
        font-size="8" fill="{GOLD}" letter-spacing="0">65 / 130 &middot; NEED 66</text>
  <text x="{DW-6}" y="33" text-anchor="end" font-family="DejaVu Sans Mono,monospace"
        font-size="8" fill="{ROSE}" letter-spacing="0">ONE SEAT SHORT</text>
</svg>"""


# ---------------------------------------------------------------- leads
def lead_card(num, scene, wide=False):
    s = BY_NUM[num]
    cls = "lead wide" if wide else "lead"
    return f"""
<article class="{cls}" data-role="lead-{num}">
  <div class="lead-head">
    {num_badge(num, "lead-num")}
    <span class="lead-region">{e(s['region'])}</span>
    {label_chip(s['label'])}
  </div>
  <div class="lead-place" data-role="lead-place-{num}">{e(s['place'])}</div>
  <div class="lead-scene">{scene}</div>
  <h2 class="lead-headline" data-role="lead-headline-{num}">{e(s['headline'])}</h2>
  <p class="lead-dek" data-role="lead-dek-{num}">{e(s['dek'])}</p>
</article>"""


def lead_row():
    return f"""
<section id="leads" data-role="leads">
  {lead_card(3, scene_ny(), wide=True)}
  {lead_card(1, scene_gulf())}
  {lead_card(5, scene_nz())}
</section>"""


# ---------------------------------------------------------------- rail
def rail():
    rows = "".join(
        f'<div class="rail-item"><div class="rail-t">{e(t)}</div>'
        f'<div class="rail-d">{e(d)}</div></div>' for t, d in TIMELINE)
    return f"""
<aside id="rail" data-role="rail">
  <div class="rail-title">UTC</div>
  <div class="rail-line"></div>
  {rows}
</aside>"""


# ---------------------------------------------------------------- numbers
def numbers_panel():
    rows = "".join(
        f'<div class="stat"><div class="stat-v">{e(v)}</div>'
        f'<div class="stat-c">{e(c)}</div></div>' for v, c in STATS)
    return f"""
<section id="numbers" data-role="numbers">
  <div class="np-title">THE DAY<br>IN NUMBERS</div>
  <div class="np-rule"></div>
  {rows}
</section>"""


# ---------------------------------------------------------------- grid
def grid_tile(num):
    s = BY_NUM[num]
    return f"""
<article class="tile" data-role="tile-{num}">
  <div class="tile-top">{num_badge(num)}{label_chip(s['label'])}</div>
  <div class="tile-place">{e(s['place'])}</div>
  <h3 class="tile-h" data-role="tile-h-{num}">{e(s['headline'])}</h3>
  <p class="tile-d" data-role="tile-d-{num}">{e(s['dek'])}</p>
</article>"""


def grid():
    return f"""
<section id="grid" data-role="grid">
  {''.join(grid_tile(n) for n in GRID_NUMS)}
</section>"""


# ---------------------------------------------------------------- briefs
def briefs():
    rows = "".join(
        f'<div class="brief" data-role="brief-{n}">'
        f'{num_badge(n, "b-num")}<span class="b-place">{e(place)}</span> '
        f'<span class="b-text">{e(text)}</span>'
        f'{(" " + label_chip(label)) if label else ""}</div>'
        for n, place, text, label in BRIEFS)
    return f"""
<section id="briefs" data-role="briefs">
  <div class="sec-head" data-role="briefs-head">ALSO &mdash; 25 MORE STORIES, ONE LINE EACH</div>
  <div class="briefs-cols" data-role="briefs-cols">{rows}</div>
</section>"""


# ---------------------------------------------------------------- map
# lat/lon -> x/y on the 292x180 equirectangular plate
PINS = [
    (1, "Gulf of Oman", 57.0, 24.5), (2, "Brussels", 4.35, 50.85),
    (3, "New York", -74.0, 40.7), (4, "Shanghai", 121.5, 31.2),
    (5, "Wellington", 174.8, -41.3), (6, "Ukraine", 31.0, 49.0),
    (7, "Gaza", 34.4, 31.5), (8, "Mombasa", 39.7, -4.0),
    (9, "Ottawa", -75.7, 45.4), (10, "Sudan", 32.5, 15.5),
    (11, "DR Congo", 23.0, -3.0), (12, "Madrid", -3.7, 40.4),
    (13, "Karachi", 67.0, 24.9), (14, "US East Coast", -77.0, 38.0),
    (15, "Serang", 106.1, -6.1),
]


def pin_xy(lon, lat):
    x = 8 + (lon + 180) / 360 * 280
    y = 14 + (80 - lat) / 160 * 158
    return x, y


def relax(pts, min_d=15.0, bounds=(12, 12, 280, 172), iters=400):
    """Fan overlapping pins apart, deterministically, inside the plate."""
    x0, y0, x1, y1 = bounds
    p = [list(q) for q in pts]
    for _ in range(iters):
        moved = False
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                dx, dy = p[j][0] - p[i][0], p[j][1] - p[i][1]
                d = (dx * dx + dy * dy) ** 0.5
                if d < min_d:
                    if d < 0.01:
                        dx, dy, d = 1.0, 0.0, 1.0
                    push = (min_d - d) / 2 + 0.05
                    ux, uy = dx / d, dy / d
                    p[i][0] -= ux * push
                    p[i][1] -= uy * push
                    p[j][0] += ux * push
                    p[j][1] += uy * push
                    moved = True
        for q in p:
            q[0] = min(max(q[0], x0), x1)
            q[1] = min(max(q[1], y0), y1)
        if not moved:
            break
    return p


def world_map():
    land = (
        "M20 52 L38 44 L58 48 L66 60 L60 74 L44 78 L30 72 L22 62 Z"
        "M46 86 L58 84 L64 96 L60 112 L52 126 L44 118 L42 100 Z"
        "M64 120 L76 116 L82 128 L80 150 L72 164 L64 158 L62 138 Z"
        "M108 46 L124 42 L132 52 L130 66 L120 76 L112 70 L106 58 Z"
        "M112 76 L126 74 L134 88 L132 108 L122 122 L112 116 L108 96 Z"
        "M132 40 L158 34 L176 40 L182 52 L172 62 L154 64 L138 58 Z"
        "M158 66 L172 64 L180 74 L176 88 L164 92 L156 82 Z"
        "M182 118 L194 114 L200 124 L196 136 L186 138 L180 128 Z"
        "M186 60 L196 58 L200 66 L196 74 L188 72 Z"
    )
    truth = [pin_xy(lon, lat) for _, _, lon, lat in PINS]
    placed = relax(truth)
    pins = []
    for (n, name, lon, lat), (tx, ty), (px, py) in zip(PINS, truth, placed):
        leader = ""
        if ((px - tx) ** 2 + (py - ty) ** 2) ** 0.5 > 1.5:
            leader = (f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{px:.1f}" '
                      f'y2="{py:.1f}" stroke="{GOLD}" stroke-width="0.6" '
                      f'opacity="0.7"/>'
                      f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="1.1" fill="{GOLD}"/>')
        pins.append(
            f'{leader}<g class="pin" data-role="pin-{n}">'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="{GOLD}" '
            f'stroke="{GROUND}" stroke-width="1"/>'
            f'<text x="{px:.1f}" y="{py+2.6:.1f}" text-anchor="middle" '
            f'font-family="DejaVu Sans, sans-serif" font-size="7.5" '
            f'font-weight="bold" fill="{GROUND}">{n}</text></g>')
    return f"""
<section id="mapwrap" data-role="mapwrap">
  <div class="sec-head" data-role="map-head">THE WORLD, 15 PINS &mdash; NUMBERS AS STORIES</div>
  <svg id="map" data-role="map" width="288" height="178" viewBox="0 0 288 178">
    <rect width="288" height="178" fill="#0a1727" stroke="{GOLD}" stroke-width="0.8"/>
    <g stroke="#1b2c46" stroke-width="0.4" opacity="0.7">
      {''.join(f'<line x1="0" y1="{y}" x2="288" y2="{y}"/>' for y in range(20, 178, 24))}
      {''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="178"/>' for x in range(24, 288, 32))}
    </g>
    <path d="{land}" fill="#16283f" stroke="#2e4668" stroke-width="0.5"/>
    {''.join(pins)}
  </svg>
</section>"""


# ---------------------------------------------------------------- date check
def datecheck():
    rows = "".join(
        f'<div class="dc-row"><span class="dc-x">&mdash;</span>'
        f'<span class="dc-t">{e(t)}</span>'
        f'<span class="dc-d">{e(d)}</span></div>' for t, d in DATECHECK)
    return f"""
<footer id="datecheck" data-role="datecheck">
  <div class="dc-head" data-role="dc-head">DATE CHECK &mdash; OTHER DAYS' NEWS, HELD OUT</div>
  <div class="dc-body" data-role="dc-body">{rows}</div>
</footer>"""


MEASURE_JS = r"""
<script>
(function () {
  var out = {roles: [], warnings: [], texts: []};
  var els = Array.prototype.slice.call(document.querySelectorAll('[data-role]'));
  for (var i = 0; i < els.length; i++) {
    var el = els[i];
    var r = el.getBoundingClientRect();
    var role = el.getAttribute('data-role');
    var rec = {role: role, x: +r.x.toFixed(1), y: +r.y.toFixed(1),
               w: +r.width.toFixed(1), h: +r.height.toFixed(1)};
    if (el.scrollWidth > el.clientWidth + 1) {
      rec.overflowX = el.scrollWidth - el.clientWidth;
      out.warnings.push(role + ': overflow-x ' + rec.overflowX);
    }
    if (el.scrollHeight > el.clientHeight + 1 && el.clientHeight > 0) {
      rec.overflowY = el.scrollHeight - el.clientHeight;
      out.warnings.push(role + ': overflow-y ' + rec.overflowY);
    }
    out.roles.push(rec);
    var txt = (el.innerText || '').trim();
    if (txt.length && el.children.length === 0) {
      var cs = getComputedStyle(el);
      out.texts.push({role: role, text: txt.slice(0, 60),
                      fs: parseFloat(cs.fontSize),
                      x: rec.x, y: rec.y, w: rec.w, h: rec.h});
    }
  }
  // Painted text: tight Range rects for SVG <text> and the HTML captions.
  out.painted = [];
  function addPainted(el, role, fs, box) {
    var rg = document.createRange();
    rg.selectNodeContents(el);
    var rects = Array.prototype.slice.call(rg.getClientRects());
    if (!rects.length) rects = [el.getBoundingClientRect()];
    for (var k = 0; k < rects.length; k++) {
      var rr = rects[k];
      var rec = {role: role,
                 text: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60),
                 fs: fs, x: +rr.x.toFixed(1), y: +rr.y.toFixed(1),
                 w: +rr.width.toFixed(1), h: +rr.height.toFixed(1)};
      if (box) {
        rec.sx = +box.x.toFixed(1); rec.sy = +box.y.toFixed(1);
        rec.sw = +box.width.toFixed(1); rec.sh = +box.height.toFixed(1);
      }
      out.painted.push(rec);
    }
  }
  var svgs = Array.prototype.slice.call(document.querySelectorAll('svg text'));
  for (var si = 0; si < svgs.length; si++) {
    var st = svgs[si];
    var owner = st.closest('svg');
    addPainted(st, 'svg:' + (si + 1) + ':' +
               (owner ? (owner.getAttribute('data-role') || 'scene') : 'scene'),
               parseFloat(getComputedStyle(st).fontSize),
               owner ? owner.getBoundingClientRect() : null);
  }
  var caps = Array.prototype.slice
    .call(document.querySelectorAll('[data-role^="lead-place-"]'));
  for (var ci = 0; ci < caps.length; ci++) {
    addPainted(caps[ci], caps[ci].getAttribute('data-role') + ':caption',
               parseFloat(getComputedStyle(caps[ci]).fontSize), null);
  }
  var doc = document.documentElement;
  var pg = document.getElementById('page').getBoundingClientRect();
  out.page = {w: Math.round(pg.width), h: Math.round(pg.height),
              scrollW: doc.scrollWidth, scrollH: doc.scrollHeight};
  var nums = Array.prototype.slice
    .call(document.querySelectorAll('.tile-num,.lead-num,.b-num'))
    .map(function (n) { return parseInt(n.innerText, 10); })
    .filter(function (n) { return !isNaN(n); });
  out.numerals = nums.slice().sort(function (a, b) { return a - b; });
  out.pinCount = document.querySelectorAll('.pin').length;
  out.hasDate = document.body.innerText.replace(/\s+/g, ' ')
    .indexOf('FRIDAY 27 NOVEMBER 2026') >= 0;
  out.mastCount = (document.querySelector('[data-role="mast-strap"]') || {}).innerText || '';
  document.getElementById('layout-report').textContent =
    'LAYOUT_JSON_BEGIN' + JSON.stringify(out) + 'LAYOUT_JSON_END';
})();
</script>
"""


# ---------------------------------------------------------------- page
CSS = f"""
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: {GROUND}; }}
#page {{ position: relative; width: 1024px; height: 1024px; overflow: hidden;
        background: {GROUND}; color: {TEXT};
        font-family: "DejaVu Serif", Georgia, serif; }}
#layout-report {{ position: absolute; left: 0; top: 0; width: 1px; height: 1px;
                 overflow: hidden; font-size: 1px; color: transparent; }}

/* masthead */
#mast {{ position: absolute; left: 84px; top: 8px; width: 920px; }}
.mast-title {{ font-family: "DejaVu Serif", serif; font-weight: bold;
              font-size: 44px; line-height: 1.08; letter-spacing: 1.5px;
              color: {TEXT}; }}
.mast-rule {{ height: 2px; background: {GOLD}; margin-top: 5px; }}
.mast-meta {{ display: flex; align-items: center; justify-content: space-between;
              gap: 8px; margin-top: 4px; }}
.mast-strap {{ font-family: "DejaVu Sans Mono", monospace; font-size: 9px;
              letter-spacing: 1.2px; color: {GOLD}; white-space: nowrap; }}
.chips {{ display: flex; gap: 4px; flex-wrap: nowrap; }}
.rg {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
      letter-spacing: 0.4px; color: {TEXT}; background: {SLATE};
      border: 1px solid #2a3d5e; padding: 1px 4px; white-space: nowrap; }}
.rg b {{ color: {GOLD}; margin-right: 3px; }}

/* date */
#date {{ position: absolute; left: 84px; top: 84px; width: 920px;
        height: 170px; }}
.date-giant {{ font-family: "DejaVu Serif", serif; font-weight: bold;
              font-size: 74px; line-height: 1.04; color: {TEXT};
              letter-spacing: -1.4px; padding-bottom: 5px; }}
.date-sub {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8px;
            letter-spacing: 1.6px; color: {GOLD}; margin-top: 3px; }}

/* rail */
#rail {{ position: absolute; left: 8px; top: 96px; width: 68px;
        border-right: 1px solid {GOLD}; padding-right: 6px; }}
.rail-title {{ font-family: "DejaVu Sans Mono", monospace; font-size: 9px;
              letter-spacing: 1px; color: {GOLD}; }}
.rail-line {{ height: 1px; background: {GOLD}; margin: 3px 0 6px; }}
.rail-item {{ margin-bottom: 12px; }}
.rail-t {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8px;
          color: {GOLD}; }}
.rail-d {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
          line-height: 1.25; color: {TEXT}; }}

/* leads */
#leads {{ position: absolute; left: 84px; top: 250px; width: 920px;
         display: flex; gap: 8px; height: 186px; }}
.lead {{ background: {SLATE}; border-top: 2px solid {GOLD};
        padding: 5px 7px 6px; overflow: hidden; }}
.lead.wide {{ width: 418px; }}
.lead:not(.wide) {{ width: 247px; }}
.lead-head {{ display: flex; align-items: center; gap: 5px; }}
.lead-num {{ font-family: "DejaVu Sans Mono", monospace; font-size: 15px;
            font-weight: bold; color: {GROUND}; background: {GOLD};
            padding: 0 4px; }}
.lead-region {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
               letter-spacing: 0.8px; color: {GOLD}; }}
.lead-place {{ font-family: "DejaVu Sans", sans-serif; font-size: 9px;
              letter-spacing: 1px; color: {TEXT}; margin-top: 2px; }}
.lead-scene {{ margin: 3px 0; }}
.lead-headline {{ font-size: 14px; line-height: 1.08; margin: 0 0 3px;
                 color: {TEXT}; }}
.lead-dek {{ font-family: "DejaVu Sans", sans-serif; font-size: 9px;
            line-height: 1.16; margin: 0; color: #d7cfc0; }}

/* chips */
.chip-day {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8px;
            letter-spacing: 0.4px; color: {GOLD}; border: 1px solid {GOLD};
            padding: 0 3px; white-space: nowrap; }}
.chip-thu {{ color: {ROSE}; border-color: {ROSE}; }}

/* numbers + grid */
#numbers {{ position: absolute; left: 84px; top: 440px; width: 168px;
           background: {SLATE}; border: 1px solid {GOLD}; padding: 6px 8px; }}
.np-title {{ font-family: "DejaVu Serif", serif; font-weight: bold;
            font-size: 15px; line-height: 1.05; color: {GOLD};
            letter-spacing: 1px; }}
.np-rule {{ height: 1px; background: {GOLD}; margin: 5px 0 6px; }}
.stat {{ margin-bottom: 6px; }}
.stat-v {{ font-family: "DejaVu Serif", serif; font-weight: bold;
          font-size: 17px; line-height: 1; color: {TEXT}; }}
.stat-c {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
          line-height: 1.2; color: {GOLD}; }}

#grid {{ position: absolute; left: 260px; top: 440px; width: 744px;
        height: 306px; display: grid;
        grid-template-columns: repeat(4, 1fr);
        grid-template-rows: repeat(3, 1fr); gap: 5px; }}
.tile {{ background: #111c30; border-left: 2px solid {GOLD};
        padding: 3px 5px 4px; overflow: hidden; }}
.tile-top {{ display: flex; align-items: center; gap: 4px; }}
.tile-num {{ font-family: "DejaVu Sans Mono", monospace; font-size: 10px;
            font-weight: bold; color: {GROUND}; background: {GOLD};
            padding: 0 3px; line-height: 1.3; }}
.tile-place {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
              letter-spacing: 0.9px; color: {GOLD}; margin-top: 1px; }}
.tile-h {{ font-size: 11px; line-height: 1.05; margin: 1px 0 1px;
          color: {TEXT}; }}
.tile-d {{ font-family: "DejaVu Sans", sans-serif; font-size: 9px;
          line-height: 1.14; margin: 0; color: #cbc3b4; }}

/* lower band: map + briefs */
#mapwrap {{ position: absolute; left: 84px; top: 750px; width: 300px; }}
.sec-head {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8px;
            letter-spacing: 1px; color: {GOLD};
            border-bottom: 1px solid {GOLD}; padding-bottom: 2px;
            margin-bottom: 4px; }}
#briefs {{ position: absolute; left: 394px; top: 750px; width: 610px; }}
.briefs-cols {{ column-count: 3; column-gap: 9px; column-rule: 1px solid #22334f;
               column-fill: balance; }}
.brief {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
         line-height: 1.02; margin-bottom: 1px; break-inside: avoid;
         color: #d7cfc0; }}
.b-num {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8px;
         font-weight: bold; color: {GOLD}; margin-right: 2px; }}
.b-place {{ font-weight: bold; color: {TEXT}; letter-spacing: 0.3px; }}
.brief .chip-day {{ font-size: 8px; }}

/* date check */
#datecheck {{ position: absolute; left: 84px; top: 950px; width: 920px;
             border: 1px solid {ROSE}; padding: 3px 8px 4px; }}
.dc-head {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8.5px;
           letter-spacing: 1.1px; color: {ROSE}; margin-bottom: 2px; }}
.dc-body {{ column-count: 2; column-gap: 14px; }}
.dc-row {{ font-family: "DejaVu Sans", sans-serif; font-size: 8px;
          line-height: 1.18; margin-bottom: 1px; break-inside: avoid;
          color: #d7cfc0; }}
.dc-x {{ color: {ROSE}; margin-right: 3px; }}
.dc-t {{ color: {TEXT}; }}
.dc-d {{ color: {GOLD}; font-weight: bold; margin-left: 3px; }}

.scene {{ display: block; width: 100%; height: auto; }}
"""


def build_html():
    body = "".join([
        masthead(), giant_date(), rail(), lead_row(), numbers_panel(),
        grid(), world_map(), briefs(), datecheck(),
        '<pre id="layout-report">pending</pre>', MEASURE_JS,
    ])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>The World in One Day - 27 November 2026</title>
<style>{CSS}</style></head>
<body><div id="page">{body}</div></body></html>"""


if __name__ == "__main__":
    with open("page.html", "w", encoding="utf-8") as f:
        f.write(build_html())
    print("wrote page.html")
