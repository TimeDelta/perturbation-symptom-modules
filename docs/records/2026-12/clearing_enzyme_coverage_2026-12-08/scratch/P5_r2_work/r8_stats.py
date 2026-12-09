"""Round 8 (Opus 5.5, waiver): counts only from proposed_clears_rows.csv. Prints counts and identifiers, no quotations."""
import csv, collections as C
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
print("cols", list(rows[0].keys()))
E=[r for r in rows if r['gives_a_candidate_edge']=='True']
print("rows",len(rows),"meds",len({r['drug'] for r in rows}),"edges",len(E),"edge_meds",len({r['drug'] for r in E}),"enz",len({r['enzyme_gene'] for r in E}))
print("roles",C.Counter(r['role'] for r in E))
g=C.Counter(r['enzyme_gene'] for r in E); gm=C.Counter(r['enzyme_gene'] for r in E if r['role']=='main')
print("byenz"," ".join(f"{k}:{v}({gm.get(k,0)})" for k,v in g.most_common()))
print("ugt_edges",sum(v for k,v in g.items() if k.startswith('UGT')),"ugt_genes",sorted(k for k in g if k.startswith('UGT')))
ns=C.Counter(r['n_sources'] for r in E); print("n_sources",sorted(ns.items()))
M=[r for r in E if r['role']=='main']
one=[r for r in M if r['n_sources']=='1']; print("main_one_kind",len(one))
nopap=[r for r in one if r.get('n_literature_papers','0') in ('0','')]; print("main_one_kind_no_paper",len(nopap),sorted(f"{r['drug']}|{r['enzyme_gene']}" for r in nopap))
for role in ('contributing','minor'):
    x=[r for r in E if r['role']==role and r['n_sources']=='1' and r.get('n_literature_papers','0') in ('0','')]; print(role,"one_kind_no_paper",len(x))
print("with_fraction",sum(1 for r in E if r['fraction_or_size'].strip() not in ('','-')))
meds=C.defaultdict(set)
for r in rows: meds[r['drug']].add(r['role'])
edge_meds={r['drug'] for r in E}
none=sorted(d for d,s in meds.items() if d not in edge_meds and 'none' in s); print("none",len(none),none)
noedge=sorted(d for d in meds if d not in edge_meds and d not in none); print("noedge_other",len(noedge))
open(R+"../../../../../../../tmp_noedge.txt" if False else "/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P5_r2_work/r8_noedge.txt","w").write("\n".join(noedge)+"\n")
b10=[r for r in E if 'round 6' in (r.get('note') or '')]; print("edges_from_batch10",len(b10),"meds",len({r['drug'] for r in b10}))
