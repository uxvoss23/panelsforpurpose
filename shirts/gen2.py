import json, math, os, datetime, shutil
ROOT = "/home/claude/shirts/project"
for f in os.listdir(ROOT):
    if f.endswith(".dc.html"): os.remove(os.path.join(ROOT, f))
S = json.load(open("/home/claude/pfp-gen/shapes.json"))
PB, PS, WB, WP = S["pblack"], S["purple"], S["wm_black"], S["wm_purple"]
INK, PUR, LIL, SOFT, WHT = "#0e1012", "#7012f4", "#9b5cff", "#c9b3ff", "#ffffff"
MUTE_D, MUTE_L = "#d9d3e6", "#5f596b"
EVB, WVB, FVB, SVB = (371.1, 62.4, 899.3, 413.4), (71.9, 499.1, 1547.7, 93.7), (-2, -2, 1286, 210), (490, -2, 795, 210)
RIB = "M50 3C29 3 23 26 35 43L17 101L32 106L50 66L68 106L83 101L65 43C77 26 71 3 50 3ZM50 15C62 15 64 30 57.5 40L50 52L42.5 40C36 30 38 15 50 15Z"
def pth(d, c): return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>'
def nest(vb, x, y, w, body):
    h = w * vb[3] / vb[2]
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" overflow="visible">{body}</svg>'
def pmark(x, y, w, body, sw): return nest(EVB, x, y, w, pth(PB, body) + pth(PS, sw))
def wline(x, y, w, c1, c2): return nest(WVB, x, y, w, pth(WB, c1) + pth(WP, c2))
def full(x, y, w, body, sw, c1, c2):
    return nest(FVB, x, y, w, f'<svg x="0" y="0" width="448.1" height="206.0" viewBox="371.1 62.4 899.3 413.4">{pth(PB, body)}{pth(PS, sw)}</svg>'
                f'<g transform="translate(420.2 -501)">{pth(WB, c1)}</g><g transform="translate(-395.9 -385)">{pth(WP, c2)}</g>')
def stack(x, y, w, c1, c2):
    return nest(SVB, x, y, w, f'<g transform="translate(420.2 -501)">{pth(WB, c1)}</g><g transform="translate(-395.9 -385)">{pth(WP, c2)}</g>')
def ribbon(x, y, h, fill): return f'<path transform="translate({x} {y}) scale({h / 110:.3f})" fill="{fill}" fill-rule="evenodd" d="{RIB}"/>'
def T(x, y, s, size, fill, weight=800, italic=False, ls=0, anchor="middle", fam="Inter Tight", extra=""):
    it = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{weight}"{it} font-size="{size}" fill="{fill}" letter-spacing="{ls}"{extra}>{s}</text>'
def svg(w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="display: block; width: 100%; height: auto; overflow: visible">{body}</svg>'
DARK = ["#111214", "#2b2c30", "#3d1590"]
LIGHT = ["#f7f7f5", "#c4c3c0", "#e6dcff"]
PURP = ["#3d1590", "#111214", "#2b2c30"]
TEE = "M150 22C170 58 230 58 250 22L330 46C350 56 372 90 394 130L346 160L318 122L320 420C240 432 160 432 80 420L82 122L54 160L6 130C28 90 50 56 70 46Z"
LONG = "M150 22C170 58 230 58 250 22L330 46C350 54 362 74 368 100L398 388L356 396L322 168L320 420C240 432 160 432 80 420L78 168L44 396L2 388L32 100C38 74 50 54 70 46Z"
def tee_svg(x, long=False):
    if long:
        extra = ('<path d="M396 372L357 380M4 372L43 380" stroke="{{rib}}" stroke-width="3"/>'
                 '<path d="M330 50C346 120 360 250 372 384M70 50C54 120 40 250 28 384" fill="none" stroke="#000" stroke-opacity="0.05" stroke-width="10"/>'
                 '<path d="M318 122L322 168M82 122L78 168" stroke="#000" stroke-opacity="0.08" stroke-width="2"/>')
    else:
        extra = '<path d="M82 122L54 160M318 122L346 160" stroke="#000" stroke-opacity="0.08" stroke-width="2"/>'
    return (f'<svg width="552" height="600" viewBox="0 0 400 435" aria-hidden="true" style="position: absolute; left: {x}px; top: 56px; filter: drop-shadow(0 18px 22px rgba(20, 15, 30, 0.18))">'
            '<path d="' + (LONG if long else TEE) + '" fill="{{shirt}}" stroke="{{edge}}" stroke-width="1.5"/>'
            '<path d="M150 22C170 58 230 58 250 22" fill="none" stroke="{{rib}}" stroke-width="9" stroke-linecap="round"/>'
            + extra +
            '<path d="M90 130C96 220 94 330 90 414M310 130C304 220 306 330 310 414" fill="none" stroke="#000" stroke-opacity="0.05" stroke-width="12"/></svg>')
FONTS = "family=Caveat:wght@700&family=Inter:wght@500;700&family=Inter+Tight:ital,wght@0,700;0,800;0,900;1,700;1,800;1,900"
def board(fname, title, sides, swatches, long=False):
    shirt = swatches[0]
    W = 600 if len(sides) == 1 else 1280
    _n = int(shirt[1:7], 16)
    bg = "#dedad3" if ((_n >> 16) * 299 + ((_n >> 8) & 255) * 587 + (_n & 255) * 114) / 1000 > 140 else "#ecebe7"
    parts = []
    for i, (html, box) in enumerate(sides):
        tx = 24 + i * 680
        parts.append(tee_svg(tx, long))
        if box == "chest": l, t, w = tx + 161, 178, 230
        elif box == "left": l, t, w = tx + 326, 184, 92
        else: l, t, w = tx + box[0], box[1], box[2]
        parts.append(f'<div style="position: absolute; left: {l}px; top: {t}px; width: {w}px">{html}</div>')
        if len(sides) == 2:
            parts.append(f'<p style="position: absolute; left: {tx}px; top: 676px; width: 552px; margin: 0; text-align: center; font: 600 12px/1 Inter, system-ui, sans-serif; letter-spacing: 0.28em; color: #5f596b">{"FRONT" if i == 0 else "BACK"}</p>')
    props = json.dumps({"shirt": {"editor": "color", "default": shirt, "options": swatches}, "$preview": {"width": W, "height": 720}})
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: {W}px; height: 720px; background: {bg}; overflow: hidden; font-family: Inter, system-ui, sans-serif">
{chr(10).join(parts)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
  renderVals() {{
    const shirt = this.props.shirt ?? '{shirt}';
    const n = parseInt(shirt.slice(1, 7), 16), rgb = [n >> 16, (n >> 8) & 255, n & 255];
    const dark = (rgb[0] * 299 + rgb[1] * 587 + rgb[2] * 114) / 1000 < 140;
    const mix = (t, p) => '#' + rgb.map(c => Math.round(c + (t - c) * p).toString(16).padStart(2, '0')).join('');
    return {{ shirt, rib: dark ? mix(255, 0.12) : mix(0, 0.14), edge: dark ? mix(255, 0.06) : mix(0, 0.1) }};
  }}
}}
</script>
</body>
</html>
'''
    open(os.path.join(ROOT, fname), "w").write(doc)
    return W
D = []
def add(f, t, sides, sw, long=False, brk=False): D.append((f, t, board(f, t, sides, sw, long), brk))

# 01 The tour tee
stops = [("JAN", "AUSTIN, TX"), ("JAN–FEB", "SAN ANTONIO, TX"), ("FEB", "HOUSTON, TX"), ("FEB", "DALLAS, TX"), ("MAR", "ARIZONA"),
         ("APR", "NEVADA"), ("APR–JUN", "CALIFORNIA"), ("JUN 21", "THE LONGEST DAY"), ("JUL", "UTAH"), ("JUL", "COLORADO")]
rows = "".join(T(78, 92 + i * 18, d, 8.5, LIL, 700, ls=1, anchor="end") + T(86, 92 + i * 18, c, 11.5, WHT, 800, True, 0.5, "start") for i, (d, c) in enumerate(stops))
f01 = svg(230, 90, full(10, 18, 210, WHT, LIL, WHT, LIL) + T(118, 80, "TOUR 2027", 12, LIL, 800, True, 7), "Panels for Purpose logo, Tour 2027")
b01 = svg(230, 336, wline(25, 4, 180, WHT, LIL) + T(115, 60, "TOUR 2027", 38, WHT, 900, True, -0.5) + rows + pmark(85, 268, 60, WHT, LIL)
          + T(115, 318, "HALF OF EVERY JOB GOES TO", 7.5, MUTE_D, 700, ls=1.4) + T(115, 329, "FAMILIES FACING ALZHEIMER&#39;S", 7.5, MUTE_D, 700, ls=1.4), "Every stop on the tour")
add("Main.dc.html", "01 · The tour tee", [(f01, "chest"), (b01, "chest")], DARK)

# 02 The big P
add("02-big-p.dc.html", "02 · The big P", [(svg(230, 160, pmark(2, 10, 226, WHT, LIL) + T(117, 150, "AUSTIN, TX · TOUR 2027", 8.5, MUTE_D, 700, ls=3.2), "Large P logo"), "chest")], DARK)

# 03 Classic
f03 = svg(92, 44, pmark(4, 2, 84, INK, PUR), "P logo")
b03 = svg(230, 48, wline(2, 4, 226, INK, PUR) + T(116, 40, "COAST TO COAST · TOUR 2027", 8.5, PUR, 800, True, 2.4), "Panels for Purpose wordmark")
add("03-classic.dc.html", "03 · The classic", [(f03, "left"), (b03, (161, 160, 230))], LIGHT)

# 04 Stacked
add("04-stacked.dc.html", "04 · Stacked logo", [(svg(230, 160, pmark(40, 4, 150, INK, PUR) + stack(25, 84, 180, INK, PUR) + T(118, 152, "TOUR 2027", 9, PUR, 800, True, 5), "Stacked logo"), "chest")], LIGHT)

# 05 Half
add("05-half.dc.html", "05 · Half of every job", [(svg(230, 200, T(113, 86, "50%", 96, LIL, 900, True, -3) + T(116, 114, "OF EVERY JOB GOES TO", 12, WHT, 800, ls=2)
    + T(116, 131, "FAMILIES FACING", 12, WHT, 800, ls=2) + T(116, 148, "ALZHEIMER&#39;S", 12, WHT, 800, ls=2) + full(30, 166, 170, WHT, LIL, WHT, LIL), "Fifty percent of every job"), "chest")], DARK)

# 06 Inspired by my dad
d06 = (f'<g transform="rotate(-4 115 60)">' + T(115, 46, "Inspired by", 44, INK, 700, fam="Caveat") + T(115, 90, "my dad", 44, INK, 700, fam="Caveat") + '</g>'
       + full(35, 120, 160, INK, PUR, INK, PUR))
add("06-inspired-by-my-dad.dc.html", "06 · Inspired by my dad", [(svg(230, 150, d06, "Inspired by my dad"), (161, 196, 230))], LIGHT)

# 07 Solar grid
cells = "".join(f'<path d="M{22 + c * 27 - r * 7 + 5} {14 + r * 18}h24l-5 15h-24z" fill="{WHT}"/>' for r in range(4) for c in range(7))
sw07 = nest(EVB, 2, 0, 226, f'<path d="{PS}" fill="{LIL}" fill-rule="evenodd" stroke="#111214" stroke-width="10" paint-order="stroke"/>')
add("07-solar-grid.dc.html", "07 · Solar grid", [(svg(230, 172, cells + sw07 + wline(15, 134, 200, WHT, LIL) + T(116, 166, "EVERY PANEL BRINGS MORE LIGHT", 7.5, MUTE_D, 700, ls=2.2), "Solar panel grid with the purple swoosh"), "chest")], DARK)

# 08 Swoosh lockup, sized to print standards (size L, ~14.8 px per inch across, ~18 px per inch down on this mockup):
# front 14 in wide, top 3.5 in below the collar. Front only (one print location).
def shirt08(fname, title, dark, long, brk=False):
    c1, c2, txt = (WHT, LIL, WHT) if dark else (INK, PUR, INK)
    rib = f'<g transform="translate(1745 540) scale(1.35)"><path d="M-14 40L8 -6C16 -22 12 -40 0 -44C-12 -40 -16 -22 -8 -6L14 40" fill="none" stroke="{c2}" stroke-width="9"/></g>'
    k = 207 / (1765 - 73.9)
    lock = nest((60, 430, 1740, 290), 108 - (880 - 60) * k, 0, 1740 * k, pth(WB, c1) + pth(WP, c2) + f'<path d="M90 624C600 654 1260 654 1712 592C1260 694 600 696 90 624Z" fill="{c2}"/>' + rib)
    f = svg(216, 60, lock + T(111.75, 55, "2027 TOUR", 13, txt, 800, True, 7.5), "Wordmark with swoosh, 2027 Tour")
    add(fname, title, [(f, (168, 193, 216))], (["#111214", "#2b2c30"] if dark else ["#f7f7f5", "#c4c3c0"]), long, brk)
shirt08("08-swoosh.dc.html", "08 · White tee", False, False, brk=True)
shirt08("08b-swoosh-black.dc.html", "08 · Black tee", True, False)
shirt08("08c-swoosh-white-long.dc.html", "08 · White long sleeve", False, True)
shirt08("08d-swoosh-black-long.dc.html", "08 · Black long sleeve", True, True)

# 09 The van
vanb = ("M8 62L8 24Q8 10 22 9L140 7Q150 7 156 14L176 40Q190 43 192 54L192 66Q192 70 188 70L180 70A13 13 0 0 0 154 70L60 70A13 13 0 0 0 34 70L12 70Q8 70 8 66Z")
van = (f'<g transform="translate(15 8)"><path d="{vanb}" fill="#ffffff" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
       f'<path d="M147 17L168 40L147 40Z" fill="{INK}" opacity=".85"/><path d="M140 10V66" stroke="{INK}" stroke-width="1.6"/><path d="M128 40h7" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
       + full(24, 30, 104, INK, PUR, INK, PUR) +
       f'<circle cx="47" cy="70" r="11" fill="{INK}"/><circle cx="47" cy="70" r="4.5" fill="#c4c3c0"/><circle cx="167" cy="70" r="11" fill="{INK}"/><circle cx="167" cy="70" r="4.5" fill="#c4c3c0"/>'
       f'<path d="M-6 84C60 92 150 92 206 78" fill="none" stroke="{PUR}" stroke-width="3.2" stroke-linecap="round"/></g>')
add("09-the-van.dc.html", "09 · The van", [(svg(230, 136, van + T(117, 128, "COAST TO COAST · 2027", 10, INK, 800, True, 3), "The van wearing the logo"), "chest")], LIGHT)

# 10 The crew
f10 = svg(92, 62, pmark(4, 2, 84, WHT, SOFT) + T(48, 56, "CREW 2027", 7, WHT, 800, ls=2.4), "P logo, crew 2027")
b10 = svg(230, 244, T(115, 44, "I HELPED", 38, WHT, 900, True, -0.5) + T(115, 90, "BRING", 42, SOFT, 900, True, -0.5) + T(113, 158, "LIGHT", 64, WHT, 900, True, -1)
          + full(25, 186, 180, WHT, SOFT, WHT, SOFT) + T(116, 236, "AUSTIN TO THE ROCKIES · 2027", 7.5, SOFT, 700, ls=2.2), "I helped bring light")
add("10-crew.dc.html", "10 · The crew", [(f10, "left"), (b10, "chest")], PURP)

# 11 They ride with us
names = [["Grandpa Joe", "Mom"], ["Nana Rose", "Dad", "Pops"], ["Aunt Linda", "Nurse Kim"], ["Abuela", "Mr. Ortiz", "Mimi"], ["Grandma June", "Uncle Ray"],
         ["Miss Carol", "Papa", "Gigi"], ["Coach Dan", "Granny Mae"], ["Aunt Sue", "Big Mike", "Bea"], ["Nurse Tony", "Mama Lou"], ["Gramps", "Ms. Patty", "Uncle Al"]]
nl = ""
for i, row in enumerate(names):
    sz = 19 if i % 2 == 0 else 16.5
    spans = "".join(f'<tspan fill="{WHT if (i + j) % 3 else LIL}">{n}{"  ·  " if j < len(row) - 1 else ""}</tspan>' for j, n in enumerate(row))
    nl += f'<text x="115" y="{44 + i * 23}" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="{sz}">{spans}</text>'
f11 = svg(230, 104, pmark(60, 6, 110, WHT, LIL) + T(117, 80, "THEY RIDE WITH US", 12, WHT, 800, True, 3.5) + T(117, 98, "2027", 8, LIL, 700, ls=4), "They ride with us")
b11 = svg(230, 306, T(116, 14, "EVERYONE WHO RODE WITH US", 9, LIL, 800, ls=2.6) + nl + wline(40, 290, 150, WHT, LIL), "Names of everyone who rode with us")
add("11-they-ride-with-us.dc.html", "11 · They ride with us", [(f11, "chest"), (b11, "chest")], DARK)

# 12 The route
pts = [(20, 84), (58, 72), (96, 90), (134, 74), (172, 88), (210, 70)]
labs = [("TX", "JAN–FEB"), ("AZ", "MAR"), ("NV", "APR"), ("CA", "APR–JUN"), ("UT", "JUL"), ("CO", "JUL")]
route = f'<path d="M20 84C38 70 44 70 58 72S82 92 96 90S120 72 134 74S158 90 172 88S198 72 210 70" fill="none" stroke="{PUR}" stroke-width="3" stroke-linecap="round"/>'
route += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{PUR if i == 0 else "#ffffff"}" stroke="{PUR}" stroke-width="2.5"/>' + T(x, 106, s, 10, INK, 800, True)
                 + T(x, 117, m, 6, MUTE_L, 700, ls=0.6) for i, ((x, y), (s, m)) in enumerate(zip(pts, labs)))
d12 = (wline(15, 4, 200, INK, PUR) + T(116, 34, "AUSTIN TO THE ROCKIES · 2027", 8, MUTE_L, 700, ls=2.2) + pmark(2, 50, 40, INK, PUR) + route
       + T(116, 146, "HALF OF EVERY JOB GOES TO", 8, INK, 800, ls=1.5) + T(116, 158, "FAMILIES FACING ALZHEIMER&#39;S", 8, INK, 800, ls=1.5))
add("12-the-route.dc.html", "12 · The route", [(svg(230, 164, d12, "The route from Texas to Colorado"), "chest")], LIGHT)

# 13 More light
rays = "".join(f'<line x1="{115 + 58 * math.cos(math.radians(a)):.1f}" y1="{66 + 58 * math.sin(math.radians(a)):.1f}" x2="{115 + (70 if k % 2 == 0 else 65) * math.cos(math.radians(a)):.1f}" y2="{66 + (70 if k % 2 == 0 else 65) * math.sin(math.radians(a)):.1f}"/>' for k, a in enumerate(range(195, 316, 15)))
d13 = (f'<g stroke="{PUR}" stroke-width="3" stroke-linecap="round">{rays}</g>' + pmark(60, 40, 110, INK, PUR)
       + T(115, 128, "Every panel", 22, INK, 800, True) + f'<text x="115" y="154" text-anchor="middle" font-family="Inter Tight" font-weight="800" font-style="italic" font-size="22" fill="{INK}">brings <tspan fill="{PUR}">more light.</tspan></text>')
add("13-more-light.dc.html", "13 · Every panel brings more light", [(svg(230, 162, d13, "Every panel brings more light"), "chest")], LIGHT)

# 14 The ribbon
rl = "".join(f'<line x1="{115 + 64 * math.cos(math.radians(a)):.1f}" y1="{104 + 64 * math.sin(math.radians(a)):.1f}" x2="{115 + (98 if k % 2 == 0 else 84) * math.cos(math.radians(a)):.1f}" y2="{104 + (98 if k % 2 == 0 else 84) * math.sin(math.radians(a)):.1f}"/>' for k, a in enumerate(range(0, 360, 12)))
d14 = f'<g stroke="{WHT}" stroke-width="2.2" stroke-linecap="round" opacity=".9">{rl}</g>{ribbon(79, 66, 80, LIL)}' + wline(20, 214, 190, WHT, LIL) + T(116, 244, "FOR FAMILIES FACING ALZHEIMER&#39;S", 7.5, LIL, 700, ls=1.8)
add("14-the-ribbon.dc.html", "14 · The ribbon", [(svg(230, 250, d14, "Ribbon with rays of light"), "chest")], DARK)

# 15 Where it started
d15 = pmark(75, 6, 80, INK, PUR) + T(115, 74, "30.2672° N, 97.7431° W", 13, INK, 700, ls=0.5) + T(116, 92, "WHERE IT STARTED · AUSTIN, TX", 7, MUTE_L, 700, ls=2.2)
add("15-where-it-started.dc.html", "15 · Where it started", [(svg(230, 100, d15, "Where it started, Austin coordinates"), (161, 196, 230))], LIGHT)

# 16 Passport stamps
def stamp_c(cx, cy, r, st, dt, col, rot):
    return (f'<g transform="rotate({rot} {cx} {cy})" opacity=".92"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r - 6}" fill="none" stroke="{col}" stroke-width="1.2"/>'
            + pmark(cx - 15, cy - 30, 30, col, col) + T(cx, cy + 6, st, 12 if len(st) < 8 else 10, col, 900, True, 0.5) + T(cx, cy + 20, dt, 6.5, col, 800, ls=0.8) + '</g>')
def stamp_r(cx, cy, w, h, st, dt, col, rot):
    return (f'<g transform="rotate({rot} {cx} {cy})" opacity=".92"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="4" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<rect x="{cx - w / 2 + 5}" y="{cy - h / 2 + 5}" width="{w - 10}" height="{h - 10}" rx="2" fill="none" stroke="{col}" stroke-width="1.1" stroke-dasharray="3 2"/>'
            + T(cx, cy - 2, st, 13 if len(st) < 8 else 11.5, col, 900, True, 0.5) + T(cx, cy + 12, dt, 6.5, col, 800, ls=0.8) + '</g>')
b16 = svg(230, 300, stamp_c(60, 56, 46, "TEXAS", "JAN–FEB 2027", PUR, -8) + stamp_r(166, 58, 96, 60, "ARIZONA", "MAR 2027", INK, 7)
          + stamp_r(62, 152, 94, 58, "NEVADA", "APR 2027", INK, 5) + stamp_c(166, 152, 46, "CALIFORNIA", "APR–JUN 2027", PUR, -6)
          + stamp_c(62, 248, 44, "UTAH", "JUL 2027", PUR, 9) + stamp_r(166, 246, 100, 60, "COLORADO", "JUL 2027 · FINISH", INK, -5), "Passport stamps from every state")
f16 = svg(92, 64, f'<g transform="rotate(-6 46 32)"><rect x="6" y="6" width="80" height="52" rx="4" fill="none" stroke="{PUR}" stroke-width="2.5"/>' + pmark(28, 12, 36, PUR, PUR) + T(46, 48, "TOUR 2027", 8.5, PUR, 900, True, 1) + '</g>', "Tour 2027 stamp")
add("16-passport.dc.html", "16 · Passport stamps", [(f16, "left"), (b16, "chest")], LIGHT)

# 17 On repeat
defs = f'<defs><g id="b17-wm"><path d="{WB}" fill-rule="evenodd" vector-effect="non-scaling-stroke"/><path d="{WP}" fill-rule="evenodd" vector-effect="non-scaling-stroke"/></g></defs>'
reps = "".join(nest(WVB, 2, 8 + i * 24, 226, f'<use href="#b17-wm" fill="none" stroke="{LIL if i % 2 else WHT}" stroke-width="0.9" opacity="{0.4 + i * 0.15:.2f}"/>') for i in range(4))
add("17-on-repeat.dc.html", "17 · On repeat", [(svg(230, 152, defs + reps + wline(2, 104, 226, WHT, LIL) + T(118, 146, "TOUR 2027", 9, LIL, 800, True, 6), "Wordmark repeated"), "chest")], DARK)

# 18 City stop
d18 = (T(113, 50, "AUSTIN", 50, INK, 900, True, 0) + f'<path d="M14 62C80 70 160 70 220 56C160 80 80 82 14 62Z" fill="{PUR}"/>'
       + T(116, 92, "TX · STOP 01 · JANUARY 2027", 8, INK, 800, ls=2.6) + full(40, 106, 150, INK, PUR, INK, PUR))
add("18-city-stop.dc.html", "18 · City stop (one per city)", [(svg(230, 134, d18, "Austin city stop"), "chest")], LIGHT)

# 19 Clean panels, full hearts
d19 = (T(113, 38, "CLEAN", 40, INK, 900, True, -0.5) + T(113, 76, "PANELS.", 40, INK, 900, True, -0.5) + T(113, 114, "FULL", 40, PUR, 900, True, -0.5)
       + T(113, 152, "HEARTS.", 40, PUR, 900, True, -0.5) + full(40, 172, 150, INK, PUR, INK, PUR))
add("19-full-hearts.dc.html", "19 · Clean panels, full hearts", [(svg(230, 200, d19, "Clean panels. Full hearts."), "chest")], LIGHT)

# 20 The longest day
sunr = "".join(f'<line x1="{115 + 60 * math.cos(math.radians(a)):.1f}" y1="{115 + 60 * math.sin(math.radians(a)):.1f}" x2="{115 + (70 if k % 2 else 76) * math.cos(math.radians(a)):.1f}" y2="{115 + (70 if k % 2 else 76) * math.sin(math.radians(a)):.1f}"/>' for k, a in enumerate(range(0, 360, 15)))
d20 = (f'<defs><path id="b20-ring" d="M115 115m-98 0a98 98 0 1 1 196 0a98 98 0 1 1 -196 0"/></defs>'
       f'<circle cx="115" cy="115" r="112" fill="none" stroke="{LIL}" stroke-width="1.6"/><circle cx="115" cy="115" r="86" fill="none" stroke="{LIL}" stroke-width="1.2"/>'
       f'<text font-family="Inter Tight" font-weight="800" font-size="11" fill="{WHT}" letter-spacing="1.5"><textPath href="#b20-ring" textLength="612" lengthAdjust="spacing">THE LONGEST DAY · JUNE 21, 2027 · ON THE ROAD IN CALIFORNIA ·</textPath></text>'
       f'<g stroke="{LIL}" stroke-width="2.2" stroke-linecap="round">{sunr}</g>' + pmark(70, 86, 90, WHT, LIL) + T(116, 148, "06.21.27", 12, WHT, 800, True, 2))
add("20-longest-day.dc.html", "20 · The longest day", [(svg(230, 230, d20, "The longest day, June 21 2027"), "chest")], DARK)

boards, order, cell, row = {}, [], 0, 0
for i, (f, t, w, brk) in enumerate(D):
    span = 1 if w == 600 else 2
    if cell + span > 4 or (brk and cell) or (i and D[i - 1][0].startswith("08d")): cell, row = 0, row + 1
    boards[f] = {"x": cell * 680, "y": row * 840, "w": w, "h": 720, "title": t}
    order.append(f); cell += span
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
          "title": "Panels for Purpose tour shirts", "launch": {"view": "canvas"}, "pages": [], "boards": boards, "order": order,
          "notes": {"heading": {"x": 0, "y": -300, "text": "Panels for Purpose · 20 shirt ideas", "kind": "title1", "maxW": 2640}}, "designSystems": []}
json.dump(canvas, open(os.path.join(ROOT, "canvas.json"), "w"), indent=1)
print(len(D), [ (f, boards[f]['x'], boards[f]['y']) for f in order][-3:])
