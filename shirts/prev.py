import re, json, glob, os
for f in sorted(glob.glob("project/*.dc.html")):
    s = open(f).read()
    shirt = json.loads(re.search(r"data-props='([^']*)'", s).group(1))["shirt"]["default"]
    n = int(shirt[1:7], 16); rgb = [n >> 16, (n >> 8) & 255, n & 255]
    dark = (rgb[0]*299 + rgb[1]*587 + rgb[2]*114)/1000 < 140
    mix = lambda t, p: '#' + ''.join('%02x' % round(c + (t - c)*p) for c in rgb)
    vals = {"shirt": shirt, "rib": mix(255, .12) if dark else mix(0, .14), "edge": mix(255, .06) if dark else mix(0, .1)}
    body = s.split("</helmet>")[1].split("</x-dc>")[0]
    for k, v in vals.items(): body = body.replace("{{" + k + "}}", v)
    body = body.replace('src="/_blob/eb25cca250e16f9dcbc9a5ccf2058bd8"', 'src="/home/claude/logo-p/pfp-p-mark-white.svg"') \
               .replace('src="/_blob/2b5271df508322884e22fafc7936c1de"', 'src="/home/claude/logo-p/pfp-p-mark.svg"') \
               .replace('src="/_blob/2ecabba7d0b4bd9de2b60aa446675d51"', 'src="/home/claude/logo-p/pfp-logo-white.svg"') \
               .replace('src="/_blob/768711079a7f9c2608824f77315ae663"', 'src="/home/claude/logo-p/pfp-logo.svg"')
    open("prev/" + os.path.basename(f).replace(".dc.html", ".html"), "w").write("<!doctype html><meta charset=utf-8><style>body{margin:0}</style>" + body)
