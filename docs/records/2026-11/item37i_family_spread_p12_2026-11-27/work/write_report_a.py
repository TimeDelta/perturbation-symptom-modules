import json,statistics as st,collections
P=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/family_rows_proxy.json')); G=json.load(open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/work/gtopdb_spread.json'))
HET={'CHEMBL1907589','CHEMBL1907594','CHEMBL2111392','CHEMBL2363065','CHEMBL2095173','CHEMBL2111463'}
o=[]
o.append('''# Within-family affinity spread for amendment item 37i, placeholder [P 12]

Fable research pass, 27 November 2026 (model claude-fable-5-2). Nothing in the repository was edited. Progress log:
report.progress.md beside this file; scripts and intermediate data: work/; saved pages: pages/.

## 0. What the rule asks for

- docs/preregistration.md, sub-item 37i: "A mechanism row on a protein-family target becomes one class-level
  annotation at reduced weight" and "The reduced weight itself comes from a sourced within-family affinity spread, a
  sourcing effort the owner asked to start no earlier than 21 November 2026; it is `[P 12]`."
- docs/item37_rulings_draft_2026-11-13.md, section 22, R4: "A mechanism row on a family target becomes one
  class-level annotation at reduced weight. The weight is to come from a sourced within-family affinity spread".
- `[R 6]` ("whether every drug whose mechanism is known only at family level takes a gate of this form, or only the
  cases already curated until each of the others is sourced") is the owner's and is not addressed here.

So this pass sources one thing: how far a drug's measured affinity differs between the members of a ChEMBL
multi-member target, on a log scale. How a spread becomes a weight is the rule's; no value is recommended.

## 1. The family targets and the drugs on each

**Graph and inputs.** The registered counts ("130 of the 260 drugs, 105 of them with every row of that kind") were
measured on the v5 build's 260 drug entry nodes. **v5 is not on this machine**, and neither is the cache
data/raw/chembl/. The table below is a proxy and is not a v5 measurement: the 262 rows of
configs/centrally_acting_drugs.csv with already_admitted True or verdict "admitted", mapped to ChEMBL ids through
data/raw/gtopdb_2026/ligand_id_mapping.csv and configs/chembl_parent_corrections.csv (253 mapped; not mapped:
deprenyl, atogepant, bromazepam, eptinezumab, methamphetamine, opicapone, pentazocine, remimazolam, tetracaine),
joined to the 7,561 ChEMBL mechanism rows fetched on 24 November 2026 (scratchpad item14_chembl/mechanisms.json) and
to the target types of data/raw/chembl_37/chembl_uniprot_mapping.txt ("# chembl_37 target list, 01/05/2026"). A
"family target" is read as any multi-member ChEMBL target type (PROTEIN FAMILY, PROTEIN COMPLEX GROUP, PROTEIN
COMPLEX, SELECTIVITY GROUP); on that reading the proxy gives **128 drugs with at least one such row and 108 with
only such rows**, against the registered 130 and 105, so the reading matches the screen's closely but not exactly.
**Owed on v5: the per-family drug counts on the 260 drug entry nodes.** Methamphetamine's "Monoamine transporter"
row (CHEMBL2363064), which the rulings draft names, is absent below only because the proxy did not map the drug.

| ChEMBL target | name | type | members | proxy drugs | drugs (proxy) |
|---|---|---|---|---|---|''')
for t,ds in sorted(P['fam'].items(),key=lambda kv:-len(kv[1])):
    i=P['T'][t]; o.append(f"| {t} | {i['name']} | {i['type']}{' (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives)' if t in HET else ''} | {len(i['acc'])} | {len(ds)} | {', '.join(ds)} |")
o.append('''
Six of the 33 are assemblies whose members are subunits of one complex (alpha4/beta2 and alpha3/beta4 nicotinic
receptors, GABA-A alpha1/beta1/gamma2, GABA-B, H+/K+-ATPase, mitochondrial complex I). A drug has one affinity for
such an assembly, not one per member, so a within-family affinity spread is not defined for them; they are listed
and not sourced further.
''')
o.append('''## 2. GtoPdb (second source; read first because ChEMBL was down)

**Source.** data/raw/gtopdb_2026/interactions.csv, first line "# GtoPdb Version: 2026.3.1 - published: 2026-10-12"
(the provider's download, already in the repository's raw data). GtoPdb's REST API answered with the environment's
key (no key in any file) and was used to check the download: ligand 4192 (flumazenil), human pKi at the alpha1,
alpha2, alpha3, alpha5, alpha6 subunits 9.1, 9.1, 9.0, 9.2, 6.8, reference PMID 30275042
(pages/gtopdb_api_ligand_4192_interactions.json), equal to the download after rounding; ligand 516 (clonidine),
pKi "6.7 - 9.2" (alpha2A), "6.3 - 9.5" (alpha2B), "6.0 - 7.8" (alpha2C)
(pages/gtopdb_api_ligand_516_interactions.json), equal to the download's High and Low.

**Method (work/gtop.py).** Human targets only; a row counts for a family when its target UniProt accession is one of
the ChEMBL family's members and the target is a single subunit. Per ligand, member and affinity unit (pKi, pIC50,
pKd, pEC50, pKB never mixed) the value is GtoPdb's "Affinity Median", or the midpoint of High and Low where GtoPdb
gives only a range (flagged "midrange": several papers pooled). Spread = highest minus lowest member value, for
ligands with values on at least two members. "one study" = one PubMed id common to every member's row and no
midrange row. "family-row drug" = the ligand's ChEMBL id has a ChEMBL mechanism row on that family target (any
drug in ChEMBL, not only the project's). For an ion-channel family GtoPdb's subunit rows are for the receptor
containing that subunit (e.g. alpha-x beta gamma2 GABA-A receptors), which is GtoPdb's convention, not a
single-subunit measurement.

| family | members | all ligands: n, median spread (IQR), max | family-row drugs: n, median (min-max) | one study only: n, median (IQR) |
|---|---|---|---|---|''')
def q(x):
    if not x: return 'n=0'
    if len(x)==1: return f'n=1, {x[0]:.2f}'
    qs=st.quantiles(x,n=4,method='inclusive'); return f'n={len(x)}, {st.median(x):.2f} ({qs[0]:.2f}-{qs[2]:.2f}), max {max(x):.2f}'
def q2(x):
    if not x: return 'n=0'
    return f'n={len(x)}, {st.median(x):.2f} ({min(x):.2f}-{max(x):.2f})'
for t,ds in sorted(P['fam'].items(),key=lambda kv:-len(kv[1])):
    if t in HET: continue
    rows=G[t]; i=P['T'][t]
    o.append(f"| {i['name']} ({t}) | {len(i['acc'])} | {q([a['range'] for a in rows])} | {q2([a['range'] for a in rows if a['has_family_row']])} | {q([a['range'] for a in rows if a['one_pmid'] and not a['midrange']])} |")
o.append('''
n counts ligand-by-unit combinations (a ligand with both pKi and pIC50 counts twice). Units are log10; a spread of
1.0 is a tenfold difference between the tightest and loosest member measured.

### 2.1 Per drug: family-row drugs and project (proxy) drugs with values on two or more members

| family | drug | unit | member values | spread | n members | reference common to all members | flags |
|---|---|---|---|---|---|---|---|''')
for t,ds in sorted(P['fam'].items(),key=lambda kv:-len(kv[1])):
    if t in HET: continue
    for a in G[t]:
        if a['has_family_row'] or a['proxy_drug']:
            fl=[x for x,c in (('project drug (proxy)',a['proxy_drug']),('not a ChEMBL family-row drug',not a['has_family_row']),('censored value',a['censored']),('midrange of pooled papers',a['midrange'])) if c]
            o.append(f"| {P['T'][t]['name']} | {a['ligand']} (GtoPdb {a['ligand_id']}, {a['chembl']}) | {a['unit']} | {', '.join(f'{g} {v:.2f}' for g,v in a['values'].items())} | {a['range']:.2f} | {a['n_members']} | {'PMID '+', '.join(a['one_pmid']) if a['one_pmid'] else 'none'} | {'; '.join(fl)} |")
open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/family_spread_p12/report.md','w').write('\n'.join(o)+'\n')
