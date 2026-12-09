"""Read-only: list the drugs of the scratch v5 evidence table whose mechanism targets include a non-single-protein
ChEMBL target, with what the repository's sources (ChEMBL_37 cache, GtoPdb 2026.3.1 interactions) name inside it."""
import sys, json, re, csv, gzip, collections
import pandas as pd
W = sys.argv[1]
r = pd.read_parquet(f'{W}/build/evidence_full_v5/evidence_records.parquet')
summ = json.load(open(f'{W}/build/evidence_full_v5/evidence_summary.json'))
narrow = summ['complex_target_narrowing']['by_drug']
T = json.load(open('data/raw/chembl/targets.json'))
d = r[r.perturbation_type == 'drug']
gt = pd.read_csv('data/raw/gtopdb_2026/interactions.csv', skiprows=1, low_memory=False)
gt = gt[gt['Target Species'] == 'Human']
# GTEx brain medians
gx = pd.read_csv('data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz', sep='\t', skiprows=2)
brain_cols = [c for c in gx.columns if c.startswith('Brain') and 'Cerebell' not in c and 'Spinal' not in c]
gx['brain'] = gx[brain_cols].median(axis=1)
brain = gx.groupby('Description').brain.max().to_dict()
rows = []; fam_rows = collections.defaultdict(list)
for pid, g in d.groupby('perturbation_id'):
    label = g.perturbation_label.iloc[0]
    tids = {}
    for s in g.source:
        m = re.search(r'targets ([^|]*)', s)
        if m:
            for x in m.group(1).split(';'):
                a, _, act = x.partition(':'); 
                if a in ('COMPOUND', 'CURATED'): a = x.rsplit(':', 1)[0]; act = x.rsplit(':', 1)[1]
                tids[a] = act
    nodes = json.loads(g.perturbation_nodes.iloc[0])
    built = sorted({n[0].replace('GENE:', '') for n in nodes})
    fam = {t: a for t, a in tids.items() if t in T and T[t]['target_type'] != 'SINGLE PROTEIN'}
    single_genes = {s for t in tids if t in T and T[t]['target_type'] == 'SINGLE PROTEIN' for s in T[t]['gene_symbols']}
    nrec = narrow.get(pid, {})
    lig = nrec.get('ligand')
    gt_genes = {}
    if lig:
        for _, x in gt[gt['Ligand ID'] == lig].iterrows():
            sym = str(x['Target Gene Symbol'])
            for sy in sym.split('|'):
                gt_genes.setdefault(sy, []).append(f"{x['Type']}/{x['Action']}/{x['Affinity Units']}{x['Affinity Median']}")
    for t, act in fam.items():
        mem = T[t]['gene_symbols']
        nar = nrec.get('narrowed', {}).get(t); kept = nrec.get('kept_whole', {}).get(t)
        gt_named = sorted(set(mem) & set(gt_genes))
        chembl_named = sorted(set(mem) & single_genes)
        ex = {m_: brain.get(m_) for m_ in mem}
        vals = [v for v in ex.values() if v is not None]
        rows.append(dict(perturbation_id=pid, drug=label, family_target=t, family_name=T[t]['pref_name'], chembl_target_type=T[t]['target_type'],
                         action=act, n_members=len(mem), members=';'.join(mem), n_targets_of_drug=len(tids), n_family_targets_of_drug=len(fam),
                         every_row_family=len(fam) == len(tids),
                         chembl_single_protein_row_names_member=';'.join(chembl_named),
                         gtopdb_ligand_id=lig or '', gtopdb_names_members=';'.join(gt_named),
                         gtopdb_member_detail=' | '.join(f"{k}:{','.join(v[:2])}" for k, v in gt_genes.items() if k in mem),
                         build_narrowed_to=';'.join(nar['after']) if nar else '', build_kept_whole_reason=kept or ('' if nar else 'no narrowing record'),
                         built_nodes=';'.join(built)))
pd.DataFrame(rows).to_csv(f'{W}/family_rows_raw.csv', index=False)
df = pd.DataFrame(rows)
print('drug-family rows', len(df), 'drugs', df.perturbation_id.nunique(), 'all rows family', df[df.every_row_family].perturbation_id.nunique(), 'of', d.perturbation_id.nunique())
print(df.groupby(['family_target', 'family_name', 'chembl_target_type', 'n_members']).perturbation_id.nunique().sort_values(ascending=False).to_string())
# family expression table
fx = []
for t in sorted(df.family_target.unique()):
    mem = T[t]['gene_symbols']
    fx.append(dict(family_target=t, family_name=T[t]['pref_name'], type=T[t]['target_type'], gtex_v10_brain_median_tpm=';'.join(f"{m_}={brain.get(m_, float('nan')):.2f}" for m_ in mem)))
pd.DataFrame(fx).to_csv(f'{W}/family_brain_expression_gtex.csv', index=False)
print(brain_cols)
