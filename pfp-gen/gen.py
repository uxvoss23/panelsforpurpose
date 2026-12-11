import json, re
S = json.load(open('/home/claude/pfp-gen/shapes.json'))
BLACK, PURPLE = '#0e1012', '#7012f4'
EVB = (371.1, 62.4, 899.3, 413.4)          # P emblem box
WVB = (71.9, 499.1, 1547.7, 93.7)          # wordmark box
LVB = (37.0, 32.0, 1616.0, 594.0)          # full logo box
def nested(vb, x, y, w, body, extra=''):
    h = w * vb[3] / vb[2]
    return (f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'viewBox="{vb[0]:.1f} {vb[1]:.1f} {vb[2]:.1f} {vb[3]:.1f}"{extra}>{body}</svg>')
EMB = f'<path d="{S["pblack"]}" fill="{BLACK}" fill-rule="evenodd"></path><path d="{S["purple"]}" fill="{PURPLE}" fill-rule="evenodd"></path>'
WM = f'<path d="{S["wm_black"]}" fill="{BLACK}" fill-rule="evenodd"></path><path d="{S["wm_purple"]}" fill="{PURPLE}" fill-rule="evenodd"></path>'
LOGO = EMB + WM
emblem = lambda x, y, w, extra='': nested(EVB, x, y, w, EMB, extra)
wordmark = lambda x, y, w, extra='': nested(WVB, x, y, w, WM, extra)
logo = lambda x, y, w, extra='': nested(LVB, x, y, w, LOGO, extra)
SB_EH, SB_GAP, SB_WW = 220.0, 50.0, 1548.0
SB_EW = SB_EH * EVB[2] / EVB[3]
SB_WH = SB_WW * WVB[3] / WVB[2]
SB_W, SB_H = SB_EW + SB_GAP + SB_WW, SB_EH
def side_body(black=BLACK, purple=PURPLE, c1=BLACK, c2=PURPLE):
    e = f'<path d="{S["pblack"]}" fill="{black}" fill-rule="evenodd"></path><path d="{S["purple"]}" fill="{purple}" fill-rule="evenodd"></path>'
    w = f'<path d="{S["wm_black"]}" fill="{c1}" fill-rule="evenodd"></path><path d="{S["wm_purple"]}" fill="{c2}" fill-rule="evenodd"></path>'
    return nested(EVB, 0, 0, SB_EW, e) + nested(WVB, SB_EW + SB_GAP, (SB_EH - SB_WH) / 2, SB_WW, w)
_wm = json.load(open('/home/claude/pfp-gen/wm_split.json'))
L2_H = 206.0; L2_EW = L2_H * EVB[2] / EVB[3]; L2_GAP = 46.0
L2_W = L2_EW + L2_GAP + 788.0
def lock_body(black=BLACK, purple=PURPLE, c1=BLACK, c2=PURPLE):
    e = f'<path d="{S["pblack"]}" fill="{black}" fill-rule="evenodd"></path><path d="{S["purple"]}" fill="{purple}" fill-rule="evenodd"></path>'
    tx = L2_EW + L2_GAP
    return (nested(EVB, 0, 0, L2_EW, e)
            + f'<g transform="translate({tx - 73.9:.1f} -501)"><path d="{_wm["PANELS"] + _wm["FOR"]}" fill="{c1}" fill-rule="evenodd"></path></g>'
            + f'<g transform="translate({tx - 890:.1f} -385)"><path d="{S["wm_purple"]}" fill="{c2}" fill-rule="evenodd"></path></g>')
def lock(x, y, w, black=BLACK, purple=PURPLE, c1=BLACK, c2=PURPLE):
    return nested((0, -4, L2_W, L2_H + 8), x, y, w, lock_body(black, purple, c1, c2))
def side(x, y, w, black=BLACK, purple=PURPLE, c1=BLACK, c2=PURPLE):
    return nested((0, 0, SB_W, SB_H), x, y, w, side_body(black, purple, c1, c2))
def lg(id_, stops, x2='1', y2='0'):
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"{"" if a is None else f" stop-opacity={chr(34)}{a}{chr(34)}"}></stop>' for o, c, a in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'
def rg(id_, stops, cx='0.5', cy='0.5', r='0.5'):
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"{"" if a is None else f" stop-opacity={chr(34)}{a}{chr(34)}"}></stop>' for o, c, a in stops)
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{st}</radialGradient>'
blur = lambda id_, sd: f'<filter id="{id_}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{sd}"></feGaussianBlur></filter>'

def page(title, w, h, inner, fonts=True):
    font = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700&family=Inter:wght@400&display=swap">\n' if fonts else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{font}<style>
body{{margin:0}}
</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''
def label(title, sub):
    return ('<div style="display: flex; flex-direction: column; align-items: center; gap: 4px">'
            f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 20px; font-weight: 700; color: #17122B">{title}</span>'
            f'<span style="font-family: Inter, system-ui, sans-serif; font-size: 15px; color: #6A6380">{sub}</span></div>')

# ---------- full logo board ----------
logo_board = page('Panels for Purpose main logo', 1680, 700,
    '<div style="width: 1680px; height: 700px; box-sizing: border-box; padding: 50px; background: #FFFFFF; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 56px">'
    f'<svg width="1100" height="{1100 * (L2_H + 8) / L2_W:.0f}" viewBox="0 -4 {L2_W:.1f} {L2_H + 8:.1f}" role="img" aria-label="Panels for Purpose logo">{lock_body()}</svg>'
    '<div style="display: flex; flex-direction: column; align-items: center; gap: 14px">'
    f'<svg width="900" height="{900 * SB_H / SB_W:.0f}" viewBox="0 0 {SB_W:.1f} {SB_H:.1f}" role="img" aria-label="Panels for Purpose logo, one line">{side_body()}</svg>'
    '<span style="font-family: Inter, system-ui, sans-serif; font-size: 15px; color: #6A6380">Wide version for long, short spaces like a website header</span></div></div>', fonts=True)

# ---------- flat shirt board ----------
TEE = ('M215 40Q300 96 385 40L470 62L585 150L540 240L480 212L482 610Q300 626 118 610L120 212L60 240L15 150L130 62Z')
TEEB = ('M215 40Q300 60 385 40L470 62L585 150L540 240L480 212L482 610Q300 626 118 610L120 212L60 240L15 150L130 62Z')
def flat(back):
    d = TEEB if back else TEE
    q = 60 if back else 96
    return (f'<path d="{d}" fill="#FFFFFF" stroke="#D6D2DC" stroke-width="2" stroke-linejoin="round"></path>'
            f'<path d="M215 40Q300 {q} 385 40" fill="none" stroke="#E4E0E8" stroke-width="{8 if back else 12}" stroke-linecap="round"></path>'
            f'<path d="M215 40Q300 {q} 385 40" fill="none" stroke="#D6D2DC" stroke-width="1.5"></path>'
            '<path d="M130 62L120 212M470 62L480 212" fill="none" stroke="#E6E2EA" stroke-width="2"></path>')
shirt_board = page('Panels for Purpose t-shirt, front and back', 1400, 820,
    '<div style="width: 1400px; height: 820px; box-sizing: border-box; padding: 50px 60px; background: #ECEAE6; display: flex; justify-content: center; gap: 80px">'
    '<div style="display: flex; flex-direction: column; align-items: center; gap: 18px">'
    f'<svg width="600" height="640" viewBox="0 0 600 640" role="img" aria-label="White t-shirt front with the P on the left chest">{flat(False)}{emblem(326, 166, 84)}</svg>'
    + label('Front', 'The P on the left chest, about 4 in wide') + '</div>'
    '<div style="display: flex; flex-direction: column; align-items: center; gap: 18px">'
    f'<svg width="600" height="640" viewBox="0 0 600 640" role="img" aria-label="White t-shirt back with Panels for Purpose across the upper back">{flat(True)}{wordmark(192, 104, 216)}</svg>'
    + label('Back', 'Panels for Purpose across the upper back, about 12 in wide') + '</div></div>')

# ---------- person wearing the shirt ----------
SKIN, SKIN_D, HAIR = '#C68B63', '#A9714D', '#2B2019'
def figure(view, p):
    front = view == 'front'
    nq = 238 if front else 220
    tee = (f'M262 206Q300 {nq} 338 206C372 212 410 220 438 236C462 262 478 300 486 346L428 368'
           'C424 350 420 334 416 322C418 400 420 500 424 598Q300 612 176 598C180 500 182 400 184 322'
           'C180 334 176 350 172 368L114 346C122 300 138 262 162 236C190 220 228 212 262 206Z')
    arm = ('<path d="M430 356L484 338C492 390 494 450 490 520C489 540 486 556 480 566L460 566C456 540 452 480 444 420C440 396 434 374 430 356Z" fill="url(#%sarm)"></path>'
           '<path d="M458 560C451 578 453 604 466 614C478 622 491 610 491 592C491 576 487 566 481 560Z" fill="%s"></path>') % (p, SKIN)
    defs = (lg(f'{p}tee', [(0, '#DEDBD6', None), (0.2, '#F5F4F2', None), (0.5, '#FFFFFF', None), (0.8, '#F3F2EF', None), (1, '#D9D6D1', None)])
            + lg(f'{p}arm', [(0, '#B07450', None), (0.55, SKIN, None), (1, '#B57A55', None)])
            + rg(f'{p}head', [(0, '#D39A72', None), (1, '#B57B56', None)], cx='0.4', cy='0.35', r='0.7')
            + lg(f'{p}pants', [(0, '#283245', None), (0.5, '#34405A', None), (1, '#273043', None)])
            + blur(f'{p}b4', 6) + blur(f'{p}b8', 8)
            + f'<clipPath id="{p}clip"><path d="{tee}"></path></clipPath>')
    fold = lambda d, w, o: f'<path d="{d}" fill="none" stroke="#B5AFA7" stroke-width="{w}" stroke-opacity="{o*0.55:.2f}" stroke-linecap="round"></path>'
    folds = [fold('M196 548C236 566 266 572 298 570', 10, .28), fold('M404 552C372 566 350 574 326 578', 10, .28),
             fold('M180 594Q300 606 420 594', 7, .35), fold('M420 326L434 364', 12, .3), fold('M180 326L166 364', 12, .3)]
    if front:
        folds += [fold('M188 328C212 348 228 364 236 386', 9, .35), fold('M412 328C388 348 372 364 364 386', 9, .35)]
    else:
        folds += [fold('M206 300C236 318 256 338 266 372', 10, .3), fold('M394 300C364 318 344 338 334 372', 10, .3)]
    hair = ('M256 122C252 84 274 64 300 64C328 64 350 84 345 124C340 104 326 90 300 90C276 90 262 102 256 122Z' if front else
            'M256 124C252 84 274 64 300 64C328 64 350 84 344 126C343 150 338 166 328 174C312 180 288 180 272 174C262 166 257 150 256 124Z')
    printed = emblem(320, 290, 54) if front else wordmark(232, 247, 136)
    cq = (238, 243) if front else (220, 225)
    return (f'<defs>{defs}</defs>'
            f'<ellipse cx="300" cy="876" rx="165" ry="12" fill="#000000" fill-opacity="0.12" filter="url(#{p}b8)"></ellipse>'
            f'<path d="M184 588L416 588L422 860L318 860L302 652L298 652L282 860L178 860Z" fill="url(#{p}pants)"></path>'
            + ('<path d="M300 600L300 646" stroke="#232c3d" stroke-width="2"></path>' if front else '<path d="M300 596L300 650" stroke="#232c3d" stroke-width="2"></path><path d="M206 612h46M348 612h46" stroke="#283245" stroke-width="2"></path>')
            + '<rect x="168" y="846" width="128" height="28" rx="13" fill="#EEEBE6" stroke="#D3CEC7"></rect><rect x="168" y="866" width="128" height="9" rx="4.5" fill="#D6D0C8"></rect>'
            '<rect x="304" y="846" width="128" height="28" rx="13" fill="#EEEBE6" stroke="#D3CEC7"></rect><rect x="304" y="866" width="128" height="9" rx="4.5" fill="#D6D0C8"></rect>'
            + arm + f'<g transform="translate(600 0) scale(-1 1)">{arm}</g>'
            f'<path d="M278 172L322 172L328 214Q300 232 272 214Z" fill="{SKIN}"></path>'
            + (f'<ellipse cx="300" cy="180" rx="22" ry="6" fill="{SKIN_D}" fill-opacity="0.55"></ellipse>' if front else '')
            + f'<ellipse cx="257" cy="132" rx="7" ry="12" fill="#BE8560"></ellipse><ellipse cx="343" cy="132" rx="7" ry="12" fill="#BE8560"></ellipse>'
            f'<ellipse cx="300" cy="126" rx="44" ry="56" fill="url(#{p}head)"></ellipse>'
            f'<path d="{hair}" fill="{HAIR}"></path>'
            f'<path d="{tee}" fill="url(#{p}tee)" stroke="#CDC8C1" stroke-width="1.2"></path>'
            + printed +
            f'<g clip-path="url(#{p}clip)"><g filter="url(#{p}b4)">{"".join(folds)}</g></g>'
            f'<path d="M262 206Q300 {cq[0]} 338 206" fill="none" stroke="#E6E3DE" stroke-width="{9 if front else 7}" stroke-linecap="round"></path>'
            f'<path d="M266 210Q300 {cq[1]} 334 210" fill="none" stroke="#CFCAC3" stroke-width="1"></path>'
            '<path d="M162 236C168 268 176 296 184 322M438 236C432 268 424 296 416 322" fill="none" stroke="#D9D4CE" stroke-width="1.5"></path>'
            '<path d="M120 336L171 356M480 336L429 356M182 590Q300 602 418 590" fill="none" stroke="#CFCAC3" stroke-width="1" stroke-dasharray="3 3"></path>')
def fig_svg(view, p):
    return (f'<svg width="460" height="930" viewBox="90 44 420 850" role="img" aria-label="Person wearing the white t-shirt, {view} view">'
            + figure(view, p) + '</svg>')
worn_board = page('Panels for Purpose t-shirt worn, front and back', 1140, 1090,
    '<div style="width: 1140px; height: 1090px; box-sizing: border-box; padding: 40px 50px; background: #ECEAE6; display: flex; justify-content: center; gap: 120px">'
    '<div style="display: flex; flex-direction: column; align-items: center; gap: 16px">' + fig_svg('front', 'wf') + label('Front', 'The P on the left chest') + '</div>'
    '<div style="display: flex; flex-direction: column; align-items: center; gap: 16px">' + fig_svg('back', 'wb') + label('Back', 'Panels for Purpose across the upper back') + '</div></div>')

# ---------- sticker ----------
sb = S['sticker_bbox']; m = 30
SVB = (sb[0] - m, sb[1] - m, sb[2] - sb[0] + 2 * m, sb[3] - sb[1] + 2 * m)
st_body = (f'<defs>{blur("stb", 10)}{lg("stg", [(0, "#FFFFFF", 0.55), (0.45, "#FFFFFF", 0), (1, "#FFFFFF", 0)], x2="1", y2="1")}'
           f'<clipPath id="stc"><path d="{S["sticker"]}"></path></clipPath></defs>'
           f'<path d="{S["sticker"]}" fill="#000000" fill-opacity="0.45" transform="translate(10 18)" filter="url(#stb)"></path>'
           f'<path d="{S["sticker"]}" fill="#FFFFFF"></path>' + EMB +
           f'<rect x="{SVB[0]}" y="{SVB[1]}" width="{SVB[2]}" height="{SVB[3]}" fill="url(#stg)" clip-path="url(#stc)"></rect>'
           f'<path d="{S["sticker"]}" fill="none" stroke="#E2DED8" stroke-width="2"></path>')
sticker_svg = (f'<svg width="900" height="700" viewBox="0 0 900 700" role="img" aria-label="Die-cut P sticker on a laptop lid">'
    f'<defs>{lg("lid", [(0, "#3A3D44", None), (1, "#24262B", None)], x2="1", y2="1")}{blur("lidb", 14)}</defs>'
    '<rect x="0" y="0" width="900" height="700" fill="#E8E4DE"></rect>'
    '<rect x="96" y="86" width="720" height="560" rx="30" fill="#000000" fill-opacity="0.18" filter="url(#lidb)"></rect>'
    '<rect x="90" y="70" width="720" height="560" rx="30" fill="url(#lid)"></rect>'
    '<rect x="91" y="71" width="718" height="558" rx="29" fill="none" stroke="#4A4E57" stroke-width="2"></rect>'
    f'<g transform="rotate(-7 450 350)">{nested(SVB, 450 - 230, 350 - 230 * SVB[3] / SVB[2] / 2, 460, st_body)}</g></svg>')
sticker_board = page('Panels for Purpose P sticker', 900, 760,
    '<div style="width: 900px; height: 760px; display: flex; flex-direction: column; align-items: center; background: #E8E4DE">'
    + sticker_svg + '<div style="margin-top: -14px">' + label('Sticker', 'Die-cut P, about 3 in wide') + '</div></div>')

# ---------- mug ----------
mug_svg = ('<svg width="800" height="680" viewBox="0 0 800 680" role="img" aria-label="White coffee mug with the Panels for Purpose logo">'
    '<defs>'
    + lg('mbody', [(0, '#D3D0CB', None), (0.12, '#F2F1EE', None), (0.33, '#FFFFFF', None), (0.6, '#FAF9F7', None), (0.86, '#E4E1DC', None), (1, '#C9C5BF', None)])
    + lg('mshade', [(0, '#000000', 0.16), (0.14, '#000000', 0.03), (0.4, '#000000', 0), (0.72, '#000000', 0.02), (1, '#000000', 0.18)])
    + lg('mhand', [(0, '#F4F3F0', None), (1, '#CFCBC5', None)], x2='1', y2='1')
    + rg('coffee', [(0, '#5A3620', None), (1, '#3A2213', None)], r='0.6')
    + blur('mb', 12) + blur('mg', 6)
    + '<clipPath id="mclip"><path d="M220 180A150 26 0 0 0 520 180L520 512A150 26 0 0 1 220 512Z"></path></clipPath>'
    '</defs>'
    '<rect x="0" y="0" width="800" height="530" fill="#F1EEE9"></rect><rect x="0" y="530" width="800" height="150" fill="#E2DCD3"></rect>'
    '<ellipse cx="392" cy="540" rx="200" ry="22" fill="#000000" fill-opacity="0.16" filter="url(#mb)"></ellipse>'
    '<path d="M516 236C606 230 628 292 624 344C620 404 586 448 514 456L514 420C566 412 590 384 592 344C594 300 572 270 516 274Z" fill="url(#mhand)" stroke="#D0CCC6" stroke-width="1.5"></path>'
    '<path d="M220 180A150 26 0 0 0 520 180L520 512A150 26 0 0 1 220 512Z" fill="url(#mbody)"></path>'
    + emblem(370 - 100, 300, 200) +
    '<g clip-path="url(#mclip)"><rect x="220" y="150" width="300" height="400" fill="url(#mshade)"></rect>'
    '<rect x="282" y="190" width="18" height="320" fill="#FFFFFF" fill-opacity="0.55" filter="url(#mg)"></rect></g>'
    '<path d="M220 180A150 26 0 0 0 520 180L520 512A150 26 0 0 1 220 512Z" fill="none" stroke="#CFCBC5" stroke-width="1.5"></path>'
    '<ellipse cx="370" cy="180" rx="150" ry="26" fill="#F7F6F3" stroke="#D2CEC8" stroke-width="1.5"></ellipse>'
    '<ellipse cx="370" cy="182" rx="138" ry="20" fill="#E3E0DB"></ellipse>'
    '<ellipse cx="370" cy="186" rx="130" ry="16" fill="url(#coffee)"></ellipse>'
    '<ellipse cx="340" cy="182" rx="40" ry="4" fill="#8A5A3A" fill-opacity="0.35"></ellipse>'
    '</svg>')
mug_board = page('Panels for Purpose coffee mug', 800, 740,
    '<div style="width: 800px; height: 740px; display: flex; flex-direction: column; align-items: center; background: #E2DCD3">'
    + mug_svg + '<div style="margin-top: 8px">' + label('Coffee mug', 'The P on the front') + '</div></div>')

# ---------- hat ----------
CROWN = 'M236 412C226 300 276 204 384 178C474 158 590 182 630 282C648 326 652 372 650 412C560 434 330 434 236 412Z'
persp = 'transform="translate(350 300) skewY(-6) scale(0.9 1) translate(-350 -300)"'
hat_svg = ('<svg width="800" height="680" viewBox="0 0 800 680" role="img" aria-label="Off-white baseball cap with the P on the front">'
    '<defs>'
    + rg('crown', [(0, '#FBF9F5', None), (0.55, '#F0ECE5', None), (1, '#D3CCC1', None)], cx='0.32', cy='0.3', r='0.8')
    + lg('brim', [(0, '#F3EFE9', None), (1, '#DCD6CC', None)], x2='0.3', y2='1')
    + lg('under', [(0, '#A9A195', None), (1, '#C4BDB2', None)], x2='0', y2='1')
    + rg('cshade', [(0, '#000000', 0), (0.6, '#000000', 0.02), (1, '#000000', 0.18)], cx='0.32', cy='0.3', r='0.85')
    + blur('hb', 14) + blur('hs', 1.2)
    + f'<clipPath id="hclip"><path d="{CROWN}"></path></clipPath>'
    '</defs>'
    '<rect x="0" y="0" width="800" height="680" fill="#E9E5DF"></rect>'
    '<ellipse cx="390" cy="546" rx="270" ry="24" fill="#000000" fill-opacity="0.16" filter="url(#hb)"></ellipse>'
    f'<path d="{CROWN}" fill="url(#crown)" stroke="#D0C9BE" stroke-width="1.5"></path>'
    '<path d="M420 172C362 204 332 300 336 426M420 172C472 212 502 300 510 428M420 172C540 192 608 262 632 400" fill="none" stroke="#D6CFC4" stroke-width="2"></path>'
    '<path d="M413 176C356 210 326 300 329 426M427 176C368 210 340 300 343 426" fill="none" stroke="#DCD5CA" stroke-width="1" stroke-dasharray="3 3"></path>'
    '<circle cx="374" cy="238" r="4.5" fill="#E2DCD2" stroke="#C6BEB2"></circle><circle cx="470" cy="228" r="4.5" fill="#E2DCD2" stroke="#C6BEB2"></circle><circle cx="566" cy="256" r="4.5" fill="#E2DCD2" stroke="#C6BEB2"></circle>'
    f'<g {persp}><g filter="url(#hs)" opacity="0.35">' + emblem(350 - 98, 258, 196) + '</g>' + emblem(350 - 100, 254, 200) + '</g>'
    '<g clip-path="url(#hclip)"><rect x="220" y="160" width="440" height="290" fill="url(#cshade)"></rect></g>'
    '<path d="M236 412C330 434 560 434 650 412" fill="none" stroke="#C6BEB2" stroke-width="2"></path>'
    '<path d="M120 480C114 496 152 506 204 502C334 490 436 454 474 420C446 462 334 502 204 514C152 518 116 508 120 480Z" fill="url(#under)"></path>'
    '<path d="M240 406C300 420 400 426 474 420C436 454 334 490 204 502C152 506 114 496 120 480C126 458 178 426 240 406Z" fill="url(#brim)" stroke="#C9C2B6" stroke-width="1.5"></path>'
    '<path d="M232 418C200 432 152 456 140 474C150 486 190 490 220 486C330 474 410 448 452 428" fill="none" stroke="#C4BDB1" stroke-width="1.2" stroke-dasharray="4 4"></path>'
    '<path d="M236 428C210 442 172 462 162 476C176 484 206 484 232 480C330 468 396 446 432 432" fill="none" stroke="#C4BDB1" stroke-width="1.2" stroke-dasharray="4 4"></path>'
    '<ellipse cx="420" cy="172" rx="13" ry="7" fill="#EFEBE4" stroke="#C9C2B6" stroke-width="1.5"></ellipse>'
    '</svg>')
hat_board = page('Panels for Purpose hat', 800, 740,
    '<div style="width: 800px; height: 740px; display: flex; flex-direction: column; align-items: center; background: #E9E5DF">'
    + hat_svg + '<div style="margin-top: 8px">' + label('Hat', 'The P embroidered on the front') + '</div></div>')

# ---------- van wraps ----------
import random
def emb_c(x, y, w, black, purple, extra=''):
    return nested(EVB, x, y, w, f'<path d="{S["pblack"]}" fill="{black}" fill-rule="evenodd"></path><path d="{S["purple"]}" fill="{purple}" fill-rule="evenodd"></path>', extra)
def wm_c(x, y, w, c1, c2, extra=''):
    return nested(WVB, x, y, w, f'<path d="{S["wm_black"]}" fill="{c1}" fill-rule="evenodd"></path><path d="{S["wm_purple"]}" fill="{c2}" fill-rule="evenodd"></path>', extra)
def logo_c(x, y, w, black, purple, c1, c2):
    cx, cy = x + w / 2, y + w * LVB[3] / LVB[2] / 2
    nw = min(w * 1.02, 286); nh = nw * (L2_H + 8) / L2_W
    return lock(cx - nw / 2, cy - nh / 2, nw, black, purple, c1, c2)
BODY = ('M34 196L30 168C30 156 34 148 44 144L86 128L150 46C156 38 164 34 174 33L556 32C566 32 572 38 572 48L572 192'
        'C572 198 568 202 562 202L520 202A44 44 0 0 0 432 202L178 202A44 44 0 0 0 90 202L40 202C36 202 34 200 34 196Z')
F = 'font-family="Inter Tight, system-ui, sans-serif" font-weight="700"'
def txt(x, y, s, size, fill, anchor='start', extra=''):
    return f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{fill}" text-anchor="{anchor}"{extra}>{s}</text>'
def phone(fill=BLACK, sub='#5B5276'):
    return txt(100, 140, '737-377-0010', 11, fill) + txt(100, 151, 'solarfoxservices.com', 7.5, sub)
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
        + logo_c(238, 48, 290, W, G, W, G) + txt(340, 168, 'Austin to the Summer Solstice · 2027', 9, W, 'middle') + phone(NIGHT, '#3B2A5C'))
d[3] = ('', f'<path d="M600 192C470 184 330 170 196 126C186 123 184 131 192 135C330 198 470 216 600 222Z" fill="{PURPLE}"></path>'
        + logo_c(250, 40, 280, BLACK, PURPLE, BLACK, PURPLE) + phone())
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
for r_, y in enumerate([98, 114, 130, 146, 162]):
    x = 220 + (r_ % 2) * 14
    lim = 410 if y > 150 else 540
    while i < len(names):
        sz = rnd.choice([9, 10, 11, 12]); col = PURPLE if i % 3 else BLACK
        if x + len(names[i]) * sz * 0.56 > lim: break
        nm += txt(x, y, names[i], sz, col, extra=' font-style="italic"'); x += len(names[i]) * sz * 0.56 + 14; i += 1
d[5] = ('', wm_c(222, 44, 260, BLACK, PURPLE) + txt(222, 76, 'Carrying their names to the solstice', 10.5, '#5B5276') + nm
        + phone())
stops = [(244, 'AUSTIN', True), (334, 'DALLAS', True), (424, 'YOUR CITY?', False), (540, 'SOLSTICE', None)]
route = f'<path d="M244 146H540" stroke="{PURPLE}" stroke-width="3"></path>'
for x, name, done in stops:
    if done is None:
        route += f'<circle cx="{x}" cy="146" r="8" fill="{G}"></circle>' + ''.join(f'<path d="M{x} 146m{dx} {dy}l{dx*0.5:.1f} {dy*0.5:.1f}" stroke="{G}" stroke-width="1.6" stroke-linecap="round"></path>' for dx, dy in [(11,0),(-11,0),(0,-11),(8,-8),(-8,-8)])
    else:
        route += f'<circle cx="{x}" cy="146" r="6" fill="{PURPLE if done else W}" stroke="{PURPLE}" stroke-width="2.5"></circle>'
    route += txt(x, 166, name, 7.5, BLACK, 'middle')
d[6] = ('', logo_c(250, 38, 250, BLACK, PURPLE, BLACK, PURPLE) + route + phone())
d[7] = ('', f'<path d="M392 20C350 90 300 160 258 240L620 240L620 20Z" fill="{BLACK}"></path>'
        f'<path d="M392 20C350 90 300 160 258 240" fill="none" stroke="{PURPLE}" stroke-width="12"></path>'
        + lock(372, 84, 180, W, PURPLE, W, PL) + phone())
d[8] = ('', wm_c(222, 58, 340, BLACK, PURPLE) + f'<path d="M224 100C330 108 460 108 560 92C460 122 330 124 224 100Z" fill="{PURPLE}"></path>' + emb_c(118, 128, 64, BLACK, PURPLE) + txt(392, 150, '737-377-0010 · solarfoxservices.com', 10, BLACK, 'middle'))
d[9] = ('', f'<rect x="0" y="0" width="600" height="250" fill="{PURPLE}"></rect>' + logo_c(244, 44, 280, W, W, W, W)
        + txt(340, 166, 'Half of every job helps families facing Alzheimer\'s', 8.5, W, 'middle') + phone(W, '#E4D8FF'))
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
INFO = [('Clean and bright', 'White van, the logo, one purple stripe. The cheapest to print, since it can be decals or a partial wrap.'),
        ('Night to dawn', 'A full wrap fading from night at the back to sunrise at the front: the tour driving toward the light.'),
        ('Giant swoosh', 'Your purple swoosh blown up to run the length of the van, so it looks like it is moving even when parked.'),
        ('Solar grid', 'The P\'s panel cells spread across the back and fade toward the logo. Says solar from a block away.'),
        ('Names on the van', 'The back fills with names of people families are honoring, and it grows city by city.'),
        ('Tour route', 'A subway-style line from Austin to the solstice. Fill in each stop as the tour reaches it.'),
        ('Split', 'Black back, white front, split by the swoosh. The P in white really stands out on the black.'),
        ('Big name', 'Panels for Purpose as big as it fits, underlined by the swoosh. The small P goes on the cab door.'),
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

# ---------- featured van: logo up top, solar-cell band along the bottom ----------
rb = random.Random(21); band = ''
rows = list(range(0, 7))
for r_ in rows:
    y = 194 - r_ * 10.5
    pr = max(0.04, 0.95 - r_ * 0.15)
    x = 14 + (r_ % 2) * 6
    while x < 600:
        if rb.random() < pr:
            c = rb.choices([PURPLE, BLACK, PL], [0.62, 0.22, 0.16])[0]
            band += f'<path d="M{x + 3:.1f} {y:.1f}h9.5l-3 8h-9.5z" fill="{c}"></path>'
        x += 12.5
feat = ('', band + lock(222, 46, 212) + txt(222, 98, 'Solar panel cleaning · half of every job helps families facing Alzheimer\'s', 7.6, '#5B5276')
        + txt(560, 60, '737-377-0010', 15, BLACK, 'end') + txt(560, 74, 'solarfoxservices.com', 9, '#5B5276', 'end'))
def bigvan(p, design):
    return van(p, design).replace('width="540" height="225"', 'width="1180" height="492"', 1)
featured_board = page('Panels for Purpose van wrap, featured', 1300, 700,
    '<div style="width: 1300px; height: 700px; box-sizing: border-box; padding: 40px 60px; background: #F1EEE9; display: flex; flex-direction: column; align-items: center; gap: 18px">'
    + bigvan('fv', feat)
    + label('Van wrap · logo up top, solar-cell band along the bottom', 'The squares are solar cells in your purple and black, thick at the bottom and scattering upward') + '</div>')

OUT = '/home/claude/pfp-logos/project/'
for name, doc in [('Logo', logo_board), ('Shirt', shirt_board), ('Worn', worn_board), ('Sticker', sticker_board), ('Mug', mug_board), ('Hat', hat_board), ('Wraps', wraps_board), ('VanFeature', featured_board)]:
    open(OUT + name + '.dc.html', 'w').write(doc)
    head = re.search(r'<helmet>(.*?)</helmet>', doc, re.S).group(1); body = re.search(r'</helmet>(.*?)</x-dc>', doc, re.S).group(1)
    open(f'/home/claude/pfp-gen/check_{name}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{head}</head><body>{body}</body></html>')
    print(name, len(doc))
# standalone logo file with purple PURPOSE
pad = 20
open('/home/claude/pfp-export/panels-for-purpose-logo.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad - 4} {L2_W + 2 * pad:.1f} {L2_H + 8 + 2 * pad:.1f}" role="img" aria-label="Panels for Purpose logo">{lock_body()}</svg>')
open('/home/claude/pfp-export/panels-for-purpose-P.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{EVB[0]-10:.1f} {EVB[1]-10:.1f} {EVB[2]+20:.1f} {EVB[3]+20:.1f}" role="img" aria-label="Panels for Purpose P mark">{EMB}</svg>')
print('SB', round(SB_W,1), round(SB_H,1))
