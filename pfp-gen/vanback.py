import runpy, sys, re, json
g = runpy.run_path('/home/claude/pfp-gen/gen.py')
sys.path.insert(0, '/home/claude/qr')
from qr import encode, svg_path
page, label, lock, txt = g['page'], g['label'], g['lock'], g['txt']
BLACK, PURPLE = g['BLACK'], g['PURPLE']
URL = 'https://claude.ai/artifact/1SQHMKnaGWZenm4bfcQ82t#add-name'
G, v, m = encode(URL, 'Q'); n = len(G)
qsize = 140; unit = qsize / n
body = ('M70 600L70 120C70 70 100 44 150 42L450 42C500 44 530 70 530 120L530 600Z')
svg = ('<svg width="600" height="660" viewBox="0 0 600 660" role="img" aria-label="Back doors of the van with a QR code and Add a name to the van">'
       '<ellipse cx="300" cy="624" rx="280" ry="14" fill="#000000" fill-opacity="0.12"></ellipse>'
       '<rect x="92" y="566" width="70" height="60" rx="10" fill="#1b1c20"></rect><rect x="438" y="566" width="70" height="60" rx="10" fill="#1b1c20"></rect>'
       f'<path d="{body}" fill="#ffffff" stroke="#c9c4bc" stroke-width="2"></path>'
       '<rect x="86" y="62" width="211" height="526" rx="6" fill="#ffffff" stroke="#d4cfc7" stroke-width="1.5"></rect>'
       '<rect x="303" y="62" width="211" height="526" rx="6" fill="#ffffff" stroke="#d4cfc7" stroke-width="1.5"></rect>'
       '<rect x="104" y="80" width="175" height="128" rx="8" fill="#2b3038"></rect><rect x="321" y="80" width="175" height="128" rx="8" fill="#2b3038"></rect>'
       '<path d="M120 196L176 92L196 92L140 196Z M337 196L393 92L413 92L357 196Z" fill="#ffffff" fill-opacity="0.1"></path>'
       f'<rect x="86" y="552" width="428" height="34" fill="{PURPLE}"></rect>'
       '<path d="M300 62V588" stroke="#bdb7ae" stroke-width="2"></path>'
       '<rect x="306" y="378" width="8" height="34" rx="3" fill="#c9c4bc"></rect>'
       '<rect x="71" y="300" width="13" height="170" rx="4" fill="#b3282d"></rect><rect x="516" y="300" width="13" height="170" rx="4" fill="#b3282d"></rect>'
       '<rect x="58" y="588" width="484" height="30" rx="8" fill="#2a2d33"></rect>'
       '<rect x="262" y="593" width="76" height="21" rx="3" fill="#f4f1e8" stroke="#9b968e"></rect>'
       + lock(135, 228, 330) +
       f'<rect x="104" y="306" width="{qsize + 32}" height="{qsize + 32}" fill="#ffffff"></rect>'
       f'<path d="{svg_path(G, 120, 322, unit)}" fill="{BLACK}"></path>'
       + txt(326, 366, 'ADD A NAME', 26, BLACK, extra=' font-weight="800"') + txt(326, 398, 'TO THE VAN', 26, PURPLE, extra=' font-weight="800"')
       + '<text x="326" y="424" font-family="Inter, system-ui, sans-serif" font-size="11.5" fill="#5b5276">Scan with your phone camera</text>'
       + txt(326, 474, '737-377-0010', 19, BLACK) + '<text x="326" y="494" font-family="Inter, system-ui, sans-serif" font-size="12" fill="#5b5276">solarfoxservices.com</text>' + txt(326, 522, '#PanelsForPurpose', 15, PURPLE)
       + '</svg>')
board = page('Panels for Purpose van, back doors', 900, 800,
    '<div style="width: 900px; height: 800px; box-sizing: border-box; padding: 40px; background: #EDEAE5; display: flex; flex-direction: column; align-items: center; gap: 14px">'
    + svg + label('Back of the van', 'QR code on the left door, "Add a name to the van" on the right. It opens the name form on the website.') + '</div>')
open('/home/claude/pfp-logos/project/VanBack.dc.html', 'w').write(board)
head = re.search(r'<helmet>(.*?)</helmet>', board, re.S).group(1); bd = re.search(r'</helmet>(.*?)</x-dc>', board, re.S).group(1)
open('/home/claude/pfp-gen/check_VanBack.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{head}</head><body>{bd}</body></html>')
# print file: QR alone with a 4-module quiet zone
q = 4; tot = n + 2 * q
open('/home/claude/pfp-export/panels-for-purpose-qr.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {tot} {tot}" shape-rendering="crispEdges"><rect width="{tot}" height="{tot}" fill="#ffffff"/><path d="{svg_path(G, q, q, 1)}" fill="#0e1012"/></svg>')
print('qr version', v, 'mask', m, 'modules', n)
