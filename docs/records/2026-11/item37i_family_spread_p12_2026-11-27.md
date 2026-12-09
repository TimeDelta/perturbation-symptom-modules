# Within-family affinity spread for amendment item 37i, placeholder [P 12]

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `fable_passes_2026-11-27/family_spread_p12/report.md`. The
> sourcing pass for `[P 12]` of amendment item 37i (the within-family affinity spread), still unfilled in
> `docs/preregistration.md` on `main` (8b0bd2ed).
>
> **Stopped, not finished.** Model: Fable 5.2 (`claude-fable-5-2`). The pass stopped at its log's step 15, when the
> session reported a fallback to Opus 4.8 ("research is stopped and reported, not finished on the fallback"); the
> session's note of about 08:55 UTC that day says the stop was preceded by a safety-classifier message. Sections 0 to
> 2.1 below were written on Fable; sections 3 (the ChEMBL tables) and 4 (coverage and limits) and the cross-source
> synthesis were never written. The session's transcript (read 9 December 2026) places the stop exactly: the ChEMBL
> harvest and analysis of log steps 12 and 13 (`work/chembl_spread.json`, `work/chembl_analyse_output.txt`) and the
> connector call of step 14 ran on Fable (08:08:30 to 08:08:47 UTC); the classifier stopped the next response at
> 08:08:54, and the step 14 and step 15 entries of the log were written on Opus 4.8 (08:09:05 and 08:09:34), so they
> are pointers only. This settles the point the check leaves open ("whether steps 12-14 ran on Fable is not
> established"). A restarted Fable pass (log entries S1 to S6, Fable only by its transcript) rechecked the ChEMBL work
> and wrote its own tables under `work/s/`; the session interrupted it at 08:49 UTC after S6, before it wrote anything
> into this report, and its note at the end of the log (about 08:55 UTC) parks the pass because the first pass was
> stopped by the classifier, which the session does not restart.
>
> Independent check: `item37i_family_spread_p12_2026-11-27.check.md` (Fable 5.2, finished), a check of this stopped
> report: 12 quotations and file statements confirmed, the family list and counts confirmed, 3 corrections
> (paracetamol and tranylcypromine flags, one MAO family-row cell) and 5 qualifications, none applied to the text
> below. No check of the restarted pass's tables exists.
>
> The counts here are of a proxy, not of the v5 build, which was not on the machine (section 1 says so). Not copied:
> the saved pages (`pages/`, `check_pages/`), listed in `item37i_family_spread_p12_2026-11-27_pages_manifest.tsv`; the
> ChEMBL activity downloads `work/chembl_act_*.json` (a script fetches them again; the restarted pass found every
> record identical to one in a saved page); `work/probe.html`; a byte-identical rerun output. The rest of `work/` and
> the check's `check_work/` are in the folder `item37i_family_spread_p12_2026-11-27/`. Paths relative to the scratch
> folder name the session's working copy; the log is filed as `item37i_family_spread_p12_2026-11-27.progress.md`, the
> check and its log as `item37i_family_spread_p12_2026-11-27.check.md` and
> `item37i_family_spread_p12_2026-11-27.check.progress.md`.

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
|---|---|---|---|---|---|
| CHEMBL2093872 | GABA-A receptor; anion channel | PROTEIN COMPLEX GROUP | 16 | 26 | acamprosate, alprazolam, cenobamate, chlordiazepoxide, clobazam, clonazepam, diazepam, estazolam, etomidate, flumazenil, flunitrazepam, flurazepam, ganaxolone, lorazepam, meprobamate, methohexital, midazolam, oxazepam, pentobarbital, primidone, propofol, quazepam, secobarbital, temazepam, thiopental, triazolam |
| CHEMBL2331043 | Sodium channel alpha subunit | PROTEIN FAMILY | 10 | 23 | articaine, carbamazepine, cenobamate, chloroprocaine, cocaine, dyclonine, eslicarbazepine, ethotoin, fosphenytoin, lacosamide, lamotrigine, lidocaine, mephenytoin, mepivacaine, oxcarbazepine, phenytoin, prilocaine, primidone, procaine, riluzole, ropivacaine, rufinamide, zonisamide |
| CHEMBL2331075 | D2-like dopamine receptor | PROTEIN FAMILY | 3 | 13 | apomorphine, bromocriptine, chlorpromazine, droperidol, haloperidol, loxapine, olanzapine, pramipexole, promazine, ropinirole, rotigotine, thioridazine, trifluoperazine |
| CHEMBL2094253 | Cyclooxygenase | PROTEIN FAMILY | 2 | 10 | acetaminophen, aspirin, diclofenac, diflunisal, flurbiprofen, ibuprofen, indomethacin, ketoprofen, naproxen, sulfasalazine |
| CHEMBL2095229 | Voltage-gated L-type calcium channel | PROTEIN FAMILY | 4 | 8 | diltiazem, felodipine, isradipine, nicardipine, nifedipine, nimodipine, nisoldipine, verapamil |
| CHEMBL2094124 | Glutamate [NMDA] receptor | PROTEIN COMPLEX GROUP | 7 | 6 | acamprosate, amantadine, esketamine, felbamate, ketamine, memantine |
| CHEMBL2095181 | Opioid receptors; mu/kappa/delta | PROTEIN FAMILY | 3 | 5 | codeine, hydrocodone, nalbuphine, naltrexone, oxymorphone |
| CHEMBL2095158 | Adrenergic receptor alpha-2 | PROTEIN FAMILY | 3 | 4 | clonidine, dexmedetomidine, lofexidine, mirtazapine |
| CHEMBL2094268 | Melatonin receptor | PROTEIN FAMILY | 2 | 4 | agomelatine, melatonin, ramelteon, tasimelteon |
| CHEMBL2096905 | Dopamine receptor | PROTEIN FAMILY | 5 | 3 | amoxapine, pergolide, pimozide |
| CHEMBL2362995 | Voltage-gated T-type calcium channel | PROTEIN FAMILY | 3 | 3 | ethosuximide, methsuximide, trimethadione |
| CHEMBL2095205 | Monoamine oxidase | PROTEIN FAMILY | 2 | 3 | isocarboxazid, phenelzine, tranylcypromine |
| CHEMBL1907589 | Neuronal acetylcholine receptor; alpha4/beta2 | PROTEIN COMPLEX (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives) | 2 | 3 | mecamylamine, nicotine, varenicline |
| CHEMBL2111329 | Adenosine receptor | PROTEIN FAMILY | 4 | 2 | caffeine, theophylline |
| CHEMBL2363032 | Voltage-gated calcium channel | PROTEIN COMPLEX GROUP | 26 | 2 | gabapentin, pregabalin |
| CHEMBL2111392 | GABA A receptor alpha-1/beta-1/gamma-2 | PROTEIN COMPLEX (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives) | 3 | 2 | zaleplon, zolpidem |
| CHEMBL3307226 | Orexin receptor | PROTEIN FAMILY | 2 | 2 | daridorexant, suvorexant |
| CHEMBL2094255 | DNA topoisomerase II | PROTEIN FAMILY | 2 | 1 | etoposide |
| CHEMBL1907594 | Neuronal acetylcholine receptor; alpha3/beta4 | PROTEIN COMPLEX (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives) | 2 | 1 | mecamylamine |
| CHEMBL2363065 | Mitochondrial complex I (NADH dehydrogenase) | PROTEIN COMPLEX (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives) | 50 | 1 | metformin |
| CHEMBL2095173 | Potassium-transporting ATPase | PROTEIN COMPLEX (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives) | 2 | 1 | omeprazole |
| CHEMBL2094251 | Adrenergic receptor alpha-1 | PROTEIN FAMILY | 3 | 1 | prazosin |
| CHEMBL2093863 | Phosphodiesterase 4 | PROTEIN FAMILY | 4 | 1 | theophylline |
| CHEMBL2094125 | Phosphodiesterase 3 | PROTEIN FAMILY | 2 | 1 | theophylline |
| CHEMBL2095203 | Adrenergic receptor alpha | PROTEIN FAMILY | 6 | 1 | ergotamine |
| CHEMBL2362996 | Voltage-gated potassium channel | PROTEIN FAMILY | 40 | 1 | amifampridine |
| CHEMBL2096904 | Serotonin (5-HT) receptor | PROTEIN FAMILY | 17 | 1 | amisulpride |
| CHEMBL2095169 | Dopamine receptors; D2 & D3 | SELECTIVITY GROUP | 2 | 1 | amisulpride |
| CHEMBL2111463 | GABA-B receptor | PROTEIN COMPLEX (obligate heteromer or holoenzyme: members are subunits of one assembly, not alternatives) | 2 | 1 | hydroxybutyrate |
| CHEMBL2096670 | Glutamate receptor ionotropic AMPA | PROTEIN COMPLEX GROUP | 4 | 1 | perampanel |
| CHEMBL2363063 | KCNQ (Kv7) potassium channel | PROTEIN FAMILY | 5 | 1 | retigabine |
| CHEMBL2095233 | Cholinesterases; ACHE & BCHE | SELECTIVITY GROUP | 2 | 1 | rivastigmine |
| CHEMBL2109244 | GABA-A receptor; agonist GABA site | PROTEIN COMPLEX GROUP | 9 | 1 | zopiclone |

Six of the 33 are assemblies whose members are subunits of one complex (alpha4/beta2 and alpha3/beta4 nicotinic
receptors, GABA-A alpha1/beta1/gamma2, GABA-B, H+/K+-ATPase, mitochondrial complex I). A drug has one affinity for
such an assembly, not one per member, so a within-family affinity spread is not defined for them; they are listed
and not sourced further.

## 2. GtoPdb (second source; read first because ChEMBL was down)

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
|---|---|---|---|---|
| GABA-A receptor; anion channel (CHEMBL2093872) | 16 | n=12, 0.60 (0.36-1.09), max 2.53 | n=8, 0.45 (0.02-2.39) | n=9, 0.48 (0.20-0.60), max 2.39 |
| Sodium channel alpha subunit (CHEMBL2331043) | 10 | n=19, 0.84 (0.24-1.85), max 3.92 | n=0 | n=12, 0.66 (0.18-1.84), max 3.92 |
| D2-like dopamine receptor (CHEMBL2331075) | 3 | n=53, 0.97 (0.40-1.75), max 2.96 | n=10, 1.05 (0.28-2.96) | n=19, 0.60 (0.24-0.99), max 2.42 |
| Cyclooxygenase (CHEMBL2094253) | 2 | n=28, 1.34 (0.60-2.26), max 4.45 | n=16, 0.78 (0.10-2.37) | n=20, 1.11 (0.60-1.90), max 4.45 |
| Voltage-gated L-type calcium channel (CHEMBL2095229) | 4 | n=7, 0.00 (0.00-1.42), max 2.40 | n=4, 0.85 (0.00-2.40) | n=0 |
| Glutamate [NMDA] receptor (CHEMBL2094124) | 7 | n=1, 0.03 | n=0 | n=1, 0.03 |
| Opioid receptors; mu/kappa/delta (CHEMBL2095181) | 3 | n=70, 1.69 (1.06-2.25), max 3.92 | n=5, 1.70 (1.41-2.56) | n=54, 1.69 (0.99-2.26), max 3.91 |
| Adrenergic receptor alpha-2 (CHEMBL2095158) | 3 | n=65, 0.90 (0.50-1.20), max 2.35 | n=15, 0.95 (0.20-1.70) | n=31, 0.80 (0.40-1.23), max 2.20 |
| Melatonin receptor (CHEMBL2094268) | 2 | n=33, 0.80 (0.45-1.70), max 2.41 | n=5, 0.35 (0.00-0.90) | n=15, 0.80 (0.60-1.52), max 2.10 |
| Dopamine receptor (CHEMBL2096905) | 5 | n=71, 0.90 (0.35-1.77), max 4.62 | n=2, 1.10 (0.10-2.10) | n=29, 0.50 (0.25-1.02), max 2.42 |
| Voltage-gated T-type calcium channel (CHEMBL2362995) | 3 | n=10, 0.72 (0.55-0.83), max 1.10 | n=2, 0.79 (0.75-0.83) | n=8, 0.76 (0.49-0.87), max 1.10 |
| Monoamine oxidase (CHEMBL2095205) | 2 | n=7, 1.04 (0.28-2.00), max 2.66 | n=1, 0.49 (0.49-0.49) | n=6, 0.77 (0.18-2.01), max 2.66 |
| Adenosine receptor (CHEMBL2111329) | 4 | n=82, 2.28 (1.50-3.05), max 4.54 | n=3, 1.13 (0.44-2.18) | n=42, 2.20 (1.20-2.94), max 4.54 |
| Voltage-gated calcium channel (CHEMBL2363032) | 26 | n=19, 0.70 (0.23-1.10), max 2.40 | n=0 | n=9, 0.82 (0.50-1.00), max 1.10 |
| Orexin receptor (CHEMBL3307226) | 2 | n=48, 1.22 (0.60-2.12), max 3.83 | n=7, 0.60 (0.05-1.10) | n=26, 1.89 (1.00-2.71), max 3.83 |
| DNA topoisomerase II (CHEMBL2094255) | 2 | n=0 | n=0 | n=0 |
| Adrenergic receptor alpha-1 (CHEMBL2094251) | 3 | n=51, 1.30 (0.90-1.83), max 3.60 | n=10, 0.80 (0.00-1.85) | n=15, 1.10 (0.65-1.40), max 1.80 |
| Phosphodiesterase 4 (CHEMBL2093863) | 4 | n=11, 0.92 (0.54-1.32), max 2.50 | n=3, 0.92 (0.65-2.50) | n=9, 1.10 (0.65-1.39), max 2.50 |
| Phosphodiesterase 3 (CHEMBL2094125) | 2 | n=5, 0.28 (0.20-0.29), max 0.36 | n=0 | n=3, 0.20 (0.12-0.24), max 0.28 |
| Adrenergic receptor alpha (CHEMBL2095203) | 6 | n=110, 1.15 (0.65-1.70), max 3.75 | n=10, 1.21 (0.60-3.50) | n=45, 1.00 (0.50-1.30), max 2.20 |
| Voltage-gated potassium channel (CHEMBL2362996) | 40 | n=28, 1.00 (0.48-1.76), max 2.80 | n=1, 0.80 (0.80-0.80) | n=7, 0.50 (0.22-0.81), max 0.90 |
| Serotonin (5-HT) receptor (CHEMBL2096904) | 17 | n=172, 1.80 (0.85-2.65), max 4.80 | n=0 | n=72, 1.50 (0.70-2.42), max 4.10 |
| Dopamine receptors; D2 & D3 (CHEMBL2095169) | 2 | n=49, 0.40 (0.16-0.97), max 2.42 | n=0 | n=19, 0.40 (0.20-0.99), max 2.42 |
| Glutamate receptor ionotropic AMPA (CHEMBL2096670) | 4 | n=3, 0.98 (0.96-1.27), max 1.57 | n=0 | n=3, 0.98 (0.96-1.27), max 1.57 |
| KCNQ (Kv7) potassium channel (CHEMBL2363063) | 5 | n=11, 0.80 (0.42-1.49), max 2.40 | n=1, 1.20 (1.20-1.20) | n=4, 0.22 (0.00-0.53), max 0.80 |
| Cholinesterases; ACHE & BCHE (CHEMBL2095233) | 2 | n=4, 0.34 (0.22-0.79), max 2.00 | n=2, 1.15 (0.30-2.00) | n=3, 0.39 (0.34-1.20), max 2.00 |
| GABA-A receptor; agonist GABA site (CHEMBL2109244) | 9 | n=12, 0.60 (0.36-1.09), max 2.53 | n=0 | n=9, 0.48 (0.20-0.60), max 2.39 |

n counts ligand-by-unit combinations (a ligand with both pKi and pIC50 counts twice). Units are log10; a spread of
1.0 is a tenfold difference between the tightest and loosest member measured.

### 2.1 Per drug: family-row drugs and project (proxy) drugs with values on two or more members

| family | drug | unit | member values | spread | n members | reference common to all members | flags |
|---|---|---|---|---|---|---|---|
| GABA-A receptor; anion channel | flumazenil (GtoPdb 4192, CHEMBL407) | pKi | GABRA1 9.10, GABRA2 9.05, GABRA3 8.98, GABRA5 9.22, GABRA6 6.83 | 2.39 | 5 | PMID 30275042 | project drug (proxy) |
| GABA-A receptor; anion channel | alprazolam (GtoPdb 7111, CHEMBL661) | pEC50 | GABRA1 7.43, GABRA2 7.92, GABRA3 7.16, GABRA5 8.00 | 0.84 | 4 | PMID 12408715 | project drug (proxy) |
| GABA-A receptor; anion channel | clonazepam (GtoPdb 6963, CHEMBL452) | pKi | GABRA1 8.90, GABRA2 8.77, GABRA3 8.70 | 0.20 | 3 | PMID 2551039 | project drug (proxy) |
| GABA-A receptor; anion channel | diazepam (GtoPdb 3364, CHEMBL12) | pKi | GABRA1 7.79, GABRA2 7.77, GABRA3 7.77 | 0.02 | 3 | PMID 2551039 | project drug (proxy) |
| GABA-A receptor; anion channel | flunitrazepam (GtoPdb 4193, CHEMBL13280) | pKi | GABRA1 8.28, GABRA2 8.28, GABRA3 7.80, GABRA5 8.26 | 0.48 | 4 | PMID 8632757 | project drug (proxy) |
| GABA-A receptor; anion channel | triazolam (GtoPdb 7313, CHEMBL646) | pKi | GABRA1 9.10, GABRA2 9.23, GABRA3 8.84, GABRA5 8.81 | 0.42 | 4 | PMID 10633039 | project drug (proxy) |
| GABA-A receptor; anion channel | triazolam (GtoPdb 7313, CHEMBL646) | pKd | GABRA1 9.00, GABRA5 8.40 | 0.60 | 2 | PMID 18537233 | project drug (proxy) |
| GABA-A receptor; anion channel | cenobamate (GtoPdb 10773, CHEMBL3989949) | pEC50 | GABRA4 4.38, GABRA6 4.24 | 0.14 | 2 | PMID 32325146 | project drug (proxy) |
| D2-like dopamine receptor | ropinirole (GtoPdb 7295, CHEMBL589) | pKi | DRD2 8.14, DRD3 7.72 | 0.42 | 2 | PMID 9057850 | project drug (proxy) |
| D2-like dopamine receptor | rotigotine (GtoPdb 941, CHEMBL1303) | pKi | DRD2 10.22, DRD3 8.40, DRD4 7.26 | 2.96 | 3 | none | project drug (proxy) |
| D2-like dopamine receptor | bromocriptine (GtoPdb 35, CHEMBL493) | pKi | DRD2 7.80, DRD3 7.65, DRD4 6.40 | 1.40 | 3 | PMID 12388666 | project drug (proxy); midrange of pooled papers |
| D2-like dopamine receptor | pramipexole (GtoPdb 953, CHEMBL301265) | pKi | DRD2 6.25, DRD3 8.55 | 2.30 | 2 | PMID 7664822, 7756621 | project drug (proxy); midrange of pooled papers |
| D2-like dopamine receptor | apomorphine (GtoPdb 33, CHEMBL53) | pKi | DRD2 6.60, DRD3 6.85, DRD4 8.40 | 1.80 | 3 | PMID 12388666 | project drug (proxy); midrange of pooled papers |
| D2-like dopamine receptor | chlorpromazine (GtoPdb 83, CHEMBL71) | pKi | DRD2 7.30, DRD3 7.35, DRD4 7.80 | 0.50 | 3 | none | project drug (proxy); midrange of pooled papers |
| D2-like dopamine receptor | haloperidol (GtoPdb 86, CHEMBL54) | pKi | DRD2 8.10, DRD3 8.05, DRD4 8.75 | 0.70 | 3 | PMID 7862709 | project drug (proxy); midrange of pooled papers |
| D2-like dopamine receptor | loxapine (GtoPdb 205, CHEMBL831) | pKi | DRD2 8.11, DRD3 7.68, DRD4 8.11 | 0.43 | 3 | none | project drug (proxy); midrange of pooled papers |
| D2-like dopamine receptor | promazine (GtoPdb 7281, CHEMBL564) | pKi | DRD2 6.52, DRD3 6.80 | 0.28 | 2 | PMID 16135699 | project drug (proxy) |
| D2-like dopamine receptor | trifluoperazine (GtoPdb 214, CHEMBL422) | pKi | DRD2 8.96, DRD4 7.36 | 1.60 | 2 | PMID 9015795 | project drug (proxy); midrange of pooled papers |
| Cyclooxygenase | aspirin (GtoPdb 4139, CHEMBL25) | pIC50 | PTGS1 3.25, PTGS2 5.62 | 2.37 | 2 | none | project drug (proxy) |
| Cyclooxygenase | diclofenac (GtoPdb 2714, CHEMBL139) | pIC50 | PTGS1 7.92, PTGS2 7.70 | 0.22 | 2 | none | project drug (proxy) |
| Cyclooxygenase | flurbiprofen (GtoPdb 4194, CHEMBL563) | pIC50 | PTGS1 7.12, PTGS2 8.00 | 0.88 | 2 | none | project drug (proxy) |
| Cyclooxygenase | ibuprofen (GtoPdb 2713, CHEMBL521) | pIC50 | PTGS1 5.52, PTGS2 5.87 | 0.35 | 2 | none | project drug (proxy) |
| Cyclooxygenase | indomethacin (GtoPdb 1909, CHEMBL6) | pIC50 | PTGS1 6.59, PTGS2 5.58 | 1.01 | 2 | PMID 29031075 | project drug (proxy) |
| Cyclooxygenase | ketoprofen (GtoPdb 4795, CHEMBL571) | pIC50 | PTGS1 6.48, PTGS2 6.16 | 0.32 | 2 | PMID 18667313 | project drug (proxy) |
| Cyclooxygenase | ketorolac (GtoPdb 6661, CHEMBL469) | pIC50 | PTGS1 7.11, PTGS2 5.57 | 1.54 | 2 | PMID 22091869 |  |
| Cyclooxygenase | meclofenamic acid (GtoPdb 7219, CHEMBL509) | pIC50 | PTGS1 7.30, PTGS2 7.40 | 0.10 | 2 | PMID 11844663 |  |
| Cyclooxygenase | mefenamic acid (GtoPdb 2593, CHEMBL686) | pIC50 | PTGS1 4.60, PTGS2 5.54 | 0.94 | 2 | PMID 23454516 |  |
| Cyclooxygenase | naproxen (GtoPdb 5230, CHEMBL154) | pIC50 | PTGS1 5.49, PTGS2 5.60 | 0.11 | 2 | PMID 9057869 | project drug (proxy) |
| Cyclooxygenase | oxaprozin (GtoPdb 7252, CHEMBL1071) | pIC50 | PTGS1 5.66, PTGS2 4.44 | 1.22 | 2 | PMID 9650852 |  |
| Cyclooxygenase | paracetamol (GtoPdb 5239, CHEMBL112) | pKi | PTGS1 3.94, PTGS2 4.59 | 0.65 | 2 | PMID 17884974 |  |
| Cyclooxygenase | phenylbutazone (GtoPdb 7270, CHEMBL101) | pIC50 | PTGS1 5.52, PTGS2 3.55 | 1.97 | 2 | none |  |
| Cyclooxygenase | piroxicam (GtoPdb 7273, CHEMBL527) | pIC50 | PTGS1 5.89, PTGS2 3.66 | 2.23 | 2 | none |  |
| Cyclooxygenase | sulindac (GtoPdb 5425, CHEMBL15770) | pIC50 | PTGS1 5.92, PTGS2 5.47 | 0.45 | 2 | PMID 20541701 |  |
| Cyclooxygenase | suprofen (GtoPdb 7298, CHEMBL956) | pIC50 | PTGS1 6.25, PTGS2 5.56 | 0.69 | 2 | PMID 18667313 |  |
| Voltage-gated L-type calcium channel | nimodipine (GtoPdb 2523, CHEMBL1428) | pIC50 | CACNA1S 6.00, CACNA1F 6.00 | 0.00 | 2 | none | project drug (proxy); censored value |
| Voltage-gated L-type calcium channel | isradipine (GtoPdb 4488, CHEMBL1648) | pIC50 | CACNA1C 8.65, CACNA1D 8.65 | 0.00 | 2 | PMID 28592699 | project drug (proxy); midrange of pooled papers |
| Voltage-gated L-type calcium channel | nifedipine (GtoPdb 2514, CHEMBL193) | pIC50 | CACNA1D 7.70, CACNA1F 6.00 | 1.70 | 2 | none | project drug (proxy) |
| Voltage-gated L-type calcium channel | nitrendipine (GtoPdb 2334, CHEMBL475534) | pIC50 | CACNA1D 8.40, CACNA1F 6.00 | 2.40 | 2 | none | censored value |
| Opioid receptors; mu/kappa/delta | cebranopadol (GtoPdb 8866, CHEMBL2364605) | pKi | OPRD1 7.74, OPRK1 8.59, OPRM1 9.15 | 1.41 | 3 | PMID 24713140 |  |
| Opioid receptors; mu/kappa/delta | nalbuphine (GtoPdb 1663, CHEMBL895) | pKi | OPRD1 6.24, OPRK1 7.45, OPRM1 8.80 | 2.56 | 3 | none | project drug (proxy); midrange of pooled papers |
| Opioid receptors; mu/kappa/delta | naloxone (GtoPdb 1638, CHEMBL80) | pKi | OPRD1 7.20, OPRK1 8.10, OPRM1 8.90 | 1.70 | 3 | PMID 9686407 | midrange of pooled papers |
| Opioid receptors; mu/kappa/delta | naltrexone (GtoPdb 1639, CHEMBL19019) | pKi | OPRD1 8.00, OPRK1 8.90, OPRM1 9.42 | 1.42 | 3 | PMID 9686407 | project drug (proxy); midrange of pooled papers |
| Opioid receptors; mu/kappa/delta | hydrocodone (GtoPdb 7081, CHEMBL1457) | pKi | OPRK1 6.59, OPRM1 8.70 | 2.11 | 2 | PMID 22439881 | project drug (proxy) |
| Adrenergic receptor alpha-2 | apraclonidine (GtoPdb 7117, CHEMBL647) | pKi | ADRA2A 8.50, ADRA2C 7.52 | 0.98 | 2 | PMID 8784451 |  |
| Adrenergic receptor alpha-2 | brimonidine (UK14304) (GtoPdb 520, CHEMBL844) | pIC50 | ADRA2A 8.90, ADRA2B 8.40, ADRA2C 8.25 | 0.65 | 3 | PMID 36101495 | midrange of pooled papers |
| Adrenergic receptor alpha-2 | clonidine (GtoPdb 516, CHEMBL134) | pIC50 | ADRA2A 8.20, ADRA2B 8.60, ADRA2C 7.60 | 1.00 | 3 | PMID 36101495 | project drug (proxy); midrange of pooled papers |
| Adrenergic receptor alpha-2 | clonidine (GtoPdb 516, CHEMBL134) | pKi | ADRA2A 7.95, ADRA2B 7.90, ADRA2C 6.90 | 1.05 | 3 | PMID 36101495, 9605427, 9760042, 9824686 | project drug (proxy); midrange of pooled papers |
| Adrenergic receptor alpha-2 | dexmedetomidine (GtoPdb 521, CHEMBL778) | pIC50 | ADRA2A 9.30, ADRA2B 10.90, ADRA2C 9.20 | 1.70 | 3 | PMID 36101495 | project drug (proxy) |
| Adrenergic receptor alpha-2 | guanfacine (GtoPdb 522, CHEMBL862) | pIC50 | ADRA2A 8.00, ADRA2B 8.70, ADRA2C 7.20 | 1.50 | 3 | PMID 36101495 |  |
| Adrenergic receptor alpha-2 | lofexidine (GtoPdb 9868, CHEMBL17860) | pKi | ADRA2A 8.36, ADRA2B 7.17, ADRA2C 7.16 | 1.20 | 3 | PMID 22341244 | project drug (proxy) |
| Adrenergic receptor alpha-2 | tizanidine (GtoPdb 7308, CHEMBL1079) | pKi | ADRA2A 6.00, ADRA2B 5.80 | 0.20 | 2 | PMID 36101495 |  |
| Adrenergic receptor alpha-2 | tizanidine (GtoPdb 7308, CHEMBL1079) | pIC50 | ADRA2A 7.60, ADRA2B 7.80 | 0.20 | 2 | PMID 36101495 |  |
| Adrenergic receptor alpha-2 | brimonidine (UK14304) (GtoPdb 520, CHEMBL844) | pKi | ADRA2A 7.55, ADRA2B 6.90, ADRA2C 6.65 | 0.90 | 3 | PMID 36101495, 9605427, 9760042, 9824686 | midrange of pooled papers |
| Adrenergic receptor alpha-2 | dexmedetomidine (GtoPdb 521, CHEMBL778) | pKi | ADRA2A 8.60, ADRA2B 8.60, ADRA2C 8.15 | 0.45 | 3 | PMID 36101495, 9605427, 9760042, 9824686 | project drug (proxy); midrange of pooled papers |
| Adrenergic receptor alpha-2 | guanfacine (GtoPdb 522, CHEMBL862) | pKi | ADRA2A 6.95, ADRA2B 6.15, ADRA2C 5.80 | 1.15 | 3 | PMID 36101495, 9605427 | midrange of pooled papers |
| Adrenergic receptor alpha-2 | idazoxan (GtoPdb 12575, CHEMBL10316) | pKi | ADRA2A 7.60, ADRA2B 7.00, ADRA2C 7.15 | 0.60 | 3 | PMID 35224877 | midrange of pooled papers |
| Adrenergic receptor alpha-2 | mirtazapine (GtoPdb 7241, CHEMBL654) | pKi | ADRA2A 6.95, ADRA2B 6.40, ADRA2C 7.35 | 0.95 | 3 | PMID 35224877 | project drug (proxy); midrange of pooled papers |
| Adrenergic receptor alpha-2 | mirtazapine (GtoPdb 7241, CHEMBL654) | pIC50 | ADRA2A 7.10, ADRA2C 6.70 | 0.40 | 2 | PMID 10636247 | project drug (proxy) |
| Melatonin receptor | agomelatine (GtoPdb 198, CHEMBL10878) | pKi | MTNR1A 10.20, MTNR1B 10.20 | 0.00 | 2 | PMID 12764576, 9618428 | project drug (proxy); midrange of pooled papers |
| Melatonin receptor | melatonin (GtoPdb 224, CHEMBL45) | pKi | MTNR1A 9.40, MTNR1B 9.60 | 0.20 | 2 | PMID 12764576, 2991499, 9089668 | project drug (proxy); midrange of pooled papers |
| Melatonin receptor | ramelteon (GtoPdb 1356, CHEMBL1218) | pKi | MTNR1A 10.90, MTNR1B 10.00 | 0.90 | 2 | PMID 15695169 | project drug (proxy) |
| Melatonin receptor | [<sup>3</sup>H]melatonin (GtoPdb 1357, CHEMBL45) | pKd | MTNR1A 9.65, MTNR1B 9.30 | 0.35 | 2 | PMID 10696085 | midrange of pooled papers |
| Melatonin receptor | tasimelteon (GtoPdb 7393, CHEMBL2103822) | pKi | MTNR1A 9.50, MTNR1B 10.20 | 0.70 | 2 | PMID 19054552 | project drug (proxy) |
| Dopamine receptor | pergolide (GtoPdb 48, CHEMBL531) | pKi | DRD1 6.20, DRD2 7.55, DRD3 8.30, DRD4 7.20, DRD5 6.75 | 2.10 | 5 | PMID 12388666 | project drug (proxy); midrange of pooled papers |
| Dopamine receptor | pimozide (GtoPdb 90, CHEMBL1423) | pKi | DRD2 7.90, DRD3 7.80 | 0.10 | 2 | PMID 1354163, 8301582 | project drug (proxy); midrange of pooled papers |
| Voltage-gated T-type calcium channel | mibefradil (GtoPdb 2522, CHEMBL45816) | pIC50 | CACNA1G 6.30, CACNA1H 6.55, CACNA1I 5.80 | 0.75 | 3 | PMID 10991994 | midrange of pooled papers |
| Voltage-gated T-type calcium channel | suvecaltamide (GtoPdb 12648, CHEMBL1684950) | pIC50 | CACNA1G 8.92, CACNA1H 8.09, CACNA1I 8.82 | 0.83 | 3 | PMID 27579577 |  |
| Monoamine oxidase | tranylcypromine (GtoPdb 5281, CHEMBL313833) | pIC50 | MAOA 4.70, MAOB 4.72 | 0.02 | 2 | PMID 15110846 | project drug (proxy); not a ChEMBL family-row drug |
| Monoamine oxidase | phenelzine (GtoPdb 7266, CHEMBL1089) | pKi | MAOA 7.33, MAOB 7.82 | 0.49 | 2 | PMID 18426226 | project drug (proxy) |
| Adenosine receptor | adenosine (GtoPdb 2844, CHEMBL477) | pKi | ADORA1 7.00, ADORA2A 6.51, ADORA2B 4.82, ADORA3 6.54 | 2.18 | 4 | PMID 14662005 | censored value |
| Adenosine receptor | caffeine (GtoPdb 407, CHEMBL113) | pKi | ADORA1 4.66, ADORA2A 5.10, ADORA2B 4.72, ADORA3 4.88 | 0.44 | 4 | none | project drug (proxy); midrange of pooled papers |
| Adenosine receptor | theophylline (GtoPdb 413, CHEMBL190) | pKi | ADORA1 5.05, ADORA2A 5.49, ADORA2B 4.59, ADORA3 4.36 | 1.13 | 4 | none | project drug (proxy); midrange of pooled papers |
| Orexin receptor | almorexant (GtoPdb 2886, CHEMBL455136) | pKB | HCRTR1 7.80, HCRTR2 8.90 | 1.10 | 2 | PMID 24376396 |  |
| Orexin receptor | almorexant (GtoPdb 2886, CHEMBL455136) | pKi | HCRTR1 8.40, HCRTR2 9.00 | 0.60 | 2 | PMID 19542319, 20404073, 28663311 | midrange of pooled papers |
| Orexin receptor | daridorexant (GtoPdb 11648, CHEMBL4297590) | pKB | HCRTR1 9.05, HCRTR2 9.00 | 0.05 | 2 | PMID 28663311 | project drug (proxy); midrange of pooled papers |
| Orexin receptor | filorexant (GtoPdb 4460, CHEMBL2107822) | pKB | HCRTR1 8.70, HCRTR2 9.70 | 1.00 | 2 | PMID 24376396 |  |
| Orexin receptor | filorexant (GtoPdb 4460, CHEMBL2107822) | pKi | HCRTR1 8.80, HCRTR2 9.35 | 0.55 | 2 | PMID 20565075, 22019562, 24376396, 31860301 | midrange of pooled papers |
| Orexin receptor | suvorexant (GtoPdb 2890, CHEMBL1083659) | pKi | HCRTR1 9.10, HCRTR2 9.30 | 0.20 | 2 | PMID 20565075, 23692283, 24376396, 28663311, 31860301 | project drug (proxy); midrange of pooled papers |
| Orexin receptor | suvorexant (GtoPdb 2890, CHEMBL1083659) | pKB | HCRTR1 8.70, HCRTR2 9.50 | 0.80 | 2 | none | project drug (proxy) |
| Adrenergic receptor alpha-1 | methoxamine (GtoPdb 483, CHEMBL524) | pEC50 | ADRA1A 7.25, ADRA1B 6.60, ADRA1D 5.40 | 1.85 | 3 | PMID 34355529 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | methoxamine (GtoPdb 483, CHEMBL524) | pKi | ADRA1A 4.90, ADRA1B 3.50, ADRA1D 4.35 | 1.40 | 3 | PMID 34355529, 7651358 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | phenylephrine (GtoPdb 485, CHEMBL1215) | pEC50 | ADRA1A 7.65, ADRA1B 9.00, ADRA1D 7.20 | 1.80 | 3 | PMID 34355529 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | phenylephrine (GtoPdb 485, CHEMBL1215) | pKi | ADRA1A 5.15, ADRA1B 3.90, ADRA1D 4.70 | 1.25 | 3 | PMID 34355529 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | alfuzosin (GtoPdb 7109, CHEMBL709) | pKi | ADRA1A 7.95, ADRA1B 8.10, ADRA1D 8.05 | 0.15 | 3 | PMID 32608144 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | doxazosin (GtoPdb 7170, CHEMBL707) | pKi | ADRA1A 8.85, ADRA1B 8.80, ADRA1D 8.70 | 0.15 | 3 | PMID 32608144 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | tamsulosin (GtoPdb 488, CHEMBL836) | pKi | ADRA1A 10.20, ADRA1B 8.90, ADRA1D 9.70 | 1.30 | 3 | PMID 10369480, 32608144, 7651358, 9249248 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | terazosin (GtoPdb 7302, CHEMBL611) | pKi | ADRA1A 8.05, ADRA1B 8.35, ADRA1D 8.15 | 0.30 | 3 | PMID 32608144, 9379432 | midrange of pooled papers |
| Adrenergic receptor alpha-1 | prazosin (GtoPdb 503, CHEMBL2) | pKi | ADRA1A 9.45, ADRA1B 9.30, ADRA1D 9.65 | 0.35 | 3 | PMID 10369480, 32608144, 7651358, 9249248 | project drug (proxy); midrange of pooled papers |
| Adrenergic receptor alpha-1 | [<sup>3</sup>H]prazosin (GtoPdb 5385, CHEMBL2) | pKd | ADRA1A 9.10, ADRA1B 9.10 | 0.00 | 2 | PMID 32608144 |  |
| Phosphodiesterase 4 | apremilast (GtoPdb 7372, CHEMBL514800) | pIC50 | PDE4A 7.85, PDE4B 7.47, PDE4C 6.93, PDE4D 7.48 | 0.92 | 4 | PMID 24882690 | midrange of pooled papers |
| Phosphodiesterase 4 | ibudilast (GtoPdb 7399, CHEMBL19449) | pIC50 | PDE4A 7.27, PDE4B 7.19, PDE4C 6.62 | 0.65 | 3 | PMID 18686943 |  |
| Phosphodiesterase 4 | rolipram (GtoPdb 5260, CHEMBL63) | pIC50 | PDE4A 9.00, PDE4B 9.00, PDE4C 6.50, PDE4D 7.20 | 2.50 | 4 | PMID 9177268 |  |
| Adrenergic receptor alpha | naphazoline (GtoPdb 5509, CHEMBL761) | pKi | ADRA1A 6.50, ADRA2A 7.00, ADRA2C 6.40 | 0.60 | 3 | none |  |
| Adrenergic receptor alpha | oxymetazoline (GtoPdb 124, CHEMBL762) | pKi | ADRA1A 7.70, ADRA1B 5.85, ADRA1D 5.85, ADRA2A 7.95, ADRA2B 5.60, ADRA2C 6.55 | 2.35 | 6 | none | midrange of pooled papers |
| Adrenergic receptor alpha | oxymetazoline (GtoPdb 124, CHEMBL762) | pEC50 | ADRA1A 9.10, ADRA1B 7.40, ADRA1D 5.60 | 3.50 | 3 | PMID 34355529 | midrange of pooled papers |
| Adrenergic receptor alpha | phentolamine (GtoPdb 502, CHEMBL597) | pKi | ADRA1A 8.25, ADRA1B 7.10, ADRA1D 7.30, ADRA2A 7.85, ADRA2B 7.45, ADRA2C 7.75 | 1.15 | 6 | none | midrange of pooled papers |
| Adrenergic receptor alpha | phenoxybenzamine (GtoPdb 7268, CHEMBL753) | pKi | ADRA1D 8.40, ADRA2B 7.45 | 0.95 | 2 | none |  |
| Adrenergic receptor alpha | naphazoline (GtoPdb 5509, CHEMBL761) | pIC50 | ADRA2A 7.80, ADRA2C 7.10 | 0.70 | 2 | PMID 36101495 |  |
| Adrenergic receptor alpha | oxymetazoline (GtoPdb 124, CHEMBL762) | pIC50 | ADRA2A 8.40, ADRA2B 8.80, ADRA2C 7.80 | 1.00 | 3 | PMID 36101495 | midrange of pooled papers |
| Adrenergic receptor alpha | xylometazoline (GtoPdb 517, CHEMBL312448) | pKi | ADRA2A 7.60, ADRA2B 5.40, ADRA2C 7.00 | 2.20 | 3 | PMID 36101495 |  |
| Adrenergic receptor alpha | xylometazoline (GtoPdb 517, CHEMBL312448) | pIC50 | ADRA2A 8.10, ADRA2B 8.80, ADRA2C 7.20 | 1.60 | 3 | PMID 36101495 |  |
| Adrenergic receptor alpha | tolazoline (GtoPdb 7310, CHEMBL770) | pKi | ADRA2A 6.70, ADRA2B 5.50, ADRA2C 5.43 | 1.27 | 3 | PMID 9605427 |  |
| Voltage-gated potassium channel | fampridine (GtoPdb 2416, CHEMBL284348) | pIC50 | KCNA10 2.80, KCNB2 2.80, KCND1 2.00 | 0.80 | 3 | none |  |
| KCNQ (Kv7) potassium channel | retigabine (GtoPdb 2601, CHEMBL41355) | pEC50 | KCNQ2 5.60, KCNQ3 6.20, KCNQ4 5.20, KCNQ5 5.00 | 1.20 | 4 | none | project drug (proxy) |
| Cholinesterases; ACHE & BCHE | rivastigmine (GtoPdb 6602, CHEMBL636) | pIC50 | ACHE 5.40, BCHE 7.40 | 2.00 | 2 | PMID 16570913 | project drug (proxy) |
| Cholinesterases; ACHE & BCHE | tacrine (GtoPdb 6687, CHEMBL95) | pKi | ACHE 7.50, BCHE 7.20 | 0.30 | 2 | PMID 18479118 |  |
