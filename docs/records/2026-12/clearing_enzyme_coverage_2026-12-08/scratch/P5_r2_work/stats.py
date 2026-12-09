import csv, collections as C, sys
R="/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/"
rows=list(csv.DictReader(open(R+"proposed_clears_rows.csv")))
print(list(rows[0].keys()))
print("rows",len(rows),"meds",len({r['drug'] for r in rows}))
for k in rows[0]:
    vals=C.Counter(r[k] for r in rows)
    if len(vals)<=12: print(k,dict(vals))
