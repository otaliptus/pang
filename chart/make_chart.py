import hashlib, html
enc=open("scores_encoded.txt").read().strip()
assert len(enc)==726
m="abcdefghij"; vals=[]
for i in range(0,726,2):
    p=enc[i:i+2]
    vals.append(None if p=="zz" else -int("".join(str(m.index(c)) for c in p)))
n=len(vals); zeros=sum(v is None for v in vals); best=max(v for v in vals if v is not None); bi=vals.index(best)
print(n,"scans; zeros",zeros,"; best",best,"at scan",bi+1)
W,H=1600,900; L,R,T,Bm=170,70,215,150
x0,x1=L,W-R; yT=T; yLogB=H-Bm-95; yZ0=H-Bm-62; yZ1=H-Bm-8
X=lambda i: x0+ (i/(n-1))*(x1-x0)
Y=lambda e: yT+ (-e/45)*(yLogB-yT)
def jit(i): return int(hashlib.md5(str(i).encode()).hexdigest()[:4],16)/65535
S="#191919"; INK="#efefef"; SEC="#9c9c9c"; GRID="#303030"; AX="#474747"; BLUE="#338ced"; RED="#dc3c3d"
o=[]
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="-apple-system, \'Helvetica Neue\', Helvetica, Arial, sans-serif">')
o.append(f'<rect width="{W}" height="{H}" fill="{S}"/>')
o.append(f'<text x="{L-110}" y="78" fill="{INK}" font-size="54" font-weight="700">{n} scans. 0 flags.</text>')
o.append(f'<text x="{L-110}" y="122" fill="{SEC}" font-size="24">Hunting a false positive in Pangram 4.1, an AI-text detector. Every dot is one human-written text.</text>')
o.append(f'<text x="{L-110}" y="154" fill="{SEC}" font-size="24">Height is the detector\'s hidden AI score for the most suspicious passage in that text.</text>')
sup={0:"1",-9:"10⁻⁹",-18:"10⁻¹⁸",-27:"10⁻²⁷",-36:"10⁻³⁶",-45:"10⁻⁴⁵"}
for e,lab in sup.items():
    y=Y(e); o.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
    o.append(f'<text x="{x0-16}" y="{y+7:.1f}" fill="{SEC}" font-size="20" text-anchor="end">{lab}</text>')
# zero band
o.append(f'<rect x="{x0}" y="{yZ0-10}" width="{x1-x0}" height="{yZ1-yZ0+20}" fill="#202020" rx="6"/>')
o.append(f'<text x="{x0-16}" y="{(yZ0+yZ1)/2+7:.1f}" fill="{SEC}" font-size="20" text-anchor="end">exactly 0</text>')
# axis break marks
for yy in (yLogB+14,yLogB+22): o.append(f'<line x1="{x0-8}" x2="{x0+8}" y1="{yy+3}" y2="{yy-3}" stroke="{AX}" stroke-width="2"/>')
o.append(f'<text transform="translate({L-118},{(yT+yLogB)/2}) rotate(-90)" fill="{SEC}" font-size="20" text-anchor="middle">Hidden AI score (log scale)</text>')
# threshold
yth=Y(-0.3)
o.append(f'<line x1="{x0}" x2="{x1}" y1="{yth:.1f}" y2="{yth:.1f}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="10 7"/>')
o.append(f'<text x="{x1}" y="{yth-14:.1f}" fill="{INK}" font-size="22" font-weight="600" text-anchor="end">⚑ Flag line: about 0.5. AI-written text scores close to 1.</text>')
# dots
for i,v in enumerate(vals):
    x=X(i)
    y=(yZ0+jit(i)*(yZ1-yZ0)) if v is None else Y(v)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{BLUE}" stroke="{S}" stroke-width="2"/>')
# closest label
bx,by=X(bi),Y(best)
o.append(f'<line x1="{bx+9:.1f}" y1="{by-7:.1f}" x2="{bx+64:.1f}" y2="{by-34:.1f}" stroke="{SEC}" stroke-width="1.5"/>')
o.append(f'<text x="{bx+72:.1f}" y="{by-32:.1f}" fill="{INK}" font-size="22" font-weight="600">Closest of all {n}: about 10⁻⁹</text>')
o.append(f'<text x="{bx+72:.1f}" y="{by-4:.1f}" fill="{SEC}" font-size="20">still hundreds of millions of times below the line</text>')
# zero note
o.append(f'<text x="{x1-14}" y="{yZ0-22}" fill="{SEC}" font-size="20" text-anchor="end">{zeros} scans scored exactly 0</text>')
# phases
ph=[(0,77,"Day 1: 78 mixed texts"),(78,126,"49 targeted probes"),(127,n-1,f"{n-127} scans of long poems")]
yb=H-Bm+34
for a,b,lab in ph:
    xa,xb=X(a)-4,X(b)+4
    o.append(f'<path d="M{xa:.1f},{yb-10} V{yb} H{xb:.1f} V{yb-10}" fill="none" stroke="{AX}" stroke-width="2"/>')
    o.append(f'<text x="{(xa+xb)/2:.1f}" y="{yb+30}" fill="{INK}" font-size="20" text-anchor="middle">{html.escape(lab)}</text>')
o.append(f'<text x="{(x0+x1)/2}" y="{yb+62}" fill="{SEC}" font-size="18" text-anchor="middle">Scans in the order they were run →</text>')
o.append(f'<text x="{L-110}" y="{H-22}" fill="{SEC}" font-size="16">Score: highest per-window AI likelihood (windows of 40+ words) in each Pangram 4.1 report, 1–2 Dec 2026. Exact zeros are numeric underflow, below about 10⁻⁴⁵.</text>')
o.append('</svg>')
svg="\n".join(o)
open("pangram_scans.svg","w").write(svg)
open("pangram_scans.html","w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:{S}}}svg{{display:block}}</style></head><body>{svg}</body></html>')
