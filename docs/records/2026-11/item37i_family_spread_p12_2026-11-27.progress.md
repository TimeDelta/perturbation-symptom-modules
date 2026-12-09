# Progress log: family_spread_p12 (Fable pass, 27 November 2026, model claude-fable-5-2)

Step 0 (07:5x). No predecessor log, report or saved pages in this directory; starting fresh.
Step 1. Read docs/preregistration.md sub-item 37i (lines 3117-3163), docs/item37_rulings_draft_2026-11-13.md
  section 22 ruling R4 (line 1852) and R2-R4 "still open" (line 1842-1845), and [R 6] (preregistration.md line 3161).
  What it showed: [P 12] = "The reduced weight itself comes from a sourced within-family affinity spread". R4: "A
  mechanism row on a family target becomes one class-level annotation at reduced weight. The weight is to come from a
  sourced within-family affinity spread". 130 of 260 drugs have such a row; 105 with every row of that kind.
  [R 6] (which of the 130 take the gate form) is the owner's, not sourced here.
  The ChEMBL cache data/raw/chembl/ (mechanisms.json, targets.json) is NOT on this machine. A copy of mechanisms.json
  is in the session scratchpad item14_chembl/. Next: find the 260-drug list and count family-target rows.
Step 2. The "260 drugs" are the v5 build's drug_entry_nodes.parquet (docs/records/2026-11/design_review_2026-11-20.md
  line 427: "260 drug nodes"); v5 is not on this machine, so the 130/105 counts cannot be re-measured here: OWED on v5.
  Proxy used and labelled as such: configs/centrally_acting_drugs.csv + mechanisms.json (scratchpad
  item14_chembl/mechanisms.json, 7,561 rows, fetched 24 Nov 2026 from the live ChEMBL API by item14_fetch_mech.py).
Step 3. read_public_page.py read https://www.ebi.ac.uk/chembl/api/data/target/CHEMBL2331043.json (200; saved
  pages/fdcbde0f3034fff2.txt): "Sodium channel alpha subunit", PROTEIN FAMILY. The ChEMBL REST API is readable by the
  reader. Running work/step1.py: target records for the 1,518 distinct target ids in mechanisms.json, in batches of 80
  (index of every fetch: work/fetch_index.jsonl; output work/targets.json).
Step 4. GtoPdb REST API tested with curl (ruled exception, key injected by the proxy; no key in any file):
  https://www.guidetopharmacology.org/services/targets/families?type=VGIC -> 200;
  /services/ligands/2623/interactions -> 200 (lidocaine, Nav1.5 first). GtoPdb answers. The GtoPdb download
  data/raw/gtopdb_2026/interactions.csv (version 2026.3.1, published 2026-10-12) is also on this machine.
  ChEMBL connector tools loaded (connector states ChEMBL v34; the project pins ChEMBL_37 - release difference to be
  stated beside every connector number).
Next: finish step1, then list multi-member targets with drug counts.
Step 5. ChEMBL connector get_bioactivity(CHEMBL12 diazepam, Ki, limit 15): 271 Ki records in total; returned e.g.
  document CHEMBL1127312 (J Med Chem 1994), rat recombinant GABA-A alpha1/3/5/6-beta2-gamma2 in HEK293, Ki 16 nM
  (a1b2g2, assay CHEMBL822941), 17 nM (a3b2g2, CHEMBL823756), 15 nM (a5b2g2, CHEMBL818508, target "Unchecked"),
  >10000 nM (a4b2g2 CHEMBL821655; a6b2g2 CHEMBL824042). Shows one-document, one-method, multi-member data exists.
  Each connector record is ~1.5 kB, so the bulk harvest is run through ChEMBL's own REST API with the reader (same
  database, live release) and the connector is used for cross-checks; connector says it serves ChEMBL v34.
Step 6. work/step1.py (full target records, batches of 80) timed out on batch 3 (transient, not a refusal); then the
  ChEMBL REST API answered HTTP 500 on every address incl. /status.json from ~07:53Z (service down, transient; not a
  refusal). To retry later. Switched step 1 to local files.
Step 7 (list of family targets, local, no network). work/step1c.py -> work/step1c_output.txt, work/family_rows_proxy.json.
  Inputs: data/raw/chembl_37/chembl_uniprot_mapping.txt ("# chembl_37 target list, 01/05/2026": target id, name, type,
  member accessions); scratchpad item14_chembl/mechanisms.json (7,561 rows); drug proxy = the 262 rows of
  configs/centrally_acting_drugs.csv with already_admitted True or verdict admitted, mapped CID/name -> ChEMBL id by
  data/raw/gtopdb_2026/ligand_id_mapping.csv and configs/chembl_parent_corrections.csv (253 mapped; 9 not: deprenyl,
  atogepant, bromazepam, eptinezumab, methamphetamine, opicapone, pentazocine, remimazolam, tetracaine).
  Result: 128 proxy drugs have >=1 mechanism row on a multi-member target (PROTEIN FAMILY / PROTEIN COMPLEX GROUP /
  PROTEIN COMPLEX / SELECTIVITY GROUP), 108 have only such rows. Registered v5 figures: 130 and 105 of 260. The proxy
  is NOT the v5 measurement; the v5 count per family is OWED.
  33 multi-member targets; biggest: GABA-A CHEMBL2093872 (26 drugs), Na channel alpha CHEMBL2331043 (23), D2-like
  CHEMBL2331075 (13), COX CHEMBL2094253 (10), L-type Ca CHEMBL2095229 (8), NMDA CHEMBL2094124 (6), opioid
  CHEMBL2095181 (5), alpha-2 CHEMBL2095158 (4), melatonin CHEMBL2094268 (4).
Next: affinity harvest. Try ChEMBL API again; meanwhile GtoPdb local interactions.csv for the same families.
Step 8 (GtoPdb, local download). work/gtop.py -> work/gtop_output.txt, work/gtopdb_spread.json. Source:
  data/raw/gtopdb_2026/interactions.csv, header "# GtoPdb Version: 2026.3.1 - published: 2026-10-12". Method: human
  targets only, target UniProt accession in the ChEMBL family's member list, single-subunit targets only, "Affinity
  Median" per ligand x member x affinity unit (pKi, pIC50, pKd, pEC50, pKB kept apart); spread = max - min over
  members, ligands with >= 2 members. "one PMID" = a PubMed id common to every member's row. Family-row drug = the
  ligand's ChEMBL id carries a ChEMBL mechanism row on that family target.
  Showed: family-row drugs with per-member values - GABA-A 8 (median range 0.45), D2-like 4 (0.42), COX 16 (0.78),
  L-type Ca 4 (1.18, no common PMID), opioid 4 (1.90), alpha-2 9 (0.50), melatonin 2 (0.80), orexin 4 (0.90),
  alpha-1 4 (1.00), MAO 2. Sodium channel: 0 family-row drugs (19 ligands in all, mostly toxins / selective tools).
  NMDA: 0 family-row drugs.
Next: ChEMBL harvest for the same families once the API answers; else the connector for the main families.
Step 9. ChEMBL REST API: answered 200 on /status.json once (~08:0xZ), then timeouts (activity.json with
  target__in + parent_molecule__in, 115 s, no page) and HTTP 500 again. ChEMBL connector
  get_bioactivity(CHEMBL79, CHEMBL4296): "500 from upstream API" (request id 7e65b521-daad-481c-a6f9-71e7cdea4bc1).
  Both ChEMBL routes are down for the same upstream reason; transient, not a refusal. Harvest script ready:
  work/chembl_harvest.py (per family: human single-protein member targets + subtype-defined complexes; Ki, IC50, Kd,
  EC50; fields activity id, assay id/type/description, document id/year/journal). Will retry.
Next: GtoPdb REST API cross-check of the local download values; then retry ChEMBL.
Step 10. GtoPdb REST API cross-check (curl, saved pages/gtopdb_api_ligand_{4192,516,7438}_interactions.json):
  flumazenil (ligand 4192) human pKi alpha1 9.1, alpha2 9.1, alpha3 9.0, alpha5 9.2, alpha6 6.8, PMID 30275042 -
  matches the local download (9.10, 9.05, 8.98, 9.22, 6.83). clonidine (516): pKi alpha2A "6.7 - 9.2", alpha2B
  "6.3 - 9.5", alpha2C "6.0 - 7.8" (PMIDs 9824686, 9605427, 9760042, 36101495) - the download holds these as
  High/Low with an empty Median, which the first run of work/gtop.py dropped. Fixed: a row with High and Low and no
  Median takes their midpoint and is flagged MIDRANGE (several papers pooled, so not one study). Re-ran;
  work/gtop_output.txt and work/gtopdb_spread.json replaced. A common PMID on a MIDRANGE row does not make it a
  one-study comparison.
Next: retry ChEMBL (API then connector).
Step 11. Wrote report.md sections 0-2 (work/write_report_a.py generates them from work/*.json). Next: ChEMBL retry.
Step 12. ChEMBL REST API back up at 08:03:10Z. Ran work/chembl_harvest.py over the 27 non-heteromer families
  (log work/chembl_harvest.log; one file per family work/chembl_act_<target>.json; every page saved under pages/ with
  address, time and SHA-256, indexed in work/fetch_index.jsonl). Query: activity.json, standard_type in Ki, IC50, Kd,
  EC50; target in (human single-protein targets of the family's member accessions + PROTEIN COMPLEX targets made
  only of member accessions); molecule in (molecule and parent ids of every ChEMBL mechanism row on the family
  target). Records: GABA-A 173, Na channel 79, D2-like 535, COX 526, L-type Ca 30, NMDA 36, opioid 350, alpha-2
  132, dopamine 36, T-type 51, MAO 303, adenosine 217, VGCC 5, orexin 64, topo II 33, alpha-1 180, PDE4 320, PDE3 0,
  alpha 76, Kv 5, 5-HT 13, D2&D3 10, AMPA 18, KCNQ 17, cholinesterases 486, GABA site 0, melatonin 213.
  Limit: human member targets only; rat/bovine tissue and rat recombinant assays (most GABA-A benzodiazepine binding,
  e.g. document CHEMBL1127312 seen through the connector in step 5) are not in this harvest.
Step 13. work/chembl_analyse.py -> work/chembl_spread.json, work/chembl_analyse_output.txt: one group = one parent
  drug x one document x one standard type x one assay type; spread = max - min of per-member median pChEMBL-scale
  value (9 - log10 nM); censored members widen the spread only as a lower bound (flagged); records with a
  data_validity_comment or a mutant/chimera assay description dropped.
Step 14. Connector cross-check (now up): get_bioactivity(CHEMBL79 lidocaine, CHEMBL4296 Nav1.7, IC50) returned 2 records, 29000 nM pChEMBL 4.54 (assay CHEMBL3119940, doc CHEMBL3112572 Eur J Med Chem 2014) and 16000 nM pChEMBL 4.80 (assay CHEMBL5224986, doc CHEMBL5223125 RSC Med Chem 2022). Agrees with the REST harvest. Next: write report sections 3-4 and summary.
Step 15 (STOP). The session banner now reports model Opus 4.8, a fallback from Fable. Per CLAUDE.md Models rule, research is stopped and reported, not finished on the fallback. Done and saved on Fable: report.md sections 0-2; work/family_rows_proxy.json, work/gtopdb_spread.json + gtop_output.txt, work/chembl_spread.json + chembl_analyse_output.txt, all pages/ with SHA-256 in work/fetch_index.jsonl. NOT finished: report.md sections 3 (ChEMBL per-family/per-drug tables and prose) and 4 (coverage/limits), and the final cross-source synthesis. A restarted Fable pass reads this log + the work/*.json and continues from here.

## Restarted pass (Fable, model claude-fable-5-2, 27 November 2026)
S1. Read whole: report.progress.md (steps 0-15), report.md (sections 0-2.1, 238 lines), and the check pass's
  check_run1_of_the_stopped_pass.md + .progress.md (it confirmed sections 0-2 and found 3 corrections: paracetamol
  flag, tranylcypromine flag, MAO family-row cell n=2 median 0.26; and 5 qualifications incl. rotigotine
  mixed radioligands and review PMIDs as "one study"). Model at start: Fable 5.2. Next: inspect work/ scripts and
  rerun chembl_analyse.py to a separate output and diff.
S2. Recheck of the predecessor's ChEMBL work (no re-harvest). (a) Reran work/chembl_analyse.py to
  work/s/chembl_spread_rerun.json and work/s/rerun_output.txt: byte-identical to work/chembl_spread.json and
  work/chembl_analyse_output.txt. (b) work/fetch_index.jsonl: 47 read pages, SHA-256 of every saved page equals the
  index; 3 unread entries are transient (timeout, HTTP 500), not refusals. All 3,908 records in
  work/chembl_act_*.json are identical to a record in a saved activity.json page. (c) Live spot-check through the
  reader: https://www.ebi.ac.uk/chembl/api/data/status.json (saved pages/29dc1fb09487a8d2.txt) and
  activity.json?activity_id__in=<50 ids, 2 random per family file, seed 20261127; ids in work/s/sample_ids.txt>
  (saved pages/7c286d74cc0d484f.txt, 08:46:05Z): 50 records returned, every harvested field equal to the live one.
  Next: connector spot-check; then own analysis script with flags by ChEMBL id and assay-method checks.
S3. Own analysis script work/s/analyse2.py on the saved harvest -> work/s/chembl_spread2.json,
  work/s/analyse2_output.txt. Same grouping as chembl_analyse.py (parent drug x ChEMBL document x standard type x
  assay type; member value = median of '=' values; censored member only widens as a lower bound) plus: project (proxy)
  flag by ChEMBL parent id (the predecessor's was by name); flag "a member measured in more than one assay"
  (rotigotine doc CHEMBL1129692: D2 in two radioligand assays pooled to 8.96); flag "radioligand named in the assay
  description differs between members" (regex, approximate); flag "every record potential_duplicate"; "strict" =
  no lower-bound and one assay per member. Group sources: 904 literature (src 1), 51 DrugMatrix (src 15, doc
  CHEMBL1909046), 10 src 37, 5 src 38, 3 PDSP (src 55), 1 src 65. ALL-group summary reproduces the predecessor's
  figures (differences <= 0.01 from rounding order). ChEMBL REST status page: "chembl_db_version": "ChEMBL_37",
  release date 2026-05-01 = the project's pin. Next: tables (work/s/tables.py), then connector spot-checks.
S4. Per-family and per-drug tables: work/s/tables.py -> work/s/table_family.md, work/s/table_drug.md (116 drug
  rows), work/s/chembl_groups.tsv (974 one-document groups with document, type, assay ids, activity ids, flags).
  Project flag now also maps through configs/chembl_parent_corrections.csv (rotigotine CHEMBL104383 -> CHEMBL1303,
  tranylcypromine CHEMBL313833 -> CHEMBL3989843). 60 of the 120 distinct proxy drugs on the 27 sourced families have
  at least one ChEMBL one-document group; none for L-type Ca, PDE3, Kv, T-type (project drugs), GABA site.
S5. ChEMBL connector spot-checks (connector states ChEMBL v34), all equal to the harvest: thioridazine CHEMBL479 x D4
  CHEMBL219 Ki: activity 7799976, 515 nM, pChEMBL 6.29, assay CHEMBL1909142 "DRUGMATRIX: Dopamine D4.2 radioligand
  binding (ligand: [3H] Spiperone)", doc CHEMBL1909046. Pregabalin CHEMBL1059 x CHEMBL1919 Ki: activity 22812944, 19
  nM, pChEMBL 7.72, assay CHEMBL4714156 "Displacement of [3H]-gabapentin from human Cav alpha2delta1 expressed in
  CHO-K1 cell membranes...", doc CHEMBL4706691 J Med Chem 2021, potential_duplicate 1 (same value in doc
  CHEMBL4823330). Diazepam CHEMBL12 x a1b2g2 CHEMBL2095172 Ki: activity 24843214, 14 nM, pChEMBL 7.85, assay
  CHEMBL5146040, doc CHEMBL5143601 Bioorg Med Chem Lett 2022. Naltrexone CHEMBL19019 x delta CHEMBL236 Ki (47
  records; read the one of doc CHEMBL1145844 by jq): activity 642013, 10.8 nM, pChEMBL 7.97, assay CHEMBL751262
  "...displacing [3H]CI-DPDPE radioligand", J Med Chem 2003.
S6. Reran work/step1c.py and work/gtop.py into work/s/rerun/: step1c_output.txt and gtop_output.txt byte-identical;
  family_rows_proxy.json and gtopdb_spread.json equal after sorting (set order only). Sections 0-2 also stand on the
  check pass (check_run1_of_the_stopped_pass.md): its 3 corrections are applied in this report.
  Next: GtoPdb REST spot-check of 3 ligands; cross-source comparison; then write.

== Note by the session (27 November 2026, about 08:55 UTC) ==
What the session had called fallbacks from Fable were, in every research agent where one occurred today, preceded by a
harness message that the agent's response "was stopped by a safety classifier". This pass was stopped that way. The
session does not restart a pass the classifier stopped, since a restart re-runs the content it stopped; the pass is
parked as it is, and the owner is told. Entries written after the stop are pointers only.
