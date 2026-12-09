# Progress log: check of family_spread_p12/report.md (Fable check pass, 27 November 2026, model claude-fable-5-2)

Step 0. No earlier check.progress.md or check.md. Read report.md (238 lines, sections 0, 1, 2, 2.1 only) and
  report.progress.md (steps 0-15). The report is UNFINISHED: its own log, step 15, says the pass stopped when its
  session fell back from Fable to Opus 4.8; sections 3 (ChEMBL tables) and 4 (limits) were never written. So the
  report holds no ChEMBL activity, assay or document value to check; its per-drug values are all GtoPdb's. The check
  covers what is in the report: quotations (section 0, 1, 2), the 33-row family list, the GtoPdb per-family and
  per-drug tables, and the arithmetic.
  Next: quotations against the repository files.
Step 1. Quotations, section 0 and 1, read in the repository checkout:
  - docs/preregistration.md line 3117 (37i heading): "A mechanism row on a protein-family target becomes one
    class-level annotation at reduced weight" - verbatim (the heading sentence continues ", and for a drug ..."). CONFIRMED.
  - docs/preregistration.md lines 3160-3161: "The reduced weight itself comes from a sourced within-family affinity
    spread, a sourcing effort the owner asked to start no earlier than 21 November 2026; it is `[P 12]`." CONFIRMED.
  - docs/preregistration.md lines 3161-3163, [R 6] wording. CONFIRMED verbatim.
  - docs/preregistration.md line 3150: "130 of the 260 drugs, 105 of them with every row of that kind". CONFIRMED.
  - docs/item37_rulings_draft_2026-11-13.md line 1852-1853, under "## 22. Rulings of 20 November 2026, late batch"
    (line 1847), R4. CONFIRMED verbatim.
  - data/raw/chembl_37/chembl_uniprot_mapping.txt line 1 "# chembl_37 target list, 01/05/2026". CONFIRMED.
  - data/raw/gtopdb_2026/interactions.csv line 1 "# GtoPdb Version: 2026.3.1 - published: 2026-10-12". CONFIRMED.
  - data/raw/chembl/ absent on this machine. CONFIRMED.
  Next: rebuild the family list independently.
Step 2. Family list (report section 1) rebuilt with my own script check_work/famlist.py from
  configs/centrally_acting_drugs.csv (262 rows with already_admitted True or verdict admitted),
  data/raw/gtopdb_2026/ligand_id_mapping.csv, configs/chembl_parent_corrections.csv,
  data/raw/chembl_37/chembl_uniprot_mapping.txt and scratchpad item14_chembl/mechanisms.json (7,561 rows, file dated
  24 Nov 00:06). Showed: 253 mapped, the same 9 unmapped; 128 drugs with any multi-member row, 108 with only such
  rows; 33 targets; every one of the 33 table rows (id, name, type, member count, drug count, drug list) identical.
  6 PROTEIN COMPLEX rows = the six assemblies named. Methamphetamine: mechanisms.json holds CHEMBL1200952 (parent
  CHEMBL1201201) on CHEMBL2363064 "Monoamine transporter inhibitor"; rulings draft line 681 names it. CONFIRMED.
  docs/records/2026-11/design_review_2026-11-20.md line 427: "260 drug nodes" on graph_full_neuronal_split_binders_drugs_v5.
  Next: recompute the GtoPdb tables from interactions.csv with an independent script.
Step 3. GtoPdb tables (report section 2 and 2.1) recomputed with my own script check_work/gt.py from
  data/raw/gtopdb_2026/interactions.csv (GtoPdb 2026.3.1), written from the report's stated method and not from
  work/gtop.py; output check_work/gt_mine.json. Showed: all 106 per-drug rows of table 2.1 identical (member values,
  spread, member count, common PMID, flags, ChEMBL id); spread = max - min of the displayed values holds in all 106;
  26 of the 27 per-family summary rows identical; the 27th (sodium channel, all ligands) has lower quartile 0.24 in
  the report against 0.25 here, a rounding-order difference (one spread is 0.265; the report rounds member values
  first, 0.26; I round the spread, 0.27). Not a correction.
  Observations for check.md: (a) the saved API page for flumazenil shows the alpha3 row carries two references,
  PMID 30275042 (Sieghart & Savic 2018, Pharmacol Rev, a review) and 20303942; a "reference common to all members"
  that is a review is not one experiment. (b) CHEMBL2109244 (GABA site) row is identical to the CHEMBL2093872 row
  because the member accessions overlap. To verify with the API.
  Next: GtoPdb REST API, two ligands per family, compared with the download.
Step 4. GtoPdb REST API (ruled exception: REST API on www.guidetopharmacology.org, key injected by the proxy, no key
  in any file), /services/ligands/<id>/interactions for 47 ligands, 1 request a second, all HTTP 200; saved
  check_pages/gtopdb_api_ligand_<id>_interactions.json, times and SHA-256 in check_pages/fetch_log.txt. Ligands: two
  per family (one where the report has one): 4192 3364 7295 941 4139 1909 2514 4488 7081 1663 9868 516 1356 7393 48
  90 2522 12648 5281 7266 407 413 2890 11648 503 488 5260 7372 517 7310 2416 2601 6602 6687, and for families with no
  per-drug row in 2.1: 10119 12644 (Na), 12050 (NMDA), 7724 12488 (VGCC), 7148 5167 (PDE3), 40 7351 (5-HT),
  966 11976 (D2&D3), 4249 4167 (AMPA). check_work/api_cmp.py compares each human member value (API gives 1 decimal;
  tolerance 0.05) and the common PMID. First run reported 32 misses: my own bug (target id -> gene symbol taken from
  non-human rows); fixed. Result: 256 member values compared, 0 not matching; common PMIDs all equal.
  No text addressed to an AI assistant in any page. The API and the download are two renderings of one source
  (GtoPdb), so this confirms transcription, not the underlying measurement.
  Next: what the common references are (review or primary), then ChEMBL connector on a few values as an independent
  source.
Step 5. Independent source: ChEMBL. check_work/chembl_match.py looks up each of the 106 rows of table 2.1 in the
  ChEMBL REST harvest the report's pass saved (work/chembl_act_<target>.json, pages under pages/ with SHA-256 in
  work/fetch_index.jsonl, fetched 27 Nov 2026 08:03Z from www.ebi.ac.uk/chembl/api/data/activity.json; human member
  targets only): same molecule, same standard type, same member target, value within 0.06 log units, all members in
  one ChEMBL document. Output check_work/chembl_match_output.txt. Showed: 19 rows matched on every member in one
  document (flumazenil, alprazolam, diazepam, triazolam pKd; ropinirole, rotigotine; indomethacin, ketoprofen,
  mefenamic acid, naproxen, oxaprozin, suprofen; apraclonidine, lofexidine, mirtazapine pIC50; ramelteon;
  suvecaltamide; ibudilast; rivastigmine), 38 rows matched on some members.
  ChEMBL connector (states ChEMBL v34), live: lofexidine CHEMBL17860 x CHEMBL1867: activity 8056273, Ki 4.365 nM,
  pChEMBL 8.36, assay CHEMBL1960286, document CHEMBL1955818 (Bioorg Med Chem 2012) = GtoPdb 8.36. Rotigotine
  CHEMBL1303 x CHEMBL217 (D2): activity 863324 Ki 0.06 nM pChEMBL 10.22, assay CHEMBL670173 "competition for
  [3H]N-0437 binding on Dopamine receptor D2L", document CHEMBL1129692 (J Med Chem 1996) = GtoPdb 10.22; the SAME
  document has activity 863321 Ki 20 nM pChEMBL 7.70, assay CHEMBL670536 "competition for [3H]spiperone binding on
  Dopamine receptor D2L". Suvecaltamide CHEMBL1684950 x CHEMBL4641: activity 16671003 IC50 1.2 nM pChEMBL 8.92,
  assay CHEMBL3855331, document CHEMBL3853331 (J Med Chem 2016) = GtoPdb 8.92.
  PubMed connector, metadata for PMID 2551039, 19054552, 30275042, 8632757: 30275042 is typed "Review" (Sieghart &
  Savic, Pharmacol Rev 2018, doi 10.1124/pr.117.014449); 19054552 is two randomised clinical trials of tasimelteon
  (Rajaratnam et al., Lancet 2009, doi 10.1016/S0140-6736(08)61812-7), abstract holds no binding value; 2551039
  (Pritchett et al., Science 1989, doi 10.1126/science.2551039) abstract: "There were no significant differences in
  the binding of clonazepam, diazepam, Ro 15-1788, or dimethoxy-4-ethyl-beta-carboline-3-carboxylate (DMCM) to all
  three recombinant receptors." The PubMed connector's result carries a notice addressed to the tool's user (cite
  PubMed, include DOIs); reported to the session, DOIs are given as ordinary citation.
  Next: rotigotine D3/D4 radioligands; partial matches per family.
Step 6. Rotigotine (largest D2-like spread in the report, 2.96; GtoPdb ligand 941): the ChEMBL harvest
  (work/chembl_act_CHEMBL2331075.json) holds, in document CHEMBL1129692 (J Med Chem 1996), activity 863324 D2 Ki 0.06
  nM (assay CHEMBL670173, "[3H]N-0437 binding on Dopamine receptor D2L"), activity 863321 D2 Ki 20 nM (assay
  CHEMBL670536, "[3H]spiperone binding on Dopamine receptor D2L"), activity 863322 D3 Ki 3.99 nM (assay CHEMBL675667,
  "[3H]spiperone"), activity 863323 D4 Ki 55 nM (assay CHEMBL670689, "[3H]spiperone ... D4.2"). GtoPdb's D2 value is
  the agonist-radioligand one, its D3 and D4 values the antagonist-radioligand ones; on [3H]spiperone alone the three
  are 7.70, 8.40, 7.26, spread 1.14. The report's 2.96 is GtoPdb's figure correctly transcribed but is not a
  same-assay comparison. GtoPdb download: DRD2 and DRD3 cite PMID 12086487, DRD4 PMID 8863800.
Step 7. Flags of table 2.1 checked by identifier (check_work/flags.py). Two errors:
  (a) paracetamol (GtoPdb 5239, CHEMBL112) carries no "project drug (proxy)" flag, but it is the project's
  acetaminophen, which table 1 lists under Cyclooxygenase (the flag was set by name match).
  (b) tranylcypromine (GtoPdb 5281, CHEMBL313833) is flagged "not a ChEMBL family-row drug"; the repository's
  configs/chembl_parent_corrections.csv row for CID 5530 gives cache ids CHEMBL313833;CHEMBL3989698 and correct
  parent CHEMBL3989843, and mechanisms.json holds CHEMBL3989698 (parent CHEMBL3989843) on CHEMBL2095205 "Monoamine
  oxidase inhibitor"; table 1 lists tranylcypromine under Monoamine oxidase. So it is a family-row drug, and the
  summary cell "Monoamine oxidase, family-row drugs: n=1, 0.49 (0.49-0.49)" becomes n=2, median 0.26 (0.02-0.49).
  Labelled ligands [3H]melatonin and [3H]prazosin share the drug's ChEMBL id and are counted among "family-row
  drugs" (melatonin n=5 and alpha-1 n=10 include them); stated by the n rule, noted.
  Clonidine API strings "6.7 - 9.2", "6.3 - 9.5", "6.0 - 7.8" confirmed in both saved pages.
  Next: write check.md.
Step 8. check.md written (sections 0-8). Check complete.
