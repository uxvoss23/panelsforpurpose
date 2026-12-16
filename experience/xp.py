# Builds the "what you get" showcase for the top of the booking form.
VAN_IMG = "img/van-name-p.webp"   # 869x465 cutout, passenger side

def van(x, y, w, name):
    h = w * 465 / 869
    nx, ny = x + 0.347 * w, y + 0.616 * h
    fs = 30 * w / 561
    return (f'<image href="{VAN_IMG}" x="{x}" y="{y:.1f}" width="{w}" height="{h:.1f}"/>'
            f'<text x="{nx:.1f}" y="{ny:.1f}" transform="rotate(-2 {nx:.1f} {ny:.1f})" font-family="Caveat,\'Bradley Hand\',cursive" '
            f'font-weight="700" font-size="{fs:.1f}" fill="#17142a" fill-opacity=".88" text-anchor="middle">{name}</text>')

ROAD = ('<rect x="0" y="330" width="600" height="70" fill="#26222f"/>'
        '<line x1="0" y1="364" x2="600" y2="364" stroke="#ffd27a" stroke-width="3" stroke-dasharray="22 18" opacity=".8"/>')

def texas():
    return f'''<linearGradient id="P-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1a5e"/><stop offset=".55" stop-color="#c2448d"/><stop offset="1" stop-color="#ffb067"/></linearGradient>
<rect width="600" height="400" fill="url(#P-sky)"/>
<circle cx="430" cy="262" r="62" fill="#ffd27a" opacity=".95"/>
<path d="M0 270Q90 238 180 262T380 255T600 250V340H0Z" fill="#7a3d82" opacity=".9"/>
<path d="M0 300Q120 270 240 296T470 288T600 292V340H0Z" fill="#3c2252"/>
<g stroke="#241330" stroke-width="3.2" stroke-linecap="round" fill="none"><path d="M96 312L110 196M124 312L110 196M101 270H119M104 240H116"/>
<g transform="translate(110 192)"><path d="M0 0L0 -28M0 0L20 -20M0 0L28 0M0 0L20 20M0 0L0 28M0 0L-20 20M0 0L-28 0M0 0L-20 -20"/></g><path d="M110 192L142 186"/></g>
{ROAD}'''

def arizona():
    cact = lambda x, s: (f'<g transform="translate({x} 330) scale({s})" fill="#2c1a24"><rect x="-7" y="-120" width="14" height="120" rx="7"/>'
                         '<path d="M-7 -60H-26a6 6 0 0 1-6-6V-92a6 6 0 0 1 12 0V-72H-7Z"/><path d="M7 -78H26a6 6 0 0 0 6-6V-104a6 6 0 0 0-12 0V-90H7Z"/></g>')
    return f'''<linearGradient id="P-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f2a6b"/><stop offset=".6" stop-color="#ff7a59"/><stop offset="1" stop-color="#ffc46b"/></linearGradient>
<rect width="600" height="400" fill="url(#P-sky)"/>
<circle cx="180" cy="250" r="56" fill="#ffe08a"/>
<path d="M0 250H60L72 228H150L162 250H340L352 214H470L486 250H600V340H0Z" fill="#a8472f"/>
<path d="M0 292H120L130 276H230L240 292H600V340H0Z" fill="#6e2a22"/>
<rect y="300" width="600" height="32" fill="#c96b3b"/>
{cact(500, 1)}{cact(560, .7)}{cact(60, .8)}
{ROAD}'''

def california():
    palm = lambda x, flip: (f'<g transform="translate({x} 330) scale({-1 if flip else 1} 1)"><path d="M0 0Q-6 -70 14 -150" stroke="#3a2a1e" stroke-width="7" fill="none" stroke-linecap="round"/>'
                            '<g fill="#1f4d2e" transform="translate(14 -150)"><path d="M0 0Q-40 -18 -66 8Q-36 -6 0 4Z"/><path d="M0 0Q40 -20 70 6Q38 -6 0 4Z"/>'
                            '<path d="M0 0Q-26 -40 -14 -64Q-10 -32 2 -2Z"/><path d="M0 0Q30 -38 22 -62Q12 -30 -2 -2Z"/><path d="M0 2Q-50 10 -58 42Q-30 14 2 6Z"/><path d="M0 2Q50 8 60 40Q30 14 -2 6Z"/></g></g>')
    return f'''<linearGradient id="P-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5cb8f5"/><stop offset=".65" stop-color="#ffc9dc"/><stop offset="1" stop-color="#ffe2a8"/></linearGradient>
<linearGradient id="P-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a86c2"/><stop offset="1" stop-color="#155a8a"/></linearGradient>
<rect width="600" height="400" fill="url(#P-sky)"/>
<circle cx="430" cy="252" r="42" fill="#fff1b8"/>
<rect y="252" width="600" height="80" fill="url(#P-sea)"/>
<g stroke="#fff6cc" stroke-width="3" opacity=".7" stroke-linecap="round"><path d="M396 266H464M408 280H452M418 294H442"/></g>
<path d="M0 214Q40 200 70 224L120 252L150 300L170 332H0Z" fill="#3b5d3a"/>
{palm(520, False)}{palm(565, True)}
{ROAD}'''

def colorado():
    return f'''<linearGradient id="P-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6fcf"/><stop offset="1" stop-color="#a9dbff"/></linearGradient>
<rect width="600" height="400" fill="url(#P-sky)"/>
<path d="M0 270L90 170L150 230L250 120L350 240L430 160L520 230L600 190V330H0Z" fill="#8193bd"/>
<path d="M250 120L222 150L240 146L256 160L270 144L282 152Z M90 170L72 190L88 188L100 196L110 186Z M430 160L410 182L428 178L440 190L452 180Z" fill="#fff"/>
<path d="M0 300L120 220L210 290L330 200L450 290L540 240L600 270V330H0Z" fill="#4b5f86"/>
<path d="M330 200L310 216L326 214L338 224L348 214Z M120 220L104 232L118 232L128 238L136 232Z" fill="#eef5ff"/>
<g fill="#1f3d2f">{''.join(f'<path d="M{x} 332L{x+12} 296L{x+24} 332Z"/>' for x in range(-6, 600, 22))}</g>
{ROAD}'''

SCENES = {"texas": ("Texas", texas), "arizona": ("Arizona", arizona), "california": ("California", california), "colorado": ("Colorado", colorado)}

def postcard(key, name="Grandpa Joe"):
    title, fn = SCENES[key]
    scene = fn().replace("P-", f"pc-{key}-")
    return f'''<g>
<rect width="600" height="400" rx="10" fill="#fffdf8"/>
<clipPath id="pc-{key}-clip"><rect x="14" y="14" width="572" height="372" rx="4"/></clipPath>
<g clip-path="url(#pc-{key}-clip)">{scene}
{van(150, 190, 300, name)}
<text x="40" y="66" font-family="Caveat,'Bradley Hand',cursive" font-weight="700" font-size="32" fill="#fff">Greetings from</text>
<text x="44" y="128" font-family="'Inter Tight','Helvetica Neue',Arial,sans-serif" font-style="italic" font-weight="800" font-size="62" fill="#2a0f63" opacity=".55">{title.upper()}</text>
<text x="40" y="124" font-family="'Inter Tight','Helvetica Neue',Arial,sans-serif" font-style="italic" font-weight="800" font-size="62" fill="#fff">{title.upper()}</text>
</g>
<g transform="translate(506 28)"><rect width="62" height="74" rx="3" fill="#7012f4" stroke="#fff" stroke-width="3" stroke-dasharray="4 3"/>
<path transform="translate(31 37) scale(.34) translate(-50 -55)" fill="#fff" fill-rule="evenodd" d="M50 3C29 3 23 26 35 43L17 101L32 106L50 66L68 106L83 101L65 43C77 26 71 3 50 3ZM50 15C62 15 64 30 57.5 40L50 52L42.5 40C36 30 38 15 50 15Z"/></g>
<g fill="none" stroke="#2a1840" stroke-opacity=".45" stroke-width="2"><circle cx="500" cy="96" r="26"/><path d="M528 88q12 -6 24 0t24 0M528 98q12 -6 24 0t24 0M528 108q12 -6 24 0t24 0"/></g>
</g>'''

def postcard_fan():
    shadow = '<filter id="pc-ds" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#1a0b3a" flood-opacity=".35"/></filter>'
    cards = [("colorado", -22, 40, -9), ("arizona", 70, 22, -2), ("california", 168, 52, 7)]
    out = []
    for key, x, y, r in cards:
        out.append(f'<g transform="translate({x} {y}) rotate({r} 160 107) scale(.6)" filter="url(#pc-ds)">{postcard(key)}</g>')
    return f'<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs>{shadow}<radialGradient id="pc-bg" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#f4eeff"/><stop offset="1" stop-color="#ddd0fb"/></radialGradient></defs><rect width="600" height="400" fill="url(#pc-bg)"/>{"".join(out)}</svg>'

TEE = "M72 8Q100 32 128 8L170 22L198 62L172 80L160 64V212H40V64L28 80L2 62L30 22Z"
def tee_scene():
    # The black 2027 Tour shirt on a purple glow (cropped from the owner's "More than a service" graphic)
    return '<img src="img/xp-shirt.webp" width="468" height="227" alt="The black Panels for Purpose 2027 Tour T-shirt" loading="lazy">'

def showcase():
    cards = [
        ('<img src="img/xp-services.webp" width="468" height="227" alt="A rotating brush cleaning solar panels" loading="lazy">', "A professional service",
         "Fully insured and experienced, with professional equipment for every job.", ""),
        (tee_scene(), "Free tour T-shirt",
         'For the first <span data-shirt-total>10</span> <span data-shirt-city>Austin</span> bookings<b data-shirt-left></b>', ' data-shirt hidden'),
        ('<img src="img/xp-van.webp" width="468" height="227" alt="The Panels for Purpose van with names on its side, and a new name, Grandpa Joe, going on" loading="lazy">', "A name on the van",
         "Your name, or one you're honoring, on the van.", ""),
        ('<img src="img/xp-postcards.webp" width="468" height="227" alt="Postcards from Colorado, Arizona and California with the van on them" loading="lazy">', "Postcards from the road",
         "A postcard from every stop, with the name you chose on the van.", ""),
    ]
    items = "".join(f'<li class="xp-card"{extra}><div class="xp-pic">{pic}</div><b>{t}</b><span>{d}</span></li>' for pic, t, d, extra in cards)
    return f'''<div class="xp">
  <p class="xp-kicker">More than a cleaning</p>
  <ul class="xp-rail" aria-label="What you get when you book">{items}</ul>
  <div class="xp-dots" aria-hidden="true"></div>
</div>'''

if __name__ == "__main__":
    open("/home/claude/experience/xp.html", "w").write(showcase())
    # standalone previews
    for k in SCENES:
        open(f"/home/claude/experience/pc-{k}.svg", "w").write(f'<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">{postcard(k)}</svg>')
    print("ok")
