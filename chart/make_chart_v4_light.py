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
S="#ffffff"; INK="#191919"; SEC="#555555"; GRID="#e7e7e7"; AX="#c2c2c2"; BLUE="#257de0"; RED="#dc3c3d"
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="-apple-system, \'Helvetica Neue\', Helvetica, Arial, sans-serif">',
'<defs>',
'<filter id="glow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="6"/></filter>',
'<filter id="lineglow" x="-5%" y="-2000%" width="110%" height="4100%"><feGaussianBlur stdDeviation="9"/></filter>',
f'<linearGradient id="heat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RED}" stop-opacity="0.22"/><stop offset="0.45" stop-color="{RED}" stop-opacity="0.06"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient>',
f'<radialGradient id="vig" cx="50%" cy="62%" r="75%"><stop offset="0" stop-color="#d6e7ff" stop-opacity="0.7"/><stop offset="1" stop-color="{S}" stop-opacity="0"/></radialGradient>',
'</defs>',
f'<rect width="{W}" height="{H}" fill="{S}"/>',
f'<rect x="{x0}" y="{Y(-14):.1f}" width="{x1-x0}" height="{yZ1-Y(-14)+14:.1f}" fill="url(#vig)"/>']
yth=Y(-0.3)
o.append(f'<rect x="{x0}" y="{yT}" width="{x1-x0}" height="{yth-yT:.1f}" fill="{RED}" opacity="0.18"/>')
o.append(f'<rect x="{x0}" y="{yth:.1f}" width="{x1-x0}" height="{Y(-7)-yth:.1f}" fill="url(#heat)"/>')
ticks={0:"1",-3:"10⁻³",-9:"10⁻⁹",-18:"10⁻¹⁸",-27:"10⁻²⁷",-36:"10⁻³⁶",-45:"10⁻⁴⁵"}
for e,lab in ticks.items():
    y=Y(e)
    if e!=0: o.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
    o.append(f'<text x="{x0-18}" y="{y+8:.1f}" fill="{SEC}" font-size="26" font-weight="700" text-anchor="end">{lab}</text>')
o.append(f'<rect x="{x0}" y="{yZ0-12}" width="{x1-x0}" height="{yZ1-yZ0+24}" fill="#f2f2f2" rx="6"/>')
o.append(f'<text x="{x0-18}" y="{(yZ0+yZ1)/2+8:.1f}" fill="{SEC}" font-size="26" font-weight="700" text-anchor="end">exactly 0</text>')
for yy in (yLogB+16,yLogB+25): o.append(f'<line x1="{x0-9}" x2="{x0+9}" y1="{yy+3}" y2="{yy-3}" stroke="{AX}" stroke-width="2"/>')
o.append(f'<text transform="translate({L-128},{(yT+yLogB)/2}) rotate(-90)" fill="{SEC}" font-size="26" font-weight="700" text-anchor="middle">Hidden AI score (log scale, top stretched)</text>')
# threshold: glow + crisp line + label
o.append(f'<line x1="{x0}" x2="{x1}" y1="{yth:.1f}" y2="{yth:.1f}" stroke="{RED}" stroke-width="10" filter="url(#lineglow)" opacity="0.55"/>')
o.append(f'<line x1="{x0}" x2="{x1}" y1="{yth:.1f}" y2="{yth:.1f}" stroke="{RED}" stroke-width="4"/>')
o.append(f'<text x="{x1}" y="{yth-22:.1f}" fill="{INK}" font-size="34" font-weight="800" text-anchor="end">⚑ AI flag threshold</text>')
# gap marker from threshold to closest dot
bx,by=X(bi),Y(best)
o.append(f'<line x1="{bx:.1f}" y1="{yth+10:.1f}" x2="{bx:.1f}" y2="{by-18:.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="3 7" opacity="0.8"/>')
o.append(f'<path d="M{bx-7:.1f},{yth+20:.1f} L{bx:.1f},{yth+8:.1f} L{bx+7:.1f},{yth+20:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>')
o.append(f'<path d="M{bx-7:.1f},{by-28:.1f} L{bx:.1f},{by-16:.1f} L{bx+7:.1f},{by-28:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>')
pts=[(X(i),(yZ0+jit(i)*(yZ1-yZ0)) if v is None else Y(v)) for i,v in enumerate(vals)]
o.append('<g filter="url(#glow)" opacity="0.45">'+"".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{BLUE}"/>' for x,y in pts)+'</g>')
o.append("".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.2" fill="{BLUE}" stroke="{S}" stroke-width="1.5"/>' for x,y in pts))
o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="12" fill="none" stroke="{INK}" stroke-width="2.5"/>')
o.append(f'<text x="{bx+26:.1f}" y="{by+11:.1f}" fill="{INK}" font-size="34" font-weight="800">10⁻⁹</text>')
# x axis: scan numbers + groups
ya=yZ1+22
for k in (1,100,200,300,n):
    x=X(k-1); o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{ya}" y2="{ya+8}" stroke="{AX}" stroke-width="2"/>')
    o.append(f'<text x="{x:.1f}" y="{ya+34}" fill="{SEC}" font-size="24" font-weight="700" text-anchor="middle">{k}</text>')
o.append(f'<line x1="{x0}" x2="{x1}" y1="{ya}" y2="{ya}" stroke="{AX}" stroke-width="2"/>')
yb=ya+58
for a,b,lab in [(0,77,"mixed texts"),(78,126,"targeted probes"),(127,n-1,"long poems")]:
    xa,xb=X(a)+3,X(b)-3
    o.append(f'<line x1="{xa:.1f}" x2="{xb:.1f}" y1="{yb}" y2="{yb}" stroke="{AX}" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<text x="{(xa+xb)/2:.1f}" y="{yb+30}" fill="{INK}" font-size="24" font-weight="700" text-anchor="middle">{lab}</text>')
o.append(f'<text x="{x1}" y="{yb+30}" fill="{SEC}" font-size="24" font-weight="700" text-anchor="end">scan number →</text>')
o.append('</svg>')
svg="\n".join(o)
open("pangram_scans_dramatic_v3_light.svg","w").write(svg)
open("pangram_scans_dramatic_v3_light.html","w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:{S}}}svg{{display:block}}</style></head><body>{svg}</body></html>')
print(n,best,bi+1)
