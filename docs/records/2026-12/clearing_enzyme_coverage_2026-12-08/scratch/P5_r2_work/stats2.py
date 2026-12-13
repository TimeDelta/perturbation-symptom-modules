import csv, collections as C
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
E=[r for r in rows if r['gives_a_candidate_edge']=='True']
print("edges",len(E),"meds",len({r['drug'] for r in E}),"enz",len({r['enzyme_gene'] for r in E}))
print("role",C.Counter(r['role'] for r in E))
print("enz",C.Counter(r['enzyme_gene'] for r in E).most_common())
print("main enz",C.Counter(r['enzyme_gene'] for r in E if r['role']=='main').most_common())
meds={r['drug'] for r in rows}; em={r['drug'] for r in E}
none={r['drug'] for r in rows if r['role']=='none'}
print("none meds",len(none), "none&edge", sorted(none&em))
rest=meds-em-none; print("no edge, not none",len(rest))
print("nonedge roles",C.Counter(r['role'] for r in rows if r['gives_a_candidate_edge']!='True'))
print("srcs kinds", C.Counter(tuple(sorted(s.strip().split(':')[0].split(' ')[0] for s in r['sources'].split(';') if s.strip())) for r in E).most_common(25))
print("main by n_sources",C.Counter(r['n_sources'] for r in E if r['role']=='main'))
m1=[r for r in E if r['role']=='main' and r['n_sources']=='1']
print("main 1 kind & 0 lit",len([r for r in m1 if r['n_literature_papers']=='0']), sorted(r['drug']+'|'+r['enzyme_gene'] for r in m1 if r['n_literature_papers']=='0'))
print("all edges by n_sources",C.Counter(r['n_sources'] for r in E))
print("edges 1 kind 0 lit by role",C.Counter(r['role'] for r in E if r['n_sources']=='1' and r['n_literature_papers']=='0'))
f=[r for r in rows if r['committed_fda_pgx_row']]
print("fda True rows as edges",len([r for r in f if 'True' in r['committed_fda_pgx_row'] and r['gives_a_candidate_edge']=='True']),"of",len([r for r in f if 'True' in r['committed_fda_pgx_row']]))
print("fda True roles",C.Counter(r['role'] for r in f if 'True' in r['committed_fda_pgx_row']))
print("fda False rows edges",[(r['drug'],r['enzyme_gene'],r['gives_a_candidate_edge'],r['role']) for r in f if 'False' in r['committed_fda_pgx_row']])
c=[r for r in rows if r['cpic_level']]
print("cpic rows",len(c),"edges",len([r for r in c if r['gives_a_candidate_edge']=='True']),"genes",C.Counter(r['enzyme_gene'] for r in c))
print("cpic only",[(r['drug'],r['enzyme_gene'],r['cpic_level'],r['role'],r['gives_a_candidate_edge']) for r in c if r['n_sources'] in('0','1') and 'label' not in r['sources'].lower()])
print("frac", len([r for r in E if r['fraction_or_size'].strip()]))
print("sample sources", [r['sources'] for r in E[:6]])
