# Progress log: item 37h sourcing pass ([P 10], [P 11]) — started 2026-11-27, model Fable 5.2 (claude-fable-5-2)

No predecessor log existed at this path (directory held only an empty pages/).

## Step 1 (2026-11-27) — rule read
- Read docs/preregistration.md lines 3073-3115 (sub-item 37h, whole), docs/item37_rulings_draft_2026-11-13.md sections 13 (l.800-832), 14 (l.965-1000), 19 (l.1600-1645), 20 "sourcing order" and "avoiding circularity" (l.1737-1754).
- [P 10] = the drug-target affinities (Ki, Kd, IC50, EC50; no Cheng-Prusoff) and the list of pairs that have none. [P 11] = class statistics (median and sourced range in log space, per GtoPdb family x eight-value mode; k = 3 back-off).
- Rulings draft s.13: on build dir graph_full_neuronal_split_binders_drugs_v5 (12 Nov 2026 files, not registered v5), measured 18 Nov 2026: 259 of 465 pairs carry a value (Ki 189, IC50 48, EC50 12, Kd 10; 189 with two sources), 206 none.
- The table behind those counts (affinity_with_ic50_2026-11-18.md, fallback_class_definition_2026-11-18.md, subtype_transfer_2026-11-19.md, gene_target_map_round2_2026-11-19.json) is NOT on this machine (find / for the names: nothing). Next: inventory repo.

## Step 2 — inventory of the repository
- item14 record (docs/records/2026-11/item14_drug_target_curation_2026-11-24.md) read: it is about action signs of six MODULATOR drugs etc.; it holds a few affinities in quotations (cariprazine label Ki D3 0.085 nM, D2L 0.49 nM; GtoPdb (-)-pentazocine pKi kappa 7.8-8.6, mu 8.4, delta 7.3) but no affinity table.
- configs/curated_drug_targets.csv (95 rows) has columns p_affinity, p_affinity_type, p_affinity_source (to be counted); configs/drug_target_additions.csv: 3 rows, cocaine SLC6A3 0.23 / SLC6A4 0.74 / SLC6A2 0.48 uM Ki (filled, multi-sourced per its note). configs/occupancy_calibration.json: a slope/bias fit over 115 drugs, not affinities. configs/chembl_action_conflict_resolutions.csv: actions only.
- data/raw/gtopdb_2026/interactions.csv present, header "GtoPdb Version: 2026.3.1 - published: 2026-10-12" (the pinned release) -> local second source. data/raw/chembl_37 holds only LICENSE, chembl_uniprot_mapping.txt, src1src7.txt.gz (no activities).
- No v5 graph on the machine; the 465-pair table of 18 Nov is not on the machine. So the exact pair list of [P 10] is OWED (v5 measurement).
## Step 3 — reconstructed pair universe (NOT the v5 list)
- Drug set by decision 9.117's rule as item14 reconstructed it: OnSIDES v3.1.1 bridge (data/releases/v0.4/onsides/ingredient_identifier_bridge.json) nervous_system_atc & ChEMBL parent: 245 drugs; SIDER 4.1 ATC-N drugs not unified with the bridge: 31, resolved by name through ChEMBL REST molecule search (saved pages/chembl/molname_*.json); propericiazine and pizotifen unresolved by name. 274 parents, 248 with a ChEMBL_37 mechanism row (item14 cache mechanisms.json sha 369ff0ee...).
- ChEMBL REST status (pages/chembl/status.json): ChEMBL_37, release 2026-05-01.
- 83 mechanism targets fetched (pages/chembl/targets_batch_*.json): 372 drug-target rows (239 single protein, 76 family, 44 complex group, 9 complex, others), 1,383 drug-gene pairs after component expansion over 189 genes. work/pairs_reconstructed.csv.
- Next: ChEMBL activity harvest per drug (Ki, Kd, IC50, EC50, human targets) running in background -> work/activities_all.json; GtoPdb local join.

## Step 4 — sources opened (2026-11-27, ~08:20-08:30Z)
- curated_drug_targets.csv: 17 of 95 rows carry p_affinity (periciazine DRD1; solriamfetol SLC6A3, SLC6A2; stiripentol SLC6A1; pizotifen HTR2C, HTR2B, CHRM1, HTR1A; nefopam SLC6A4, SLC6A2; budipine GRIN1/2A-D, CHRM1; valbenazine SLC18A2). Most name ONE source (DrugCentral or a label) -> single-sourced candidates.
- GtoPdb local join (work/step5_gtopdb.py -> work/gtopdb_rows.csv): 257 of 274 drugs map to a GtoPdb ligand (ChEMBL id, else INN/name); 369 affinity rows (pKi 270, pIC50 62, pKd 21, pEC50 16; human 291, rat 66, mouse 12) covering 296 of 1,397 reconstructed drug-gene pairs.
- ChEMBL connector tried once: get_bioactivity(CHEMBL1076903 varenicline, CHEMBL1907589 nAChR a4b2) -> 34 records; returns activity_id, standard_type, assay_chembl_id, assay_description, document_chembl_id. The connector's own description says "ChEMBL Database v34"; the repository pins ChEMBL_37. So the bulk harvest is taken from ChEMBL's documented REST API (status.json says ChEMBL_37, 2026-05-01), 1 request/s, every response saved under pages/chembl with INDEX.tsv (address, time, sha256). Observation from the connector sample: one document (CHEMBL1143481) carries Ki 0.11, 240, 617, 3540 nM all filed against a4b2 although the assay descriptions name IMR32 cells and [3H]alpha-bungarotoxin (other subtypes) -> ChEMBL target assignment is not always the subtype; per-record assay description must be read.
- GtoPdb targets_and_families.csv fetched with read_public_page.py (200, robots allowed): pages/9e91ae4eed1e147f.txt, sha256 9e91ae4e..., header "GtoPdb Version: 2026.3.1 - published: 2026-10-12" = the pinned release. Gives Type and Family name per HGNC symbol for [P 11]'s class.
- The "eight-value rule" for mode is NOT defined in any file on this machine (git grep "eight-value": only the rule's name in preregistration.md, rulings draft s.14, literature_bias_2026-11-20.md l.56; its definition is in fallback_class_definition_2026-11-18.md, an earlier session's scratch file that is absent). So [P 11] cannot be computed to the registered definition here; inputs will be tabulated and the statistic listed as owed.
- ChEMBL harvest running: work/step4_harvest.py, log work/harvest.log (drug 29 of 274 at 08:30Z). Next: consolidate when done.

## Step 5 — ChEMBL human harvest done and consolidated (08:33-08:45Z)
- work/activities_all.json: all Ki/Kd/IC50/EC50 activities on Homo sapiens targets for 274 parents (pages/chembl/act_<parent>_<offset>.json, INDEX.tsv). 2,536 ChEMBL documents; their PubMed ids fetched (pages/chembl/docs_batch_*.json -> work/documents.json).
- work/step7_consolidate.py -> pairs_summary.csv (1,397 reconstructed drug-gene pairs), work/values_database.csv (4,528 value rows), censored_or_unstandardised_records.csv (331).
- Rule used to count sources: a primary document (PubMed id, else ChEMBL document id), not a database; ChEMBL and GtoPdb citing the same paper count once (CLAUDE.md: two renderings of one document are one source). Records with a ChEMBL validity flag, potential_duplicate=1, or a mutant named in the assay description are kept in values but not counted.
- Result on human, subunit-specific (single-protein) records: 253 pairs with >=2 primary documents; 103 with one; 89 with only complex-level or non-human values; 952 with no value in either database. Of the 952: GABA-A subunits 461, NaV 205, Kv 67, CaV 34, iGluR 32, K2P 19 — i.e. the ChEMBL family/complex-group mechanism rows expanded to subunits. 52 no-value pairs are on SINGLE PROTEIN mechanism targets (listed in report).
- Next: non-human harvest (rat, mouse, guinea pig, cow, pig) for the 200-odd drugs with a pair not at two documents, running: work/step8_nonhuman.py, log work/harvest_nh.log. Then literature for the single-protein gaps.

## STOP — model fell back from Fable to Opus 4.8 (2026-11-27, ~08:50Z)
A system reminder reported the running model as Opus 4.8 (claude-opus-4-8), not Fable 5.2, during the non-human ChEMBL harvest / consolidation step. CLAUDE.md "Models": a research step whose model falls back from Fable is stopped and reported, not finished on the fallback model. This pass's brief repeats it. This pass IS research (sourcing affinities; turning database/label records into values). So the pass is STOPPED here.

What stands (done ON FABLE, saved to disk):
- Rule reading and inventory (steps 1-3), the reconstructed pair universe (work/pairs_reconstructed.csv), the drug set (work/drugs_final.json).
- All ChEMBL_37 REST reads: pages/chembl/*.json with INDEX.tsv (address, time, sha256); human activities work/activities_all.json; documents work/documents.json; targets work/targets.json.
- GtoPdb 2026.3.1 local join work/gtopdb_rows.csv; GtoPdb targets_and_families.csv pages/9e91ae4eed1e147f.txt (sha 9e91ae4e...).
- The consolidation script step7 and its outputs (pairs_summary.csv, work/values_database.csv, censored_or_unstandardised_records.csv) were produced by a deterministic script over Fable-read data, but the interpretation of them into the final report and value table is the research step NOT completed on Fable.

NOT completed on Fable, left for a Fable recheck before anyone relies on it:
- The non-human (rat/mouse/etc.) harvest work/step8_nonhuman.py was still running at the stop; its output is partial and NOT consolidated.
- Per-pair sourcing judgements (which single-protein gaps are genuinely uncovered vs. subunit-mismatch; whether GtoPdb/ChEMBL disagreements are real), the [P 11] class-statistic inputs, and reading of PMC full texts for single-protein gaps were NOT finished on Fable.
- One source read on the fallback model (PubMed full text PMC1448202, Han & Gu 2006, cocaine/amphetamine transporter KI) must be re-read on Fable; it only confirms values already curated in configs/drug_target_additions.csv.

== Note by the session (27 November 2026, 08:5x UTC) ==
The pass fell back from Fable 5.2 to Opus 4.8 at 08:45:42 UTC (first assistant message on Opus in its transcript) and
stopped, as its brief says. After the fallback it wrote the STOP entry above, report.md and values.csv. report.md was
renamed report.written_after_fallback_to_opus48.md (kept, not relied on). values.csv was a byte-identical copy of
work/values_database.csv (checked with cmp) and was removed; work/values_database.csv, written at 08:34 on Fable, stays.
The STOP entry's own statement that PMC1448202 (Han and Gu 2006) was read on the fallback model stands: re-read it on
Fable. A restarted Fable pass continues from Step 5 and reruns or finishes work/step8_nonhuman.py, whose output is
partial. The check this run gives item37h checks a stopped pass; a new check is owed after the restart.

== Note by the session (27 November 2026, about 08:55 UTC) ==
What the session had called fallbacks from Fable were, in every research agent where one occurred today, preceded by a
harness message that the agent's response "was stopped by a safety classifier". This pass was stopped that way. The
session does not restart a pass the classifier stopped, since a restart re-runs the content it stopped; the pass is
parked as it is, and the owner is told. Entries written after the stop are pointers only.
