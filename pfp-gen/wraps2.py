import runpy, random, re
g = runpy.run_path('/home/claude/pfp-gen/gen.py')
van, lock, txt, page, label = g['van'], g['lock'], g['txt'], g['page'], g['label']
BLACK, PURPLE, W, G, PL, NIGHT, lg = g['BLACK'], g['PURPLE'], g['W'], g['G'], g['PL'], g['NIGHT'], g['lg']
phone = g['phone']
def contact(col=BLACK, sub='#5B5276', y=60):
    return txt(560, y, '737-377-0010', 13, col, 'end') + txt(560, y + 13, 'solarfoxservices.com', 8.5, sub, 'end')
LOGO = lambda **k: lock(222, 46, 228, **k)
def cells(test, seed, colors=(PURPLE, BLACK, PL), weights=(0.6, 0.24, 0.16), y0=196, rows=16, prob=None):
    r = random.Random(seed); out = ''
    for row in range(rows):
        y = y0 - row * 10.5; x = 14 + (row % 2) * 6
        while x < 600:
            if test(x, y) and (prob is None or r.random() < prob(x, y)):
                c = r.choices(colors, weights)[0]
                out += f'<path d="M{x + 3:.1f} {y:.1f}h9.5l-3 8h-9.5z" fill="{c}"></path>'
            x += 12.5
    return out
D = {}
D[1] = ('', f'<rect x="0" y="150" width="600" height="100" fill="{BLACK}"></rect>'
        f'<rect x="0" y="143" width="600" height="4" fill="{PURPLE}"></rect><rect x="0" y="138" width="600" height="2" fill="{PL}"></rect>'
        + LOGO() + contact() + txt(318, 168, 'Half of every job helps families facing Alzheimer\'s', 8.5, W, 'middle'))
D[2] = ('', f'<rect x="0" y="0" width="600" height="250" fill="{NIGHT}"></rect>'
        f'<path d="M500 0L560 0L470 250L410 250Z" fill="{PURPLE}"></path><path d="M572 0L590 0L500 250L482 250Z" fill="{PL}"></path>'
        + LOGO(black=W, purple=PURPLE, c1=W, c2=PL) + txt(222, 104, 'Solar panel cleaning · half supports families facing Alzheimer\'s', 7.4, '#CFC6E8')
        + phone(W, '#CFC6E8'))
D[3] = ('', f'<path d="M0 150C120 132 220 176 330 156C430 138 520 162 600 146L600 250L0 250Z" fill="{PL}" fill-opacity="0.55"></path>'
        f'<path d="M0 166C120 148 220 190 330 170C430 152 520 178 600 160L600 250L0 250Z" fill="{PURPLE}"></path>'
        + LOGO() + contact() + txt(305, 196, 'Every panel brings more light.', 9, W, 'middle'))
D[4] = ('', cells(lambda x, y: y > 210 - (x - 330) * 0.62, 5, prob=lambda x, y: min(1, 0.25 + (y - (210 - (x - 330) * 0.62)) / 40))
        + LOGO() + txt(222, 104, 'Solar panel cleaning · half supports families facing Alzheimer\'s', 7.4, '#5B5276') + phone())
D[5] = ('', f'<rect x="0" y="0" width="600" height="60" fill="{PURPLE}"></rect>'
        + txt(392, 51, 'HALF OF EVERY JOB HELPS FAMILIES FACING ALZHEIMER\'S', 8.6, W, 'middle', ' letter-spacing="1"')
        + lock(222, 76, 228) + contact(y=104))
D[6] = ('', f'<path d="M478 0L506 0L436 250L408 250Z" fill="{BLACK}"></path><path d="M516 0L544 0L474 250L446 250Z" fill="{PURPLE}"></path>'
        f'<path d="M554 0L572 0L502 250L484 250Z" fill="{PL}"></path>'
        + LOGO() + txt(222, 104, 'Austin to the Summer Solstice · 2027', 8, '#5B5276') + phone())
rays = ''.join(f'<path d="M572 204L{572 - 150 * __import__("math").cos(a):.1f} {204 - 150 * __import__("math").sin(a):.1f}" stroke="{PURPLE if i % 2 else PL}" stroke-width="{7 if i % 2 else 4}"></path>'
               for i, a in enumerate([0.25 + k * 0.16 for k in range(8)]))
D[7] = ('', rays + f'<circle cx="572" cy="204" r="54" fill="{G}"></circle>'
        + LOGO() + txt(222, 104, 'Austin to the Summer Solstice · 2027', 8, '#5B5276') + phone())
D[8] = ('', f'<rect x="0" y="178" width="600" height="80" fill="{PURPLE}"></rect>'
        + cells(lambda x, y: y < 178, 9, colors=(PURPLE, BLACK, PL), weights=(0.7, 0.18, 0.12), y0=167, rows=5, prob=lambda x, y: max(0.04, (y - 118) / 52))
        + LOGO() + contact())
INFO = [('Black base', 'White on top, black along the bottom with a purple pinstripe. Clean and sharp, and it hides road dirt.'),
        ('Night van', 'A dark van with the logo in white and light purple, and two slashes at the back. Like the version you liked.'),
        ('Purple wave', 'Two purple waves rolling along the bottom, with the logo riding above them.'),
        ('Rising cells', 'Solar cells climbing up the back of the van, thinning out as they rise toward the logo.'),
        ('Purple roofline', 'A purple band across the top carries the message, with the logo just below it.'),
        ('Racing stripes', 'Three slanted stripes at the back in black and two purples. Simple and sporty.'),
        ('Sunrise corner', 'A gold sun rising from the back corner with purple rays. The tour heading toward the solstice.'),
        ('Solid base, dissolving', 'Solid purple along the bottom that breaks up into solar cells as it rises.')]
tiles = []
for n in range(1, 9):
    t, note = INFO[n - 1]; pick = n == 8
    tiles.append(f'<div style="width: 580px; height: 352px; box-sizing: border-box; border-radius: 16px; background: #FFFFFF; border: {"2px solid #F2B84B" if pick else "1px solid #E3DED6"}; padding: 18px 20px; display: flex; flex-direction: column; gap: 6px; position: relative">'
                 + ('<span style="position: absolute; top: 14px; right: 14px; font-family: Inter, system-ui, sans-serif; font-size: 12px; font-weight: 500; color: #17122B; background: #F2B84B; border-radius: 999px; padding: 3px 10px">My pick</span>' if pick else '')
                 + f'<div style="background: #F4F1EC; border-radius: 10px; display: flex; justify-content: center">{van(f"w2{n}", D[n])}</div>'
                 f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 12px; font-weight: 700; color: #7012F4; letter-spacing: .04em">{n:02d}</span>'
                 f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 17px; font-weight: 700; color: #17122B">{t}</span>'
                 f'<span style="font-family: Inter, system-ui, sans-serif; font-size: 13px; line-height: 1.4; color: #5B5276">{note}</span></div>')
rows = ''.join(f'<div style="display: flex; gap: 24px">{tiles[i]}{tiles[i + 1]}</div>' for i in range(0, 8, 2))
board = page('Panels for Purpose van wraps, logo beside the name', 1264, 1650,
    '<div style="width: 1264px; height: 1650px; box-sizing: border-box; padding: 40px; background: #F1EEE9; display: flex; flex-direction: column; gap: 24px">'
    '<div style="display: flex; flex-direction: column; gap: 6px">'
    '<h1 style="margin: 0; font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 30px; font-weight: 700; letter-spacing: -0.02em; color: #17122B">8 more van wraps · P beside the name</h1>'
    '<p style="margin: 0; font-family: Inter, system-ui, sans-serif; font-size: 15px; color: #5B5276">Same logo layout every time, high on the side like your example. Only the background graphics change.</p></div>'
    + rows + '</div>')
open('/home/claude/pfp-logos/project/Wraps2.dc.html', 'w').write(board)
head = re.search(r'<helmet>(.*?)</helmet>', board, re.S).group(1); body = re.search(r'</helmet>(.*?)</x-dc>', board, re.S).group(1)
open('/home/claude/pfp-gen/check_Wraps2.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{head}</head><body>{body}</body></html>')
print(len(board))
