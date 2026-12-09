import json,re
S="/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208"
exec(open(f"{S}/b3/assemble.py").read())
d=json.load(open(f"{S}/sort_batch3.json"))["locations"]
ba=json.load(open(f"{S}/b3/bib_ans.json"))
sh=json.load(open(f"{S}/b3/second_hits.json"))
DS=[(r"(?i)human protein atlas.*per-cluster|rna_single_nuclei_brain_cluster|per-cluster file","docs/data_sources.md row 31: 'CC BY 4.0 (HPA), verified on Fable on 4 December 2026, and CC BY 4.0 on the third-party data inside it, with attribution to Siletti et al. 2023' (hpa_per_cluster_file_licence_2026-12-04.md)"),
    (r"(?i)cluster-type file|rna_single_nuclei_cluster_type","docs/data_sources.md row 30: 'CC BY 4.0 (HPA version 26.0), verified on Fable on 4 December 2026'"),
    (r"(?i)siletti","docs/data_sources.md row 36: CC BY 4.0 (CELLxGENE, verified 28 Nov 2026), with the Allen Institute's CC BY-NC 4.0 recorded on the cluster-400 row; row 37: aggregate file states no licence of its own"),
    (r"(?i)reactome","docs/data_sources.md row 69: 'CC0' (name only, no sentence)"),
    (r"(?i)uniprot","docs/data_sources.md rows 59-62: 'CC BY 4.0' (name only)"),
    (r"(?i)human-gem","docs/data_sources.md row 8 (current): CC BY 4.0, LICENSE.md at tag v2.1.1 'Attribution 4.0 International', read on Fable 8 Dec 2026"),
    (r"(?i)bionumbers","docs/data_sources.md row 101: '**unverified**' (BioNumbers states no licence)"),
    (r"(?i)clinicaltrials","docs/data_sources.md row 43: 'U.S. Government work' per NLM web policies page; the site's own terms page was not read"),
]
for e in d:
    extra=[]
    if e["kind"]=="dataset_or_database":
        for pat,txt in DS:
            if re.search(pat,e["work"]) and txt not in e["second_source_recorded"]:
                extra.append(txt); break
    else:
        key=e["doi"] or e.get("pmid","")
        r=ba.get(key)
        if r:
            rec,ans=r[0],r[1]
            if rec and rec[1] and rec[1][:60] not in e["second_source_recorded"]:
                extra.append(f"references.bib {rec[0]} note: {rec[1][:300]}")
            if ans: extra.append("licence also discussed in "+", ".join(ans[:3]))
        for idv in (e["doi"],e.get("pmid","")):
            if idv and idv in sh:
                extra.append("; ".join(x[:220] for x in sh[idv][:2]))
    if extra:
        e["second_source_recorded"]=" | ".join([x for x in [e["second_source_recorded"]]+extra if x])
json.dump({"locations":d},open(f"{S}/sort_batch3.json","w"),indent=1,ensure_ascii=False)
print(len(d))
