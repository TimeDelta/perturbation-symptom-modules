import re,sys,collections
lenses=["nosology","genetic","mechanistic","evaluation"]
def parse(path):
    txt=open(path,encoding="utf-8").read()
    lines=txt.split("\n"); ents=[]; i=0
    while i<len(lines):
        l=lines[i]
        m=re.match(r'^(% ?)?@(\w+)\{([^,]+),',l)
        if m:
            commented=bool(m.group(1)); buf=[l]; i+=1
            while i<len(lines):
                buf.append(lines[i])
                if re.match(r'^(% ?)?\}\s*$',lines[i]): break
                i+=1
            body="\n".join(buf)
            if commented: body="\n".join(re.sub(r'^% ?','',b) for b in buf)
            ents.append((m.group(3).strip(),commented,body))
        i+=1
    return ents
def fld(body,name):
    m=re.search(r'^\s*'+name+r'\s*=\s*\{(.*?)\},?\s*$',body,re.M|re.I)
    return m.group(1).strip().lower() if m else None
seen={}; order=[]; dups=[]; keys=collections.Counter()
for ln in lenses:
    for key,com,body in parse(f"lens_{ln}.bib"):
        ident=fld(body,"pmid") or fld(body,"doi") or key
        doi=fld(body,"doi")
        hit=None
        for k in (ident,doi):
            if k and k in seen: hit=k
        if hit:
            e=seen[hit]; e["lenses"].append(ln); dups.append((key,ln,e["key"],e["lens"]))
            if com: e["com"]=True
            continue
        e={"key":key,"com":com,"body":body,"lens":ln,"lenses":[ln]}
        seen[ident]=e
        if doi: seen[doi]=e
        order.append(e)
for e in order: keys[e["key"]]+=1
clash=[k for k,v in keys.items() if v>1]
out=["% Merged proposed entries for docs/references.bib from the research gaps pass of 6 December 2026 (Fable).",
"% Built by merge_bib.py from lens_nosology.bib, lens_genetic.bib, lens_mechanistic.bib and lens_evaluation.bib",
"% (lens_medication.bib is empty: that pass stopped on a model fallback). Duplicates removed by PMID, then DOI;",
"% the first lens's entry is kept and a comment names the other lenses that proposed it. Entries the lenses found",
"% already in docs/references.bib stay commented out. Scratch file; nothing in the repository was edited.",
"% Sources named only by the verification passes have no entry here; they are listed in report.md section 7.",""]
na=nc=0
for e in order:
    if len(e["lenses"])>1: out.append("% also proposed by lens: "+", ".join(e["lenses"][1:]))
    if e["com"]:
        nc+=1; out.append("% already in docs/references.bib; not proposed again, shown for the record")
        out+=["% "+b for b in e["body"].split("\n")]
    else:
        na+=1; out.append("% lens: "+e["lens"]); out.append(e["body"])
    out.append("")
open("report.bib","w",encoding="utf-8").write("\n".join(out))
print("active",na,"commented",nc,"dups removed",len(dups)); 
for d in dups: print(" dup",d)
print("key clashes",clash)
