import runpy, re, json
g = runpy.run_path('/home/claude/pfp-gen/gen.py')
S, nested, page, label, BLACK, PURPLE = g['S'], g['nested'], g['page'], g['label'], g['BLACK'], g['PURPLE']
EVB, WVB = g['EVB'], g['WVB']
xs = lambda t: [float(v) for v in re.findall(r'[-\d.]+', t)[0::2]]
subs = re.findall(r'M[^M]*', S['wm_black'])
PANELS = ''.join(t for t in subs if min(xs(t)) < 700)
FOR = ''.join(t for t in subs if min(xs(t)) >= 700)
PURP = S['wm_purple']
path = lambda d, c: f'<path d="{d}" fill="{c}" fill-rule="evenodd"></path>'
WM = path(PANELS + FOR, BLACK) + path(PURP, PURPLE)
EMB = path(S['pblack'], BLACK) + path(S['purple'], PURPLE)
def ribbon(cx, cy, s):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-14 40L8 -6C16 -22 12 -40 0 -44C-12 -40 -16 -22 -8 -6L14 40" '
            f'fill="none" stroke="{PURPLE}" stroke-width="9"></path></g>')
# 1 wordmark + swoosh (source coordinates)
L1 = (f'<svg width="560" height="96" viewBox="60 430 1740 290" role="img" aria-label="Panels for Purpose wordmark with swoosh">'
      + WM + f'<path d="M90 624C600 654 1260 654 1712 592C1260 694 600 696 90 624Z" fill="{PURPLE}"></path>' + ribbon(1745, 540, 1.35) + '</svg>')
# 2 side by side: P left, wordmark right
eh = 260; ew = eh * EVB[2] / EVB[3]; gap = 70; wmw = 1548; wmh = wmw * WVB[3] / WVB[2]
L2w = ew + gap + wmw
L2 = (f'<svg width="560" height="{560 * eh / L2w:.0f}" viewBox="-10 -10 {L2w + 20:.0f} {eh + 20}" role="img" aria-label="P with Panels for Purpose beside it">'
      + nested(EVB, 0, 0, ew, EMB) + nested(WVB, ew + gap, (eh - wmh) / 2 + 10, wmw, WM) + '</svg>')
# 3 small P on top, centered
pw = 520; ph = pw * EVB[3] / EVB[2]
L3h = ph + 36 + wmh
L3 = (f'<svg width="520" height="{520 * L3h / wmw:.0f}" viewBox="-10 -10 {wmw + 20} {L3h + 20:.0f}" role="img" aria-label="Small P above Panels for Purpose">'
      + nested(EVB, (wmw - pw) / 2, 0, pw, EMB) + nested(WVB, 0, ph + 36, wmw, WM) + '</svg>')
# 4 stacked: PANELS for / PURPOSE
L4 = (f'<svg width="400" height="{400 * 312 / 900:.0f}" viewBox="-20 -14 900 312" role="img" aria-label="Panels for, Purpose stacked on two lines">'
      f'<g transform="translate(-67 -499)">{path(PANELS + FOR, BLACK)}</g>'
      f'<g transform="translate(-854 -381)">{path(PURP, PURPLE)}</g>'
      f'<path d="M20 238C250 258 560 258 800 226C560 290 250 292 20 238Z" fill="{PURPLE}"></path>' + ribbon(830, 190, 0.95) + '</svg>')
opts = [(L1, 'Wordmark and swoosh', 'The name is the logo. Your purple swoosh underlines it and ends in the ribbon. For the van, the website and the back of the shirt.', True),
        (L2, 'Side by side', 'A small P on the left, with the name doing the work. For the website header, emails and invoices.', False),
        (L3, 'Small P on top', 'Your current layout with the P shrunk down, so the name leads.', False),
        (L4, 'Stacked', 'Two lines for square spaces: rear van doors, social profile picture, round stickers.', False)]
tiles = []
for i, (svg, t, note, pick) in enumerate(opts, 1):
    tiles.append(f'<div style="width: 640px; height: 470px; box-sizing: border-box; border-radius: 16px; background: #FFFFFF; border: {"2px solid #F2B84B" if pick else "1px solid #E3DED6"}; padding: 24px; display: flex; flex-direction: column; gap: 8px; position: relative">'
                 + ('<span style="position: absolute; top: 16px; right: 16px; font-family: Inter, system-ui, sans-serif; font-size: 12px; font-weight: 500; color: #17122B; background: #F2B84B; border-radius: 999px; padding: 3px 10px">My pick</span>' if pick else '')
                 + f'<div style="height: 300px; display: flex; align-items: center; justify-content: center">{svg}</div>'
                 f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 12px; font-weight: 700; color: #7012F4; letter-spacing: .04em">{i:02d}</span>'
                 f'<span style="font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 18px; font-weight: 700; color: #17122B">{t}</span>'
                 f'<span style="font-family: Inter, system-ui, sans-serif; font-size: 14px; line-height: 1.45; color: #5B5276">{note}</span></div>')
board = page('Panels for Purpose main logo options', 1400, 1170,
    '<div style="width: 1400px; height: 1170px; box-sizing: border-box; padding: 40px 48px; background: #F1EEE9; display: flex; flex-direction: column; gap: 24px">'
    '<div style="display: flex; flex-direction: column; gap: 6px">'
    '<h1 style="margin: 0; font-family: \'Inter Tight\', system-ui, sans-serif; font-size: 30px; font-weight: 700; letter-spacing: -0.02em; color: #17122B">Main logo: the name leads</h1>'
    '<p style="margin: 0; font-family: Inter, system-ui, sans-serif; font-size: 15px; color: #5B5276">The P stays as the small mark for hats, mugs and stickers.</p></div>'
    f'<div style="display: flex; gap: 24px">{tiles[0]}{tiles[1]}</div><div style="display: flex; gap: 24px">{tiles[2]}{tiles[3]}</div></div>')
open('/home/claude/pfp-logos/project/Lockups.dc.html', 'w').write(board)
head = re.search(r'<helmet>(.*?)</helmet>', board, re.S).group(1); body = re.search(r'</helmet>(.*?)</x-dc>', board, re.S).group(1)
open('/home/claude/pfp-gen/check_Lockups.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{head}</head><body>{body}</body></html>')
json.dump({'PANELS': PANELS, 'FOR': FOR}, open('/home/claude/pfp-gen/wm_split.json', 'w'))
print(len(board))
