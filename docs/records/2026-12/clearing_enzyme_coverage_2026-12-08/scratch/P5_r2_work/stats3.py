import csv, collections as C, re
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
E=[r for r in rows if r['gives_a_candidate_edge']=='True']
print("srcset",C.Counter(r['sources'] for r in rows).most_common(40))
print("cpic alone",[(r['drug'],r['enzyme_gene'],r['cpic_level'],r['role'],r['cpic_used_for_recommendation']) for r in E if r['sources'].strip().startswith('CPIC')])
em={r['drug'] for r in E}
print("NONE",sorted(r['drug'] for r in rows if r['role']=='none'))
ne=[r for r in rows if r['drug'] not in em and r['role']!='none']
print("NOEDGE",len({r['drug'] for r in ne}))
for r in ne: print(" ",r['drug'],'|',r['enzyme_gene'],'|',r['role'],'|',r['sources'][:40],'|',r['fda_label_set_id'][:8],'|',r['ema_brand'],'|',r['curation_note'][:110])
