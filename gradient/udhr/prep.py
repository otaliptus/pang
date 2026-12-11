import os,re,json,gzip,hashlib
import xml.etree.ElementTree as ET
rows=[]
for f in sorted(os.listdir("raw")):
    code=f[:-4]
    try: root=ET.parse("raw/"+f).getroot()
    except Exception as e: print(code,"XMLERR",e); continue
    txt="".join(root.itertext())
    toks=[t for t in re.split(r"[ \t\n\r]+",txt) if t]
    full=" ".join(toks); fb=full.encode()
    probe=" ".join(toks[:300]); pb=probe.encode()
    first800=" ".join(toks[:800]).encode()
    rows.append(dict(code=code,name=root.attrib.get("n",""),words=len(toks),gz800=round(len(gzip.compress(first800))/max(1,len(first800)),3),probe_sha=hashlib.sha256(pb).hexdigest(),probe=probe))
json.dump(rows,open("udhr_probes.json","w"),ensure_ascii=False,indent=0)
for r in rows: print(f'{r["code"]:11s} {r["name"][:28]:28s} {r["words"]:5d}w gz800 {r["gz800"]:.3f} | {r["probe"][:60]}')
