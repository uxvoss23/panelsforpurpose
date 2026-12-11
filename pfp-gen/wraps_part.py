# ---------- van wraps ----------
import random
def emb_c(x, y, w, black, purple, extra=''):
    return nested(EVB, x, y, w, f'<path d="{S["pblack"]}" fill="{black}" fill-rule="evenodd"></path><path d="{S["purple"]}" fill="{purple}" fill-rule="evenodd"></path>', extra)
def wm_c(x, y, w, c1, c2, extra=''):
    return nested(WVB, x, y, w, f'<path d="{S["wm_black"]}" fill="{c1}" fill-rule="evenodd"></path><path d="{S["wm_purple"]}" fill="{c2}" fill-rule="evenodd"></path>', extra)
def logo_c(x, y, w, black, purple, c1, c2):
    body = (f'<path d="{S["pblack"]}" fill="{black}" fill-rule="evenodd"></path><path d="{S["purple"]}" fill="{purple}" fill-rule="evenodd"></path>'
            f'<path d="{S["wm_black"]}" fill="{c1}" fill-rule="evenodd"></path><path d="{S["wm_purple"]}" fill="{c2}" fill-rule="evenodd"></path>')
    return nested(LVB, x, y, w, body)
BODY = ('M34 196L30 168C30 156 34 148 44 144L86 128L150 46C156 38 164 34 174 33L556 32C566 32 572 38 572 48L572 192'
        'C572 198 568 202 562 202L520 202A44 44 0 0 0 432 202L178 202A44 44 0 0 0 90 202L40 202C36 202 34 200 34 196Z')
F = 'font-family="Inter Tight, system-ui, sans-serif" font-weight="700"'
def txt(x, y, s, size, fill, anchor='start', extra=''):
    return f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{fill}" text-anchor="{anchor}"{extra}>{s}</text>'
def phone(fill=BLACK, sub='#5B5276'):
    return txt(100, 152, '737-377-0010', 11, fill) + txt(100, 165, 'solarfoxservices.com', 7.5, sub)
def van(p, design):
    return (f'<svg width="540" height="225" viewBox="0 0 600 250" role="img" aria-label="Van wrap sketch">'
            f'<defs><clipPath id="{p}c"><path d="{BODY}"></path></clipPath>{design[0]}</defs>'
            '<ellipse cx="300" cy="238" rx="285" ry="7" fill="#000000" fill-opacity="0.12"></ellipse>'
            f'<path d="{BODY}" fill="#FFFFFF"></path>'
            f'<g clip-path="url(#{p}c)">{design[1]}</g>'
            f'<path d="{BODY}" fill="none" stroke="#B9B4AC" stroke-width="1.5"></path>'
            '<path d="M100 124L152 54C156 49 162 46 170 46L206 46L206 124Z" fill="#2B3038"></path>'
            '<path d="M120 112L160 58L176 58L134 112Z" fill="#FFFFFF" fill-opacity="0.12"></path>'
            '<path d="M210 40L210 200M330 34L330 200M92 130L92 200" stroke="#000000" stroke-opacity="0.16" stroke-width="1"></path>'
            '<path d="M92 102L82 103L80 120L94 120Z" fill="#22252B"></path>'
            '<path d="M32 150L46 146L48 156L34 160Z" fill="#F4F1E8" stroke="#9B968E" stroke-width="0.8"></path>'
            '<path d="M28 178L62 178L62 202L38 202C33 202 30 198 30 193Z" fill="#2A2D33"></path>'
            '<rect x="558" y="186" width="18" height="16" rx="2" fill="#2A2D33"></rect>'
            + ''.join(f'<circle cx="{cx}" cy="206" r="34" fill="#1B1C20"></circle><circle cx="{cx}" cy="206" r="18" fill="#9A9CA3"></circle><circle cx="{cx}" cy="206" r="6" fill="#55575E"></circle>' for cx in (134, 476))
            + '</svg>')
W, G, PL, NIGHT = '#FFFFFF', '#F2B84B', '#A58AE8', '#17122B'
d = {}
d[1] = ('', logo_c(236, 46, 280, BLACK, PURPLE, BLACK, PURPLE) + txt(376, 164, 'Every panel brings more light.', 9, '#5B5276', 'middle')
        + f'<path d="M30 184L572 170L572 186L30 200Z" fill="{PURPLE}"></path>' + phone())
stars = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" fill-opacity="0.8"></circle>' for x, y, r in [(430,52,1.2),(470,70,1),(512,48,1.4),(548,82,1),(500,104,1.1),(452,96,0.9),(540,130,1.2),(420,138,0.9)])
d[2] = (lg('n2', [(0, G, None), (0.22, '#FF7A6B', None), (0.5, '#6A2FB8', None), (0.78, '#2A1B4F', None), (1, NIGHT, None)]),
        '<rect x="0" y="0" width="600" height="250" fill="url(#n2)"></rect>' + stars
        + logo_c(238, 48, 290, W, G, W, G) + txt(383, 174, 'Austin to the Summer Solstice · 2027', 9.5, W, 'middle') + phone(NIGHT, '#3B2A5C'))
d[3] = ('', f'<path d="M600 192C470 184 330 170 196 126C186 123 184 131 192 135C330 198 470 216 600 222Z" fill="{PURPLE}"></path>'
        + logo_c(250, 40, 280, BLACK, PURPLE, BLACK, PURPLE) + txt(500, 211, '737-377-0010', 9, W, 'middle')
        + txt(100, 152, 'Solar Fox', 11, BLACK) + txt(100, 165, 'solarfoxservices.com', 7.5, '#5B5276'))
cells = ''
for row in range(6):
    for col in range(7):
        x = 426 + col * 30 + row * -9; y = 40 + row * 27
        op = max(0.12, min(1, (x - 400) / 150))
        cells += f'<path d="M{x+9} {y}h24l-9 23h-24z" fill="{BLACK}" fill-opacity="{op:.2f}"></path>'
d[4] = ('', cells + logo_c(216, 62, 200, BLACK, PURPLE, BLACK, PURPLE) + txt(316, 156, 'Solar panel cleaning · half supports families facing Alzheimer\'s', 6.5, '#5B5276', 'middle') + phone())
names = ['Margaret', 'Luis', 'For Dad', 'June', 'Ray', 'Elena', 'Walt', 'Aunt Rosa', 'Pop', 'Carmen', 'Henry', 'Nana', 'Frank', 'Lupe', 'Grandpa Joe',
         'Dolores', 'Sam', 'Mom', 'Bill', 'Teresa', 'Arthur', 'Mimi', 'Rudy', 'Grace', 'Abuelo', 'Dot', 'Ernie', 'Linda', 'Hal', 'Bea']
rnd = random.Random(4); nm = ''; i = 0
for r_, y in enumerate([98, 116, 134, 152, 170, 188]):
    x = 220 + (r_ % 2) * 14
    while x < 560 and i < len(names):
        sz = rnd.choice([9, 10, 11, 12]); col = PURPLE if i % 3 else BLACK
        nm += txt(x, y, names[i], sz, col, extra=' font-style="italic"'); x += len(names[i]) * sz * 0.56 + 14; i += 1
d[5] = ('', wm_c(222, 44, 260, BLACK, PURPLE) + txt(222, 76, 'Carrying their names to the solstice', 10.5, '#5B5276') + nm
        + emb_c(100, 136, 100, BLACK, PURPLE))
stops = [(244, 'AUSTIN', True), (334, 'DALLAS', True), (424, 'YOUR CITY?', False), (540, 'SOLSTICE', None)]
route = f'<path d="M244 166H540" stroke="{PURPLE}" stroke-width="3"></path>'
for x, name, done in stops:
    if done is None:
        route += f'<circle cx="{x}" cy="166" r="8" fill="{G}"></circle>' + ''.join(f'<path d="M{x} 166m{dx} {dy}l{dx*0.5:.1f} {dy*0.5:.1f}" stroke="{G}" stroke-width="1.6" stroke-linecap="round"></path>' for dx, dy in [(11,0),(-11,0),(0,-11),(8,-8),(-8,-8)])
    else:
        route += f'<circle cx="{x}" cy="166" r="6" fill="{PURPLE if done else W}" stroke="{PURPLE}" stroke-width="2.5"></circle>'
    route += txt(x, 186, name, 7.5, BLACK, 'middle')
d[6] = ('', logo_c(250, 38, 250, BLACK, PURPLE, BLACK, PURPLE) + route + phone())
d[7] = ('', f'<path d="M392 20C350 90 300 160 258 240L620 240L620 20Z" fill="{BLACK}"></path>'
        f'<path d="M392 20C350 90 300 160 258 240" fill="none" stroke="{PURPLE}" stroke-width="12"></path>'
        + emb_c(418, 52, 140, W, PURPLE) + wm_c(398, 134, 168, W, PL) + phone())
d[8] = ('', emb_c(236, 34, 270, BLACK, PURPLE) + wm_c(240, 166, 180, BLACK, PURPLE) + phone())
d[9] = ('', f'<rect x="0" y="0" width="600" height="250" fill="{PURPLE}"></rect>' + logo_c(244, 44, 280, W, W, W, W)
        + txt(384, 172, 'Half of every job helps families facing Alzheimer\'s', 9, W, 'middle') + phone(W, '#E4D8FF'))
qr = ''; q = random.Random(11); cs = 50 / 21
for yy in range(21):
    for xx in range(21):
        finder = any(fx <= xx < fx + 7 and fy <= yy < fy + 7 for fx, fy in [(0, 0), (14, 0), (0, 14)])
        if finder:
            on = not (1 <= (xx % 14 if xx >= 14 else xx) <= 5 and 1 <= (yy % 14 if yy >= 14 else yy) <= 5) or (2 <= (xx % 14 if xx >= 14 else xx) <= 4 and 2 <= (yy % 14 if yy >= 14 else yy) <= 4)
        else:
            on = q.random() < 0.5
        if on: qr += f'<rect x="{396 + xx * cs:.2f}" y="{102 + yy * cs:.2f}" width="{cs + 0.05:.2f}" height="{cs + 0.05:.2f}" fill="{BLACK}"></rect>'
d[10] = ('', txt(222, 70, 'Clean panels.', 22, BLACK) + txt(222, 94, 'Help families facing Alzheimer\'s.', 15, PURPLE)
         + logo_c(220, 110, 160, BLACK, PURPLE, BLACK, PURPLE) + qr + txt(421, 166, 'BOOK NOW', 7.5, BLACK, 'middle') + phone())
INFO = [('Clean and bright', 'White van, full logo, one purple stripe. The cheapest to print, since it can be decals or a partial wrap.'),
        ('Night to dawn', 'A full wrap fading from night at the back to sunrise at the front: the tour driving toward the light.'),
        ('Giant swoosh', 'Your purple swoosh blown up to run the length of the van, so it looks like it is moving even when parked.'),
        ('Solar grid', 'The P\'s panel cells spread across the back and fade toward the logo. Says solar from a block away.'),
        ('Names on the van', 'The back fills with names of people families are honoring, and it grows city by city.'),
        ('Tour route', 'A subway-style line from Austin to the solstice. Fill in each stop as the tour reaches it.'),
        ('Split', 'Black back, white front, split by the swoosh. The P in white really stands out on the black.'),
        ('Big P', 'One giant P and almost nothing else. Bold and simple, like a team logo.'),
        ('All purple', 'The whole van in Alzheimer\'s purple with a white logo. Impossible to miss, but the priciest wrap.'),
        ('Message first', 'The reason in big words, plus a QR code to book. Readable at a red light.')]
tiles = []
for n in range(1, 11):
    t, note = INFO[n - 1]
    pick = n == 6
    tiles.append(f'<div style="width: 580px; height: 352px; box-sizing: border-box; border-radius: 16px; background: #FFFFFF; border: {"2px solid #F2B84B" if pick else "1px solid #E3DED6"}; padding: 18px 20px; display: flex; flex-direction: column; gap: 6px; position: relative">'
                 + (f'<span style="position: absolute; top: 14px; right: 14px; font-family: Inter, system-ui, sans-serif; font-size: 12px; font-weight: 500; color: #17122B; background: #F2B84B; border-radius: 999px; padding: 3px 10px">My pick</span>' if pick else '')
                 + f'<div style="background: #F4F1EC; border-radius: 10px; display: flex; justify-content: center">{van(f"v{n}", d[n])}</div>'
                 f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 12px; font-weight: 700; color: #7012F4; letter-spacing: .04em">{n:02d}</span>'
                 f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 17px; font-weight: 700; color: #17122B">{t}</span>'
                 f'<span style="font-family: Inter, system-ui, sans-serif; font-size: 13px; line-height: 1.4; color: #5B5276">{note}</span></div>')
rows = ''.join(f'<div style="display: flex; gap: 24px">{tiles[i]}{tiles[i + 1]}</div>' for i in range(0, 10, 2))
wraps_board = page('Panels for Purpose van wrap ideas', 1264, 2040,
    '<div style="width: 1264px; height: 2040px; box-sizing: border-box; padding: 40px; background: #F1EEE9; display: flex; flex-direction: column; gap: 24px">'
    '<div style="display: flex; flex-direction: column; gap: 6px">'
    '<h1 style="margin: 0; font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 30px; font-weight: 700; letter-spacing: -0.02em; color: #17122B">Panels for Purpose · 10 van wrap ideas</h1>'
    '<p style="margin: 0; font-family: Inter, system-ui, sans-serif; font-size: 15px; color: #5B5276">Rough sketches on a generic high-roof cargo van, driver side. Names and the QR code are placeholders.</p></div>'
    + rows + '</div>')
