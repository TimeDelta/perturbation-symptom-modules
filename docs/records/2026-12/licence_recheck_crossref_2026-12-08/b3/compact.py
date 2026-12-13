import json,re,collections
S="/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208"
d=json.load(open(f"{S}/sort_batch3.json"))["locations"]
def cut(s,n):
    s=s.replace('\\"','"')
    return s if len(s)<=n else s[:n-3].rsplit(" ",1)[0]+"..."
COLL={("docs/records/2026-12/item37o_vesicle_lumen_ph_2026-12-06.md",849),
      ("docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md",1848),
      ("docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.check.md",131),
      ("docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.md",956),
      ("docs/records/2026-12/item_level_trial_effects_2026-12-05.progress.md",184),
      ("docs/records/2026-12/golgi_calcium_pair_2026-12-08.progress.md",228),
      ("docs/records/2026-12/golgi_calcium_pair_2026-12-08.recheck.md",58),
      ("docs/records/2026-12/owner_question_sheet_2026-12-08.md",2891)}
groups=collections.OrderedDict(); out=[]
for e in d:
    if e["state_class"] in ("verified_already","not_about_this_work"): continue
    k=(e["path"],e["line"])
    if k in COLL and e["kind"]=="published_work":
        groups.setdefault(k,[]).append(e); continue
    x=dict(path=e["path"],line=e["line"],work=cut(e["work"],70),doi=e["doi"],kind=e["kind"],current_state=cut(e["current_state"],90),state_class=e["state_class"],second_source_recorded=cut(e["second_source_recorded"],(55 if e["kind"]!="published_work" else 75)),kind_of_file=e["kind_of_file"])
    if e.get("pmid") and not e["doi"]: x["pmid"]=e["pmid"]
    out.append(x)
for (path,line),es in groups.items():
    items=[]
    for e in es:
        w=re.sub(r'\s*\(.*?\)\s*$','',e["work"])
        w=re.sub(r',.*$','',w) if len(w)>28 else w
        items.append(f"{w[:28]} doi:{e['doi'] or '-'}"+(f" pmid:{e['pmid']}" if e.get('pmid') else ""))
    cls=collections.Counter(e["state_class"] for e in es).most_common(1)[0][0]
    out.append(dict(path=path,line=line,work=f"COLLECTIVE passage, {len(es)} works: "+"; ".join(items),doi="",kind="published_work",
        current_state="collective passage (one row per work in sort_batch3.json): "+cut(es[0]["current_state"],110),state_class=cls,
        second_source_recorded="per work in sort_batch3.json (Europe PMC licence fields from bib notes where held)",kind_of_file=es[0]["kind_of_file"]))
out.sort(key=lambda x:(x["path"],x["line"]))
json.dump(out,open(f"{S}/sort_batch3.compact.json","w"),ensure_ascii=False,separators=(",",":"))
s=json.dumps(out,ensure_ascii=False,separators=(",",":"))
print(len(out),len(s))
