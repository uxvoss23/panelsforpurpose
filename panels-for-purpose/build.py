import json, random, math, sys
sys.path.insert(0, '/home/claude/qr')
from qr import encode, svg_path
QR_URL = 'https://claude.ai/artifact/1SQHMKnaGWZenm4bfcQ82t#add-name'
QG, QV, QM = encode(QR_URL, 'Q')
S = json.load(open('/home/claude/pfp-gen/shapes.json'))
WS = json.load(open('/home/claude/pfp-gen/wm_split.json'))
EVB = (371.1, 62.4, 899.3, 413.4)
H = 206.0; EW = H * EVB[2] / EVB[3]; GAP = 46.0; LW = EW + GAP + 788.0
LOCK_VB = f'0 -4 {LW:.1f} {H + 8:.1f}'
tx = EW + GAP
A, B, C = 'fill:var(--lk-a,#0e1012)', 'fill:var(--lk-b,#7012f4)', 'fill:var(--lk-c,#7012f4)'
symbol = (f'<symbol id="lockup" viewBox="{LOCK_VB}">'
          f'<svg x="0" y="0" width="{EW:.1f}" height="{H:.1f}" viewBox="{EVB[0]} {EVB[1]} {EVB[2]} {EVB[3]}">'
          f'<path d="{S["pblack"]}" style="{A}" fill-rule="evenodd"/><path d="{S["purple"]}" style="{B}" fill-rule="evenodd"/></svg>'
          f'<g transform="translate({tx - 73.9:.1f} -501)"><path d="{WS["PANELS"] + WS["FOR"]}" style="{A}" fill-rule="evenodd"/></g>'
          f'<g transform="translate({tx - 890:.1f} -385)"><path d="{S["wm_purple"]}" style="{C}" fill-rule="evenodd"/></g>'
          '</symbol>')
SYMBOLS = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{symbol}</defs></svg>'

BODY = ('M34 196L30 168C30 156 34 148 44 144L86 128L150 46C156 38 164 34 174 33L556 32C566 32 572 38 572 48L572 192'
        'C572 198 568 202 562 202L520 202A44 44 0 0 0 432 202L178 202A44 44 0 0 0 90 202L40 202C36 202 34 200 34 196Z')
M = 'translate(600 0) scale(-1 1)'
PURPLE, BLACK, LILAC = '#7012f4', '#0e1012', '#9b5cff'
r = random.Random(9); cells = ''
for row in range(5):
    y = 167 - row * 10.5; x = 14 + (row % 2) * 6
    pr = max(0.04, (y - 118) / 52)
    while x < 600:
        if r.random() < pr:
            c = r.choices([PURPLE, BLACK, LILAC], [0.7, 0.18, 0.12])[0]
            cells += f'<path d="M{x + 3:.1f} {y:.1f}h9.5l-3 8h-9.5z" fill="{c}"/>'
        x += 12.5
def wheel(cx):
    spokes = ''.join(f'<line x1="{cx}" y1="206" x2="{cx + 15 * math.cos(a):.1f}" y2="{206 + 15 * math.sin(a):.1f}"/>' for a in [k * 2 * math.pi / 5 for k in range(5)])
    return (f'<circle cx="{cx}" cy="206" r="34" fill="#1b1c20"/><g class="spin"><circle cx="{cx}" cy="206" r="18" fill="#9a9ca3"/>'
            f'<g stroke="#55575e" stroke-width="3" stroke-linecap="round">{spokes}</g><circle cx="{cx}" cy="206" r="5" fill="#55575e"/></g>')
van = (f'<defs><clipPath id="vanclip"><path d="{BODY}" transform="{M}"/></clipPath></defs>'
       f'<g transform="{M}"><ellipse cx="300" cy="240" rx="285" ry="7" fill="#000" fill-opacity=".5"/><path d="{BODY}" fill="#fff"/></g>'
       f'<g clip-path="url(#vanclip)"><rect x="0" y="182" width="600" height="80" fill="{PURPLE}"/>'
       f'<use href="#lockup" x="74" y="48" width="246" height="{246 * (H + 8) / LW:.1f}" style="--lk-a:#0e1012;--lk-b:#7012f4;--lk-c:#7012f4"/>'
       f'<text x="76" y="110" font-family="Inter Tight, system-ui, sans-serif" font-weight="700" font-size="8.6" fill="#5b5276">Solar panel cleaning · half of every job helps families facing Alzheimer&#39;s</text></g>'
       f'<g transform="{M}"><path d="{BODY}" fill="none" stroke="#c9c4bc" stroke-width="1.5"/>'
       '<path d="M100 124L152 54C156 49 162 46 170 46L206 46L206 124Z" fill="#2b3038"/>'
       '<path d="M120 112L160 58L176 58L134 112Z" fill="#fff" fill-opacity=".12"/>'
       '<path d="M210 40L210 200M330 34L330 200M92 130L92 200" stroke="#000" stroke-opacity=".16" stroke-width="1"/>'
       '<path d="M92 102L82 103L80 120L94 120Z" fill="#22252b"/>'
       '<path d="M32 150L46 146L48 156L34 160Z" fill="#f4f1e8" stroke="#9b968e" stroke-width=".8"/>'
       '<path d="M28 178L62 178L62 202L38 202C33 202 30 198 30 193Z" fill="#2a2d33"/>'
       '<rect x="558" y="186" width="18" height="16" rx="2" fill="#2a2d33"/></g>'
       + wheel(466) + wheel(124))
rs = random.Random(3)
stars = ''.join(f'<circle cx="{rs.uniform(0,1200):.0f}" cy="{rs.uniform(-80,300):.0f}" r="{rs.choice([0.8,1,1.3]):.1f}" fill="#fff" fill-opacity="{rs.uniform(.15,.5):.2f}"/>' for _ in range(46))
def house(x, w, h, roof, side):
    base = 440; top = base - h
    peak = top - roof
    body = f'<path d="M{x} {base}V{top}L{x + w / 2:.0f} {peak}L{x + w} {top}V{base}Z" fill="#14161b" stroke="#22252d" stroke-width="1.2"/>'
    # panel cells on the near roof slope
    cells = ''
    sx, sy, ex, ey = (x, top, x + w / 2, peak) if side == 'l' else (x + w / 2, peak, x + w, top)
    for i in range(3):
        for j in range(2):
            t0 = 0.18 + i * 0.22; t1 = t0 + 0.18
            ax, ay = sx + (ex - sx) * t0, sy + (ey - sy) * t0
            bx, by = sx + (ex - sx) * t1, sy + (ey - sy) * t1
            off = 6 + j * 9
            cells += (f'<path d="M{ax:.1f} {ay + off:.1f}L{bx:.1f} {by + off:.1f}L{bx:.1f} {by + off + 7:.1f}L{ax:.1f} {ay + off + 7:.1f}Z" '
                      f'fill="#2a2440" stroke="{LILAC}" stroke-opacity=".45" stroke-width=".8"/>')
    win = f'<rect x="{x + w * 0.3:.0f}" y="{top + h * 0.35:.0f}" width="{w * 0.16:.0f}" height="{h * 0.22:.0f}" fill="#fff" fill-opacity=".14"/>'
    return body + cells + win
houses = (house(20, 120, 70, 44, 'r') + house(150, 96, 54, 36, 'l') + house(-40, 70, 40, 26, 'r')
          + house(950, 110, 64, 40, 'l') + house(1070, 120, 80, 46, 'r') + house(1196, 80, 46, 30, 'l'))
SCENE = (f'<svg class="tour-map" viewBox="0 150 1200 370" role="img" aria-label="The Panels for Purpose van driving at night toward the light">'
         '<defs><linearGradient id="sky" gradientUnits="userSpaceOnUse" x1="0" y1="150" x2="0" y2="460"><stop offset="0" stop-color="#0e1012"/><stop offset="1" stop-color="#16112a"/></linearGradient>'
         f'<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{LILAC}" stop-opacity=".38"/><stop offset="1" stop-color="{LILAC}" stop-opacity="0"/></radialGradient></defs>'
         '<rect x="-100" y="-200" width="1400" height="660" fill="url(#sky)"/>'
         '<ellipse cx="1110" cy="430" rx="360" ry="200" fill="url(#glow)"/>' + stars + houses +
         '<rect x="-100" y="440" width="1400" height="200" fill="#08090b"/>'
         '<line x1="-100" y1="441" x2="1300" y2="441" stroke="#fff" stroke-opacity=".14" stroke-width="2"/>'
         '<line class="road-dash" x1="-100" y1="486" x2="1300" y2="486"/>'
         '<g class="speed"><line x1="214" y1="300" x2="282" y2="300"/><line x1="190" y1="334" x2="270" y2="334"/><line x1="224" y1="368" x2="288" y2="368"/></g>'
         f'<g transform="translate(300 200)"><g class="bob">{van}</g></g></svg>')
def band(seed, flip):
    rb = random.Random(seed); out = '<rect x="0" y="0" width="1440" height="5" fill="#0e1012"/>'
    for row in range(7):
        y = 2 + row * 15.5; pr = 1 if row < 2 else max(0.03, 1 - (row - 1) * 0.19)
        x = -10 + (row % 2) * 11
        while x < 1450:
            if rb.random() < pr:
                c = rb.choices([BLACK, PURPLE, LILAC], [0.72, 0.17, 0.11])[0] if row > 1 else BLACK
                out += f'<path d="M{x + 4:.1f} {y:.1f}h16l-4 11h-16z" fill="{c}"/>'
            x += 22
    t = ' transform="translate(0 110) scale(1 -1)"' if flip else ''
    cls = 'band band-foot' if flip else 'band band-hero'
    return f'<svg class="{cls}" viewBox="0 0 1440 110" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><g{t}>{out}</g></svg>'
html = open('index.template.html').read()
import re as _re
def _prefix_ids(markup, ids, pre):
    for i in ids:
        markup = markup.replace(f'id="{i}"', f'id="{pre}{i}"').replace(f'url(#{i})', f'url(#{pre}{i})')
    return markup
BKVAN = _prefix_ids(open('/home/claude/vanfx/namevan.html').read(), ['nf-status', 'shp', 'shd', 'bodyGF', 'glassGF', 'bodyGR', 'glassGR'], 'bk-').replace('id="bk-nf-status"', 'id="bk-status"')
XPPEEL = _prefix_ids(open('/home/claude/svccards/vanpeel.svg').read(), ['vp-sh','vp-flap','vp-ds'], 'xp-')
BKPEEL = _prefix_ids(open('/home/claude/svccards/vanpeel.svg').read(), ['vp-sh', 'vp-flap', 'vp-ds'], 'bk-')
html = (html.replace('{{SYMBOLS}}', SYMBOLS).replace('{{LOCK_VB}}', LOCK_VB).replace('{{SCENE}}', SCENE).replace('{{NAMEVAN}}', open('/home/claude/vanfx/namevan.html').read()).replace('{{BKVAN}}', BKVAN).replace('{{XP}}', open('/home/claude/experience/xp.html').read().replace('{{XPPEEL}}', XPPEEL)).replace('{{BKPEEL}}', BKPEEL).replace('{{VANFX}}', open('/home/claude/vanfx/vanfx.html').read()).replace('{{VANFX_CSS}}', open('/home/claude/vanfx/vanfx.css').read())
        .replace('{{BAND_HERO}}', band(5, False)).replace('{{BAND_FOOT}}', band(8, True)))
assert '{{' not in html
open('index.html', 'w').write(html)
print(len(html))
