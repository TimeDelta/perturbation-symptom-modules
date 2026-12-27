# Progress log: enzyme_ph_local_training_data_2026-12-27

Class: record. Recorded 27 December 2026. Append only.

Fable pass (model reported to the pass as Fable 5.2, `claude-fable-5-2`) for decisions 9.135 and 9.191.
Repository at commit ebae9763 as briefed (the working copy is not a git checkout here, so the commit is the brief's).

## Step 0, 27 December 2026. Start.
- Model check: Fable 5.2. Proceeding.
- Read `CLAUDE.md` sections Modelling, Reading sources, Models, Research passes keep their work on disk, Wording.
- Found beside this pass, not named in the brief: `ph_optimum_predictors_2026-12-07.md` (an earlier pass on
  predictors) and its check, recheck; `ph_optimum_isozymes_and_brenda_2026-12-07.md`. These are read next so nothing
  in them is reported as new.
- Next: read ph_and_store_fixed_values sections 2 and 6, rows 9.135 and 9.191, the 8 December curation record, the
  7 December predictors record.

## Step 1. Repository records read (no new source).
- Read: `ph_and_store_fixed_values_2026-12-27.md` sections 0, 1 and 6; rows 9.135 (`docs/open_decisions.md:256`),
  9.170 (`:280`), 9.191 (`:301`); `ph_optimum_predictors_2026-12-07.md` sections 0, 1, 5, 6.
- What they show that bounds this pass. ALREADY KNOWN, beyond what the brief lists, and not to be reported as new:
  the 7 December predictors record already covers direction 1 nearly in full: EpHod, OphPred, Seq2pHopt, Venus-DREAM,
  CatOpt, OpHReda, pHoptNN, GraphEC-pH, their licences, errors (0.8 to 0.9 RMSE random split against 1.155 for a
  constant), that no precomputed human-proteome table was found, that EpHod found "little or no correlation between
  the isoelectric point and optimum pH" and beat PROPKA3's pH of maximum stability, and that organism growth pH is
  nearly uncorrelated with enzyme optima (r = 0.17 and -0.17). Row 9.135 names no predictor; the record's section 6
  question 1 (whether a predictor has any role) is unruled.
- So what is left for this pass to add: (i) whether the predictors' TRAINING TABLES are an outcome (b) target for
  a function on the node's own ESM-2 descriptor, their coverage of Human-GEM proteins and their overlap with BRENDA
  and UniProt; (ii) direction 2, computed pKa (not covered before beyond EpHod's one sentence); (iii) direction 3,
  curve databases other than BRENDA (not covered before); (iv) direction 4 items not covered (stability databases,
  orthologue data).
- Next: web searches for (ii), (iii), (iv); then fetch the EpHod and EnzyBase12k tables and count Human-GEM overlap.

## Step 2. First searches and four pages (22:52Z to 22:53Z).
Saved pages are in `data/raw/public_pages/enzyme_ph_local_training_data_2026-12-27_pages/` (not in git).
- Web searches (three): curve databases; SABIO-RK terms; catalytic-residue pKa. Leads: Open Enzyme Database (NAR
  2026), CatPred-DB (Hugging Face), SABIO-RK terms page, two Oxford ORA files and a Jyvaskyla file not yet opened.
- REFUSED, recorded, not routed around: `pmc.ncbi.nlm.nih.gov/articles/PMC12807643/` (check that the visitor is
  human, HTTP 200); `academic.oup.com/nar/article/54/D1/D643/8313833` (HTTP 403);
  `sabiork.h-its.org/layouts/content/about.gsp` (robots disallows).
- READ: SABIO-RK terms, `https://sabio-old.h-its.org/layouts/content/termscondition.gsp`, saved `1ce9e174bf39254f.html`,
  SHA-256 1ce9e174bf39254f5428ed7806eb23eddd5159c56a14b15ac96e694f150a1fbe. Quotation: "This license is to use the
  Database for Non-Commercial Purpose only. Non-Commercial Purpose means the use of the Database solely for internal
  non-commercial research and academic purposes." So SABIO-RK is non-commercial, by HITS gGmbH.
- READ: Open Enzyme Database paper, Yuan et al., Nucleic Acids Res 54(D1):D643-D651, PMID 41188073, PMC12807643,
  doi 10.1093/nar/gkaf1082, via Europe PMC full-text XML
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12807643/fullTextXML`, saved `8c635c6e32292de2.txt`, SHA-256
  8c635c6e32292de2c218e1553dab9ce23926d13935d065fca6baa8053a9004b5. Article licence as its XML states: CC BY-NC 4.0.
  Quotations: "we first gathered enzyme kinetic data from publicly available databases, i.e. BRENDA and SABIO-RK";
  "This process resulted in 87 833 entries for enzyme turnover number ( k cat ), 169 264 entries for Michaelis
  constant ( K m ), and 51 698 entries for enzyme catalytic efficiency ( k cat / K m )"; "Taking the K m parameter
  entries as an example, the OED supplies 110 855 entries with associated pH data"; "the OED currently includes
  13 914 unique proteins"; "Programmatic access to the enzyme dataset in the OED is available to the public via API
  at https://openenzymedb-api.platform.moleculemaker.org/api/v1/docs/".
  What it shows: a kinetic parameter WITH ITS ASSAY pH per entry is a data type distinct from a "pH optimum" row.
  The same protein and substrate measured at several pH values is a curve. It is derived from BRENDA and SABIO-RK,
  so it is not independent of BRENDA. The data licence of OED itself is not yet read.
- TRANSIENT (HTTP 500 twice): Europe PMC full text of PMC10335264; to retry.
- Next: find how many proteins have kcat at three or more pH values (CatPred-DB or OED); pKa databases; stability.

## Step 3. More searches; four full texts; a measurement started (22:54Z to 22:58Z). Model check: Fable 5.2.
- Web searches (three more): pKPDB/PypKa; LLM-extracted kinetics; kcat at stated pH.
- READ (Europe PMC full-text XML, `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`):
  - PypKa server, Reis et al., Nucleic Acids Res 2024, PMID 38619040, PMC11223823, doi 10.1093/nar/gkae255; saved
    `c82a6e758f1d5a28.txt`, SHA-256 c82a6e758f1d5a280be0b44afda7b4d09e9ab9bcfc1a512facb36722c3ab5872. Article CC BY 4.0
    (its XML). Quotations: "The results for over 200k structures taken from the Protein Data Bank and the AlphaFold DB
    have been precomputed"; "the pKPDB database has been extended to more than 100k structures obtained from the
    AlphaFold DB selection of model organisms ( C. albicans , Zebrafish, Fruit Fly, E. coli , Mouse, Human, Rat and
    Yeast)"; "over 200k structures and 20M p K a values available currently". So computed per-residue pKa values for
    the human AlphaFold proteome exist precomputed. It reports no test against enzyme pH optima.
  - UniKP, Yu et al., Nat Commun 2023, PMID 38081905, PMC10713628, doi 10.1038/s41467-023-44113-1; saved
    `4d06dbe269dd95ae.txt`, SHA-256 4d06dbe269dd95aef3794b82d7731ad07e0cbce31f183a460a169f7e638b0743. CC BY 4.0.
    Quotation: "The pH and temperature datasets comprised 636 and 572 samples, respectively, and exhibited a wide
    range of values from 3 to 10.5 and 4 to 85 degrees". So the published set of kcat values with a stated pH that a
    model was trained on is 636 samples over all organisms: the curve data type is small.
  - MPEK, Brief Bioinform 2024, PMID 39129365, PMC11317537; saved `16beccd1ba70b996.txt`, SHA-256
    16beccd1ba70b9964fabee6cfd95234751cf893a425883ae9663389ce98cdb9a. Uses assay pH as an input feature; sizes not
    yet extracted.
  - Proteome-pI 2.0, PMC8728302; saved `b033b944af07bcbc.txt`, SHA-256
    b033b944af07bcbc853290cf69f0c91c42c81b3e7808203990ef90c6628b8fcd. Not yet read.
- TRANSIENT (HTTP 500): PMC12355964, PMC10335264 at Europe PMC. To retry.
- EpHod accepted manuscript (`9abd662474c52cc8.txt` of the 7 December record) is NOT on this machine; its sentences on
  PROPKA and isoelectric point are taken from the 7 December record's quotation, not re-read.
- FETCHED: UniProt, reviewed entries with a pH-dependence comment, all organisms, with sequence and kinetics
  comment: `https://rest.uniprot.org/uniprotkb/stream?query=(cc_bpcp_ph_dependence:*) AND (reviewed:true)&fields=
  accession,gene_primary,organism_name,organism_id,lineage_ids,ec,length,ph_dependence,kinetics,sequence&format=tsv`
  at 22:55:51Z, 7,280,178 bytes, saved `072c8f752398dd5d.txt`, SHA-256
  072c8f752398dd5d955d60d173036d470fb5cd8ad2c021b8f19df85e3943f656. 5,734 rows.
- ESM-2 35M weights fetched to `data/raw/esm/` from the two addresses of `scripts/fetch_raw_sources.sh:299-300`; both
  SHA-256 values equal the script's pins (7f21e80e..., 16641e05...). `fair-esm` 2.0.0 installed with pip (no deps).
- MEASUREMENT STARTED (engineering): `data/raw/enzyme_ph_local_2026-12-27_work/embed_uniprot_ph.py` embeds the 5,734
  sequences with `embed_sequence` of `experiments/compute_protein_embeddings.py` (the node's own pooling), output
  `data/raw/enzyme_ph_local_2026-12-27_work/emb/batch*.npz`, log `embed.log`. Purpose: test whether the node's own
  kind of descriptor, fitted to measured optima (not symptom labels), predicts held-out human optima better than a
  constant. This is the direct test of outcome (b) in its cross-protein form.
- Next while it runs: pKa accuracy and catalytic-residue sources; stability databases; OED/CatPred curve counts.

## Step 4. Open Enzyme Database read and counted (22:58Z to 23:02Z). Model check: Fable 5.2.
- REFUSED: Hugging Face `datasets/RosettaCommons/CatPred-DB/raw/main/README.md` (HTTP 401). CatPred-DB not read.
  Second source for the same data type: OED, below, which read.
- TRANSIENT, Europe PMC HTTP 500, each tried twice: PMC2203286, PMC2312414, PMC60078, PMC12355964, PMC10335264.
  Read but irrelevant: PMC9072336 (a zearalenone hydrolase design paper), saved `05b97ec552805f74.txt`.
- READ: OED API description, `https://openenzymedb-api.platform.moleculemaker.org/api/v1/openapi.json`, saved
  `68cd4ef0c0ba4735.txt`, SHA-256 68cd4ef0c0ba4735a60dc0e798124de637903fb638a4a869fa6ff9d03978627b. Licence sentence:
  "The Open Enzyme Database dataset is licensed under the Creative Commons Attribution 4.0 International License
  (CC BY 4.0)." NOTE: the paper says the data were gathered from BRENDA and SABIO-RK, and SABIO-RK's own terms are
  non-commercial (step 2); the two statements are recorded side by side, not settled.
- FETCHED: `https://openenzymedb.platform.moleculemaker.org/assets/downloads/OpenEnzymeDatabase-1.0.0.csv.gz` (the
  address the API description publishes for download; the host serves no robots file), 968,394 bytes, saved
  `5cfc32cbffceb25b.txt` (a gzip despite the name), SHA-256
  5cfc32cbffceb25beba0928a73fd0c00be550e9418839c2f1c0cbe4df9654060.
- MEASURED (run `run_5mj7x0r8hgnt0r7aky55hr89n1`, on that file and the saved Human-GEM v2.0.1 `genes.tsv`, SHA-256
  7b37ce03...; not on a graph build): 47,092 rows, every row with a pH, 5,681 UniProt accessions, 26,890 wildtype
  rows. Human-GEM proteins (of 2,839) with any OED row: 349. With a wildtype kcat for ONE substrate at >=3 distinct
  pH values: 18 Human-GEM proteins (119 proteins of any organism, 172 protein-substrate pairs); at >=4: 7; at >=5: 3.
  For kcat/Km: 11, 5, 3. For Km: 15, 7, 3. Median pH span of the >=3 kcat sets: 2.0 units (quartiles 1.09 to 2.70).
  The file is smaller than the paper's counts (87,833 kcat entries); the download is what was counted.
  Reading: these sets are rows pooled across papers, so "three pH values" is usually three laboratories, not one
  pH-rate profile. As a per-protein fitting target it reaches under 1% of the model's proteins.
- Embedding job: running (see embed.log).
- Next: the cross-protein test on UniProt optima once embeddings finish; pKa and stability sources via PubMed tools.

## Step 5. Direction 2 sources through the PubMed connector (about 23:00Z). Model check: Fable 5.2.
Correction to times above: the embedding job started at about 22:56Z, not 22:58Z; steps 3 and 4 ran 22:54Z to 23:00Z.
- PubMed full-text tool for PMC2203286, PMC2312414, PMC60078: "PMC sent no full text"; abstracts only. Saved
  `pubmed_fulltext_PMC2203286_PMC2312414_PMC60078.json`, SHA-256 bf94b30e0723ed618e095d7543bb980b201456d993ed48da36d920eb7509b3c1.
- PubMed metadata, saved `pubmed_metadata_pka_7.json`, SHA-256
  eec61323296860efd7a6005cf98c2ed2e85f9289492e7b67c9cba1fdbe795799 (PMIDs 37549424, 32857502, 30895643, 34165292,
  35837736, 41570305, 34260689), and `pubmed_metadata_phprofile_5.json`, SHA-256
  acd51aff9f3163670ff08e0cf04e2925307a8b35eda7ea955d0bb028379375c8 (PMIDs 11522925, 10491128, 10860737, 20954248,
  29106569). ALL READ AT THE ABSTRACT ONLY (AB).
- What they show (abstract quotations):
  - Wei, Hogues, Sulea 2023, J Chem Inf Model 63(16):5169-5181, PMID 37549424, doi 10.1021/acs.jcim.3c00165: seven
    fast pKa predictors "were systematically tested on a nonredundant subset of 408 measured protein residue pK_a_
    shifts"; "While no method outperformed the null hypotheses with confidence, as illustrated by statistical
    bootstrapping, DeepKa, PKAI+, PROPKA3, and H++ had utility"; the best consensus reached "a root-mean-square error
    of 0.76 pK_a_ units and a correlation coefficient (R^2^) of 0.45 to experimental pK_a_ shifts".
  - Nielsen, Borchert, Vriend 2001, Protein Eng 14(7):505-12, PMID 11522925, doi 10.1093/protein/14.7.505: "The
    changes in the pH-activity profile for these neutral --> charged mutations do not, however, correlate with the
    predictions from calculations of the p K(a) values of the active site residues."
  - Nielsen et al. 1999, Eur J Biochem 264(3):816-24, PMID 10491128, doi 10.1046/j.1432-1327.1999.00664.x: "In
    several cases we observed that pH-activity profiles shifted in the opposite direction compared to the shift
    predicted from electrostatic calculations."
  - pKPDB, Reis, Clevert, Machuqueiro 2021, Bioinformatics 38(1):297-298, PMID 34260689, doi
    10.1093/bioinformatics/btab518: "pKPDB is a database of over 12 M theoretical pKa values calculated over 120k
    protein structures deposited in the Protein Data Bank"; "Gzipped csv files containing p Ka and isoelectric point
    values can be downloaded from https://pypka.org/pKPDB".
  - M-CSA, Ribeiro et al. 2018, Nucleic Acids Res 46(D1):D618-D623, PMID 29106569, doi 10.1093/nar/gkx1012: "M-CSA
    contains 961 entries, 423 of these with detailed mechanism information, and 538 with information on the catalytic
    site residues only". Europe PMC full text of PMC5753290 answered HTTP 500 (transient); abstract only.
- Reading: computed pKa values exist for every human AlphaFold model (PypKa server, step 3), but (i) the fast
  predictors do not beat a null model with confidence on measured pKa shifts, (ii) the catalytic residues are curated
  for 961 enzymes, and (iii) the two alpha-amylase studies found calculated active-site pKa did not predict measured
  shifts of the profile. Direction 2 gives neither a value nor a bound.
- Next: write report sections; then the cross-protein test when embeddings finish.

## Step 6. Labels parsed; the frozen-mean rule scored (about 23:02Z). Model check: Fable 5.2.
- Run `run_7zwarmmsyg52jxds9a93h4qs39` on the UniProt table of step 3: 5,734 rows; an optimum parsed from "Optimum pH
  is ..." (a range taken at its midpoint; a script parse, first statement only) for 5,411; human 372, parsed 343;
  Human-GEM 262, parsed 248 (the earlier pass parsed 250 with its own pattern). Parsed optima, all organisms: median
  7.50, quartiles 6.50 to 8.00, SD 1.38. Human-GEM 248: median 7.5, mean absolute distance from 7.2 = 1.058 (the
  earlier pass: 1.06). 159 parsed entries are longer than 1,022 residues. Comments with a range or retained-activity
  statement (a possible width source): 505 of 5,734, of which 9 are Human-GEM proteins.
- Run `run_hermrb5tqjgxmvbnd1q6yx1cgy`: the ruled start value, the mean resting pH of the protein's compartments
  (Human-GEM's own `compartments` column, NOT the sourced localisation the row rules; resting values of
  `mechanistic_pathway_learning/graph/compartment_resting_ph.py:51-64`; mapping as the earlier pass's step 19), scored
  against the parsed human optimum on the 225 of 248 proteins that have a mapped compartment:
  constant 7.2: MAE 1.063, RMSE 1.351, 62% within 1.0. Frozen mean: MAE 0.993, RMSE 1.258, 64% within 1.0,
  correlation with the measured optimum 0.47. On the 60 proteins whose frozen mean is below 6.9: frozen mean MAE
  1.265 against 1.433 for the constant. Not on a graph build; Human-GEM v2.0.1 model file.
  Reading: this is the first scoring of the compartment rule against measured optima in the repository (the 7 December
  record: "No source compares a predictor with the rule"). It beats a constant by little.
- Embedding job at 2,000 of 5,734.
- Next: write report sections 1 to 5; the cross-protein fit when embeddings finish.

## Step 7. Report sections 1 to 5 written; one check of them (about 23:03Z). Model check: Fable 5.2.
- Run `run_y891p5mppd2qfb66tsfp1at9m4` (OED file): the 18 Human-GEM proteins give 28 protein-substrate kcat sets with
  >=3 pH values; 2 of 28 rest on one publication (ALDH1A1/acetaldehyde, LTC4S/leukotriene A4 methyl ester); the
  rest pool 2 to 10 publications. All organisms: 76 of 172 sets rest on one publication. Report text corrected to
  this (it had said "three rows from different publications" before the count).
- Proteome-pI 2.0 record read from its saved XML: published 28 October 2021, volume 50, first page D1535.
- Embedding job at 2,600 of 5,734 at 23:02:52Z.
- Next: cross-protein fit.

## Step 8. EpHod's training table fetched and counted (about 23:04Z). Model check: Fable 5.2.
- FETCHED with the page reader (robots allowed all three):
  - `https://zenodo.org/records/14252615/files/pHopt_data.csv?download=1`, 4,841,831 bytes, saved
    `6c2ce7f68e28e413.txt`, SHA-256 6c2ce7f68e28e4130904a96fc071dbf7fe78e090bd1e408408038f01fa75a3e9. The record's
    licence, CC BY 4.0, is as the 7 December record read it on the Zenodo page; not re-read here.
  - `.../files/README.txt?download=1`, saved `d430f324d6580ae9.txt`, SHA-256
    d430f324d6580ae948da9d4a6d5a62952aac88fb429042191b9859c5ea6c8d12. "Sequences of enzymes with catalytic optimum pH
    data (total of 9,855 enzymes)"; header fields "UniProt_accession | Organism_name | EC_number_4_digit |
    pHopt_or_pHenv | sample_weight".
  - `https://raw.githubusercontent.com/SizheQiu/CatOpt/main/data/input_data/test_pH.csv`, saved
    `c7086e30c6aefdb7.txt`, SHA-256 c7086e30c6aefdb71b144f02f00a031d6ea88f409812d1719e8e926cbdba10e7. Not used yet.
- MEASURED (runs `run_cnpdn3exdwk8gd1y6hztyg1xrd`, `run_dsq4j73jthk296abg1vmvdk7w1`; files only, no graph build):
  - The table has one row per UniProt accession: 9,855 accessions, 759 human, **511 in Human-GEM**.
  - Human-GEM: EpHod 511, UniProt comment 262, both 73, **EpHod only 438, union 700 of 2,839 (25%)**.
  - Of the 438 EpHod-only Human-GEM values, 35% are exactly 7.4 or 7.5 (all EpHod human rows: 32%; all rows: 22%),
    which is the "assay at" signature the 7 December record describes (its M4). 438 x 0.65 = 285, close to the
    earlier pass's sample estimate of "about +294 (147 to 537)" BRENDA rows that name the accession and are not an
    assay pH. So this is the same BRENDA evidence, counted exactly, in a file that is on disk today.
  - Label agreement on the same protein, EpHod (BRENDA-derived) against UniProt's comment: n = 1,371, MAE 0.277,
    RMSE 0.580, exactly equal 52%, more than 1 unit apart 6%, correlation 0.90. Human-GEM subset: n = 68, MAE 0.433,
    RMSE 0.664, more than 1 apart 10%.
  - Overlap for double counting: 1,405 EpHod accessions are in the UniProt comment table; 4,040 of the 5,411 parsed
    UniProt optima are not in EpHod; the union is 13,895 labelled sequences.
- QUEUED: embedding of the 8,450 EpHod-only sequences (`ephod_only.tsv`, output `emb_ephod/`, human first), to start
  when the first job ends. First job at 3,000 of 5,734 at 23:04:07Z.
- Next: the fit on UniProt optima; then, if time allows, with EpHod added.

## Step 9. The cross-protein fit, form (b2), measured (23:24Z). Model check: Fable 5.2.
- Embeddings of all 5,734 UniProt entries finished (`emb/`, 29 batch files; 1,445 s of computing).
- Runs `run_a0azth7cyfyzt5r7tbp7qdj7ta` (functions), `run_dy719wqqrksg8y0zm0v5dm7jyw` (fits),
  `run_ddgjdangfw1ma5jackc47s8md2` (head-to-head). Method: ridge regression from the standardised 480-dimension ESM-2
  35M mean embedding (pooled as `experiments/compute_protein_embeddings.py` pools it) to the parsed UniProt optimum;
  the penalty chosen by 5-fold cross-validation inside the training set only, folds grouped by gene symbol; the test
  set is the 248 Human-GEM proteins with a parsed human optimum and is never trained on. Not a graph build.
  - Constant 7.2 on the 248: MAE 1.058, RMSE 1.337.
  - A, trained on all 5,068 non-human entries: MAE 0.855, RMSE 1.066, correlation 0.61.
  - B, A minus the 115 entries sharing a gene symbol with a test protein (4,953): MAE 0.872, RMSE 1.108, corr 0.57.
  - C, non-vertebrates only (4,616): MAE 0.909, RMSE 1.142, corr 0.53.
  - D, human entries only, out-of-fold (about 274 training): MAE 0.862, RMSE 1.087, corr 0.58.
  - Head to head on the 225 with a mapped compartment: constant 1.063 / 1.351; frozen compartment mean 0.993 / 1.258
    (corr 0.47); fit A 0.846 / 1.056; fit B 0.861 / 1.093 (corr 0.61); fit C 0.894 / 1.122; average of frozen mean
    and fit B 0.889 / 1.109.
  - Paired bootstrap of the MAE difference (10,000 resamples, 95%): fit B minus constant -0.202 [-0.273, -0.130];
    fit B minus frozen mean -0.132 [-0.225, -0.041]; frozen mean minus constant -0.070 [-0.168, +0.028]; fit C minus
    frozen mean -0.099 [-0.193, -0.006].
  - By measured optimum (fit B, MAE; constant in brackets): below 6, n = 39, 1.582 (2.279), mean signed error +1.58;
    6 to 8, n = 116, 0.502 (0.446), +0.11; 8 and above, n = 93, 1.037 (1.310), -1.01.
  - By predicted optimum (fit B, RMSE): below 6.5, n = 35, 1.321; 6.5 to 7, n = 60, 1.301; 7 to 7.5, n = 77, 1.070;
    7.5 to 8, n = 55, 0.849; 8 and above, n = 21, 0.813.
  - Spread: measured SD 1.34; fit B's predictions SD 0.64 (range 5.22 to 8.52); frozen mean SD 0.79.
  - On the 60 proteins whose frozen mean is below 6.9: frozen 1.265 / 1.547 (corr 0.27); fit B 1.129 / 1.347 (corr
    0.60); constant 1.433 / 1.777.
  - Per-protein predictions saved: `data/raw/enzyme_ph_local_2026-12-27_work/human_gem_248_predictions.csv`.
- Reading: a function of the node's own kind of descriptor, fitted to measured optima of other organisms and never to
  a symptom label, predicts held-out human optima better than a constant and better than the frozen compartment
  mean, by about 0.13 to 0.20 pH units of MAE; it still misses by about 0.86 on average, pulls acid and alkaline
  enzymes to the middle, and does not beat a constant inside 6 to 8. The frozen mean is not distinguishable from a
  constant on these proteins.
- EpHod-only embedding job: started after the first; state on the next line of this log when read.
- Next: write sections 6 to 10 and the summary.

## Step 10. Replication on a second label set, and the side-of-rest test (23:27Z to 23:31Z). Model check: Fable 5.2.
- The waiter I queued in step 8 never started the second job (its own command line matched its `pgrep`); I stopped
  that waiter (my own process) and started the EpHod-only embedding directly at about 23:25Z. Human rows are first;
  I stopped the job after the batch log showed 1,000+ of 8,450 (all 438 Human-GEM EpHod-only proteins embedded),
  because the test below needs no more. The fit was NOT retrained with EpHod's labels added: not done.
- Run `run_srx1c3530h2mdk567bnzsj6rfb`: fit B2 = fit B with training entries sharing a gene symbol with either test
  set removed (4,888 entries), applied to the 438 Human-GEM proteins that have an EpHod (BRENDA-derived) value and no
  UniProt comment. Against the EpHod value:
  all 438: constant 7.2 MAE 0.495 / RMSE 0.679; fit B2 0.522 / 0.695 (corr 0.36); on the 430 with a compartment,
  frozen mean 0.505 / 0.710 (corr 0.38), fit B2 0.512 / 0.682; fit minus frozen +0.008 [-0.043, +0.057]; fit minus
  constant +0.022 [-0.022, +0.067].
  Excluding the values exactly 7.4 or 7.5 (286): constant 0.621 / 0.818; fit B2 0.587 / 0.771 (corr 0.42); on 281,
  frozen 0.596 / 0.816, fit 0.576 / 0.759; fit minus frozen -0.020 [-0.090, +0.049]; fit minus constant -0.038
  [-0.097, +0.021].
  Reading: THE GAIN OF STEP 9 DOES NOT REPLICATE on this set. These labels sit much nearer neutral (mean distance
  from 7.2 of 0.495 against 1.058 for the UniProt-commented proteins), and here the fit, the frozen mean and a
  constant are indistinguishable. Saved `human_gem_ephod_only_predictions.csv`.
- Runs `run_nekrz848yhny98p869qmkew9rj`, `run_4zg1pcmrwebt7e23rc7784yjrq`: for proteins whose measured optimum is 0.5
  or more from the frozen mean, is the fitted optimum on the same side of it? UniProt-labelled: 115 of 161 (71%,
  Wilson 64 to 78%); EpHod-only: 119 of 156 (76%, 69 to 82%); excluding 7.4/7.5: 100 of 133 (75%). BUT the measured
  optimum is above the frozen mean for 68%, 78% and 81% of those proteins, so always guessing "above" scores 68%,
  78%, 81%: the fit does not beat that rule on raw accuracy. Split by side: right for 79% / 79% / 80% of the truly
  above and 55% / 68% / 56% of the truly below.
  Also: under the as-built weight (not rescaled, deviation inert) a fitted centre would put a static factor
  exp(-((prediction - rest)/1.5)^2) on single-value proteins: median 0.90, tenth percentile 0.50, below 0.8 for 35%
  of the UniProt-labelled test proteins (the measured optimum would give median 0.75, tenth percentile 0.17).
- Next: finish the report (sections 6.5 to 10, the summary), then hand back.

## Step 11. Finished (about 23:40Z). Model check: Fable 5.2, no fallback at any step.
- Correction to step 10's heading: it ran 23:24Z to 23:29Z.
- Report complete: sections 0 to 11 and "Entries owed in docs/references.bib". Bibliographic fields added from the
  saved XML: PypKa server is Nucleic Acids Res 52(W1):W294; UniKP is Nat Commun 14:8211; MPEK's first authors are
  Wang, Yang, Chen.
- Left for the session: the record is not registered in `configs/documentation_registry.json` (this pass was told
  to touch no other file); the ten bibliography entries are owed; licences are recorded as read, not verified;
  `data/raw/esm/` now holds the pinned ESM-2 weights and `fair-esm` 2.0.0 was installed with pip on this machine;
  no process of this pass is left running.
- Not done, listed in the report's section 10: fit retrained with EpHod's labels; non-linear fit; pKPDB and M-CSA
  coverage counts; stability databases; an independent check of the fit.
