import csv, sys
from collections import defaultdict
path = sys.argv[1]
rows = defaultdict(list)
with open(path) as f:
    r = csv.DictReader(f, delimiter='\t')
    for row in r:
        rows[row['Gene name']].append(row)
for gene in sorted(rows):
    out = [gene, rows[gene][0]['Gene'], str(len(rows[gene]))]
    for col in ('TPM','pTPM','nTPM'):
        vals = [(float(x[col]), x[col], x['Brain region']) for x in rows[gene]]
        m = max(v[0] for v in vals)
        regs = [v[2] for v in vals if v[0]==m]
        txt = [v[1] for v in vals if v[0]==m][0]
        # excluding spinal cord
        vals2 = [v for v in vals if v[2] != 'spinal cord']
        m2 = max(v[0] for v in vals2)
        n_ge1 = sum(1 for v in vals if v[0] >= 1)
        out.append(f"{col}: {txt} ({'; '.join(regs)}) [no spinal cord: {m2}] regions>=1: {n_ge1}")
    print(' | '.join(out))
