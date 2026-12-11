import json, math, os, datetime
ROOT = "/home/claude/shirts/project"
A = dict(PM_W="/_blob/eb25cca250e16f9dcbc9a5ccf2058bd8", PM_C="/_blob/2b5271df508322884e22fafc7936c1de",
         LG_W="/_blob/2ecabba7d0b4bd9de2b60aa446675d51", LG_C="/_blob/768711079a7f9c2608824f77315ae663",
         VAN="/_blob/f1a534ce60b5d10e217efe5db2821dc7")
PUR, LIL, INK, YEL, ORG = "#7012f4", "#9b5cff", "#141418", "#ffc84d", "#ff8a4c"
RIB = "M50 3C29 3 23 26 35 43L17 101L32 106L50 66L68 106L83 101L65 43C77 26 71 3 50 3ZM50 15C62 15 64 30 57.5 40L50 52L42.5 40C36 30 38 15 50 15Z"
def ribbon(x, y, h, fill):  # top-left x,y, height h
    s = h / 110
    return f'<path transform="translate({x} {y}) scale({s:.3f})" fill="{fill}" fill-rule="evenodd" d="{RIB}"/>'
VANP = "M4 40V18Q4 8 14 8L84 6Q94 6 100 14L111 27Q119 29 119 37V42Q119 45 116 45H104A9 9 0 0 0 86 45H37A9 9 0 0 0 19 45H7Q4 45 4 40Z"
def van(x, y, w, fill):
    s = w / 123
    return (f'<g transform="translate({x} {y}) scale({s:.3f})" fill="{fill}"><path d="{VANP}"/>'
            '<circle cx="28" cy="45" r="7.5"/><circle cx="95" cy="45" r="7.5"/></g>')
TEE = "M150 22C170 58 230 58 250 22L330 46C350 56 372 90 394 130L346 160L318 122L320 420C240 432 160 432 80 420L82 122L54 160L6 130C28 90 50 56 70 46Z"
def tee_svg(x):
    return (f'<svg width="552" height="600" viewBox="0 0 400 435" aria-hidden="true" style="position: absolute; left: {x}px; top: 56px; filter: drop-shadow(0 18px 22px rgba(20, 15, 30, 0.18))">'
            '<path d="' + TEE + '" fill="{{shirt}}" stroke="{{edge}}" stroke-width="1.5"/>'
            '<path d="M150 22C170 58 230 58 250 22" fill="none" stroke="{{rib}}" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M82 122L54 160M318 122L346 160" stroke="#000" stroke-opacity="0.08" stroke-width="2"/>'
            '<path d="M90 130C96 220 94 330 90 414M310 130C304 220 306 330 310 414" fill="none" stroke="#000" stroke-opacity="0.05" stroke-width="12"/></svg>')
def svg(vb_w, vb_h, body, label):
    return f'<svg viewBox="0 0 {vb_w} {vb_h}" role="img" aria-label="{label}" style="display: block; width: 100%; height: auto">{body}</svg>'
FAMS = {"bebas": "Bebas+Neue", "oswald": "Oswald:wght@500;600;700", "anton": "Anton", "caveat": "Caveat:wght@700",
        "arvo": "Arvo:wght@700", "shrikhand": "Shrikhand", "overpass": "Overpass:wght@800;900", "grotesk": "Space+Grotesk:wght@700",
        "righteous": "Righteous", "graduate": "Graduate", "mono": "Space+Mono:wght@400;700", "archivo": "Archivo+Black",
        "tight": "Inter+Tight:wght@700;800", "inter": "Inter:wght@500;700"}

def board(fname, title, sides, shirt, swatches, fonts):
    """sides: list of (html, box) ; box = 'chest' | 'left' | (dx, top, width)"""
    W = 600 if len(sides) == 1 else 1280
    light = shirt.lower() in ("#f5f4f0", "#ffffff", "#efe6d2", "#d8c7a3", "#c9def2", "#b8b6b1", "#d9c9a8")
    bg = "#dedad3" if light else "#ecebe7"
    parts = []
    for i, (html, box) in enumerate(sides):
        tx = 24 + i * 680
        parts.append(tee_svg(tx))
        if box == "chest": l, t, w = tx + 161, 178, 230
        elif box == "left": l, t, w = tx + 326, 184, 92
        else: l, t, w = tx + box[0], box[1], box[2]
        parts.append(f'<div style="position: absolute; left: {l}px; top: {t}px; width: {w}px">{html}</div>')
        if len(sides) == 2:
            parts.append(f'<p style="position: absolute; left: {tx}px; top: 676px; width: 552px; margin: 0; text-align: center; font: 600 12px/1 Inter, system-ui, sans-serif; letter-spacing: 0.28em; color: #5f596b">{"FRONT" if i == 0 else "BACK"}</p>')
    fam = "&".join("family=" + FAMS[f] for f in sorted(set(fonts) | {"inter"}))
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fam}&display=swap">
<style>
body{{margin:0}}
a{{color:#5f596b}}a:hover{{color:#141418}}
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

D = []   # (file, title, cells)
DARK = ["#141418", "#2e3036", "#3b1a85", "#1b1e3d"]
LIGHT = ["#f5f4f0", "#b8b6b1", "#d9c9a8", "#c9def2"]

# 01 The tour tee
stops = [("JAN", "AUSTIN, TX"), ("JAN–FEB", "SAN ANTONIO, TX"), ("FEB", "HOUSTON, TX"), ("FEB", "DALLAS, TX"), ("MAR", "ARIZONA"),
         ("APR", "NEVADA"), ("APR–JUN", "CALIFORNIA"), ("JUN 21", "THE LONGEST DAY"), ("JUL", "UTAH"), ("JUL", "COLORADO")]
rows = "".join(f'<text x="80" y="{96 + i * 19}" text-anchor="end" font-family="Oswald" font-weight="500" font-size="10" fill="{LIL}" letter-spacing="1">{d}</text>'
               f'<text x="90" y="{96 + i * 19}" font-family="Oswald" font-weight="700" font-size="12.5" fill="#fff" letter-spacing="1">{c}</text>' for i, (d, c) in enumerate(stops))
back = svg(230, 344, f'<text x="115" y="14" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="11" fill="{LIL}" letter-spacing="3.5">PANELS FOR PURPOSE</text>'
       f'<text x="115" y="64" text-anchor="middle" font-family="Bebas Neue" font-size="54" fill="#fff" letter-spacing="2">TOUR 2027</text>{rows}'
       f'{ribbon(103, 284, 26, LIL)}<text x="115" y="324" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8" fill="#d9d3e6" letter-spacing="1.5">HALF OF EVERY JOB GOES TO</text><text x="115" y="336" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8" fill="#d9d3e6" letter-spacing="1.5">FAMILIES FACING ALZHEIMER&#39;S</text>', "Tour back print listing every stop")
front = (f'<img src="{A["LG_W"]}" alt="Panels for Purpose logo" style="display: block; width: 214px; margin: 18px auto 0">'
         f'<p style="margin: 10px 0 0; text-align: center; font: 700 11px/1 Oswald, sans-serif; letter-spacing: 0.42em; color: {LIL}">TOUR 2027</p>')
D.append(("Main.dc.html", "01 · The tour tee", board("Main.dc.html", "The tour tee", [(front, "chest"), (back, "chest")], "#141418", DARK, ["oswald", "bebas"])))

# 02 National park badge
park = svg(230, 230, f'''<defs><clipPath id="pk-in"><circle cx="115" cy="115" r="80"/></clipPath>
<path id="pk-top" d="M23 115A92 92 0 0 1 207 115"/><path id="pk-bot" d="M12 115A103 103 0 0 0 218 115"/></defs>
<circle cx="115" cy="115" r="110" fill="none" stroke="#2e3b2f" stroke-width="4"/><circle cx="115" cy="115" r="82" fill="none" stroke="#2e3b2f" stroke-width="2.5"/>
<text font-family="Arvo" font-weight="700" font-size="15" fill="#2e3b2f" letter-spacing="2"><textPath href="#pk-top" startOffset="50%" text-anchor="middle">PANELS FOR PURPOSE</textPath></text>
<text font-family="Arvo" font-weight="700" font-size="12" fill="#2e3b2f" letter-spacing="2"><textPath href="#pk-bot" startOffset="50%" text-anchor="middle">AUSTIN TO THE ROCKIES</textPath></text>
<path d="M8 115l4-3 4 3-4 3zM214 115l4-3 4 3-4 3z" fill="#c8642d"/>
<g clip-path="url(#pk-in)"><circle cx="146" cy="92" r="22" fill="#c8642d"/>
<path d="M30 150L72 98L96 124L126 82L168 136L190 116L214 150V200H30Z" fill="#2e3b2f"/>
<path d="M126 82L116 96L124 94L130 100L136 92Z M72 98L64 108L72 106L78 112Z" fill="#d9c9a8"/>
<rect x="30" y="152" width="170" height="60" fill="#2e3b2f"/><path d="M40 166H190" stroke="#d9c9a8" stroke-width="2" stroke-dasharray="10 7"/>
{van(84, 128, 62, "#c8642d")}</g>
<rect x="68" y="176" width="94" height="20" rx="2" fill="#c8642d"/><text x="115" y="190.5" text-anchor="middle" font-family="Arvo" font-weight="700" font-size="11" fill="#2e3b2f" letter-spacing="2">EST. 2027</text>''', "National park style badge with mountains and the van")
D.append(("02-national-park.dc.html", "02 · National park badge", board("02-national-park.dc.html", "National park badge", [(park, "chest")], "#d9c9a8", ["#d9c9a8", "#5b6b4e", "#f5f4f0", "#2e3036"], ["arvo"])))

# 03 More light
rays = "".join(f'<line x1="{60 + 34 * math.cos(math.radians(a)):.1f}" y1="{56 - 34 * math.sin(math.radians(a)):.1f}" x2="{60 + 46 * math.cos(math.radians(a)):.1f}" y2="{56 - 46 * math.sin(math.radians(a)):.1f}"/>' for a in range(20, 161, 20))
more = (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 12px; padding-top: 4px">'
        f'<div style="position: relative; width: 120px; height: 74px"><svg viewBox="0 0 120 74" aria-hidden="true" style="position: absolute; inset: 0; width: 120px; height: 74px"><g stroke="{PUR}" stroke-width="3" stroke-linecap="round">{rays}</g></svg>'
        f'<img src="{A["PM_C"]}" alt="Panels for Purpose P mark" style="position: absolute; left: 24px; top: 34px; width: 72px"></div>'
        f'<p style="margin: 0; text-align: center; font: 800 23px/1.1 \'Inter Tight\', sans-serif; letter-spacing: -0.01em; color: {INK}">Every panel<br>brings <span style="color: {PUR}">more light.</span></p></div>')
D.append(("03-more-light.dc.html", "03 · Every panel brings more light", board("03-more-light.dc.html", "Every panel brings more light", [(more, "chest")], "#f5f4f0", LIGHT, ["tight"])))

# 04 Half
half = (f'<div style="text-align: center; color: #fff; padding-top: 4px">'
        f'<p style="margin: 0; font: 400 108px/0.92 Anton, sans-serif; color: {LIL}">50%</p>'
        f'<p style="margin: 10px 0 0; font: 700 13px/1.4 Oswald, sans-serif; letter-spacing: 0.16em">OF EVERY JOB GOES TO<br>FAMILIES FACING<br>ALZHEIMER&#39;S</p>'
        f'<img src="{A["PM_W"]}" alt="Panels for Purpose P mark" style="display: block; width: 48px; margin: 16px auto 0"></div>')
D.append(("04-half.dc.html", "04 · Half of every job", board("04-half.dc.html", "Half of every job", [(half, "chest")], "#141418", DARK, ["anton", "oswald"])))

# 05 Inspired by my dad
dad = (f'<div style="text-align: center; padding-top: 34px">'
       f'<p style="margin: 0; font: 700 46px/0.95 Caveat, cursive; color: #1d1b22; transform: rotate(-4deg)">Inspired by<br>my dad</p>'
       f'<div style="display: flex; align-items: center; justify-content: center; gap: 8px; margin-top: 18px">'
       f'<svg viewBox="0 0 100 110" aria-hidden="true" style="width: 13px; height: 14px"><path fill="{PUR}" fill-rule="evenodd" d="{RIB}"/></svg>'
       f'<span style="font: 800 9px/1 \'Inter Tight\', sans-serif; letter-spacing: 0.32em; color: #1d1b22">PANELS FOR PURPOSE</span></div></div>')
D.append(("05-inspired-by-my-dad.dc.html", "05 · Inspired by my dad", board("05-inspired-by-my-dad.dc.html", "Inspired by my dad", [(dad, "chest")], "#b8b6b1", ["#b8b6b1", "#f5f4f0", "#c9b8f5", "#d9c9a8"], ["caveat", "tight"])))

# 06 Greetings from the road
road = svg(230, 64, f'<text x="117" y="50" text-anchor="middle" font-family="Shrikhand" font-size="40" fill="{YEL}" textLength="212" lengthAdjust="spacingAndGlyphs">THE ROAD</text>'
           f'<text x="114" y="47" text-anchor="middle" font-family="Shrikhand" font-size="40" fill="{PUR}" textLength="212" lengthAdjust="spacingAndGlyphs">THE ROAD</text>', "The road")
greet = (f'<p style="margin: 0; text-align: center; font: 700 28px/1 Caveat, cursive; color: {INK}">Greetings from</p>{road}'
         f'<img src="{A["VAN"]}" alt="The Panels for Purpose van" style="display: block; width: 196px; margin: 4px auto 0">'
         f'<p style="margin: 8px 0 0; text-align: center; font: 800 10px/1 \'Inter Tight\', sans-serif; letter-spacing: 0.3em; color: {INK}">PANELS FOR PURPOSE · 2027</p>')
D.append(("06-greetings.dc.html", "06 · Greetings from the road", board("06-greetings.dc.html", "Greetings from the road", [(greet, "chest")], "#f5f4f0", LIGHT, ["caveat", "shrikhand", "tight"])))

# 07 Highway shield
hw = svg(230, 250, f'''<path d="M58 22Q115 -2 172 22Q175 46 170 70Q160 118 115 140Q70 118 60 70Q55 46 58 22Z" fill="{PUR}" stroke="#fff" stroke-width="4"/>
<path d="M60 44Q115 36 170 44" stroke="#fff" stroke-width="3" fill="none"/><path d="M58 22Q115 -2 172 22Q174 33 171 44Q115 36 59 44Q56 33 58 22Z" fill="{LIL}"/>
<text x="115" y="37" text-anchor="middle" font-family="Overpass" font-weight="900" font-size="13" fill="#fff" letter-spacing="2">TOUR</text>
<text x="115" y="104" text-anchor="middle" font-family="Overpass" font-weight="900" font-size="58" fill="#fff">27</text>
<rect x="14" y="158" width="202" height="78" rx="9" fill="{PUR}"/><rect x="19" y="163" width="192" height="68" rx="6" fill="none" stroke="#fff" stroke-width="2"/>
<text x="115" y="192" text-anchor="middle" font-family="Overpass" font-weight="900" font-size="21" fill="#fff" letter-spacing=".5">THE ROCKIES →</text>
<text x="115" y="216" text-anchor="middle" font-family="Overpass" font-weight="800" font-size="10.5" fill="#e6dbff" letter-spacing="1">VIA AZ · NV · CA · UT</text>''', "Highway shield and road sign to the Rockies")
D.append(("07-highway.dc.html", "07 · Highway shield", board("07-highway.dc.html", "Highway shield", [(hw, "chest")], "#2e3036", DARK, ["overpass"])))

# 08 Solar cell heart
cells = []
cols, rws, cs, gp = 13, 12, 14.5, 2.2
for r in range(rws):
    for c in range(cols):
        x = (c - (cols - 1) / 2) / 5.0; y = ((rws - 1) / 2 - r) / 5.0 + 0.15
        if (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0:
            col = PUR if (r + c) % 5 == 0 else ("#c6a8ff" if (r * 3 + c) % 7 == 0 else LIL)
            cells.append(f'<rect x="{12 + c * (cs + gp):.1f}" y="{4 + r * (cs + gp):.1f}" width="{cs}" height="{cs}" rx="1.5" fill="{col}"/>')
heart = svg(230, 250, "".join(cells) + f'<text x="115" y="226" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="16.5" fill="#fff" letter-spacing="1.5">PANELS FOR PURPOSE</text>'
            f'<text x="115" y="244" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="8.5" fill="{LIL}" letter-spacing="2">EVERY PANEL BRINGS MORE LIGHT</text>', "Heart built from solar cells")
D.append(("08-solar-heart.dc.html", "08 · Solar cell heart", board("08-solar-heart.dc.html", "Solar cell heart", [(heart, "chest")], "#141418", DARK, ["grotesk"])))

# 09 Retro sunset
bands = [(0, 46, YEL), (49, 62, ORG), (66, 76, "#f0607a"), (81, 90, "#b03aa8"), (96, 104, PUR), (111, 116, PUR)]
bandsvg = "".join(f'<rect x="20" y="{30 + a}" width="190" height="{b - a}" fill="{c}"/>' for a, b, c in bands)
sun = svg(230, 222, f'''<defs><clipPath id="ss-c"><circle cx="115" cy="146" r="96"/></clipPath></defs>
<g clip-path="url(#ss-c)">{bandsvg}</g><path d="M6 147H224" stroke="#2a1f3d" stroke-width="3"/>{van(58, 98, 114, "#2a1f3d")}
<text x="115" y="186" text-anchor="middle" font-family="Righteous" font-size="18" fill="#2a1f3d" letter-spacing="1">PANELS FOR PURPOSE</text>
<text x="115" y="207" text-anchor="middle" font-family="Righteous" font-size="9.5" fill="#b03aa8" letter-spacing="1.5">AUSTIN TO THE ROCKIES · 2027</text>''', "Seventies sunset with the van on the horizon")
D.append(("09-retro-sunset.dc.html", "09 · Retro sunset", board("09-retro-sunset.dc.html", "Retro sunset", [(sun, "chest")], "#efe6d2", ["#efe6d2", "#f5f4f0", "#c9def2", "#b8b6b1"], ["righteous"])))

# 10 The crew
crew_f = (f'<img src="{A["PM_W"]}" alt="P mark" style="display: block; width: 62px; margin: 0 auto">'
          f'<p style="margin: 6px 0 0; text-align: center; font: 700 8px/1 Oswald, sans-serif; letter-spacing: 0.34em; color: #fff">CREW 2027</p>')
sunico = '<circle cx="115" cy="210" r="9" fill="#ffd166"/>' + "".join(f'<line x1="{115 + 13 * math.cos(math.radians(a)):.1f}" y1="{210 + 13 * math.sin(math.radians(a)):.1f}" x2="{115 + 19 * math.cos(math.radians(a)):.1f}" y2="{210 + 19 * math.sin(math.radians(a)):.1f}" stroke="#ffd166" stroke-width="2.5" stroke-linecap="round"/>' for a in range(0, 360, 45))
crew_b = svg(230, 290, f'''<text x="115" y="44" text-anchor="middle" font-family="Anton" font-size="46" fill="#fff">I HELPED</text>
<text x="115" y="98" text-anchor="middle" font-family="Anton" font-size="46" fill="#ffd166">BRING</text>
<text x="115" y="176" text-anchor="middle" font-family="Anton" font-size="78" fill="#fff">LIGHT</text>{sunico}
<text x="115" y="256" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="11" fill="#fff" letter-spacing="2.5">PANELS FOR PURPOSE CREW</text>
<text x="115" y="274" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8.5" fill="#cdb8ff" letter-spacing="2.5">AUSTIN TO THE ROCKIES · 2027</text>''', "I helped bring light")
D.append(("10-crew.dc.html", "10 · The crew", board("10-crew.dc.html", "The crew", [(crew_f, "left"), (crew_b, "chest")], "#3b1a85", ["#3b1a85", "#141418", "#2e3036", "#1b1e3d"], ["anton", "oswald"])))

# 11 They ride with us
names = [["Grandpa Joe", "Mom"], ["Nana Rose", "Dad", "Pops"], ["Aunt Linda", "Nurse Kim"], ["Abuela", "Mr. Ortiz", "Mimi"], ["Grandma June", "Uncle Ray"],
         ["Miss Carol", "Papa", "Gigi"], ["Coach Dan", "Granny Mae"], ["Aunt Sue", "Big Mike", "Bea"], ["Nurse Tony", "Mama Lou"], ["Gramps", "Ms. Patty", "Uncle Al"]]
nl = ""
for i, row in enumerate(names):
    sz = 19 if i % 2 == 0 else 16.5
    spans = "".join(f'<tspan fill="{"#fff" if (i + j) % 3 else LIL}">{n}{"  ·  " if j < len(row) - 1 else ""}</tspan>' for j, n in enumerate(row))
    nl += f'<text x="115" y="{44 + i * 23}" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="{sz}">{spans}</text>'
ride_b = svg(230, 320, f'<text x="115" y="14" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="10" fill="{LIL}" letter-spacing="3">EVERYONE WHO RODE WITH US</text>{nl}'
             f'{ribbon(105, 272, 22, LIL)}<text x="115" y="312" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8" fill="#d9d3e6" letter-spacing="2.5">PANELS FOR PURPOSE · 2027</text>', "Names of everyone who rode with us")
ride_f = (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px; padding-top: 12px">'
          f'<svg viewBox="0 0 100 110" aria-hidden="true" style="width: 22px; height: 24px"><path fill="{LIL}" fill-rule="evenodd" d="{RIB}"/></svg>'
          f'<p style="margin: 0; font: 700 13px/1 Oswald, sans-serif; letter-spacing: 0.3em; color: #fff">THEY RIDE WITH US</p>'
          f'<p style="margin: 0; font: 500 9px/1 Oswald, sans-serif; letter-spacing: 0.3em; color: {LIL}">2027</p></div>')
D.append(("11-they-ride-with-us.dc.html", "11 · They ride with us", board("11-they-ride-with-us.dc.html", "They ride with us", [(ride_f, "chest"), (ride_b, "chest")], "#141418", DARK, ["oswald", "caveat"])))

# 12 Mile marker
st = ["TX", "AZ", "NV", "CA", "UT", "CO"]
dots = "".join(f'<circle cx="{20 + i * 38}" cy="78" r="6" fill="{PUR if i == 0 else "#fff"}" stroke="{PUR}" stroke-width="3"/>'
               f'<text x="{20 + i * 38}" y="100" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="11" fill="{INK}">{s}</text>' for i, s in enumerate(st))
mile = svg(230, 170, f'''<text x="115" y="16" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="12.5" fill="{INK}" letter-spacing="1">AUSTIN → THE ROCKIES</text>
<text x="115" y="32" text-anchor="middle" font-family="Space Mono" font-size="8" fill="#5f596b" letter-spacing="1.5">MILE 0 · JANUARY 2027</text>
{van(6, 46, 30, PUR)}<path d="M20 78H210" stroke="{INK}" stroke-width="2.5"/>{dots}
<text x="115" y="134" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="9" fill="{INK}" letter-spacing=".5">ONE VAN. HALF OF EVERY JOB</text>
<text x="115" y="148" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="9" fill="{INK}" letter-spacing=".5">TO FAMILIES FACING ALZHEIMER&#39;S.</text>''', "Route from Texas to Colorado")
D.append(("12-mile-marker.dc.html", "12 · Mile marker", board("12-mile-marker.dc.html", "Mile marker", [(mile, "chest")], "#f5f4f0", LIGHT, ["mono"])))

# 13 Varsity
var = svg(230, 220, f'''<defs><path id="vs-arc" d="M14 96Q115 18 216 96"/></defs>
<text font-family="Graduate" font-size="30" fill="#5a1fd0" stroke="#fff" stroke-width="5" paint-order="stroke" letter-spacing="1"><textPath href="#vs-arc" startOffset="50%" text-anchor="middle">PURPOSE</textPath></text>
<text x="115" y="160" text-anchor="middle" font-family="Graduate" font-size="84" fill="#5a1fd0" stroke="#fff" stroke-width="6" paint-order="stroke">27</text>
<text x="115" y="190" text-anchor="middle" font-family="Graduate" font-size="10" fill="#2a1f3d" letter-spacing="1">DEPT. OF BRINGING LIGHT</text>
<text x="115" y="208" text-anchor="middle" font-family="Graduate" font-size="8.5" fill="#2a1f3d" letter-spacing="2">EST. AUSTIN, TX</text>''', "Varsity style Purpose 27")
D.append(("13-varsity.dc.html", "13 · Varsity", board("13-varsity.dc.html", "Varsity", [(var, "chest")], "#b8b6b1", ["#b8b6b1", "#f5f4f0", "#3b1a85", "#141418"], ["graduate"])))

# 14 The ribbon
rl = "".join(f'<line x1="{115 + r1 * math.cos(math.radians(a)):.1f}" y1="{108 + r1 * math.sin(math.radians(a)):.1f}" x2="{115 + r2 * math.cos(math.radians(a)):.1f}" y2="{108 + r2 * math.sin(math.radians(a)):.1f}"/>'
             for k, a in enumerate(range(0, 360, 12)) for r1, r2 in [(64, 100 if k % 2 == 0 else 86)])
rib = svg(230, 262, f'<g stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".9">{rl}</g>{ribbon(79, 70, 80, LIL)}'
          f'<text x="115" y="236" text-anchor="middle" font-family="Inter Tight" font-weight="800" font-size="11.5" fill="#fff" letter-spacing="3.4">PANELS FOR PURPOSE</text>'
          f'<text x="115" y="254" text-anchor="middle" font-family="Inter Tight" font-weight="700" font-size="8" fill="{LIL}" letter-spacing="1.2">FOR FAMILIES FACING ALZHEIMER&#39;S</text>', "Awareness ribbon with rays of light")
D.append(("14-the-ribbon.dc.html", "14 · The ribbon", board("14-the-ribbon.dc.html", "The ribbon", [(rib, "chest")], "#141418", DARK, ["tight"])))

# 15 Coordinates
coord = (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; padding-top: 28px">'
         f'<img src="{A["PM_C"]}" alt="Panels for Purpose P mark" style="display: block; width: 46px">'
         f'<p style="margin: 0; font: 700 13px/1 \'Space Mono\', monospace; color: {INK}">30.2672° N, 97.7431° W</p>'
         f'<p style="margin: 0; font: 400 8px/1 \'Space Mono\', monospace; letter-spacing: 0.22em; color: #5f596b">WHERE IT STARTED · AUSTIN, TX</p></div>')
D.append(("15-coordinates.dc.html", "15 · Where it started", board("15-coordinates.dc.html", "Where it started", [(coord, "chest")], "#f5f4f0", LIGHT, ["mono"])))

# 16 Passport stamps
def stamp_circle(cx, cy, r, top, mid, bot, col, rot):
    return (f'<g transform="rotate({rot} {cx} {cy})" fill="none" stroke="{col}" opacity=".9"><circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r - 6}" stroke-width="1.2"/>'
            f'<text x="{cx}" y="{cy - 6}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{14 if len(mid) < 7 else 11}" fill="{col}" stroke="none" letter-spacing="1">{mid}</text>'
            f'<text x="{cx}" y="{cy + 10}" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="7.5" fill="{col}" stroke="none">{bot}</text>'
            f'<text x="{cx}" y="{cy - r + 16}" text-anchor="middle" font-family="Space Mono" font-size="5.5" fill="{col}" stroke="none" letter-spacing="1">{top}</text></g>')
def stamp_rect(cx, cy, w, h, mid, bot, col, rot):
    return (f'<g transform="rotate({rot} {cx} {cy})" fill="none" stroke="{col}" opacity=".9"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="4" stroke-width="3"/>'
            f'<rect x="{cx - w / 2 + 5}" y="{cy - h / 2 + 5}" width="{w - 10}" height="{h - 10}" rx="2" stroke-width="1.2" stroke-dasharray="3 2"/>'
            f'<text x="{cx}" y="{cy}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{14 if len(mid) < 8 else 12}" fill="{col}" stroke="none" letter-spacing="1">{mid}</text>'
            f'<text x="{cx}" y="{cy + 14}" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="7.5" fill="{col}" stroke="none">{bot}</text></g>')
RUST = "#a3402c"; DP = "#5a1fd0"
pp_b = svg(230, 300, stamp_circle(60, 56, 46, "TOUR &#39;27", "TEXAS", "JAN–FEB 2027", DP, -8) + stamp_rect(166, 58, 96, 62, "ARIZONA", "MAR 2027", RUST, 7)
           + stamp_rect(62, 152, 92, 58, "NEVADA", "APR 2027", RUST, 5) + stamp_circle(166, 152, 46, "LONGEST DAY", "CALIFORNIA", "APR–JUN 2027", DP, -6)
           + stamp_circle(62, 248, 44, "TOUR &#39;27", "UTAH", "JUL 2027", DP, 9) + stamp_rect(166, 246, 100, 62, "COLORADO", "JUL 2027 · FINISH", RUST, -5), "Passport stamps from every state on the tour")
pp_f = svg(92, 64, f'<g transform="rotate(-6 46 32)" fill="none" stroke="{DP}"><rect x="6" y="8" width="80" height="48" rx="4" stroke-width="2.5"/>'
           f'<text x="46" y="30" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="11" fill="{DP}" stroke="none" letter-spacing="1">TOUR 2027</text>'
           f'<text x="46" y="45" text-anchor="middle" font-family="Space Mono" font-weight="700" font-size="5.5" fill="{DP}" stroke="none">PANELS FOR PURPOSE</text></g>', "Tour 2027 stamp")
D.append(("16-passport.dc.html", "16 · Passport stamps", board("16-passport.dc.html", "Passport stamps", [(pp_f, "left"), (pp_b, "chest")], "#d8c7a3", ["#d8c7a3", "#f5f4f0", "#b8b6b1", "#c9def2"], ["oswald", "mono"])))

# 17 Forecast
fc = svg(230, 200, f'''<text x="115" y="14" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="11" fill="#1b2a4a" letter-spacing="4">TODAY&#39;S FORECAST</text>
<circle cx="60" cy="74" r="24" fill="#ffc233" stroke="#1b2a4a" stroke-width="3"/>{"".join(f'<line x1="{60 + 31 * math.cos(math.radians(a)):.1f}" y1="{74 + 31 * math.sin(math.radians(a)):.1f}" x2="{60 + 40 * math.cos(math.radians(a)):.1f}" y2="{74 + 40 * math.sin(math.radians(a)):.1f}" stroke="#1b2a4a" stroke-width="3" stroke-linecap="round"/>' for a in range(0, 360, 45))}
<text x="166" y="94" text-anchor="middle" font-family="Anton" font-size="54" fill="#1b2a4a">100%</text>
<text x="115" y="150" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="30" fill="{PUR}">chance of more light</text>
<text x="115" y="184" text-anchor="middle" font-family="Oswald" font-weight="500" font-size="8.5" fill="#1b2a4a" letter-spacing="3">PANELS FOR PURPOSE · AUSTIN, TX</text>''', "Forecast: 100% chance of more light")
D.append(("17-forecast.dc.html", "17 · The forecast", board("17-forecast.dc.html", "The forecast", [(fc, "chest")], "#c9def2", ["#c9def2", "#f5f4f0", "#efe6d2", "#b8b6b1"], ["oswald", "anton", "caveat"])))

# 18 Uniform
uni = (f'<img src="{A["PM_W"]}" alt="P mark" style="display: block; width: 58px; margin: 0 auto">'
       f'<p style="margin: 7px 0 0; text-align: center; font: 800 6.5px/1.3 \'Inter Tight\', sans-serif; letter-spacing: 0.24em; color: #fff">PANELS FOR PURPOSE</p>'
       f'<p style="margin: 3px 0 0; text-align: center; font: 700 5.5px/1 \'Inter Tight\', sans-serif; letter-spacing: 0.24em; color: {LIL}">EXTERIOR CLEANING</p>')
D.append(("18-uniform.dc.html", "18 · On the job", board("18-uniform.dc.html", "On the job", [(uni, "left")], "#2e3036", DARK, ["tight"])))

# 19 Clean panels, full hearts
cp = (f'<div style="padding-top: 8px; text-align: center">'
      f'<p style="margin: 0; font: 400 40px/0.98 \'Archivo Black\', sans-serif; letter-spacing: -0.01em; color: {INK}">CLEAN<br>PANELS.</p>'
      f'<p style="margin: 2px 0 0; font: 400 40px/0.98 \'Archivo Black\', sans-serif; letter-spacing: -0.01em; color: {PUR}">FULL<br>HEARTS.</p>'
      f'<div style="display: flex; align-items: center; justify-content: center; gap: 7px; margin-top: 14px">'
      f'<svg viewBox="0 0 100 110" aria-hidden="true" style="width: 11px; height: 12px"><path fill="{PUR}" fill-rule="evenodd" d="{RIB}"/></svg>'
      f'<span style="font: 800 8.5px/1 \'Inter Tight\', sans-serif; letter-spacing: 0.3em; color: {INK}">PANELS FOR PURPOSE</span></div></div>')
D.append(("19-full-hearts.dc.html", "19 · Clean panels, full hearts", board("19-full-hearts.dc.html", "Clean panels, full hearts", [(cp, "chest")], "#f5f4f0", LIGHT, ["archivo", "tight"])))

# 20 The longest day
sunr = "".join(f'<line x1="{115 + 50 * math.cos(math.radians(a)):.1f}" y1="{115 + 50 * math.sin(math.radians(a)):.1f}" x2="{115 + (62 if k % 2 else 70) * math.cos(math.radians(a)):.1f}" y2="{115 + (62 if k % 2 else 70) * math.sin(math.radians(a)):.1f}"/>' for k, a in enumerate(range(0, 360, 15)))
ld = svg(230, 230, f'''<defs><path id="ld-ring" d="M115 115m-96 0a96 96 0 1 1 192 0a96 96 0 1 1 -192 0"/></defs>
<circle cx="115" cy="115" r="111" fill="none" stroke="{LIL}" stroke-width="2"/><circle cx="115" cy="115" r="80" fill="none" stroke="{LIL}" stroke-width="1.5"/>
<text font-family="Oswald" font-weight="600" font-size="12.5" fill="#ffd166" letter-spacing="2"><textPath href="#ld-ring" startOffset="0" textLength="596" lengthAdjust="spacing">THE LONGEST DAY · JUNE 21, 2027 · PANELS FOR PURPOSE · TOUR 2027 ·</textPath></text>
<g stroke="#ffd166" stroke-width="2.5" stroke-linecap="round">{sunr}</g><circle cx="115" cy="115" r="44" fill="#ffd166"/>
<text x="115" y="123" text-anchor="middle" font-family="Anton" font-size="22" fill="#1b1e3d">06·21·27</text>''', "The longest day, June 21 2027")
D.append(("20-longest-day.dc.html", "20 · The longest day", board("20-longest-day.dc.html", "The longest day", [(ld, "chest")], "#1b1e3d", ["#1b1e3d", "#141418", "#3b1a85", "#2e3036"], ["oswald", "anton"])))

# layout: rows of 4 cells (600 wide, 80 apart); doubles take two cells
boards, order, cell, row, y = {}, [], 0, 0, 0
for f, t, w in D:
    span = 1 if w == 600 else 2
    if cell + span > 4: cell, row = 0, row + 1
    boards[f] = {"x": cell * 680, "y": row * 840, "w": w, "h": 720, "title": t}
    order.append(f); cell += span
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
          "title": "Panels for Purpose tour shirts", "launch": {"view": "canvas"}, "pages": [], "boards": boards, "order": order,
          "notes": {"heading": {"x": 0, "y": -300, "text": "Panels for Purpose · 20 shirt ideas", "kind": "title1", "maxW": 2640}}, "designSystems": []}
json.dump(canvas, open(os.path.join(ROOT, "canvas.json"), "w"), indent=1)
for f in order: print(f, boards[f]["x"], boards[f]["y"], boards[f]["w"])
