import json,re,collections
S="/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208"
d=json.load(open(f"{S}/sort_batch3.compact.json"))
def cut(s,n):
    return s if len(s)<=n else s[:n-3].rsplit(" ",1)[0]+"..."
g=collections.OrderedDict()
for x in d:
    key=(x["path"],x["kind"],x["doi"] or x["work"][:40])
    g.setdefault(key,[]).append(x)
out=[]
for (path,kind,_),xs in g.items():
    xs.sort(key=lambda y:y["line"])
    lines=[y["line"] for y in xs]
    cls="unverified" if any(y["state_class"]=="unverified" for y in xs) else xs[0]["state_class"]
    first=xs[0]
    st=first["current_state"]
    if len(xs)>1:
        st=f"at lines {','.join(map(str,lines))}: "+cut(st,75)
    else:
        st=cut(st,90)
    r=dict(path=path,line=lines[0],work=first["work"] if first["work"].startswith("COLLECTIVE") else cut(first["work"],60),doi=first["doi"],kind=kind,current_state=st,state_class=cls,
           second_source_recorded=cut(first["second_source_recorded"],(50 if kind!="published_work" else 70)),kind_of_file=first["kind_of_file"])
    if "pmid" in first: r["pmid"]=first["pmid"]
    out.append(r)
json.dump(out,open(f"{S}/sort_batch3.compact2.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(out),len(json.dumps(out,ensure_ascii=False,separators=(",",":"))))
