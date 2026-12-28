# Progress log: curation pass for per-protein enzyme pH optima (28 December 2026)

Class: record (progress log of a Fable pass, Fable 5.2). Appended after every source read, fetch or measurement.
Report: `curated_enzyme_ph_optima_2026-12-28.md`. Draft table: `configs/curated_enzyme_ph_optima_draft.csv`.
Scratch: `data/raw/curated_enzyme_ph_optima_2026-12-28_work/` (not in git). Saved pages: `data/raw/public_pages/`.

- Step 0 (28 Dec). Model checked: Fable 5.2. Read `CLAUDE.md`, the 27 December record in full (sections 0-12).
  Container is fresh: `data/raw/` did not exist; `data/` held only `brenda/` and `releases/`. Next: decision rows
  9.135, 9.170, 9.191; `docs/data_sources.md` rows; the fetch pins; then fetch Human-GEM v2.1.1 `genes.tsv`.
- Step 1 (14:45-14:48 UTC). Read rows 9.135, 9.170, 9.191 of `docs/open_decisions.md`, the BRENDA/SABIO-RK/UniProt
  rows of `docs/data_sources.md`, and the head and section 8 of `ph_optimum_curation_9135_2026-12-08.md` (the earlier
  tranche of 29 proteins, 43 rows; it read BRENDA's public pH Optimum tables page by page at
  `www.brenda-enzymes.org/all_enzymes.php?ecno=<EC>&table=pH_Optimum`, "which its robots file allows").
  Fetched, all saved under `data/raw/public_pages/curated_enzyme_ph_optima_2026-12-28_pages/` with `.json` beside:
  - Human-GEM v2.1.1 `genes.tsv` (raw.githubusercontent.com, tag v2.1.1) -> `data/raw/Human-GEM/model/genes.tsv`,
    SHA-256 `3d56ce634b26f7d327702e0bee2b309533e9e4b75435b9d2b063af8238ccf0e4` = the pin. 2,870 genes, 2,861 distinct
    values of `geneUniProtID`, 4 of them holding two accessions.
  - UniProt reviewed entries with a pH-dependence comment, all organisms (stream of section 11 of the 27 Dec record
    with `temp_dependence` added to the fields) -> `c0eb45aac008f2ff.txt`, SHA-256 `c0eb45aa...3d5d4b`, 7,759,039 B.
    Release header: 2026_04 (04-November-2026).
  - UniProt reviewed human proteome with EC, pH comment, location -> `f2e33535db14639c.txt`, SHA-256 `f2e33535...`.
  - EpHod `pHopt_data.csv` (Zenodo 14252615) -> `6c2ce7f68e28e413.txt`; SHA-256
    `6c2ce7f68e28e4130904a96fc071dbf7fe78e090bd1e408408038f01fa75a3e9`, **identical** to 27 December. README
    `d430f324...` identical too.
  - OED 1.0.0 gzip -> `5cfc32cbffceb25b.txt`, SHA-256 `5cfc32cb...654060`, identical to 27 December; API description
    `68cd4ef0...` identical.
  - `zenodo.org/api/records/14252615`: REFUSED by robots (not routed around; the licence sentence of the deposit is
    therefore not re-read by this route - try the record's HTML page next).
  - Graph release on disk: `data/releases/v0.5` (created 2026-12-15, commit 80274838): 12,718 protein nodes, 2,860 of
    them `in_metabolic_layer`; 2,851 Human-GEM accessions match a protein node's `uniprot_entry`.
  Next: recompute the candidate set (step 1 of the brief).
- Step 2 (14:48). Candidate set recomputed on Human-GEM v2.1.1 by `build_candidates.py` (scratch). Universe: the
  2,863 distinct UniProt accessions of `genes.tsv` (2,870 genes; 2,859 found in the reviewed human proteome file).
  UniProt pH comment: 262 proteins (265 comment blocks; optimum parsed for 251; evidence ECO:0000269 on 253 blocks,
  ECO:0000305 on 4, none on 8; 256 blocks carry a PMID). EpHod: 512 proteins (all `Homo sapiens` rows). Both: 73.
  Union: **701 of 2,863 (24.5%)**; EpHod-only: **439**. (27 Dec on v2.0.1: 700 of 2,839; 438.) OED: 349 universe
  proteins, 5,569 rows, 171 of them with neither a UniProt comment nor an EpHod row (OED holds assay pH, not optima).
  Exact values among the 439 EpHod-only: 7.0: 26; 7.2: 17; 7.4: 66; 7.5: 86 (7.4+7.5 = 152, as on 27 Dec); 8.0: 28.
  At 0.1 resolution: 7.4: 83; 7.5: 105 (188 of 439, 43%); 7.2: 25; 7.0: 27. 106 EpHod-only values carry more than
  one decimal (e.g. P21673 7.47), i.e. EpHod's value is an average over several BRENDA rows, so "exactly 7.4 or 7.5"
  undercounts the signature. UniProt first parsed optimum at 7.4-7.5: 31 of 251 (12%). Outputs in scratch:
  `universe.csv`, `uniprot_human_gem_ph_comments.csv`, `ephod_human_gem.csv`, `oed_human_gem.csv`,
  `value_histogram_0p1.csv`.
- Step 3 (14:49). SABIO-RK: `https://sabiork.h-its.org/robots.txt` answers 200 with "User-Agent: *" / "Disallow: /"
  (plus an ASCII drawing of a robot saying "Read my shiny robot txt!", no instruction). The reader refused
  `sabiork.h-its.org/sabioRestWebServices/searchKineticLaws/sbml?q=UniProtKB_AC:P21673`. **REFUSAL, respected**; the
  pacing rule only lifts a crawl delay, not a disallow. Second source for the same data type: OED (built from
  BRENDA and SABIO-RK), on disk.
- Step 4 (14:49). Zenodo record page `https://zenodo.org/records/14252615` read -> `a5403cfc408d2065.html`
  (SHA-256 `a5403cfc...f76bd`): "Published June 6, 2023 | Version v2", "Rights License Creative Commons Attribution
  4.0 International". (Sentence recorded; the licence cell is an Opus step.)
- Step 5 (14:48-). BRENDA's **public pH Optimum table pages** (not the gated download): robots file read 28 Dec,
  "User-agent: *", "Crawl-delay: 2", "Disallow: /taxonomy2" - the table and literature pages are allowed. Test page
  `all_enzymes.php?ecno=2.3.1.57&table=pH_Optimum` -> `brenda/caca8399d8a38e65.html`; it states "Release 2026.1
  (March 2026)" and gives per row: value, organism, UniProt accession(s), commentary (e.g. "assay at", "determined by
  pH activity profile"), literature id. For P21673 (EpHod 7.47): human rows 7.2 "assay at" (lit 660954) and 8
  "determined by pH activity profile" (lit 685168). A literature page (`literature.php?e=2.3.1.57&r=685168` ->
  `brenda_lit/00363b4e5a879401.html`) gives the citation, a PubMed link (17516632), and the pH Range row.
  Background job started 14:49: `fetch_brenda_tables.sh`, 524 EC numbers (382 of the EpHod candidates, 142 more of
  the UniProt-commented proteins), 3 s pause + reader, index in scratch `brenda_index.jsonl`; parser
  `parse_brenda.py` -> `brenda_ph_optimum_rows.csv`.
  Next: while it runs, write report section 1; then the BRENDA-commentary census of every EpHod candidate.
- Step 6 (14:50-14:52). Sample drawn BEFORE any BRENDA row or paper was read for it: `draw_sample.py`, seed 20261228
  (+0, +1, +2 per stratum), 20 proteins each from A = EpHod-only at exactly 7.4/7.5 (152), B = EpHod-only elsewhere
  (287), C = UniProt comment with a parsed optimum (251). List in scratch `sample.csv`.
  A: Q712K3 Q16647 Q99943 O95340 Q96HD9 Q96PD7 Q96GX9 Q7L266 P16930 P19440 P50226 P37058 Q86VF5 P36537 O15382 O00762
  P52888 Q15738 P49427 Q9H553. B: P33316 Q16878 P21980 Q9GZT4 P22309 P08294 O60476 Q9NSU2 Q9HA47 P19835 O75936 P00374
  Q6E213 Q9BXR0 P20132 Q6ZQW0 Q92830 P49888 Q9UBX1 P00915. C: Q9BPX1 P11908 Q8IWA5 Q9NUN7 Q86VW1 Q9NPH2 Q96FL8 Q9Y6L6
  P19801 Q96AB6 P07711 Q9NZK7 Q9BZM2 Q96NT5 Q14542 Q7Z5Q5 Q9NP73 Q7Z4W1 O95544 P15586.
- Step 7 (14:52-15:05). Literature tooling: `epmc.py` (Europe PMC REST, 1 request/s, 3 attempts on 429/500/503,
  each answer saved with SHA-256 under `.../epmc/`, index `epmc/index.jsonl`), `lit_extract.py` (abstract + full-text
  pH sentences), `crossref_licence.py` (records Crossref licence entries; recording only - verification is Opus's).
  `www.jbc.org/article/.../fulltext`: REFUSED by robots (the publisher's site). Europe PMC `fullTextXML` answers 500
  for PMC author manuscripts (PMC4589871, PMC3085321, PMC2519682; transient by rule, retried 3 times each).
  Crossref entries recorded: 10.1016/s0021-9258(18)82187-1 (vor, CC BY 4.0, start 2020-10-20; `crossref/7574ff966e09bd58.txt`),
  10.1074/jbc.m110703200 (vor CC BY 4.0, 2020-09-27; `fde519e5ecd3d3db.txt`), 10.1074/jbc.275.8.5785 (vor CC BY 4.0,
  2020-10-08; `4c3759e643cfb6de.txt`). api.crossref.org answered 429 for 10.1074/jbc.m203883200, .m604317200,
  .273.8.4478, .m102818200, .m312078200: TO REPEAT (not a refusal). Europe PMC's own record gives licence "cc by" for
  each of these JBC articles. NOTE: two JBC texts (m604317200, m203883200) were read through Consensus before their
  Crossref entry was in hand; the entries are owed and flagged for the session.
  Stratum C readings so far (UniProt sentence -> what the primary says; route):
  - P11908 PRPS2 "Optimum pH is 7.5" (PMID 8387514). Consensus passages of the JBC text: "PRSII was most active at
    pH 7.4 and possessed only 41% of maximal activity at pH 8.8"; the 7.5 is from "Optimum activity at pH 7.5 was
    obtained at a Pi concentration of 40-50 mM", a Pi statement at the assay pH. OPTIMUM of the human protein, true
    value 7.4, UniProt off by 0.1.
  - Q7Z4W1 DCXR "Optimum pH is 7.0" (PMID 11882650). Consensus passages: "These activities decreased by increasing the
    pH from 5.8 to 9.0 and exhibited about 40% of their maximum at pH 7.0" (diacetyl reduction, five species incl.
    human); kinetics "pH 7.0". 7.0 is NOT the optimum of the reductase direction; CONTRADICTED/assay pH unless the
    dehydrogenase direction peaks at 7.0 (to check with one more query).
  - Q9NZK7 PLA2G2E "7-9" (PMID 10681567): "its optimal activity was detected within pH 7-9 (Fig. 3C)". OPTIMUM (range).
  - Q7Z5Q5 POLN "8.8" (PMID 16787914): "The optimal pH was 8.8, the same as POLQ (5) (data not shown)". OPTIMUM.
  - Q86VW1 SLC22A16 "8.5 for carnitine uptake" (PMID 12089149): "The rate of CT2-specific transport gradually
    increased as the pH was increased from 5.5 to 8.5." EDGE OF TESTED RANGE, monotone; not an optimum (transporter).
  - Q8IWA5 SLC44A2 "8.5" (PMID 33789160; full text PMC8081925, `epmc/2367a22912718f58.txt`): "reduced when
    extracellular pH was lowered from 7 to 5.5 and stimulated when pH was increased to 8.5"; buffers "pH 5.5-8.5".
    EDGE OF TESTED RANGE; measured in fibroblasts (CTL1+CTL2 and CTL1-deficient), ethanolamine transport.
  - Q9NUN7 ACER3 9.5 (PMID 11356846), abstract: "aPHC had a pH optimum of 9.5". OPTIMUM (abstract).
  - Q9NPH2 ISYNA1 8.0 (PMID 15024000), abstract: "Activity of the recombinant human MIP synthase purified from
    Escherichia coli was optimal at pH 8.0 at 37 degrees C". OPTIMUM (abstract).
  - Q9BZM2 PLA2G2F 7-8 (PMID 11112443), abstract: "maximally active at pH 7-8". OPTIMUM (abstract).
  - Q9NP73 ALG13 7.0 (PMID 36200043; full text PMC9527342 `epmc/38158f299226437b.txt`): "the optimum pH and reaction
    temperature were 7.0°C and 37°C, respectively" (sic), buffers at whole pH units 4-10. OPTIMUM (ALG13/14 complex).
  - Q14542 SLC29A2 5.5 urate (PMID 40367900), abstract: "quite efficient at an acidic pH of 5.5 ... the uptake
    activity decreased with increasing pH". Lowest pH tested unknown from abstract; likely EDGE. Transporter.
  - Q96NT5 SLC46A1 4.0-5.5 (PMIDs 17129779, 17475902), abstracts: acidic pH transport, "absent at near-neutral pH";
    optimum range not in abstract. Transporter. PARTLY supported.
  Not yet resolved in C: Q9BPX1 (no PMID on the comment), Q96FL8, Q9Y6L6, P19801, Q96AB6, P07711, O95544, P15586.
  BRENDA job at 121 of 524 pages. Next: finish C; then census when BRENDA job ends.
- Step 8 (15:05-15:12). More of stratum C.
  - Q9BPX1 HSD17B14 "8.5 to 9.0" (no evidence tag on the comment; UniProt flat file `uniprot_entries/` read, refs with
    BIOPHYSICOCHEMICAL PROPERTIES: PMID 38944119 and 17067289). Full text PMC11293516 (`epmc/5166569b1cd4c393.txt`,
    CC BY per Europe PMC): "the human enzyme exhibited the highest activity in the pH range from 8.5 to 9.0, with a
    decrease at higher pH values". OPTIMUM (L-fucose dehydrogenase activity).
  - Q96AB6 NTAN1 "6.0-7.5" (PMID 21375249, PMC3085321 author manuscript; Europe PMC fullTextXML 500 three times; read
    through the PubMed connector's full-text tool at about 15:10, text not saved byte for byte - the tool returns it
    to the session only): "the enzyme exhibited an activity optimum between pH 6.0-7.5, followed by a sharp decline in
    activity at alkaline pH"; buffers "Bis-Tris, pH 6.0-6.5, 50mM Tris-HCl, pH 7.0-8.5, or 50mM CAPSO, pH 10", so 6.0
    is the lowest pH tested. OPTIMUM (plateau, lower edge untested). doi 10.1021/bi101832w.
  - P19801 AOC1 "7.2" (PMID 12072962), abstract only: "The pH dependence of k(cat) for putrescine oxidation gives two
    apparent p K(a) values at 6.0 and 8.2." A bell between 6.0 and 8.2 peaks near 7.1; consistent with 7.2, the
    stated optimum itself not seen. OPTIMUM (abstract, indirect).
  - Q9Y6L6 SLCO1B1 "6.5 with prostaglandin E2 and L-thyroxine" (PMID 19129463), abstract only: "a low extracellular pH
    stimulated transport activity". Direction only; 6.5 is one tested pH, no optimum shown at this level. UNCLEAR/EDGE.
  - P07711 CTSL (4 PMIDs), O95544 NADK (11594753), P15586 GNS (1463457), Q96FL8 SLC47A1 (3 PMIDs): abstracts carry no
    optimum; full texts not obtained (EMBO J PMC305660 and Biochem J PMC1132044 not served by Europe PMC; BBRC, PNAS,
    Biochem Pharmacol closed). NOT RESOLVED at this pass.
  The PubMed tool's whole-article answers are too large to use for every paper; from here closed papers are read by
  abstract, and JBC (CC BY at Crossref) by Consensus passages.
- Clock note (15:07 UTC by `date -u`): the step times written above for steps 7 and 8 run a few minutes ahead of the
  machine clock; the `requested_at` stamps in the `.json`/index files beside each saved page are the true times.
- Step 9 (15:07). `census.py` written and run on the 182 BRENDA tables read so far (INTERIM, not a result): human
  rows 1,049, 60% "assay at"; human rows carrying a universe accession 671, **553 (82%) "assay at"**, 118 stated;
  304 rows list several accessions. EpHod's value equals the mean of ALL BRENDA 2026.1 rows for the accession within
  0.05 for 267 of 290 proteins: EpHod averaged assay-at rows into its "optimum". Exactly-7.4 rows: 11 stated / 200
  assay; exactly-7.5: 10 / 151. Commentaries such as "activity assay", "kinetic assay" also mark assay pH and are not
  caught by "assay at" - to list once all pages are in. Final numbers after the page job ends (about 15:45).
  Next: write report sections 1-2 while the job runs.
- Step 10 (15:08-15:20). The committed BRENDA subset `data/brenda/brenda_2026_1_human_regulation_subset.json.gz`
  (SHA-256 `3f98badf...b9fd5`, release 2026.1, 1,806 EC entries) read: keys are `protein`, `inhibitor`, `ki_value`,
  `activating_compound`, `cofactor`, `metals_ions`, `ic50_value`, `reference`; **no `ph_optimum`/`ph_range` field**.
  Its `reference` blocks carry PMIDs but under per-EC local ids ("32"), not the global literature ids the pH Optimum
  pages show (685168), so it cannot map a pH row to its paper. Nothing usable for this pass.
- Step 11. Report section 1 written. The 14 EC tables of sampled proteins not yet reached by the job were read
  directly (same reader, 4 s apart). BRENDA rows for all 40 sampled EpHod-only proteins listed (scratch
  `brenda_rows_universe.csv`):
  A (20, EpHod exactly 7.4/7.5): every one has BRENDA 2026.1 accession rows and **every row is "assay at"** (19) or
  "kinetic assay" (PTGIS Q16647, lit 702350). 0 of 20 has a stated optimum row.
  B (20): only assay-at rows for 15 (DUT, CDO1, TGM2, SRR, UGT1A1, SOD3, TREX1, UCK1, CEL, BBOX1, DHFR, AWAT2,
  SULT1E1, KAT2A; SDS has "assay at" 8 + "activity assay" 8.3). A non-assay row for 5: MAN1A2 O60476 ("6 - 6.5
  isoform ManIC" and "6.5 - 7 isoform ManIA2", both rows list Q9NR34;O60476, lit 715684), QTRT1 Q9BXR0 (7.3 assay at;
  7.8 "-" lit 758889), IDO2 Q6ZQW0 (6.5 "-" and 7.5 "-", both rows two accessions, lit 741581), CTSF Q9UBX1
  ("5.2 - 6.8" "-", lit 137262), CA1 P00915 (five assay-at rows; 8 "immobilized enzyme", lit 749204).
- Step 12. `brenda_lit.py` written; 15 BRENDA literature pages read (index scratch `brenda_lit_index.jsonl`, pages
  under `.../brenda_lit/`): 715684 = PMID 21450520; 758889 = 30149595; 741581 = 24875753; 137262 = 9822672;
  749204 = no PMID (Al-Dhrub et al. 2017, Process Biochem 57:95-104); 702350 = 19187034; 730835 = 24367089;
  707482 = 19839645; 487204 = 9461603; 754228 = 29290764; 741585 = 25261132; 704657 = 20106978; 745774 = 26912083;
  678411 = 16580895; 687636 = 17848562.
  Primary readings:
  - QTRT1 7.8 (PMID 30149595, FT PMC6165067 `epmc/4fd60f7edc671266.txt`, CC BY): the paper's four pH sentences are
    purification buffers ("50 mM HEPES pH 7.5") and "crystallization condition (100 mM Tris pH 7.8, 200 mM KBr ...)".
    **BRENDA's uncommented 7.8 is the crystallization buffer: NOT an optimum and not an assay pH.** So an
    uncommented BRENDA row is not safely an optimum.
  - CTSF 5.2-6.8 (PMID 9822672, AB): "The protease had a broad pH optimum between 5.2 and 6.8." OPTIMUM (range).
  - MAN1A2 6.5-7 (PMID 21450520, AB): "The properties including optimal temperature, optimal pH, and substrate
    specificity of the purified enzymes were investigated"; value not in abstract. OPTIMUM measured, value as BRENDA
    reads it; EpHod's 6.5 is the mean of both isoforms' rows (ManIC is MAN1C1 Q9NR34, not this protein).
  - IDO2 (PMID 24875753, AB): abstract has no pH sentence; two values, two accessions, which is whose is not shown.
    UNRESOLVED.
  - CA1 8 "immobilized enzyme" (no PMID; Process Biochem 2017): a preparation on magnetic nanoparticles. UNRESOLVED,
    and not the free enzyme in any case.
  - SOD3 "7.4 - 9 assay at" (PMID 26912083, FT PMC4794606 `epmc/ddf34a1742b4e759.txt`, CC BY-NC-SA): 14 pH sentences,
    none on an optimum. ASSAY pH confirmed.
  - ACY3 7.5 "assay at" (PMID 29290764, FT PMC5743706 `epmc/87a493d9d0c2852f.txt`, CC BY-NC): 6 pH sentences, all
    buffers ("50 mM Na-phosphate buffer, pH 7.5"). ASSAY pH confirmed.
  - AGPAT1 (9461603), SRR (20106978), DUT (17848562): JBC, Europe PMC licence "cc by"; Consensus passage search for
    "pH optimum or pH dependence of activity" returned no such passage in any of the three (returned passages are on
    kinetics and assays). Weak confirmation of "assay at" (CP, absence in a passage search, not a full reading).
    Crossref entries for these three DOIs still owed (429 earlier).
  - PTGIS, APIP, ASRGL1, CDO1, SDS: abstracts carry no pH sentence; full texts closed or PMC author manuscripts.
    NOT CHECKED against the primary.
  Next: when the page job ends, final census; literature pages for every stated row; then the draft table.
- Step 13 (15:20-15:26). `sample_ledger.csv` (scratch) now holds all 60 sampled proteins with outcome, evidence level
  (FT full text, CP Consensus passages, PM PubMed tool, AB abstract, BC BRENDA commentary only, BR a BRENDA row from a
  different paper), PMID, verbatim and note; `reliability.py` computes Wilson intervals from it. `build_table.py`
  written and tested on partial pages. Literature-page job for every non-assay human row started (`lit_job.py`).
  Report section 2 written. All 342 BRENDA table pages saved so far carry "Use of this online version of BRENDA is
  free under the CC BY 4.0 license. See terms of use for full details. Release 2026.1 (March 2026)"; none carries
  text addressed to an AI assistant (pattern scan).
  DCXR second passage query (Consensus, same DOI): no optimum at 7.0 found. BRENDA tables of 3.4.22.15, 2.7.1.23,
  3.1.6.14, 1.1.1.10, 1.4.3.22 read for the unresolved C enzymes, with 8 literature pages:
  - DCXR: BRENDA row "7 | Q7Z4W1 | assay at | 656049" and 656049 = PMID 11882650, the paper UniProt cites: BRENDA
    reads UniProt's "optimum" as an assay pH. ASSAY pH, two readings agree.
  - CTSL: BRENDA rows 5.5 (753545 = PMID 26306868) and 5.5 - 6 (682723 = PMID 18221013), papers UniProt does not
    cite. OPTIMUM supported by a second database's rows from different papers (BR).
  - GNS: BRENDA "4.8 | substrate O-(alpha-2-sulfamino glucosamine 6-sulfate)-(1-4)-L-idose" (135580 = PMID 3689315),
    "4.2 - 6 depending on substrate structure"; 5.6 recombinant (774374 = PMID 33320673). OPTIMUM, substrate-dependent (BR).
  - NADK: BRENDA reads the same paper (641193 = PMID 11594753) as 7.8; UniProt 7.5. UNRESOLVED (0.3 apart).
  - AOC1: BRENDA's accession row is "7.2 assay at" from PMID 19764817 (same laboratory). Kept as optimum on the
    pKa pair of the abstract, flagged.
  Crossref entries now recorded also for 10.1074/jbc.273.8.4478, .m102818200, .m706230200 (each: vor, CC BY 4.0,
  start 2020); still 429: .m203883200, .m604317200, .273.7.4096?, .m109.050062?, .273.48.32000 (see
  `crossref_retry.log`); to repeat.
- Step 14 (15:39). **BRENDA table job finished: 524 EC numbers (+5 read directly), every request answered, 0 refused.**
  505 EC numbers have at least one row; 24 pages hold no pH Optimum row. FINAL CENSUS (`census.py`, commentary
  containing "assay" = assay row): all rows 14,363; human rows 2,511 (58% assay); human rows naming a universe
  accession 1,243, **980 assay (79%), 263 stated**; 457 list several accessions; 577 universe proteins have any such
  row, 151 a stated one. The 512 EpHod candidates: **only assay rows 391 (76%)**, mixed 47, only stated 63, no
  accession row 11. EpHod-only (439): 351 / 30 / 47 / 11. EpHod-only at exactly 7.4/7.5 (152): **143 only assay
  (94%)**, 2 mixed, 6 only stated, 1 none. EpHod-only elsewhere (287): 208 (72%) / 28 / 41 / 10. EpHod's value
  equals the mean of all current BRENDA rows of the accession within 0.05 for 462 of 501. Exact-value rows: 7.0: 21
  stated / 65 assay; 7.2: 0 / 39; 7.4: 13 / 312; 7.5: 20 / 223; 8.0: 22 / 94. New candidates (a stated row, no EpHod
  row, no UniProt comment): 16; union UniProt comment or BRENDA stated row: 355 proteins.
  Agreement with UniProt's parsed optimum on the 71 proteins with both: EpHod RMSE 0.72 overall; **0.78 where
  BRENDA's rows are all assay rows (n=39), 0.34 where all are stated (n=16)**; mean of stated rows against UniProt
  RMSE 0.36 (n=32), mean of assay rows against UniProt RMSE 0.90 (n=55).
- Step 15 (15:40-15:50). Stratum D drawn after the census (`draw_sample_d.py`, seed 20261228+3): proteins with a
  non-assay, single-accession, numeric BRENDA row and no UniProt comment; population 71 proteins (94 rows); 20 drawn,
  one row each. 17 literature pages and abstracts read; GDA and ENPP7 by Consensus passages (JBC, cc by at Europe
  PMC, Crossref owed); OAT by the open review PMC5372011; HACL1 PubMed tool returned no full text. Outcomes in
  scratch `stated_row_ledger.csv`: optimum of the human protein 4 (CTSF AB, GCLC AB, OAT review FT, GDA CP); not an
  optimum of the human protein 3 (QTRT1 crystallisation buffer FT; FMO3 two-point comparison 8.4 vs 7.4 AB; TPI1 a
  review's general sentence attached to many organisms); unresolved 13 (abstracts silent, texts closed).
  Jobs chained in the background: literature pages for all 170 stated-row papers, then the 692 remaining universe
  EC numbers (`fetch_brenda_tables_rest.sh`).
  Next: build the draft table; write report sections 3-8.
- Step 16 (15:43-15:50). Report sections 3 (the screen) and 4 (the sample, with Wilson intervals) written.
  Reliability figures as of this step: A 0/20 optima (0-16%); B 2/20 (3-30%), 2/19 of resolved; C 12/20 (39-78%),
  12/17 of resolved; C enzymes 12/13 of resolved (67-99%); C transporters 0/4; D 4/20, 4/7 of resolved (25-84%).
  40 UniProt-optimum proteins have a BRENDA assay row at a value inside the UniProt optimum; their 85 literature
  pages are being read to see whether BRENDA marks the SAME paper as assay pH (the DCXR pattern).
- Step 17 (15:46-15:52). Literature-page job for the stated rows finished ("LITDONE"); the job for the 692 remaining
  universe EC numbers started at about 15:46 (`fetch_brenda_tables_rest.sh`, index lines after "DONE"). Parser
  check: on all 567 table pages saved so far, each of the 2,480 collapsed groups ("N entries") has exactly N
  sub-rows in the saved HTML (11,359 rows), so the parse loses no hidden row. Measured: 43 of the 251 parsed
  UniProt proteins have no EC number, every one an SLC/SLCO transporter (8 of the 40 below pH 6, 21 of 117 in 6-8,
  14 of 94 at 8 and above). BRENDA rows carrying an accession on the pages read: human 997, 78% assay rows;
  non-human 2,831, 45% assay rows.
- Step 18 (15:52-15:57, by `date -u`). Model still Fable 5.2. Mechanical same-paper check tightened: a UniProt row is
  downgraded only when its value is a single number that BRENDA reads from the same PMID as "assay at" (UROS 8.2,
  PMID 18004775; DCXR 7.0, PMID 11882650, already contradicted by the paper). Range-inclusion matches (CERK,
  NMNAT2, NMRK1, NUDT14) are noted on the row and not downgraded. Table rebuilt at 15:54: 2,273 rows, 848
  proteins; proteins with a human optimum row of verdict curated or single_source, EpHod excluded: 301 (UniProt
  only 207, both 40, BRENDA only 54). Uniform subset for the fit: 207 proteins (UniProt, EC present).
  Crossref entries arrived for 10.1074/jbc.273.7.4096, .m305437200, .274.12.8175, .273.48.32000 (all vor CC BY
  4.0); still owed .m203883200, .m604317200, .m109.050062.
  Report sections 5, 6, 8, 9, 10 written; text fixes applied in sections 3 and 7.
  Remaining-EC job at about 110 of 692 pages at 15:55; next: wait for it, rerun parse/census/table, write
  section 11 (addendum) and section 0.
- Step 19 (15:58). Tried the check of report section 10 on the five commentary-only sampled rows that carry a PMID:
  PTGIS 19187034 (PMC2849756, not open access), APIP 24367089 (PMC3890807, not open access), ASRGL1 19839645
  (PMC2782781, not open access), CDO1 25261132 (not in PMC), SDS 16580895 (not in PMC). Europe PMC records saved
  under `epmc/`; no abstract has a pH sentence; no full text reachable. So none of the five is resolved; they stay
  commentary-only. Next: wait for the remaining-EC job.
- Step 20 (16:51-16:57). Model still Fable 5.2. Remaining-EC job finished at 16:51: 1,216 table pages in all, every
  one HTTP 200, no refusal. 43 more literature pages read (307). Parse, census, table and reliability rerun.
  Final: 23,793 BRENDA rows, 3,663 human, 1,465 human rows naming a universe accession (1,137 assay, 325
  non-assay), 655 proteins. EpHod-only 439: 356 assay-only, 30 mixed, 48 non-assay only, 5 no row; exact 7.4/7.5
  unchanged (143/2/6/1). 49 new candidates from BRENDA non-assay rows. Table: 2,492 rows, 911 proteins, SHA-256
  c97e4471...cf52c8. Usable optimum claims: 326 proteins (207 UniProt only, 40 both, 79 BRENDA only); 38 curated.
  Crossref: .m203883200 and .m604317200 arrived (vor CC BY 4.0); .m109.050062 (SRR) still 429 at 16:57, owed.
  Report sections 0 and 11 written. The pass ends here; nothing committed or pushed; no background job left.
