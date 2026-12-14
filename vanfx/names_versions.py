import cv2, numpy as np
def ink(img, r, holes=()):
    x0, y0, x1, y1 = r
    roi = img[y0:y1, x0:x1].astype(np.float32)
    bg = cv2.GaussianBlur(cv2.morphologyEx(roi.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))).astype(np.float32), (0, 0), 4)
    a = np.clip((np.max((bg - roi) / np.maximum(bg, 1), axis=2) - 0.16) / 0.6, 0, 1)
    for hx0, hy0, hx1, hy1 in holes:
        a[max(hy0 - y0, 0):max(hy1 - y0, 0), max(hx0 - x0, 0):max(hx1 - x0, 0)] = 0
    col = np.clip(np.where(a[..., None] > 0.05, (roi - (1 - a[..., None]) * bg) / np.maximum(a[..., None], 0.05), 0), 0, 255)
    return col, a
def paste(dst, col, a, x, y):
    h, w = a.shape
    reg = dst[y:y + h, x:x + w]
    dst[y:y + h, x:x + w] = reg * (1 - a[..., None]) + col * a[..., None]
W1 = 1672
PN = cv2.imread('passenger_names_src.png')
# driver: the mirrored clean van, with the passenger's names copied (reading the right way) into the mirrored areas
D = cv2.imread('driver_mirror_src.png').astype(np.float32)
REG = [(196, 228, 732, 316), (738, 228, 1072, 316), (190, 318, 348, 488), (348, 318, 905, 346), (348, 450, 905, 488),
       (905, 318, 1062, 488), (190, 488, 732, 608), (738, 488, 1072, 612), (1080, 520, 1300, 612)]
HOLES = [(1088, 505, 1152, 532), (1108, 552, 1134, 580)]          # door handle and lock are not names
for r in REG:
    c, a = ink(PN, r, HOLES)
    paste(D, c, a, W1 - r[2], r[1])
cv2.imwrite('driver_names_src.png', np.clip(D, 0, 255).astype(np.uint8))
# rear: the clean rear photo with the names from the names mockup
RC = cv2.imread('rear_noname_src.png').astype(np.float32)
RN = cv2.imread('rear_names_src.png')
for r in [(150, 315, 598, 1001), (613, 780, 1056, 1001)]:
    c, a = ink(RN, r, [(640, 850, 804, 920)])
    paste(RC, c, a, r[0], r[1])
cv2.imwrite('rear_names_built.png', np.clip(RC, 0, 255).astype(np.uint8))
# 2:1 versions, framed exactly like the picker photos
def side2(src, dst):
    cv2.imwrite(dst, cv2.resize(cv2.imread(src)[92:92 + 836], (1280, 640), interpolation=cv2.INTER_AREA))
def fill(strip, width):
    tiles = []; tot = 0; k = 0
    while tot < width:
        t = strip if k % 2 == 0 else strip[:, ::-1]; tiles.append(t); tot += t.shape[1]; k += 1
    return np.hstack(tiles)[:, :width]
def tall(src, dst, L, R, blur):
    im = cv2.imread(src); h, w = im.shape[:2]; s = 640 / h; nw = int(round(w * s))
    sc = cv2.resize(im, (nw, 640), interpolation=cv2.INTER_AREA)
    pl = (1280 - nw) // 2; pr = 1280 - nw - pl
    Ls = sc[:, L[0]:L[1]]; Rs = sc[:, R[0]:R[1]]
    if R[2]: Rs = Rs[:, ::-1]
    ext = np.hstack([fill(Ls[:, ::-1], pl)[:, ::-1], sc, fill(Rs, pr)]).astype(np.float32)
    bg = cv2.GaussianBlur(ext, (0, 0), blur)
    a = np.zeros((640, 1280), np.float32); a[:, pl:pl + nw] = 1; f = 30
    for i in range(f): t = (i + 1) / (f + 1); a[:, pl + i] = t; a[:, pl + nw - 1 - i] = t
    cv2.imwrite(dst, (ext * a[..., None] + bg * (1 - a[..., None])).astype(np.uint8))
side2('passenger_names_src.png', 'pn_2x1.png'); side2('driver_names_src.png', 'dn_2x1.png')
tall('front_names_src.png', 'fn_2x1.png', (0, 62), (582, 640, 0), 8)
tall('rear_names_built.png', 'rn_2x1.png', (0, 24), (0, 24, 1), 13)
import os
for k, f in [('passenger', 'pn_2x1.png'), ('driver', 'dn_2x1.png'), ('front', 'fn_2x1.png'), ('rear', 'rn_2x1.png')]:
    cv2.imwrite(f'nvn-{k}.webp', cv2.imread(f), [cv2.IMWRITE_WEBP_QUALITY, 82]); print(k, os.path.getsize(f'nvn-{k}.webp'))
im = [cv2.resize(cv2.imread(f), (640, 320)) for f in ['pn_2x1.png', 'dn_2x1.png', 'fn_2x1.png', 'rn_2x1.png']]
cv2.imwrite('/tmp/names4.png', np.vstack([np.hstack(im[:2]), np.hstack(im[2:])]))
