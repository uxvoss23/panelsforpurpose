import cv2, numpy as np
hero = cv2.imread('hero_orig.png').astype(np.float32)
src = cv2.imread('side_names_src.png').astype(np.float32)
H, W = hero.shape[:2]
van = cv2.imread('/home/claude/vanfx/van_full.png', 0) > 127

# 1) Purple off the whole van (wave, stripe on the rocker, logo): repaint as white body, keeping the light.
b, g, r = hero[..., 0], hero[..., 1], hero[..., 2]
purple = van & (b > r + 25) & (b > g + 45)
purple = cv2.dilate(purple.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
purple &= van
# white tint of this scene's body paint, sampled from clean white paint on the side
white = van & (np.abs(b - g) < 22) & (r > 170) & (g > 165)
tint = np.median(hero[white], axis=0); tint = tint / tint.max()
V = np.maximum(np.maximum(b, g), r)
fixed = hero.copy()
fixed[purple] = (np.clip(V[purple] * 1.02, 0, 255)[:, None] * tint[None, :])
fixed = np.where(purple[..., None], cv2.GaussianBlur(fixed, (0, 0), 1.2), fixed)

# 2) The side's light without any graphics: close away dark lettering, then blur
gray = cv2.cvtColor(fixed.astype(np.uint8), cv2.COLOR_BGR2GRAY)
closed = cv2.morphologyEx(fixed.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
shade = cv2.GaussianBlur(closed.astype(np.float32), (0, 0), 6)

def warp_panel(src_quad, dst_quad, region):
    M = cv2.getPerspectiveTransform(np.float32(src_quad), np.float32(dst_quad))
    s = cv2.GaussianBlur(src, (0, 0), 0.9)            # the photo shrinks about 2x: soften first
    w = cv2.warpPerspective(s, M, (W, H), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    inside = np.zeros((H, W), np.uint8); cv2.fillPoly(inside, [np.int32(np.round(dst_quad))], 1); inside = inside > 0
    # white level of the source paint
    sw = np.percentile(src[int(min(q[1] for q in src_quad)):int(max(q[1] for q in src_quad)),
                           int(min(q[0] for q in src_quad)):int(max(q[0] for q in src_quad))].reshape(-1, 3), 80, axis=0)
    norm = np.clip(w / sw[None, None, :], 0, 1.08)
    lit = norm * shade
    sky = (w[..., 0] - w[..., 2] > 50) & (w[..., 1] - w[..., 2] > 20)
    return lit, inside & region & ~sky

# paint only where the hero has body paint (not the black trim, arches, glass)
lum = cv2.cvtColor(fixed.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
paint = van & (lum > 120)
paint = cv2.morphologyEx(paint.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) > 0
paint |= purple
out = fixed.copy()
CARGO_SRC = [(152, 196), (938, 198), (938, 535), (148, 532)]
CARGO_DST = [(187, 151), (598, 121), (598, 386), (167, 375)]
yy = np.arange(H)[:, None] * np.ones((1, W))
dark_low = (lum < 110) & (yy > 330)
lit, m = warp_panel(CARGO_SRC, CARGO_DST, van & ~dark_low)
a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8)[..., None]
out = out * (1 - a) + lit * a
DOOR_SRC = [(941, 448), (1150, 448), (1166, 535), (941, 535)]
DOOR_DST = [(602, 306), (724, 301), (729, 384), (602, 387)]
lit2, m2 = warp_panel(DOOR_SRC, DOOR_DST, paint)
a2 = cv2.GaussianBlur(m2.astype(np.float32), (0, 0), 0.8)[..., None]
out = out * (1 - a2) + lit2 * a2
cv2.imwrite('hero_new.png', np.clip(out, 0, 255).astype(np.uint8))
cv2.imwrite('/tmp/hero_new_crop.png', cv2.resize(np.clip(out, 0, 255).astype(np.uint8)[60:500, 100:1000], None, fx=1.3, fy=1.3))
print('purple px', purple.sum(), 'tint', tint)
cv2.imwrite('/tmp/hero_new_full.png', np.clip(out, 0, 255).astype(np.uint8))
