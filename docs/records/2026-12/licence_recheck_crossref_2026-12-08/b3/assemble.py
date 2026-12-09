import json,sys,os
S="/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208"
order=["golgi_progress","golgi_recheck","hpa","item21","item37o","itemlevel","mar","nax","norad","oqs","ph"]
allL=[]
for n in order:
    f=f"{S}/b3/{n}.py"
    if not os.path.exists(f): continue
    g={}
    exec(open(f).read(),g)
    allL+=g["L"]
for e in allL:
    e["doi"]=e["doi"].lower(); e.setdefault("pmid","")
json.dump({"locations":allL},open(f"{S}/sort_batch3.json","w"),indent=1,ensure_ascii=False)
print(len(allL))
