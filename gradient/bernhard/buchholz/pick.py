import re,json
L=open("buchholz.txt",encoding="utf-8").read().split("\n")
start=5755; end=len(L)
for i in range(start+50,len(L)):
    if re.match(r"^\s*(CONCLUSION|BIBLIOGRAPHY|WORKS CITED|REFERENCES)\b",L[i]): end=i; break
txt="\n".join(L[start:end]).replace("\x0c","\n\n")
paras=[" ".join(p.split()) for p in re.split(r"\n\s*\n",txt)]
paras=[p for p in paras if p]
def anchors(p):
    return len(re.findall(r"\(\D{0,40}\d+[^)]*\)|\d{2,}|[äöüßÄÖÜ]|“|\"|\bibid\b",p))
info=[(len(p.split()),anchors(p),p) for p in paras]
print("paras",len(info),"words",sum(x[0] for x in info),"chapter lines",start,end)
best=[]
for i in range(len(info)):
    w=a=0
    for j in range(i,len(info)):
        n,an,p=info[j]
        if n<25 or re.match(r"^\d+\s",p): break   # stop at footnotes/headers/short fragments
        w+=n; a+=an
        if w>=760:
            if w<=900: best.append((a/w*100,a,w,i,j))
            break
best.sort()
for r in best[:8]:
    d,a,w,i,j=r; print(f"{d:.2f} anchors/100w | {a} anchors | {w} words | paras {i}-{j} | {info[i][2][:70]!r} ... {info[j][2][-60:]!r}")
json.dump({"paras":[x[2] for x in info],"best":best[:8]},open("pick.json","w"),ensure_ascii=False)
