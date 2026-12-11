import runpy, sys, re, random
g = runpy.run_path('/home/claude/pfp-gen/gen.py')
sys.path.insert(0, '/home/claude/qr')
from qr import encode, svg_path
page, label, lock, txt = g['page'], g['label'], g['lock'], g['txt']
BLACK, PURPLE = g['BLACK'], g['PURPLE']; BRIGHT = '#9b5cff'
G, v, m = encode('https://claude.ai/artifact/1SQHMKnaGWZenm4bfcQ82t', 'Q'); n = len(G)
F = 'font-family="Inter Tight, system-ui, sans-serif"'; FI = 'font-family="Inter, system-ui, sans-serif"'
def lines(x, y, rows, size, fill, lh, weight='400', fam=FI):
    return f'<text {fam} font-size="{size}" font-weight="{weight}" fill="{fill}">' + ''.join(f'<tspan x="{x}" y="{y + i * lh}">{r}</tspan>' for i, r in enumerate(rows)) + '</text>'
r = random.Random(12); cells = ''
for row in range(6):
    y = 388 - row * 12; x = -6 + (row % 2) * 7
    pr = 1 if row == 0 else max(0.04, 0.9 - row * 0.17)
    while x < 610:
        if r.random() < pr:
            c = r.choices([PURPLE, BRIGHT, '#2a2d36'], [0.55, 0.3, 0.15])[0]
            cells += f'<path d="M{x + 4:.1f} {y:.1f}h10l-3 8.5h-10z" fill="{c}"/>'
        x += 14
front = (f'<svg width="600" height="400" viewBox="0 0 600 400" role="img" aria-label="Pass the light card, front">'
         f'<defs><clipPath id="pcclip"><rect width="600" height="400" rx="14"/></clipPath></defs><rect width="600" height="400" rx="14" fill="{BLACK}"/><g clip-path="url(#pcclip)">{cells}</g>'
         + lock(40, 36, 200, black='#ffffff', purple=BRIGHT, c1='#ffffff', c2=BRIGHT)
         + f'<text x="40" y="186" {F} font-size="56" font-weight="700" fill="#ffffff" letter-spacing="-1.5">Pass the light.</text>'
         + lines(40, 226, ['Someone who cares about you just had their solar', 'panels cleaned, and half of it went to families facing', 'Alzheimer\'s and dementia. Now it\'s your turn.'], 16.5, '#c9c4d8', 24)
         + '</svg>')
back = (f'<svg width="600" height="400" viewBox="0 0 600 400" role="img" aria-label="Pass the light card, back">'
        '<rect width="600" height="400" rx="14" fill="#ffffff" stroke="#e1dde8"/>'
        + f'<text x="40" y="58" {F} font-size="12.5" font-weight="700" letter-spacing="2" fill="{PURPLE}">PASSED TO YOU BY</text>'
        + '<line x1="40" y1="100" x2="340" y2="100" stroke="#0e1012" stroke-width="1.5"/>'
        + lines(40, 150, ['Book a solar panel cleaning,', 'or add the name of someone', 'you love to the van.'], 19, BLACK, 25, '700', F)
        + lines(40, 246, ['Half of every job goes to families', 'facing Alzheimer\'s and dementia.'], 13.5, '#5b5276', 20)
        + f'<rect x="404" y="36" width="160" height="160" fill="#ffffff"/><path d="{svg_path(G, 414, 46, 140 / n)}" fill="{BLACK}"/>'
        + f'<text x="484" y="216" {F} font-size="12" font-weight="700" letter-spacing="1.5" fill="{BLACK}" text-anchor="middle">SCAN ME</text>'
        + f'<path d="M0 330H600V386A14 14 0 0 1 586 400H14A14 14 0 0 1 0 386Z" fill="{PURPLE}"/>'
        + f'<text x="300" y="371" {F} font-size="15" font-weight="700" fill="#ffffff" text-anchor="middle">737-377-0010 · solarfoxservices.com · #PanelsForPurpose</text>'
        + '</svg>')
def side(svg, t, s):
    return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 14px">{svg}{label(t, s)}</div>'
board = page('Pass the light card', 1360, 580,
    '<div style="width: 1360px; height: 580px; box-sizing: border-box; padding: 50px 60px; background: #EDEAE5; display: flex; justify-content: center; gap: 40px">'
    + side(front, 'Front', '6 × 4 in card, leave two after every job')
    + side(back, 'Back', 'They write their name, then hand it to a neighbor with solar') + '</div>')
open('/home/claude/pfp-logos/project/PassCard.dc.html', 'w').write(board)
head = re.search(r'<helmet>(.*?)</helmet>', board, re.S).group(1); bd = re.search(r'</helmet>(.*?)</x-dc>', board, re.S).group(1)
open('/home/claude/pfp-gen/check_PassCard.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{head}</head><body>{bd}</body></html>')
print('ok', len(board))
