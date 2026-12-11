import re,json
P=json.load(open("pick.json"))["paras"]
out=[]; page=170; skip=False; pagebreak=False
for p in P[2:]:
    if re.fullmatch(r"\d{1,3}",p):
        n=int(p)
        if n==page: page+=1; skip=False; pagebreak=True
        else: skip=True          # footnote number: skip notes until the page number
        continue
    if skip: continue
    if pagebreak and out and not re.search(r"[.!?][”\"’)]?\d*$",out[-1]): out[-1]+=" "+p
    else: out.append(p)
    pagebreak=False
print("running paragraphs",len(out),"words",sum(len(p.split()) for p in out),"last page",page-1)
def anchors(p): return len(re.findall(r"\([^)]*\d+[^)]*\)|[äöüßÄÖÜ]|“|[a-z”.,]\d{1,3}(?=\s|$)",p))
best=[]
for i in range(len(out)):
    w=a=0
    for j in range(i,len(out)):
        w+=len(out[j].split()); a+=anchors(out[j])
        if w>=760:
            if w<=960: best.append((round(a/w*100,2),a,w,i,j))
            break
best.sort()
for d,a,w,i,j in best[:10]: print(d,a,w,i,j,"|",repr(out[i][:60]),"...",repr(out[j][-50:]))
json.dump({"out":out,"best":best[:10]},open("pick2.json","w"),ensure_ascii=False)
