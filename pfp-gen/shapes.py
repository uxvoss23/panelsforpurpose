# Builds the logo pieces (paths) once and saves them for the mockup generator.
import runpy, json, re, numpy as np, cv2
g = runpy.run_path('/home/claude/trace/trace.py')
P = json.load(open('/home/claude/trace/paths.json'))
subs = re.findall(r'M[^M]*', P['black'])
ys = lambda t: [float(v) for v in re.findall(r'[-\d.]+', t)[1::2]]
xs = lambda t: [float(v) for v in re.findall(r'[-\d.]+', t)[0::2]]
pblack = [t for t in subs if max(ys(t)) < 480] + [c['d'] for c in P['cells']]
words = [t for t in subs if min(ys(t)) >= 490]
wm_black = [t for t in words if min(xs(t)) < 880]
wm_purple = [t for t in words if min(xs(t)) >= 880]
# die-cut sticker outline around the P emblem
black, purple, lab, cells, k = g['black'], g['purple'], g['lab'], g['cells'], g['k']
em = (black | purple | np.isin(lab, cells)).astype(np.uint8)
em[485:, :] = 0
o = cv2.dilate(em, k(26))
o = cv2.morphologyEx(o, cv2.MORPH_CLOSE, k(30))
cnts, _ = cv2.findContours(o, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
fill = np.zeros_like(o); cv2.drawContours(fill, cnts, -1, 1, -1)
outline = g['trace'](None, src=cv2.GaussianBlur(fill.astype(np.float32), (0, 0), 3), blur=1.0, minarea=200)
out = {'pblack': ''.join(pblack), 'purple': P['purple'], 'wm_black': ''.join(wm_black),
       'wm_purple': ''.join(wm_purple), 'sticker': outline}
for key in ('pblack', 'purple', 'wm_black', 'wm_purple', 'sticker'):
    X = xs(out[key]); Y = ys(out[key]); out[key + '_bbox'] = [min(X), min(Y), max(X), max(Y)]
json.dump(out, open('/home/claude/pfp-gen/shapes.json', 'w'))
print({k: v for k, v in out.items() if k.endswith('bbox')}, len(wm_black), len(wm_purple))
