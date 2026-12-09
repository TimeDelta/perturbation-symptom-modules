# Check of family_spread_p12/report.md (within-family affinity spread, item 37i, [P 12])

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy:
> `fable_passes_2026-11-27/family_spread_p12/check_run1_of_the_stopped_pass.md`, the independent check of the stopped
> pass `item37i_family_spread_p12_2026-11-27.md`. Model: Fable 5.2, by its header and log; finished (log step 8). It
> calls itself `check.md` and its log `check.progress.md`; they are filed as
> `item37i_family_spread_p12_2026-11-27.check.md` and `item37i_family_spread_p12_2026-11-27.check.progress.md`. Its
> scripts and outputs are in `item37i_family_spread_p12_2026-11-27/check_work/`, its fetch log in
> `item37i_family_spread_p12_2026-11-27/check_pages/fetch_log.txt`, and the pages it fetched are listed in
> `item37i_family_spread_p12_2026-11-27_pages_manifest.tsv`.

Fable check pass, 27 November 2026 (model claude-fable-5-2). The report was not edited; nothing in the repository was
edited. Progress log: check.progress.md. My scripts and outputs: check_work/. Pages I fetched: check_pages/ (with
check_pages/fetch_log.txt: time, ligand id, HTTP status, SHA-256).

## 0. State of the report

The report is unfinished. It holds sections 0, 1, 2 and 2.1 (238 lines). Its own progress log, step 15, says the pass
stopped when its session fell back from Fable to Opus 4.8, with "NOT finished: report.md sections 3 (ChEMBL
per-family/per-drug tables and prose) and 4 (coverage/limits), and the final cross-source synthesis". So:

- The report contains no ChEMBL activity, assay or document value. Every per-drug value in it is GtoPdb's.
- The files work/chembl_spread.json and work/chembl_analyse_output.txt (log steps 12-14) are not in the report and
  were not reviewed here. The log does not say at which step the fallback happened, so whether steps 12-14 ran on
  Fable is not established. I used the raw harvest of step 12 (work/chembl_act_<target>.json, a script fetch) only
  as a lookup of ChEMBL records, and confirmed three of its records live through the ChEMBL connector (section 4).

## 1. Quotations and statements about files (12 checked, 12 confirmed)

| # | Report statement | Read where | Result |
|---|---|---|---|
| 1 | "A mechanism row on a protein-family target becomes one class-level annotation at reduced weight" | docs/preregistration.md line 3117 (37i heading; the sentence continues ", and for a drug whose mechanism is known only at family level ...") | confirmed verbatim |
| 2 | "The reduced weight itself comes from a sourced within-family affinity spread, a sourcing effort the owner asked to start no earlier than 21 November 2026; it is `[P 12]`." | docs/preregistration.md lines 3160-3161 | confirmed verbatim |
| 3 | R4: "A mechanism row on a family target becomes one class-level annotation at reduced weight. The weight is to come from a sourced within-family affinity spread" | docs/item37_rulings_draft_2026-11-13.md lines 1852-1853, under "## 22. Rulings of 20 November 2026, late batch" (line 1847) | confirmed verbatim |
| 4 | `[R 6]`: "whether every drug whose mechanism is known only at family level takes a gate of this form, or only the cases already curated until each of the others is sourced" | docs/preregistration.md lines 3161-3163 | confirmed verbatim |
| 5 | "130 of the 260 drugs, 105 of them with every row of that kind" | docs/preregistration.md line 3150 | confirmed verbatim |
| 6 | the 260 are the v5 build's drug entry nodes | docs/records/2026-11/design_review_2026-11-20.md line 427: "`graph_full_neuronal_split_binders_drugs_v5` holds `drug_entry_nodes.parquet` (its summary: 260 drug nodes, 1,268 mechanism edges)" | confirmed |
| 7 | "# chembl_37 target list, 01/05/2026" | data/raw/chembl_37/chembl_uniprot_mapping.txt line 1 | confirmed verbatim |
| 8 | "# GtoPdb Version: 2026.3.1 - published: 2026-10-12" | data/raw/gtopdb_2026/interactions.csv line 1 | confirmed verbatim |
| 9 | data/raw/chembl/ is not on this machine | directory listing | confirmed |
| 10 | Methamphetamine's "Monoamine transporter" row (CHEMBL2363064), named by the rulings draft | scratchpad item14_chembl/mechanisms.json (CHEMBL1200952, parent CHEMBL1201201, "Monoamine transporter inhibitor"); docs/item37_rulings_draft_2026-11-13.md line 681 | confirmed |
| 11 | GtoPdb API, flumazenil (4192): pKi 9.1, 9.1, 9.0, 9.2, 6.8 at alpha1, 2, 3, 5, 6; PMID 30275042 | pages/gtopdb_api_ligand_4192_interactions.json and my own fetch check_pages/gtopdb_api_ligand_4192_interactions.json | confirmed (the alpha3 row carries a second reference, PMID 20303942) |
| 12 | GtoPdb API, clonidine (516): pKi "6.7 - 9.2", "6.3 - 9.5", "6.0 - 7.8" | both saved pages for ligand 516 | confirmed verbatim |

## 2. The family list (report section 1): 33 rows and the counts, all confirmed

Rebuilt with my own script (check_work/famlist.py) from the files the report cites:
configs/centrally_acting_drugs.csv, data/raw/gtopdb_2026/ligand_id_mapping.csv,
configs/chembl_parent_corrections.csv, data/raw/chembl_37/chembl_uniprot_mapping.txt and the scratchpad's
item14_chembl/mechanisms.json (7,561 rows; file dated 24 November 2026).

- 262 proxy rows, 253 mapped, the same nine unmapped drugs: confirmed.
- 128 drugs with at least one multi-member row, 108 with only such rows, 33 targets: confirmed.
- All 33 table rows identical to mine in target id, name, type, member count, drug count and drug list.
- Six PROTEIN COMPLEX rows are the six assemblies the report names: confirmed.
- Member list of CHEMBL2331043 also checked against the live ChEMBL target record the pass saved
  (pages/fdcbde0f3034fff2.txt, "Sodium channel alpha subunit", PROTEIN FAMILY, 10 components): the same 10 accessions.

This is a proxy count, as the report says. Graph: none; it was taken on configuration files, not on a graph.
**Owed on v5** (not on this machine; release v0.4 was not substituted): the per-family drug counts on the 260 drug
entry nodes of graph_full_neuronal_split_binders_drugs_v5, and the re-measurement of 130 and 105.

## 3. GtoPdb tables (report sections 2 and 2.1)

### 3.1 Recomputation from the download

My own script (check_work/gt.py), written from the report's stated method and not from work/gtop.py, on
data/raw/gtopdb_2026/interactions.csv (GtoPdb 2026.3.1):

- Table 2.1: all 106 rows identical in member values, spread, member count, common PMID, ChEMBL id and the
  midrange and censored flags.
- Arithmetic: spread = highest minus lowest displayed member value holds in all 106 rows.
- Per-family table: 26 of 27 rows identical. The 27th, sodium channel "all ligands", has lower quartile 0.24 in the
  report and 0.25 here; one ligand's spread is 0.265, and the report rounds member values before subtracting. A
  rounding-order difference, not an error.

### 3.2 Two drugs per family against GtoPdb's REST API

47 ligands fetched from www.guidetopharmacology.org/services/ligands/<id>/interactions (the ruled REST exception;
key injected by the proxy; one request a second; all HTTP 200). Two ligands for every family with per-drug values,
one where the family has one (fampridine; retigabine; SAGE-718 for NMDA), none for DNA topoisomerase II (n=0 in the
report), and GABA site (CHEMBL2109244) shares GABA-A's ligands:

GABA-A flumazenil, diazepam; D2-like ropinirole, rotigotine; cyclooxygenase aspirin, indomethacin; L-type
nifedipine, isradipine; opioid hydrocodone, nalbuphine; alpha-2 lofexidine, clonidine; melatonin ramelteon,
tasimelteon; dopamine pergolide, pimozide; T-type mibefradil, suvecaltamide; monoamine oxidase tranylcypromine,
phenelzine; adenosine caffeine, theophylline; orexin suvorexant, daridorexant; alpha-1 prazosin, tamsulosin; PDE4
rolipram, apremilast; adrenergic alpha xylometazoline, tolazoline; Kv fampridine; KCNQ retigabine; cholinesterases
rivastigmine, tacrine; sodium channel AM-6120, funapide; NMDA SAGE-718; voltage-gated calcium channel TTA-A2,
flunarizine; PDE3 cilostazol, cilostamide; 5-HT eletriptan, vortioxetine; D2 & D3 eticlopride, chlorprothixene; AMPA
LY404187, cyclothiazide.

Result (check_work/api_cmp.py): 256 member values compared with the API's one-decimal values, 0 disagree; the
common PMIDs agree. The API and the download are two renderings of one source, so this confirms transcription.

### 3.3 Against ChEMBL (independent source)

check_work/chembl_match.py looks each row of table 2.1 up in the ChEMBL REST harvest saved by the report's pass
(www.ebi.ac.uk/chembl/api/data/activity.json, 27 November 2026 08:03Z, human member targets): same molecule, same
standard type, same member target, within 0.06 log units, all members in one ChEMBL document. Full list:
check_work/chembl_match_output.txt. 19 rows match on every member; 38 match on some members; 49 on none (the
harvest holds human single-protein targets only).

| family | drug (unit) | GtoPdb spread | ChEMBL document | ChEMBL records (member: value, activity id, assay id) | ChEMBL spread |
|---|---|---|---|---|---|
| GABA-A | flumazenil (Ki) | 2.39 | CHEMBL4837182, J Nat Prod 2021 | GABRA1 0.7943 nM, 23282401, CHEMBL4837570; GABRA2 0.7943 nM, 23282402, CHEMBL4837571; GABRA3 1.0 nM, 23282403, CHEMBL4837572; GABRA5 0.631 nM, 23282400, CHEMBL4837569; GABRA6 158.49 nM, 23282404, CHEMBL4837573 | 2.40 |
| GABA-A | diazepam (Ki) | 0.02 | CHEMBL4402545, J Med Chem 2020 | GABRA1 16 nM, 19259362, CHEMBL4403718; GABRA2 17 nM, 19259380, CHEMBL4403717; GABRA3 17 nM, 19259408, CHEMBL4403719 | 0.03 |
| GABA-A | alprazolam (EC50) | 0.84 | CHEMBL1135642, J Med Chem 2002 | GABRA1 37 nM, 350411, CHEMBL823141; GABRA2 12 nM, 350413, CHEMBL678889; GABRA3 69 nM, 350415, CHEMBL678894; GABRA5 10 nM, 350417, CHEMBL680330 | 0.84 |
| D2-like | ropinirole (Ki) | 0.42 | CHEMBL1130416, J Med Chem 1997 | DRD2 7.2 nM, 136461, CHEMBL672313; DRD3 19 nM, 136462, CHEMBL673828 | 0.42 |
| D2-like | rotigotine (Ki) | 2.96 | CHEMBL1129692, J Med Chem 1996 | DRD2 0.06 nM, 863324, CHEMBL670173; DRD3 3.99 nM, 863322, CHEMBL675667; DRD4 55 nM, 863323, CHEMBL670689 | 2.96 (see 5.1) |
| Cyclooxygenase | indomethacin (IC50) | 1.01 | CHEMBL1149776, Eur J Med Chem 2008 | PTGS1 260 nM, 2219854, CHEMBL970164; PTGS2 2630 nM, 2219809, CHEMBL970163 | 1.00 |
| Cyclooxygenase | naproxen (IC50) | 0.11 | CHEMBL1129962, J Med Chem 1997 | PTGS1 3200 nM, 909384, CHEMBL772917; PTGS2 2500 nM, 909385, CHEMBL766723 | 0.11 |
| Alpha-2 | lofexidine (Ki) | 1.20 | CHEMBL1955818, Bioorg Med Chem 2012 | ADRA2A 4.365 nM, 8056273, CHEMBL1960286; ADRA2B 67.61 nM, 8056293, CHEMBL1960287; ADRA2C 69.18 nM, 8056313, CHEMBL1960288 | 1.20 |
| Alpha-2 | apraclonidine (Ki) | 0.98 | CHEMBL1129794, J Med Chem 1996 | ADRA2A 2.9 nM, 70025, CHEMBL647722; ADRA2C 30 nM, 70027, CHEMBL648624 | 1.01 |
| Melatonin | ramelteon (Ki) | 0.90 | CHEMBL4834409, J Med Chem 2021 | MTNR1A 0.014 nM, 23270156, CHEMBL4835156; MTNR1B 0.112 nM, 23270157, CHEMBL4835157 | 0.90 |
| T-type calcium | suvecaltamide (IC50) | 0.83 | CHEMBL3853331, J Med Chem 2016 | CACNA1G 1.2 nM, 16671003, CHEMBL3855331; CACNA1H 8.2 nM, 16671002, CHEMBL3855324; CACNA1I 1.5 nM, 16671001, CHEMBL3855322 | 0.83 |
| PDE4 | ibudilast (IC50) | 0.65 | CHEMBL1157355, J Med Chem 2008 | PDE4A 54 nM, 2234509, CHEMBL1003881; PDE4B 65 nM, 2234510, CHEMBL1003882; PDE4C 239 nM, 2234511, CHEMBL1003883 | 0.65 |
| Cholinesterases | rivastigmine (IC50) | 2.00 | CHEMBL1135547, J Med Chem 2002 | ACHE 4150 nM, 839077, CHEMBL644832; BCHE 37 nM, 839078, CHEMBL654402 | 2.05 |

(The other six full matches: triazolam pKd, ketoprofen, mefenamic acid, oxaprozin, suprofen, mirtazapine pIC50.)
Where the ChEMBL document is not the paper GtoPdb cites (flumazenil, diazepam, ramelteon, rivastigmine, oxaprozin),
the ChEMBL document may be re-citing the same primary values; that was not established, so those are agreement of
numbers and not proof of a second measurement.

Confirmed live through the ChEMBL connector (it states ChEMBL v34; the project pins ChEMBL_37): lofexidine at
alpha-2A (activity 8056273, "Displacement of [3H]RS-79948-197 from human adrenoceptor aplha 2A expressed in CHO
cells", pChEMBL 8.36); rotigotine at D2 (activities 863324 and 863321); suvecaltamide at Cav3.1 (activity 16671003,
pChEMBL 8.92).

Families with two drugs confirmed in ChEMBL on every member: GABA-A, D2-like, cyclooxygenase, alpha-2. One drug:
melatonin, T-type, PDE4, cholinesterases. Some members only: L-type (isradipine), opioid (nalbuphine 2 of 3,
hydrocodone 1 of 2), dopamine, adenosine, alpha-1 (prazosin 2 of 3), adrenergic alpha, KCNQ. None in the harvest:
monoamine oxidase, orexin, voltage-gated potassium channel. Those rest on GtoPdb alone in this check.

## 4. Corrections (3)

1. **Paracetamol's row lacks the "project drug (proxy)" flag.** Table 2.1, "paracetamol (GtoPdb 5239, CHEMBL112)":
   it is the project's acetaminophen, which the report's own table 1 lists under Cyclooxygenase. The flag was set by
   name match (check_work/flags.py finds it by ChEMBL id and PubChem CID).
2. **Tranylcypromine is wrongly flagged "not a ChEMBL family-row drug".** Table 2.1, "tranylcypromine (GtoPdb 5281,
   CHEMBL313833)". configs/chembl_parent_corrections.csv, row for CID 5530: cache ids
   "CHEMBL313833;CHEMBL3989698", correct parent "CHEMBL3989843"; mechanisms.json holds CHEMBL3989698 (parent
   CHEMBL3989843) on CHEMBL2095205, "Monoamine oxidase inhibitor"; and table 1 lists tranylcypromine under Monoamine
   oxidase. GtoPdb's ChEMBL id is another form of the same drug.
3. **Consequence in the per-family table.** "Monoamine oxidase (CHEMBL2095205) ... family-row drugs: n=1, 0.49
   (0.49-0.49)" becomes n=2, median 0.26 (0.02-0.49) once tranylcypromine (pIC50, MAOA 4.70, MAOB 4.72, spread 0.02)
   is counted.

## 5. Confirmed as transcribed, but qualified by what the sources show

1. **Rotigotine, D2-like, spread 2.96** (the largest family-row value of that family, and the "max 2.96" of the
   row). ChEMBL, document CHEMBL1129692 (J Med Chem 1996), holds four Ki records: D2 0.06 nM in assay CHEMBL670173,
   "Binding affinity was evaluated by calculating competition for [3H]N-0437 binding on Dopamine receptor D2L of
   CHO K-1 cells"; D2 20 nM in assay CHEMBL670536 (activity 863321), "competition for [3H]spiperone binding on
   Dopamine receptor D2L of CHO K-1 cells"; D3 3.99 nM and D4 55 nM in assays whose descriptions name
   [3H]spiperone. GtoPdb's three values are therefore the agonist-radioligand D2 value beside
   antagonist-radioligand D3 and D4 values. On [3H]spiperone alone the three are 7.70, 8.40, 7.26: spread 1.14. The
   same applies to rotigotine's D2/D3 pair (spread 1.82, common PMID 12086487), which enters the "one study only"
   column of the "Dopamine receptors; D2 & D3" row; ChEMBL's records for that document (CHEMBL1135499, J Med Chem
   2002) name [3H]N-0437 for D2 and [3H]spiperone for D3 and are flagged potential duplicates. Read from ChEMBL's
   assay descriptions; the papers themselves were not read.
2. **"One study" is one common citation, which is not always one experiment.** Flumazenil's common reference, PMID
   30275042, is a review: according to PubMed it is typed "Review" (Sieghart and Savic, Pharmacol Rev 2018,
   https://doi.org/10.1124/pr.117.014449). Tasimelteon's, PMID 19054552, is according to PubMed "two randomised
   controlled multicentre trials" (Rajaratnam et al., Lancet 2009, https://doi.org/10.1016/S0140-6736(08)61812-7),
   whose abstract holds no binding value. Both rows count in the "one study only" column (GABA-A n=9; melatonin
   n=15). How many of the 68 PMIDs in table 2.1 are reviews or secondary citations was checked for these two only.
3. **Diazepam and clonazepam, PMID 2551039**: according to PubMed the abstract reads "There were no significant
   differences in the binding of clonazepam, diazepam, Ro 15-1788, or dimethoxy-4-ethyl-beta-carboline-3-carboxylate
   (DMCM) to all three recombinant receptors" (Pritchett et al., Science 1989,
   https://doi.org/10.1126/science.2551039), which agrees with the spreads 0.02 and 0.20. GtoPdb lists these rows as
   human; the species of the clones is not in the abstract and was not verified.
4. **Isradipine, L-type, spread 0.00**: CACNA1C is the median of 8.8 and 8.5; CACNA1D is the median of a range
   midpoint (7.8 - 8.2) and 9.3 from another paper (PMID 19029287). The zero is a coincidence of two medians, and the
   row is already flagged "midrange".
5. **Counting.** [3H]melatonin and [3H]prazosin share their drug's ChEMBL id and are counted as family-row drugs
   (melatonin n=5, alpha-1 n=10); this follows the stated rule that n counts ligand-by-unit combinations. The
   "GABA-A receptor; agonist GABA site" row equals the "GABA-A receptor; anion channel" row because their member
   accessions overlap; it is not a second measurement.

## 6. Not found

None. No statement of the report failed to be located in its cited source.

## 7. Tally

- Confirmed: 12 quotations and file statements; 33 family-list rows and the counts (253 mapped, 128, 108, 33, six
  assemblies); 26 of 27 per-family GtoPdb rows; 104 of 106 per-drug rows (values and arithmetic confirmed in all
  106). 256 member values of 47 ligands confirmed against GtoPdb's API; 19 rows confirmed against ChEMBL records.
- Corrected: 3 (section 4).
- Not found: 0.
- Qualified: 5 (section 5).
- Claims with no quotation behind them in this check: the species of the Pritchett 1989 clones; whether a ChEMBL
  document that differs from GtoPdb's citation is an independent measurement.

## 8. Refusals, and text addressed to an assistant

No refusal was met: no robots or human-check refusal, no unanswered permission request. No fetched page held text
addressed to an AI assistant. The PubMed connector's result carries a notice addressed to the tool's user requiring
that PubMed be named and DOIs given; it is reported here, and the DOIs are given above as ordinary citation.
