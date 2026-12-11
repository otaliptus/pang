import hashlib
enc=open("scores_encoded.txt").read().strip(); m="abcdefghij"; vals=[]
for i in range(0,726,2):
    p=enc[i:i+2]; vals.append(None if p=="zz" else -int("".join(str(m.index(c)) for c in p)))
n=len(vals); best=max(v for v in vals if v is not None); bi=vals.index(best)
W,H=1600,1200; L,R,T,Bm=175,55,95,125
x0,x1=L,W-R; yT=T; yLogB=H-Bm-100; yZ0=H-Bm-66; yZ1=H-Bm-10
X=lambda i: x0+(i/(n-1))*(x1-x0)
Y=lambda e: yT+((max(0.0,-e))**0.5/45**0.5)*(yLogB-yT)
jit=lambda i: int(hashlib.md5(str(i).encode()).hexdigest()[:4],16)/65535
S="#ffffff"; INK="#111111"; SEC="#3d3d3d"; GRID="#e4e4e4"; BLUE="#257de0"; RED="#dc3c3d"
F="-apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif"
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{F}">',
   f'<rect width="{W}" height="{H}" fill="{S}"/>']
yth=Y(-0.3)
# AI zone above the line: flat tint, no haze
o.append(f'<rect x="{x0}" y="{yT}" width="{x1-x0}" height="{yth-yT:.1f}" fill="{RED}" opacity="0.13"/>')
ticks={0:"1",-3:"10⁻³",-9:"10⁻⁹",-18:"10⁻¹⁸",-27:"10⁻²⁷",-36:"10⁻³⁶",-45:"10⁻⁴⁵"}
for e,lab in ticks.items():
    y=Y(e)
    if e!=0: o.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1.5"/>')
    o.append(f'<line x1="{x0-8}" x2="{x0}" y1="{y:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<text x="{x0-18}" y="{y+9:.1f}" fill="{INK}" font-size="27" font-weight="700" text-anchor="end">{lab}</text>')
# zero band
o.append(f'<rect x="{x0}" y="{yZ0-12}" width="{x1-x0}" height="{yZ1-yZ0+24}" fill="#eef2f7"/>')
o.append(f'<text x="{x0-18}" y="{(yZ0+yZ1)/2+9:.1f}" fill="{INK}" font-size="27" font-weight="700" text-anchor="end">exactly 0</text>')
# y axis line with break
o.append(f'<line x1="{x0}" x2="{x0}" y1="{yT}" y2="{yLogB+10}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<line x1="{x0}" x2="{x0}" y1="{yZ0-12}" y2="{yZ1+12}" stroke="{INK}" stroke-width="2"/>')
for yy in (yLogB+13,yLogB+21): o.append(f'<line x1="{x0-10}" x2="{x0+10}" y1="{yy+3}" y2="{yy-3}" stroke="{INK}" stroke-width="2"/>')
o.append(f'<text transform="translate({L-128},{(yT+yLogB)/2}) rotate(-90)" fill="{SEC}" font-size="26" font-weight="700" text-anchor="middle">Hidden AI score (log scale, top stretched)</text>')
# threshold
o.append(f'<line x1="{x0}" x2="{x1}" y1="{yth:.1f}" y2="{yth:.1f}" stroke="{RED}" stroke-width="5"/>')
o.append(f'<text x="{x1-6}" y="{yth-24:.1f}" fill="{INK}" font-size="36" font-weight="800" text-anchor="end">⚑ AI flag threshold</text>')
# gap arrow: solid, filled heads
bx,by=X(bi),Y(best)
a0,a1=yth+12,by-20
o.append(f'<line x1="{bx:.1f}" y1="{a0+14:.1f}" x2="{bx:.1f}" y2="{a1-14:.1f}" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M{bx:.1f},{a0:.1f} l-9,18 h18 z" fill="{INK}"/>')
o.append(f'<path d="M{bx:.1f},{a1:.1f} l-9,-18 h18 z" fill="{INK}"/>')
pts=[(X(i),(yZ0+jit(i)*(yZ1-yZ0)) if v is None else Y(v)) for i,v in enumerate(vals)]
o.append("".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.4" fill="{BLUE}" stroke="{S}" stroke-width="1.8"/>' for x,y in pts))
o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="14" fill="none" stroke="{INK}" stroke-width="3"/>')
o.append(f'<text x="{bx+28:.1f}" y="{by+12:.1f}" fill="{INK}" font-size="36" font-weight="800">10⁻⁹</text>')
# x axis
ya=yZ1+12
o.append(f'<line x1="{x0}" x2="{x1}" y1="{ya}" y2="{ya}" stroke="{INK}" stroke-width="2"/>')
for k in (1,100,200,300,n):
    x=X(k-1); o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{ya}" y2="{ya+9}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<text x="{x:.1f}" y="{ya+38}" fill="{INK}" font-size="25" font-weight="700" text-anchor="middle">{k}</text>')
yb=ya+64
for a,b,lab in [(0,77,"mixed texts"),(78,126,"targeted probes"),(127,n-1,"long poems")]:
    xa,xb=X(a)+3,X(b)-3
    o.append(f'<line x1="{xa:.1f}" x2="{xb:.1f}" y1="{yb}" y2="{yb}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<text x="{(xa+xb)/2:.1f}" y="{yb+32}" fill="{INK}" font-size="25" font-weight="700" text-anchor="middle">{lab}</text>')
o.append(f'<text x="{x1}" y="{yb+32}" fill="{SEC}" font-size="24" font-weight="700" text-anchor="end">scan number →</text>')
o.append('</svg>')
svg="\n".join(o)
open("pangram_scans_light_v2.svg","w").write(svg)
open("pangram_scans_light_v2.html","w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:{S}}}svg{{display:block}}</style></head><body>{svg}</body></html>')
