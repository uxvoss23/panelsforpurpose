"""Name picker views built on the four real van photos (2:1, full bleed).
Spots are in view units (viewBox 640x320). th = how tall the name is drawn."""
PURPLE = '#7012f4'

def spot(i, label, x, y, w, h, th, tilt=-2, tx=None, ty=None):
    cx, cy = x + w / 2, y + h / 2
    tx = cx if tx is None else tx
    ty = cy if ty is None else ty
    return (f'<g class="spot" data-i="{i}" data-label="{label}" tabindex="0" role="button" aria-pressed="false" aria-label="Put the name on the {label}">'
            f'<rect class="spot-hit" x="{x - 4}" y="{y - 4}" width="{w + 8}" height="{h + 8}" fill="transparent"/>'
            f'<rect class="spot-box" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'
            f'<text class="spot-hint" x="{tx}" y="{ty + 3.2:.1f}" font-size="{min(9.5, w / 5.6):.1f}">Add here</text>'
            f'<text class="nm" x="{tx}" y="{ty + th * .06:.1f}" data-w="{w}" data-h="{th / .82:.1f}" transform="rotate({tilt} {tx} {ty})"></text>'
            f'<g class="spot-ok" transform="translate({x + w - 1} {y + 1})"><circle r="8" fill="{PURPLE}"/>'
            '<path d="M-3.6 .2l2.4 2.4 4.4-4.8" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g></g>')

VER = {'rear': '?v=2'}
def photo(name):
    return f'<image class="vimg" data-href="img/nv-{name}.webp{VER.get(name, "")}" x="0" y="0" width="640" height="320" preserveAspectRatio="xMidYMid slice"/>'

# Eight sections per side, traced from the side mockup (view units).
# (label, x, y, w, h, text size, tilt, text x, text y)
PASSENGER = [
    ('bottom, back',      75, 152, 204, 44, 13, -2, None, None),
    ('top strip, back',   78,  54, 200, 30, 11,  2, None, None),
    ('top strip, front', 283,  54, 126, 30, 11, -2, None, None),
    ('back corner',       75,  88,  57, 60, 11,  2, None, None),
    ('next to the logo', 347,  88,  58, 62, 11, -2, None, None),
    ('sliding door',     283, 151, 126, 46, 13,  2, None, None),
    ('front door',       415, 166,  81, 31, 12, -2, None, None),
    ('front fender',     513, 158,  46, 33, 11,  2, None, None),
]
DRIVER = [
    ('bottom, back',     361, 152, 204, 44, 13,  2, None, None),
    ('top strip, back',  362,  54, 200, 30, 11, -2, None, None),
    ('top strip, front', 231,  54, 126, 30, 11,  2, None, None),
    ('back corner',      515,  88,  48, 60, 11, -2, None, None),
    ('next to the logo', 234,  88,  29, 62, 11,  2, None, None),
    ('side panel',       231, 151, 126, 46, 13, -2, None, None),
    ("driver's door",    144, 166,  81, 31, 12,  2, None, None),
    ('front fender',      81, 158,  46, 33, 11, -2, None, None),
]
def side(name, spots):
    return photo(name) + ''.join(spot(i, l, x, y, w, h, th, t, tx, ty) for i, (l, x, y, w, h, th, t, tx, ty) in enumerate(spots))
def passenger():
    return side('passenger', PASSENGER)
def driver():
    return side('driver', DRIVER)

def front():
    return (photo('front')
            + spot(0, 'roof above the windshield', 250, 30, 144, 60, 14, -2)
            + spot(1, 'hood', 236, 174, 168, 30, 13, 2))

def rear():
    return (photo('rear')
            + spot(0, 'left door, middle', 214, 80, 104, 92, 14, -2)
            + spot(1, 'left door, top', 212, 51, 68, 21, 11, -2)
            + spot(2, 'left door, bottom', 212, 182, 106, 56, 14, 2)
            + spot(3, 'right door, top', 369, 51, 62, 21, 11, 2)
            + spot(4, 'right door, middle', 330, 78, 100, 28, 13, -2)
            + spot(5, 'right door, bottom', 330, 182, 102, 56, 14, -2, ty=197))

VIEWS = [('passenger', 'Passenger side', passenger), ('driver', 'Driver side', driver),
         ('front', 'Front', front), ('rear', 'Rear', rear)]
TOGGLE_ORDER = ['rear', 'front', 'driver', 'passenger']
SHORT = {'rear': ('Rear', ''), 'front': ('Front', ''), 'driver': ('Driver', ' side'), 'passenger': ('Passenger', ' side')}

def block():
    views = ''.join(
        f'<div class="vw" data-view="{k}"{"" if k == "passenger" else " hidden"}>'
        f'<svg viewBox="0 0 640 320" role="img" aria-label="{name} of the van">{fn()}</svg></div>'
        for k, name, fn in VIEWS)
    toggles = ''.join(
        f'<button type="button" data-view="{k}" aria-pressed="{"true" if k == "passenger" else "false"}">{SHORT[k][0]}<span class="nf-x">{SHORT[k][1]}</span></button>'
        for k in TOGGLE_ORDER)
    return (f'<div class="nf-van"><div class="nf-views" role="group" aria-label="Choose a view of the van">{toggles}</div>'
            f'<div class="nf-stage"><div class="nf-turn">{views}</div></div>'
            f'<p class="nf-status" id="nf-status" aria-live="polite">Type a name, then tap a dashed spot to claim it.</p></div>')

if __name__ == '__main__':
    open('/home/claude/vanfx/namevan.html', 'w').write(block())
    print(len(block()))
