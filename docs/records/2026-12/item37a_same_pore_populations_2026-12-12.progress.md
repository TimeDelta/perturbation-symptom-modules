# Progress log: pass P1-SAMEPORE (item 37a, [P 1]), 12 December 2026

Model: claude-fable-5-2 (checked in the system prompt at the start). Pass folder for saved pages:
/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P1-SAMEPORE_pages/

## Step 1 (files read, no source yet)
- Read item 37a of docs/preregistration.md (lines 2940-2990): (vii) "2 to 4 of 47 populations"; Nax edge weight
  "waiting on [P 1]".
- Read docs/records/2026-12/item37a_pore_reactions_2026-12-06.md and the head of its .csv and _catalyst_genes.csv:
  56 pore reactions (45 Reactome, 8 curated, 3 Human-GEM), 260 genes today (267 on the 12 November code).
- Read the 27 November pass report (fable_passes_2026-11-27/item37a/report.md) and its 28 November check
  (check_2026-11-28/check.md): 99 + 19 rows of quotations, all verified then; closed there: Kir6.1 second sources
  for mural cells and astroglia, TCDB for the four SLC26 genes, second sources for ORAI, Nav, Cav, GABA_A, Tien 2013
  full text. Still open there: the table itself, the ranking quotation, ANO6's own TCDB entry, full texts of Cui 2001,
  Hofmann 2002, Storch 2012, Broeker-Lai 2017, Koehler 1993, and Kv/K2P/BK/SK/bestrophin/TTYH/ClC unsourced.
- Read docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md lines 24-31, 98-111 and the question sheet of
  7 December, Nos. 48-50.
- Next: rulings draft sections 10-12 (where 47 and 52 come from); then the 56-row table.

## Step 2 (rulings draft; UniProt for the genes the 27 November pass did not read)
- Read docs/item37_rulings_draft_2026-11-13.md sections 10-12: 47 is the 16 November conductance pass's count
  ("2 to 4 of 47 pore populations"), 52 the 17 November table's ("52 populations over the 56 pore reactions (65 pore
  nodes after the ruled splits), 11 of them holding more than one reaction"); section 12 names "Nav, Cav1, Cav2, Cav3,
  BK, SK, anoctamin, ASIC, AMPA" as nine populations (family grain). Neither table is on disk.
- UniProtKB REST (reviewed, human), 8 batches, 144 genes not read on 27 November (143 catalysts + KCNJ14), fields
  accession, gene, cc_subunit, cc_function, cc_subcellular_location, cc_tissue_specificity, 12 Dec 2026 19:46-19:47 UTC,
  through experiments/read_public_page.py. Saved in the pass folder: 560c2cc3b5edd179, 66d77c8f8b472dbc,
  9824edbec05bfcd1, 04123f368e4d4f92, acf24edf5cf53804, 8b4a9ab0271e31a1, 5dd8228501880b00, fecc18d20b75b583 (.txt
  with .json). Merged with the 27 November copy into work/uniprot_all.json (all 260 catalyst genes now covered).
- Next: read the subunit comments family by family; then the Concise Guide's sections for Kv, K2P, KCa, ClC, Kir.

## Step 3 (UniProt subunit comments for K channels; Concise Guide overviews)
- UniProt (saved copies of step 2): Kv1 (KCNA1, KCNA2: "Homotetramer and heterotetramer with other channel-forming alpha
  subunits, such as KCNA2, KCNA4, KCNA5, KCNA6 and KCNA7"; KCNA10 "Homotetramer" only; KCNAB1-3 beta subunits);
  Kv2 (KCNB1 "Homotetramer or heterotetramer with KCNB2. Heterotetramer with non-conducting channel-forming alpha
  subunits such as KCNF1, KCNG1, KCNG3, KCNG4, KCNH1, KCNH2, KCNS1, KCNS2, KCNS3 and KCNV1"; KCNG3/4, KCNS1-3, KCNV2
  "Does not form homomultimer(s)"); Kv3 (KCNC1 with KCNC2, KCNC3); Kv4 (KCND1-3 together); Kv7 (KCNQ2/3, KCNQ3/5,
  KCNQ1/5, KCNQ4 "May form ... with KCNQ3"); KCNH (KCNH1 with KCNH5; KCNH2 with KCNH6, KCNH7; KCNH6/7 "can associate
  only within their subfamily"). Cross-subfamily statements in UniProt: KCNB1 lists KCNH1 and KCNH2 among silent
  partners; KCNC1 "Heteromultimer with KCNG3, KCNG4 and KCNV2 (By similarity)"; KCNV1 "Interacts with KCNC4 and KCND1".
- K2P: UniProt gives cross-subfamily heterodimers: KCNK1 with KCNK2 ("In astrocytes, forms mostly heterodimeric
  potassium channels with KCNK2"), KCNK1 with KCNK3 and KCNK9, KCNK2/KCNK10 with KCNK18, KCNK13 with KCNK12, KCNK16
  and KCNK17 with KCNK5. So the six K2P reactions are not closed under co-assembly.
- BK: KCNMA1 "Homotetramer"; KCNMB1-4 "Beta and gamma subunits are accessory". SK: KCNN1-3 heteromultimers with each
  other; KCNN4 "Homotetramer. Heterotetramer of potassium channel proteins (Probable)". Kir1.1: no co-assembly
  stated; KCNJ14 has no subunit comment; Kir4.1 with Kir5.1, Kir5.1 with Kir4.2, "May form heteromers with
  Kir2.1/KCNJ2 (Probable)".
- Concise Guide 2023/24 (the 27 November copy, pages/4a0c122a1dba171b.txt, text work/concise_guide.txt in that pass's
  folder): Kv overview "Heteromeric channels can only be formed within subfamilies (e.g. Kv1.1 with Kv1.2; Kv7.2 with
  Kv7.3)"; KCa overview "heteromeric channels may be formed within subfamilies"; K2P overview "Some of the K2P subunits
  can form heterodimers across subfamilies (e.g. K2P3.1 with K2P9.1)"; ClC overview "ClC-1 and ClC-2 are plasma
  membrane chloride channels. ClC-Ka and ClC-Kb are also plasma membrane channels ... when associated with barttin".
  The Guide has no bestrophin and no TTYH section.
- Finding so far: the rule ruling 2 of 17 November used for ANO ("three populations by the same rule", co-assembly)
  applied uniformly splits RCT_1296127 (Kv) into subfamilies and the Nav/Cav2/Cav1/Cav3 reactions into single alpha
  subunits; the rulings draft's section 12 counts those as one population each. This is the crux of 47 vs 52.
- Next: UniProt for chloride channels, auxiliary and scaffold catalysts; then web sources.

## Step 4 (full texts on PMC article pages, through read_public_page.py, 12 Dec 2026 19:48-19:50 UTC)
- UniProt read for the chloride channels and auxiliary/scaffold catalysts (step 2's saved copies): BEST2 "Pentamer",
  BEST1/3/4 no assembly stated; TTYH1/2/3 homodimers/homotetramers, no heteromer stated; CLCN1, CLCN2, CLCNKA, CLCNKB
  each "Homodimer", CLCNK with BSND; ANO3, ANO4, ANO5, ANO7, ANO8, ANO10 scramblases or "Does not exhibit
  calcium-activated chloride channel (CaCC) activity"; ANO9 "PKA-activated nonselective cation channel"; ASIC5
  "Forms homotrimeric channels", "bile acid-gated sodium channels"; ARHGEF9, ACTN2, LRRC7, NEFL, NCALD not channel
  subunits by their function comments.
- Saved (pass folder, .html with .json): PMC14656 Cui 2001 (sha 22781e01...), PMC124253 Hofmann 2002 (fcaad730...),
  PMC3271006 Storch 2012 (1f215989...). PMC5599801, the PMCID the 27 November report gave for Broeker-Lai 2017, is a
  different paper (Katsyuba and Auwerx, EMBO J 2017); PubMed's converter gives PMC5599800 for PMID 28790178; read that.
  Also Cui 2001's DOI by PubMed is 10.1073/pnas.011370498 (the 27 November table has 10.1073/pnas.98.2.729).
- PubMed id converter: no PMCID for Seharaseyon 2000 (10837494), Pountney 2001 (11448141), Koehler 1993 (7681676),
  Teramoto 2009, Bondjers 2006, Thomzig 2005, Struebing 2001. PMCIDs exist for Egebjerg 1993 (PMC45744), Burnashev 1995
  (PMC1158001), Parsons 2010 (PMC6634592), Sancho 2022 (PMC9623876); pages requested.
- Plain text of each page: work/<PMCID>.plain.txt in the pass folder.
- Next: read the full texts for method/preparation/species; then Koehler 1993 routes, Seharaseyon 2000 at JBC.

## Step 5 (full texts read)
- Saved: PMC5599800 Broeker-Lai 2017 (sha 54b807a0...), PMC9623876 Sancho 2022 author manuscript (5f253edb...),
  PMC45744 Egebjerg 1993 and PMC1158001 Burnashev 1995 (page images; the HTML holds the abstract only).
  PMC6634592 (Parsons and Hirasawa 2010): the PMC page answered with a check that the visitor is human, 19:49 UTC;
  a refusal, respected; second route to try: the PubMed connector's full-text tool.
- Cui 2001 full text (PMC14656): HEK293 cells, stable lines; co-immunoprecipitation both ways with isoform-specific
  antisera; dominant negatives at 1:1 ("potent suppression of current"), no effect on Kir2.1; single-channel, "five
  distinct populations"; dimeric Kir6.1-Kir6.2 construct with SUR2B of intermediate conductance; discussion: "in brain
  and, in particular, smooth muscle, there seems to be significant heterogeneity in the measured single-channel
  conductance" (inference, no brain measurement of their own). Recording temperature not stated in the text read.
- Hofmann 2002 full text (PMC124253): HEK293, four approaches (cotrafficking, dominant negatives, FRET, co-IP);
  "(ii) TRPC1 has the ability to form channel complexes together with TRPC4 and TRPC5. (iii) All other TRPCs
  exclusively assemble into homo- or heterotetramers within the confines of TRPC subfamilies-e.g., TRPC4/5 or TRPC3/6/7".
- Storch 2012 full text (PMC3271006): HEK293 with human TRPC1, 3, 6, 7, mouse TRPC5, rat TRPC4beta1 and the M5
  receptor; evidence for TRPC1 with TRPC3/6/7 is electrophysiological (changed rectification and calcium permeability
  on co-expression); native part: immortalised mouse GnRH neurons (Gn11) "endogenously expressing TRPC1, -2, -5, and
  -6", TRPC1 knockdown raises calcium permeability.
- Broeker-Lai 2017 full text (PMC5599800): knockout-controlled affinity purification with quantitative mass
  spectrometry on mouse whole-brain and hippocampal membranes; "TRPC1/4/5 channels may form ternary assemblies
  (TRPC1-C4-C5), as well as heteromers from two distinct subunits (TRPC1-TRPC4, TRPC1-TRPC5, TRPC4-TRPC5). The
  formation of TRPC homomeric channels cannot be excluded by the results of the MS analysis either."
- Next: Seharaseyon 2000 and Koehler 1993 routes; Parsons 2010 by the connector; the ranking quotation for Kir6.1.

## Step 6 (Koehler 1993, Seharaseyon 2000, Parsons 2010 routes; the Kir6.1 ranking)
- Refused by robots file, 12 Dec 2026 19:50 UTC, respected: www.jbc.org/article/S0021-9258(19)83275-0/fulltext
  (Seharaseyon 2000) and www.cell.com/neuron/fulltext/0896-6273(93)90336-P (Koehler 1993). Neither has a PMCID (PubMed
  converter). Europe PMC core records re-saved (16926aba... for 7681676, 5f25b06a... for 10837494): abstracts only.
  Koehler 1993: no permitted route found (Elsevier's archive is not an open licence, so the Consensus route does not
  apply; the owner's copy is not under data/raw/owner_supplied, which holds two unrelated PDFs). Seharaseyon 2000: a
  Consensus full-text read would be permitted only after an Opus check that Crossref holds an open licence entry for
  10.1074/jbc.275.23.17561; not done here. Pountney 2001 (J Mol Cell Cardiol): no PMCID, publisher route not tried
  (same publisher platform as the two refusals).
- Parsons and Hirasawa 2010 (PMID 20554857): PMC page PMC6634592 answered a human check (refusal, 19:49 UTC); PubMed
  connector full-text tool: "PMC sent no full text"; Europe PMC fullTextXML timed out once (transient, to retry). Held
  as abstract (Europe PMC record saved 3c857b79...).
- PubMed connector search "(Kcnj8 OR Kir6.1) AND (pericytes OR mural) AND brain": 10 records. Used: Hosford et al. 2019
  (PMID 29862863, doi 10.1177/0271678X18780602, PMC6775590; PMC page answered a human check, Europe PMC fullTextXML
  read and saved f96cb396...): "K IR 6.1 (KCNJ8) ... is highly expressed in brain contractile cells (vascular smooth
  muscle cells and pericytes)". Ando et al. 2022 (PMID 35588738, doi 10.1016/j.devcel.2022.04.019; abstract, Europe PMC
  record saved 4f6146f9...): brain VSMCs develop from "KCNJ8/ABCC9-containing K-ATP channel-expressing mural cell
  progenitor". Sancho 2022 full text (PMC9623876): "Existing single-cell RNA sequencing data for mouse brain vascular
  cells indicate that both cECs and pericytes-especially the latter-express the genes Kcnj8 and Abcc9".
  None of these compares mural cells with astroglia in words. The connector's results carry its attribution notice
  addressed to the tool's user (cite PubMed, link DOIs); reported, and DOIs are cited.
- MEASUREMENT (not a graph; pinned raw file data/raw/hpa/rna_single_nuclei_cluster_type/
  rna_single_nuclei_cluster_type.tsv.zip, sha256 b24e46d4..., human brain single nuclei, 48 cluster types, nCPM;
  read 12 Dec 2026): KCNJ8 pericytes 90.1, vascular smooth muscle cells 15.9, choroid plexus epithelial cells 13.8,
  forebrain projection neurons 5.1, astrocytes 3.9, vascular endothelial cells 3.5, ependymal 3.1. KCNJ11 at most
  6.4 (cerebellar granular cells), all top types neuronal. ABCC9 pericytes 468.3, ependymal 187.6, astrocytes 103.6;
  ABCC8 highest in neurons (Purkinje 152.7), astrocytes 50.1. So in human nuclei mRNA the mural part of the ranking
  holds by a factor of 23 over astrocytes, and astrocytes are not second.
- Next: TCDB ANO6 entry; second sources for bestrophin, TTYH, ClC-1/ClC-2; then write the record and CSV.

## Step 7 (TCDB, 12 Dec 2026 19:55 UTC, through read_public_page.py, robots allowing)
- www.tcdb.org/search/result.php?tc=1.A.17.1 (saved 206e4f55...; text work/tcdb_1.A.17.1.plain.txt). Entry 1.A.17.1.4,
  "Anoctamin-6 (ANO6: TMEM16F) Ca 2+ -dependent phospholipid scramblase (flippase)"; "It is an essential component of
  the outwardly rectifying chloride channel"; "It has also been reported to be an anion channel with delayed Ca 2+
  activation ( Adomaviciene et al. 2013 ) as well as a Ca 2+ -activated cation channel with activity that is required
  for lipid scrambing ( Yang et al. 2012 ). However, Suzuki et al. ( 2013 ) showed that TMEM16F is a Ca 2+ -dependent
  phospholipid scramblase ... but lacks calcium-dependent chloride channel activity"; "also functions as a largely
  non-selective ion channel". So TCDB's entry text does not support ANO6 as a chloride-selective pore; it records the
  dispute. Entry 1.A.17.1.3 (ANO2): "Exists in the membrane as a homodimer" (citing Tien 2013).
- tc=1.A.46 bestrophins (saved 3f421e55...): "Using single-molecule subunit analysis, Bharill et al. 2014 found that
  human Best1, 2, 3 and 4 each preferentially self-assembles into a homotetrameric channel. Thus, despite considerable
  conservation among human Bests, hBest1 has little or no interaction with other hBests or mTMEM16A." Same page: BEST1
  "is formed from a pentameric assembly of subunits" (Kane Dickson 2014, chicken); UniProt BEST2 "Pentamer". The
  stoichiometry differs between the statements; that the four do not co-assemble is stated once (TCDB, citing Bharill).
- tc=1.A.48 Tweety (saved eaacfc7a...): "These TTYH structures seem to lack ion conducting pathways, and channel
  activity was not observed. Li et al. 2021 suggested that TTYHs are not pore forming subunits of anion channels";
  "As none of the proteins shows attributes reminiscent of an anion channel, the authors revisited functional
  experiments and did not find an indication of ion conduction" (Sukalskaia et al. 2021). UniProt (TTYH1-3):
  "Calcium-independent, swelling-dependent volume-regulated anion channel (VRAC-swell)". DISAGREEMENT between the two
  sources 37a (vi) names, bearing on RCT_2744242 and RCT_2744349. New in this pass.
- Next: check the Guide for the remaining families, the Nax record of 8 December, then write the CSV and the record.

## Step 8 (the table)
- Wrote item37a_same_pore_populations_2026-12-12.csv with item37a_same_pore_populations_2026-12-12_build_table.py
  (copy beside the record; working copy in the pass folder, work/build_table.py). The script refuses to write unless
  every quotation is a substring of its saved source (UniProt fields after removing evidence tags and PubMed brackets;
  the Guide's text; the TCDB pages; the PMC full texts; for rows carried from 27/28 November, the quotation cells of
  check_2026-11-28/values.checked.csv, which that check verified against the saved copies). It ran clean.
- Output: 118 rows (reaction x population) over the 56 reactions; 197 of the 260 catalyst genes are pore-forming
  subunits placed in a population; the other 63 are auxiliary subunits or not channel subunits and are named per
  reaction. Counts: 56 populations at the reaction grain with the ruled splits (13 on more than one reaction; 74 pore
  nodes); 98 at the strict grain, where a subunit joins a population only if a source read names the co-assembly
  (14 on more than one reaction; 117 nodes). CHRNA9 is listed and counted in neither.
- MEASUREMENT for the brain-expression column: GTEx v10 gene median TPM, maximum over the 13 brain tissues, read from
  the pinned data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz (sha256 b951fd32..., 12 Dec 2026;
  not a graph). It agrees with every non-empty value of the 6 December catalyst table. FOUND: 53 catalyst genes have an
  empty brain_median_tpm_max in that table although GTEx holds a value (KCNK1 145.9, KCNH3 118.5, KCNJ6 8.5, ANO6 5.4,
  TRPV2 7.4 ...): the gene node carried no value on the 6 December scratch build. Engineering to look at; not touched.
  18 strict populations have no pore gene at 1 TPM in any GTEx brain tissue (list in the record).
- Kainate mapping read off the 6 December CSV: RCT_451311 "Activation of Ca-permeable Kainate receptors" moves Ca2+
  (GRIK1-5 and scaffolds); RCT_451310 "Activation of Edited Kainate receptors" moves Na+ (GRIK1, GRIK2).
- ENaC is written twice with the same four catalysts and the same ion: RCT_2672334 and MAR_ENAC_SODIUM.
- Europe PMC fullTextXML for PMC6634592 (Parsons 2010): second try 20:02 UTC answered HTTP 500 (transient).
- Next: write the record; retry Parsons once more at the end.

## Step 9 (record written)
- Record written section by section: item37a_same_pore_populations_2026-12-12.md (sections 1-12), with the
  per-reaction table generated from the CSV (work/table.md in the pass folder).
- Corrections made while checking the record against the table: the subfamily-grain count is 92 (Kv 13 to 8, Kir2 2 to
  1), not 91; undoing the anoctamin and K_ATP splits gives 53, not 52; UniProt coverage is 117 + 143.
- Europe PMC fullTextXML for PMC6634592: third try 20:05 UTC, HTTP 500 again (transient). Owed another request later.
- Pass complete as far as it goes. Owed: record section 12.

## Correction, 12 December 2026 (session, Opus)
The step 6 line above gives www.jbc.org/article/S0021-9258(19)83275-0/fulltext as the Seharaseyon 2000 (PMID
10837494) address. That identifier is another article's; the paper's own is S0021-9258(19)83278-7, per PubMed and
the saved Europe PMC record 5f25b06a... (which links www.jbc.org/article/S0021925819832787/pdf). The outcome is
unchanged: jbc.org's robots file disallows the paper's own address for this reader too, so it stays "Not read".
The record's section 11 carries the corrected address; this note closes the stale line here (verification round 2,
non-blocking).
