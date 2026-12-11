import sys,json,time,re,html,urllib.request,urllib.parse,os,hashlib
UA={"User-Agent":"Mozilla/5.0 (research script)"}
def get(u,t=45):
    for a in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t) as r: return r.read()
        except Exception as e:
            err=e; time.sleep(4)
    raise err
def cdx(url,prefix=False,frm="2019",to="2021",limit=40):
    q={"url":url,"output":"json","from":frm,"to":to,"filter":["statuscode:200","mimetype:text/html"],"fl":"timestamp,original","collapse":"urlkey","limit":str(limit)}
    if prefix: q["matchType"]="prefix"
    u="https://web.archive.org/cdx/search/cdx?"+urllib.parse.urlencode(q,doseq=True)
    j=json.loads(get(u)); return j[1:]
T=[l.strip().split("|") for l in open("targets.txt") if l.strip() and not l.startswith("#")]
out=[]
done={l.split("\t")[0] for l in open("fetched.tsv")} if os.path.exists("fetched.tsv") else set()
log=open("fetched.tsv","a")
for key,mode,url in T:
    if key in done: continue
    try:
        rows=cdx(url,prefix=(mode=="p"))
        if mode=="p":
            rows=[r for r in rows if len(r[1].rstrip("/").split("/")[-1])>12 and not re.search(r"\?|/page/|/tag/|/category/|\.(jpg|png|css|js)$",r[1])]
            rows=rows[len(rows)//2:len(rows)//2+1]
        else: rows=rows[-1:]
        if not rows: print(key,"NO CAPTURE"); log.write(f"{key}\tNONE\t\n"); log.flush(); time.sleep(1.5); continue
        ts,orig=rows[0]; time.sleep(1.5)
        b=get(f"https://web.archive.org/web/{ts}id_/{orig}")
        open(f"raw/{key}.html","wb").write(b)
        log.write(f"{key}\t{ts}\t{orig}\n"); log.flush(); print(key,ts,orig,len(b))
    except Exception as e:
        print(key,"ERR",repr(e)[:100])
    time.sleep(1.5)
