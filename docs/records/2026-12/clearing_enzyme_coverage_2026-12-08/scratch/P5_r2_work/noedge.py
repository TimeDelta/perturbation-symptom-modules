import csv, re, collections, sys
D="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(D+"proposed_clears_rows.csv")))
by=collections.defaultdict(list)
for r in rows: by[r["drug"]].append(r)
src=open(D+"epmc_unsourced_sweep.py").read()
meds=re.search(r'MEDS = """(.*?)"""',src,re.S).group(1).split()
noedge=[d for d,rs in by.items() if not any(r["gives_a_candidate_edge"]=="True" for r in rs) and not any(r["role"]=="none" for r in rs)]
print("noedge",len(noedge),"sweep",len(meds))
print("noedge not in sweep:",sorted(set(noedge)-set(meds)))
print("sweep with edge already:",sorted(d for d in meds if d not in noedge))
for d in sorted(noedge):
    rs=by[d]
    print(d,"|",";".join(f'{r["enzyme_gene"] or "-"}/{r["enzyme_as_named"][:40]}/{r["role"]}/n{r["n_sources"]}/lab{"Y" if r["fda_label_set_id"] else "N"}/ema{"Y" if r["ema_brand"] else "N"}' for r in rs))
