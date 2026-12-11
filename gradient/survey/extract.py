import re,html,json,os,hashlib,gzip
rows=[l.rstrip("\n").split("\t") for l in open("fetched.tsv")]
probes=[]
for key,ts,url in rows:
    if ts=="NONE" or not os.path.exists(f"raw/{key}.html"): continue
    h=open(f"raw/{key}.html",encoding="utf-8",errors="replace").read()
    h=re.sub(r"(?is)<(script|style|noscript|nav|header|footer|aside|form|figure|table)\b.*?</\1>"," ",h)
    ps=re.findall(r"(?is)<p\b[^>]*>(.*?)</p>",h)
    ps=[" ".join(html.unescape(re.sub(r"(?s)<[^>]+>","",p)).split()) for p in ps]
    ps=[p for p in ps if 18<=len(p.split())<=220 and "\x80" not in p and "â€" not in p and not re.search(r"any opinions, findings|ukessays|cookie|subscribe|newsletter|all rights reserved|privacy policy|sign up|copyright ©",p,re.I)]
    if sum(len(p.split()) for p in ps)<260: print(key,"TOO SHORT",sum(len(p.split()) for p in ps)); continue
    # skip the first paragraph if there is enough text after it
    start=1 if sum(len(p.split()) for p in ps[1:])>=300 else 0
    sel=[];n=0
    for p in ps[start:]:
        sel.append(p); n+=len(p.split())
        if n>=280: break
    t="\n\n".join(sel); b=t.encode()
    probes.append(dict(key=key,ts=ts,url=url,words=n,gzip=round(len(gzip.compress(b))/len(b),3),sha256=hashlib.sha256(b).hexdigest(),text=t))
    print(f"{key:14s} {ts[:8]} {n:4d}w g{len(gzip.compress(b))/len(b):.2f} | {t[:95]!r}")
json.dump(probes,open("probes.json","w"),ensure_ascii=False,indent=0)
print(len(probes),"probes; credits:",sum(-(-p["words"]//100) for p in probes))
