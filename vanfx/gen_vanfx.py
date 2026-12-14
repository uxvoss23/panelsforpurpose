import json
W,H=1206,648
meta=json.load(open('/home/claude/vanfx/meta.json')); wheels=json.load(open('/home/claude/vanfx/wheels.json'))
pc=lambda v,d: f'{v/d*100:.3f}%'
bx,by,bw,bh=meta['body']
VP=(-2000,300)
ROAD=[(526,90,420,1.3,.2,1.0),(556,120,480,1.7,.22,.92),(590,150,560,2.1,.22,.86),(628,180,640,2.5,.17,.8)]
lines=[]
for i,(yr,d,g,sw,op,dur) in enumerate(ROAD):
    k=(yr-VP[1])/(1206-VP[0]); y=lambda x: VP[1]+k*(x-VP[0])
    lines.append(f'<path d="M1230 {y(1230):.1f}L-30 {y(-30):.1f}" style="stroke-width:{sw};stroke-opacity:{op};stroke-dasharray:{d} {g};--p:-{d+g}px;animation-duration:{dur}s;animation-delay:-{(i*0.37)%dur:.2f}s"/>')
VP2=(-2257,364)
air=[]
for i,y0 in enumerate((188,242,300,352)):
    k=(y0-VP2[1])/(150-VP2[0]); y1=y0-150*k
    d,g=34+i*6,230+i*20
    air.append(f'<path d="M150 {y0}L-10 {y0-160*k:.1f}" style="--p:-{d+g}px;stroke-dasharray:{d} {g};animation-duration:{0.7+i*0.08:.2f}s;animation-delay:-{i*0.23:.2f}s"/>')
wh=[]
for o in wheels:
    b=o['b']
    wh.append(f'<div class="vf-wh" style="left:{pc(o["cx"]-b,W)};top:{pc(o["cy"]-b,H)};width:{pc(2*b,W)};height:{pc(2*b,H)};transform:rotate({o["ang"]}deg) scale({o["sx"]:.4f},1)"><img src="{o["uri"]}" alt=""></div>')
html=f'''<div class="vf" id="vf">
<img class="vf-bg" src="img/hero-van.webp?v=3" width="1206" height="648" fetchpriority="high" alt="The Panels for Purpose van, its side covered in the names of loved ones, driving a mountain road at sunset">
<svg class="vf-road" viewBox="0 0 1206 648" preserveAspectRatio="none" aria-hidden="true"><defs><clipPath id="vf-clip"><path clip-rule="evenodd" d="M0 0H1206V648H0Z{meta["excl"]}"/></clipPath></defs><g clip-path="url(#vf-clip)">{"".join(lines)}</g></svg>
<div class="vf-wheels" aria-hidden="true">{"".join(wh)}</div>
<img class="vf-body" src="img/van-body.webp?v=3" width="{bw}" height="{bh}" alt="" aria-hidden="true" style="left:{pc(bx,W)};top:{pc(by,H)};width:{pc(bw,W)}">
<svg class="vf-air" viewBox="0 0 1206 648" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="vf-fade" x1="0" x2="150" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".2"/></linearGradient></defs>{"".join(air)}</svg>
<div class="vf-sun" aria-hidden="true"></div>
</div>'''
css='''.vf{position:relative;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 13%,#000 85%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 13%,#000 85%,transparent 100%)}
.vf-bg{display:block;width:100%;height:auto}
.vf-road,.vf-air,.vf-wheels{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.vf-road path{fill:none;stroke:#fff1e0;stroke-linecap:round;animation:vf-dash 1s linear infinite}
.vf-air path{fill:none;stroke:url(#vf-fade);stroke-width:2.4;stroke-linecap:round;opacity:.7;animation:vf-dash 1s linear infinite}
@keyframes vf-dash{to{stroke-dashoffset:var(--p)}}
.vf-wh{position:absolute}
.vf-wh img{display:block;width:100%;height:100%;animation:vf-spin .9s linear infinite}
@keyframes vf-spin{to{transform:rotate(360deg)}}
.vf-body{position:absolute;height:auto;animation:vf-bob 1.5s ease-in-out infinite;will-change:transform}
@keyframes vf-bob{0%,100%{transform:translateY(0)}18%{transform:translateY(-.55%)}34%{transform:translateY(-.12%)}52%{transform:translateY(-.45%)}70%{transform:translateY(.04%)}86%{transform:translateY(-.3%)}}
.vf-sun{position:absolute;left:88.56%;top:17.3%;width:30%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,222,160,.55) 0,rgba(255,190,120,.18) 35%,transparent 62%);mix-blend-mode:screen;pointer-events:none;animation:vf-sun 3.6s ease-in-out infinite alternate}
@keyframes vf-sun{from{opacity:.2;transform:translate(-50%,-50%) scale(.92)}to{opacity:.6;transform:translate(-50%,-50%) scale(1.06)}}
.vf.still *{animation-play-state:paused!important}
@media (prefers-reduced-motion:reduce){.vf *{animation:none!important}.vf-road,.vf-air,.vf-sun{display:none}}'''
open('/home/claude/vanfx/vanfx.html','w').write(html); open('/home/claude/vanfx/vanfx.css','w').write(css)
open('/home/claude/panels-for-purpose/vf_test.html','w').write(f'<!doctype html><meta name=viewport content="width=device-width,initial-scale=1"><style>body{{margin:0;background:#0e1012}}.wrap{{max-width:1000px;margin:0 auto}}{css}</style><div class="wrap">{html}</div>')
print(len(html))
