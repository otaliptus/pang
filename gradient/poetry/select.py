import csv,re,json,gzip,hashlib,sys,random
csv.field_size_limit(10**9)
rows=list(csv.DictReader(open("pf.csv",encoding="utf-8",newline="")))
print(len(rows),rows[0].keys())
def norm(t):
    t=t.replace("\r","")
    lines=[re.sub(r"^[ \t]+|[ \t]+$","",l) for l in t.split("\n")]
    out=[];blank=True
    for l in lines:
        if l=="":
            if not blank: out.append("")
            blank=True
        else: out.append(l); blank=False
    while out and out[-1]=="": out.pop()
    return "\n".join(out)
def excerpt(t,minw=760):
    out=[];w=0
    for l in t.split("\n"):
        out.append(l); w+=len([x for x in re.split(r"[ \t\n]+",l) if x])
        if w>=minw: break
    return "\n".join(out),w
cands=[]
for i,r in enumerate(rows):
    t=norm(r["Poem"]); wc=len([x for x in re.split(r"[ \t\n]+",t) if x])
    if wc<760: continue
    e,w=excerpt(t)
    if w>830: continue   # a single very long line overshoots
    b=e.encode(); g=len(gzip.compress(b))/len(b)
    cands.append(dict(off=i,poet=r["Poet"].strip(),title=" ".join(r["Title"].split()),total=wc,words=w,gzip=round(g,3),sha=hashlib.sha256(b).hexdigest(),tags=(r.get("Tags") or "")[:60]))
print(len(cands),"poems with >=760 words; gzip<0.25:",sum(c["gzip"]<0.25 for c in cands))
json.dump(cands,open("cands.json","w"),ensure_ascii=False)
import collections
print(collections.Counter(c["poet"] for c in cands).most_common(25))
