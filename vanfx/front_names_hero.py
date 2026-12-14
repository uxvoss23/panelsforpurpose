import cv2, numpy as np
hero = cv2.imread('hero_new.png').astype(np.float32)
H, W = hero.shape[:2]
def ink_layer(img, rect, holes=()):
    x0, y0, x1, y1 = rect
    roi = img[y0:y1, x0:x1].astype(np.float32)
    bg = cv2.GaussianBlur(cv2.morphologyEx(roi.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))).astype(np.float32), (0, 0), 4)
    a = np.clip((np.max((bg - roi) / np.maximum(bg, 1), axis=2) - 0.18) / 0.62, 0, 1)
    for hx0, hy0, hx1, hy1 in holes: a[hy0 - y0:hy1 - y0, hx0 - x0:hx1 - x0] = 0
    col = np.clip(np.where(a[..., None] > 0.05, (roi - (1 - a[..., None]) * bg) / np.maximum(a[..., None], 0.05), 0), 0, 255)
    return col, a
shade = cv2.GaussianBlur(cv2.morphologyEx(hero.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))).astype(np.float32), (0, 0), 3)
def place(col, a, dst, out):
    h, w = a.shape
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(dst))
    k = max(w / (dst[1][0] - dst[0][0]), 1)
    s = 0.45 * k ** 0.5
    colw = cv2.warpPerspective(cv2.GaussianBlur(col * a[..., None], (0, 0), s), M, (W, H), flags=cv2.INTER_AREA)
    aw = cv2.warpPerspective(cv2.GaussianBlur(a, (0, 0), s), M, (W, H), flags=cv2.INTER_AREA)
    ink = colw / np.maximum(aw[..., None], 1e-3)
    lit = ink * np.clip(shade / 235.0, 0, 1.1)
    aw = np.clip(aw * 1.15, 0, 1)[..., None]
    return out * (1 - aw) + lit * aw
out = hero.copy()
F = cv2.imread('front_names_src.png')
c, a = ink_layer(F, (345, 112, 915, 302), holes=[(612, 250, 645, 302)])
out = place(c, a, [(703, 137), (798, 156), (798, 171), (703, 160)], out)          # above the windshield
c, a = ink_layer(F, (280, 688, 940, 806))
out = place(c, a, [(796, 272), (972, 302), (972, 316), (806, 294)], out)          # hood
R = cv2.imread('rear_names_src.png')
c, a = ink_layer(R, (165, 575, 600, 745))
out = place(c, a, [(735, 309), (790, 304), (792, 352), (735, 358)], out)          # front fender
cv2.imwrite('hero_front.png', np.clip(out, 0, 255).astype(np.uint8))
z = np.clip(out, 0, 255).astype(np.uint8)[90:400, 600:1030]
cv2.imwrite('/tmp/front_zoom.png', cv2.resize(z, None, fx=2.2, fy=2.2, interpolation=cv2.INTER_CUBIC))
