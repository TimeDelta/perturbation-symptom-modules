import csv, collections as C
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
E=[r for r in rows if r['gives_a_candidate_edge']=='True']
B=[r for r in E if r['curation_file']=='curation_batch10.txt']; O=[r for r in E if r['curation_file']!='curation_batch10.txt']
print("b10 edges",len(B),"meds",len({r['drug'] for r in B}),sorted({r['drug'] for r in B}))
print("b10 roles",C.Counter(r['role'] for r in B))
print("b10 n_sources",C.Counter(r['n_sources'] for r in B),"n_papers",C.Counter(r['n_literature_papers'] for r in B))
print("b10 sources",C.Counter(r['sources'] for r in B))
print("zero-source edges",[(r['drug'],r['enzyme_gene'],r['curation_file']) for r in E if r['n_sources']=='0'])
print("other edges",len(O),"with_fraction",sum(1 for r in O if r['fraction_or_size'].strip() not in ('','-')))
print("other n_sources",sorted(C.Counter(r['n_sources'] for r in O).items()))
print("all n_papers>0",sum(1 for r in E if r['n_literature_papers'] not in ('0','')))
M=[r for r in E if r['role']=='main']; print("main by kinds",sorted(C.Counter(r['n_sources'] for r in M).items()))
print("b10 main one paper",[(r['drug'],r['enzyme_gene']) for r in B if r['role']=='main' and r['n_literature_papers']=='1'])
