import json, math, os, datetime
ROOT = "/home/claude/socks/project"
S = json.load(open("/home/claude/pfp-gen/shapes.json"))
PB, PS, WB, WP = S["pblack"], S["purple"], S["wm_black"], S["wm_purple"]
INK, PUR, LIL, SOFT, WHT, DEEP = "#0e1012", "#7012f4", "#9b5cff", "#c9b3ff", "#ffffff", "#4a14b5"
EVB = (371.1, 62.4, 899.3, 413.4)
RIB = "M50 3C29 3 23 26 35 43L17 101L32 106L50 66L68 106L83 101L65 43C77 26 71 3 50 3ZM50 15C62 15 64 30 57.5 40L50 52L42.5 40C36 30 38 15 50 15Z"
def pth(d, c): return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>'
def pmark(x, y, w, body, sw):
    h = w * EVB[3] / EVB[2]
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{EVB[0]} {EVB[1]} {EVB[2]} {EVB[3]}" overflow="visible">{pth(PB, body)}{pth(PS, sw)}</svg>'
def ribbon(x, y, h, fill, rot=0):
    s = h / 110
    return f'<path transform="translate({x} {y}) rotate({rot} {50 * s:.1f} {55 * s:.1f}) scale({s:.3f})" fill="{fill}" fill-rule="evenodd" d="{RIB}"/>'
def T(x, y, s, size, fill, weight=800, italic=False, ls=0, anchor="middle", fam="Inter Tight", extra=""):
    it = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{weight}"{it} font-size="{size}" fill="{fill}" letter-spacing="{ls}"{extra}>{s}</text>'

SOCK = "M44 0H156V282C156 300 168 316 190 324L240 342C266 352 274 384 256 404C244 418 226 422 204 420L96 412C58 410 30 384 30 348C30 328 44 312 44 296Z"
HEEL = "M24 326C24 386 54 414 96 416L108 370C82 366 62 350 52 318Z"
TOE = "M222 334C270 348 280 388 258 406C246 420 226 424 200 422C214 398 222 366 222 334Z"

def sock(uid, base, pattern, heel, toe, cuff, cuff_stripes=()):
    """One crew sock, facing right, in a 280 x 430 box."""
    dark = (lambda c: (int(c[1:3], 16) * 299 + int(c[3:5], 16) * 587 + int(c[5:7], 16) * 114) / 1000 < 140)(base)
    rib = "#000" if not dark else "#fff"
    stripes = "".join(f'<rect x="0" y="{y}" width="280" height="{h}" fill="{c}"/>' for y, h, c in cuff_stripes)
    ribs = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="40" stroke="{rib}" stroke-opacity=".12" stroke-width="1.6"/>' for x in range(48, 156, 6))
    return f'''<svg width="280" height="430" viewBox="0 0 280 430" overflow="visible">
<defs><clipPath id="{uid}-c"><path d="{SOCK}"/></clipPath>
<linearGradient id="{uid}-sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient>
<linearGradient id="{uid}-fs" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient></defs>
<g clip-path="url(#{uid}-c)">
<rect width="280" height="430" fill="{base}"/>{pattern}
<path d="{HEEL}" fill="{heel}"/><path d="{TOE}" fill="{toe}"/>
<rect x="0" y="0" width="280" height="40" fill="{cuff}"/>{stripes}{ribs}
<rect x="0" y="38" width="280" height="3" fill="#000" opacity=".1"/>
<rect width="280" height="430" fill="url(#{uid}-sh)"/><rect width="280" height="430" fill="url(#{uid}-fs)"/>
</g>
<path d="{SOCK}" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="1.4"/>
</svg>'''

def board(fname, title, uid, mk, light):
    W, H = 600, 720
    bg = "#dedad3" if light else "#ecebe7"
    a = mk(uid + "a"); b = mk(uid + "b")
    body = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; inset: 0">'
            f'<ellipse cx="300" cy="640" rx="250" ry="18" fill="#000" opacity=".10"/>'
            f'<g transform="translate(40 178) rotate(-4 140 215)" style="filter: drop-shadow(0 14px 18px rgba(20, 15, 30, 0.22))">{a}</g>'
            f'<g transform="translate(286 150) rotate(3 140 215)" style="filter: drop-shadow(0 14px 18px rgba(20, 15, 30, 0.22))">{b}</g></svg>')
    props = json.dumps({"$preview": {"width": W, "height": H}})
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Inter+Tight:ital,wght@0,800;0,900;1,800;1,900&display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: {W}px; height: {H}px; background: {bg}; overflow: hidden">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    open(os.path.join(ROOT, fname), "w").write(doc)

D = []
def add(fname, title, uid, mk, light=True):
    board(fname, title, uid, mk, light); D.append((fname, title))

# 1 Solar grid
def grid_pat():
    out = []
    for r in range(15):
        for c in range(6):
            x = 50 + c * 18 - (r % 2) * 0 - r * 1.2; y = 52 + r * 16
            col = LIL if (r * 7 + c * 3) % 11 == 0 else WHT
            out.append(f'<path d="M{x + 4:.1f} {y}h14l-4 12h-14z" fill="{col}" opacity="{.95 if col == WHT else 1}"/>')
    out += [f'<path d="M{x}  356h14l-3 10h-14z" fill="{WHT}" opacity=".9"/>' for x in range(120, 210, 18)]
    return "".join(out)
add("Main.dc.html", "01 · Solar grid", "s1", lambda u: sock(u, "#111214", grid_pat(), LIL, LIL, "#111214", ((12, 6, LIL), (24, 3, LIL))), light=False)

# 2 The big P
add("02-big-p.dc.html", "02 · The big P", "s2", lambda u: sock(u, "#f7f7f5", pmark(48, 122, 104, INK, PUR) + ribbon(186, 352, 26, PUR, 20), PUR, PUR, "#f7f7f5", ((10, 7, PUR), (21, 4, LIL))))

# 3 Ribbons all over
def rib_pat():
    out = []
    for r in range(8):
        for c in range(5):
            x = 34 + c * 34 + (17 if r % 2 else 0); y = 48 + r * 38
            out.append(ribbon(x, y, 24, SOFT if (r + c) % 2 else WHT, -12 if (r + c) % 2 else 10))
    out += [ribbon(x, 346, 20, SOFT, 80) for x in (120, 152, 184)]
    return "".join(out)
add("03-ribbons.dc.html", "03 · Ribbons all over", "s3", lambda u: sock(u, "#5b18c9", rib_pat(), INK, INK, "#5b18c9", ((12, 6, WHT),)), light=False)

# 4 More light
def rays_pat():
    out = []
    for k, a in enumerate(range(200, 341, 10)):
        r1, r2 = 30, (230 if k % 2 == 0 else 180)
        x1, y1 = 100 + r1 * math.cos(math.radians(a)), 300 + r1 * math.sin(math.radians(a))
        x2, y2 = 100 + r2 * math.cos(math.radians(a)), 300 + r2 * math.sin(math.radians(a))
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{LIL}" stroke-width="3" stroke-linecap="round" opacity=".85"/>')
    out.append(f'<circle cx="100" cy="300" r="22" fill="{LIL}"/>')
    return "".join(out) + pmark(50, 150, 100, WHT, LIL)
add("04-more-light.dc.html", "04 · Every panel brings more light", "s4", lambda u: sock(u, "#111214", rays_pat(), PUR, PUR, "#111214", ((14, 5, LIL),)), light=False)

# 5 Tour stripes
def tour_pat():
    return (f'<rect x="0" y="52" width="280" height="11" fill="{PUR}"/><rect x="0" y="69" width="280" height="6" fill="{LIL}"/><rect x="0" y="81" width="280" height="11" fill="{PUR}"/>'
            + T(100, 150, "2027", 34, PUR, 900, True, 1) + T(100, 182, "TOUR", 26, INK, 900, True, 3) + ribbon(88, 214, 30, PUR))
add("05-tour-stripes.dc.html", "05 · Tour stripes", "s5", lambda u: sock(u, "#f7f7f5", tour_pat(), "#e6dcff", "#e6dcff", "#f7f7f5"))

# 6 Inspired by my dad
def dad_pat():
    return (f'<text x="0" y="0" transform="translate(112 284) rotate(-90)" font-family="Caveat" font-weight="700" font-size="32" fill="{WHT}" textLength="232" lengthAdjust="spacingAndGlyphs">Inspired by my dad</text>'
            + ribbon(186, 352, 26, SOFT, 20))
add("06-inspired.dc.html", "06 · Inspired by my dad", "s6", lambda u: sock(u, DEEP, dad_pat(), LIL, LIL, DEEP, ((12, 6, LIL),)), light=False)

# 7 The route
def route_pat():
    st = ["TX", "AZ", "NV", "CA", "UT", "CO"]
    out = [f'<path d="M86 62V292" stroke="{PUR}" stroke-width="3.5" stroke-linecap="round"/>']
    for i, s in enumerate(st):
        y = 70 + i * 43
        out.append(f'<circle cx="86" cy="{y}" r="7" fill="{PUR if i in (0, 5) else WHT}" stroke="{PUR}" stroke-width="3"/>' + T(102, y + 5, s, 15, INK, 900, True, 1, "start"))
    return "".join(out) + pmark(148, 352, 50, INK, PUR)
add("07-route.dc.html", "07 · The route", "s7", lambda u: sock(u, "#f7f7f5", route_pat(), PUR, PUR, "#f7f7f5", ((10, 6, PUR),)))

# 8 Purple argyle
def argyle_pat():
    out = []
    for r in range(5):
        for c in range(-1, 4):
            cx = 46 + c * 56 + (28 if r % 2 else 0); cy = 70 + r * 58
            col = PUR if (r + c) % 2 else "#3b0f8f"
            out.append(f'<path d="M{cx} {cy - 30}L{cx + 28} {cy}L{cx} {cy + 30}L{cx - 28} {cy}Z" fill="{col}"/>')
    for k in range(-4, 8):
        out.append(f'<path d="M{k * 56 - 200} 360L{k * 56 + 100} 40" stroke="{WHT}" stroke-width="1.2" opacity=".55" stroke-dasharray="4 4"/>')
        out.append(f'<path d="M{k * 56} 40L{k * 56 + 300} 360" stroke="{LIL}" stroke-width="1.2" opacity=".55" stroke-dasharray="4 4"/>')
    return "".join(out)
add("08-argyle.dc.html", "08 · Purple argyle", "s8", lambda u: sock(u, "#111214", argyle_pat(), PUR, PUR, "#111214", ((12, 6, LIL),)), light=False)

boards, order = {}, []
for i, (f, t) in enumerate(D):
    boards[f] = {"x": (i % 4) * 680, "y": (i // 4) * 840, "w": 600, "h": 720, "title": t}
    order.append(f)
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
          "title": "Panels for Purpose socks", "launch": {"view": "canvas"}, "pages": [], "boards": boards, "order": order,
          "notes": {"heading": {"x": 0, "y": -300, "text": "Panels for Purpose · 8 sock ideas", "kind": "title1", "maxW": 2640}}, "designSystems": []}
json.dump(canvas, open(os.path.join(ROOT, "canvas.json"), "w"), indent=1)
print(order)
