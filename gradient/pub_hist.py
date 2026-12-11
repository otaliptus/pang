import json,glob,math,collections,sys
D="/Users/talip/Desktop/pang/research_notes/Pangram 4.1 bounty strategies/public_report_json"
groups=collections.defaultdict(list); docs=[]
for f in glob.glob(D+"/*.json"):
    try: j=json.load(open(f))
    except Exception: continue
    rp=j.get("response_payload") or {}
    if str(rp.get("version"))!="4.1": continue
    ws=rp.get("windows") or []
    fh=rp.get("fraction_human",0); fa=rp.get("fraction_ai",0)+rp.get("fraction_ai_assisted",0)
    kind="humandoc" if fh>=0.999 else ("aidoc" if fa>=0.75 else "mixeddoc")
    docs.append((kind,rp.get("word_count"),f.split("/")[-1][:8]))
    for w in ws:
        al=w.get("ai_likelihood")
        if al is None: continue
        groups[(kind,w.get("label"))].append((al,w.get("word_count"),w.get("class_probabilities"),w.get("humanizer_score"),w.get("calibrated_confidence"),f.split("/")[-1][:8]))
print(collections.Counter(k for k,_,_ in docs))
def L(x): return -99 if x<=0 else math.log10(x)
bins=[-99,-30,-20,-15,-12,-10,-8,-6,-4,-3,-2,-1,-0.3,0.01]
for k,v in sorted(groups.items(),key=lambda kv:str(kv[0])):
    ls=sorted(L(a[0]) for a in v)
    h=[0]*(len(bins)-1)
    for x in ls:
        for i in range(len(bins)-1):
            if bins[i]<=x<bins[i+1]: h[i]+=1;break
    q=lambda p: ls[int(p*(len(ls)-1))]
    print(k,"n",len(ls),"q10 %.1f med %.1f q90 %.1f max %.2f"%(q(.1),q(.5),q(.9),ls[-1]),"hist",h)
print("bins",bins)
ex=groups[("humandoc","Human")][:3]+groups[("aidoc","Human")][:3]+groups[("aidoc","AI")][:2]
for e in ex: print(e)
print("labels:",collections.Counter(k[1] for k in groups))
