# Progress log: v5 rebuild research pass (Fable, 4 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`). Report: `v5_rebuild_research_2026-12-04.md` beside this file.
Saved pages: `data/raw/public_pages/fable_2026-12-04/v5_rebuild/` in the worktree
`.claude/worktrees/agent-a8761775cdea7184d` (not tracked by the repository).

## Step 0 (start)
- Read `scripts/fetch_raw_sources.sh` lines 156-175: the two HPA pins are
  `rna_brain_region_hpa.tsv.zip` sha256 a6cd5e14...4340d and `rna_single_nuclei_cluster_type.tsv.zip` sha256 b24e46d4...70edf.
- Read `docs/data_sources.md` HPA rows (file lines 29 and 30) and `docs/records/2026-12/hpa_per_cluster_file_licence_2026-12-04.md`.
- Read `configs/chembl_parent_corrections.csv` row 123 (pitavastatin: cache CHEMBL1237061;CHEMBL3392031, parent CHEMBL1201753).
- Next: read decision 9.155 (4) and 9.92 (c), the 3 December HPA record, then HPA's licence page.

## Step 1: item 1, HPA pages (all read 4 December 2026, 20:39-20:40 UTC, `experiments/read_public_page.py`; saved under the pages directory as `<first 16 of sha256>.html|.txt` with a `.json` beside each)
- `www.proteinatlas.org/about/licence`: 167,896 bytes, sha256 d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e
  (same bytes as the reading of 18:20 UTC today by the per-cluster-file pass). Sentence unchanged: "The Human Protein Atlas is
  licensed under the Creative Commons Attribution 4.0 International License for all copyrightable parts of our database. Data
  subject to third-party constraints may also be included ..." Link behind the licence name: https://creativecommons.org/licenses/by/4.0/.
- `www.proteinatlas.org/about/download`: 181,476 bytes, sha256 75dc39a3...f74ffc. "The data files represented here includes data
  available in the Human Protein Atlas version 26.0." States no licence of its own (footer link only). Brain: "RNA gene expression
  (HPA) 11 ... 20162"; Single nuclei brain: "RNA expression 48 RNA expression for genes across 48 cell types 19580".
- `www.proteinatlas.org/about/releases`: 1,627,710 bytes, sha256 2c371b78...6b347. "Protein Atlas version 26.0 Release date:
  2026.11.11 Ensembl version: 109". Previous: "Protein Atlas version 25.1 Release date: 2026.05.25". Brain notes of 26.0 describe
  the regional refinement (choroid plexus removed, white matter folded in) and the single-nuclei re-clustering: matches 13 -> 11
  regions and 34 -> 48 types. So the pinned release is version 26.0; the pin before 27 November (fetched 7 October) was 25.1.
- `www.proteinatlas.org/humanproteome/brain/data`: sha256 5ce2b6a1...c18f5. Entry of `rna_brain_region_hpa.tsv.zip`: "...11 regions
  based on samples from the Human Brain Tissue Bank (HBTB; Semmelweis University, Budapest) analysed with RNA-seq on the MGI
  platform. ... The data is based on The Human Protein Atlas version 26.0 and Ensembl version 109." No licence term in the entry.
- `www.proteinatlas.org/humanproteome/brain/cell+type/data`: sha256 4f57189d...5d54 (same bytes as 18:20 UTC). Lists
  `rna_single_nuclei_cell_type.tsv.zip` ("48 cell types from 11 brain regions", column "Cell type"); does NOT list the pinned
  `rna_single_nuclei_cluster_type.tsv.zip` (already found on 28 November, `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md` section 6).
  The download page's link for the 48-type row is `/humanproteome/single+cell/single+nuclei+brain/data#cluster_types`.
- `v26.proteinatlas.org/about/licence` and `/about/download`: both 302 to the www pages (same bytes). So www is version 26.
- `v25.proteinatlas.org/about/licence`: 127,946 bytes, sha256 4c9b589b90bd63fd0b1fe63ea528e7df80287ede333ab8762960742c13301678.
  First 16 = the digest `docs/data_sources.md` records for the reading of 20 October 2026, so that reading was of the version 25
  page and the copy "not kept" is recoverable there. Same licence sentence word for word.
- The two pinned addresses fetched again: both serve the pinned bytes today (a6cd5e14...4340d 2,096,025 bytes;
  b24e46d4...70edf 5,254,086 bytes). The listed `rna_single_nuclei_cell_type.tsv.zip` is e3b09b5d...4be1c, 5,246,206 bytes (as on 28 November).
- Zip headers of the pinned copies in the main checkout (`data/raw/hpa/`): archive comment empty, one member each
  (`rna_brain_region_hpa.tsv` 10,888,262 bytes dated 2026-11-10 19:31:58; `rna_single_nuclei_cluster_type.tsv` 46,044,977 bytes
  dated 2026-10-25 16:19:44), first line a header, no licence text.
- `www.proteinatlas.org/robots.txt`: disallows only two image patterns.
- Next: method page for the single-nuclei data (third party) and CELLxGENE's licence statement; then write section 1.

## Step 2: item 1, third party (read 20:40 UTC)
- `www.proteinatlas.org/humanproteome/brain/cell+type/method`: sha256 fedddc26...c3385 (same bytes as 18:20 UTC). "generated
  externally by Siletti K et al. (2023)"; "downloaded from the CellxGene browsing tool"; link to collection 283d65eb-....
- `cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data`: sha256 c7f3232c...b0d4 (unchanged). "subject to a CC-BY 4.0 license ...".
- `www.proteinatlas.org/humanproteome/brain/method`: sha256 4c1259d9...57e4. Names the Human Brain Tissue Bank; no licence term.
- Section 1 of the report written (verdict, routes, proposed cells for rows 24 and 25). Committed.
- Next: item 2, pitavastatin. Local ChEMBL_37 mechanisms on disk first, then ChEMBL API/connector, WHO ATC, GtoPdb REST, a second ATC source.

## Step 3: item 2, pitavastatin, ChEMBL (pinned copy and live API; API read 20:42-20:44 UTC with `experiments/read_public_page.py`)
- Pinned `data/raw/chembl/mechanisms.json` (main checkout; `chembl_release.json`: ChEMBL_37, release date 2026-05-01): three mechanism
  rows with parent_molecule_chembl_id CHEMBL1201753: mec_id 1054 (molecule CHEMBL1237061), 6914 (CHEMBL3989923), 6915 (CHEMBL3989920);
  all target CHEMBL402, action_type INHIBITOR, "HMG-CoA reductase inhibitor", direct_interaction 1, disease_efficacy 1, ref FDA label
  2013/022363s012lbl.pdf. No row has molecule_chembl_id CHEMBL1201753 itself; none names CHEMBL3392031.
  Pinned `targets.json`: CHEMBL402 = "3-hydroxy-3-methylglutaryl-coenzyme A reductase", SINGLE PROTEIN, Homo sapiens, HMGCR, P04035.
  Pinned `molecule_parents.json`: only CHEMBL3392031 -> parent CHEMBL3392031 (pref_name null). `pubchem_to_chembl_with_parents.json`:
  132804 -> [CHEMBL1237061, CHEMBL3392031].
- API `status.json` (sha256 29dc1fb0...): ChEMBL_37, 2026-05-01. So the live API is the pinned release.
- API `molecule/CHEMBL1201753.json` (69a4d871...): PITAVASTATIN, max_phase 4, first_approval 2009, atc_classifications [C10AA08],
  parent = itself, InChIKey VGYFMXBACGZSIL-MCBHFWOFSA-N, C25H24FNO4. Synonyms include Pitavastatin|INN, |ATC.
- API `molecule/CHEMBL1237061.json` (2f77207b...): PITAVASTATIN CALCIUM, parent CHEMBL1201753, InChIKey RHGYHLPFVJEAOC-FFNUKLMVSA-L, atc [] ; synonyms Livalo, NK-104.
- API `molecule/CHEMBL3392031.json` (f4590cd9...): pref_name null, max_phase null, its own parent, InChIKey VGYFMXBACGZSIL-RTBURBONSA-N
  (same connectivity and 3R,5S centres; the C6=C7 double bond drawn without geometry: SMILES has C=C where the parent has /C=C/). No synonyms, no ATC.
- API `molecule_form/CHEMBL1201753.json` (db0a3899...): forms CHEMBL1201753 (parent), CHEMBL1237061, CHEMBL3989920, CHEMBL3989923.
  `molecule/CHEMBL3989920.json` (e1d8b815...) PITAVASTATIN SODIUM; `molecule/CHEMBL3989923.json` (e45851bf...) PITAVASTATIN MAGNESIUM.
- API `mechanism.json?parent_molecule_chembl_id=CHEMBL1201753` (4e076bfe...): total_count 3, the same three rows as the pinned copy.
- API `atc_class.json?level5=C10AA08` (70454948...): C10AA08, who_name pitavastatin, level4 C10AA "HMG CoA reductase inhibitors".
- API `target/CHEMBL402.json` (4cb945df...): Homo sapiens, SINGLE PROTEIN, P04035, HMGCR.

## Step 4: item 2, GtoPdb REST (key injected by the proxy; read 20:43-20:44 UTC; no key in any saved file)
- `services/ligands?name=pitavastatin` (f096e03c...): ligandId 3035, inn pitavastatin, approved, "FDA (2009)".
- `services/ligands/3035/structure` (41bc3d4b...): InChIKey VGYFMXBACGZSIL-MCBHFWOFSA-N, IUPAC (E,3R,5S)-... = ChEMBL parent's key.
- `services/ligands/3035/databaseLinks` (cbf55da1...): ChEMBL Ligand CHEMBL1201753; PubChem CID 5282452; CAS 147511-69-1; ChEBI 694761;
  DrugBank DB08860; DrugCentral 2214. NOTE: PubChem CID 5282452, not the repository's 132804.
- `services/ligands/3035/interactions` (ff75c828...): ONE interaction: target 639 hydroxymethylglutaryl-CoA reductase, species Rat, type
  Inhibitor, action Inhibition, selectivity Selective, primaryTarget false, pKi 5.1 (Ki 8.9x10-6), "Note this assay used the pitavastatin
  calcium salt.", ref PMID 19879766 (Zhao, Zhou, Liu 2009 Bioorg Med Chem 17:7915).
- `services/ligands/3035/comments` (cc80a9d9...): mechanismOfAction "Like other statins, pitavastatin inhibits HMG CoA reductase (HMGCR)
  activity. As this enzyme is responsible for catalysing the first step of cholesterol synthesis, its inhibition reduces the amount of
  cholesterol produced."; bioactivityComments "We have been unable to find publicly available bioactivity for this drug at its proposed human
  target, therefore we have not tagged a primary drug target in this instance."
- `services/targets/639` (0077d57b...): HGNC HMGCR (5006), human UniProt P04035, Ensembl ENSG00000113161.
  `services/targets/639/databaseLinks?species=Human` (4b7c3a62...): ChEMBL Target CHEMBL402.

## Step 5: item 2, WHO ATC/DDD index
- `https://atcddd.fhi.no/atc_ddd_index/?code=C10AA08` (20:44 UTC; 11,413 bytes; sha256 d2d4d68f...6529; saved .html): "C10AA08 pitavastatin 2 mg O";
  C10AA "HMG CoA reductase inhibitors": "This group comprises agents which act as competitive inhibitors of 3-hydroxy-3-methylglutaryl
  coenzyme A reductase (HMG CoA reductase)."
- Next: WHO name search (other codes holding pitavastatin), a second ATC source that is not WHO-derived ChEMBL (a regulator's SmPC or KEGG),
  the FDA label's mechanism sentence, ChEMBL activities at human HMGCR (GtoPdb says none public).

## Step 6: item 2, further sources (read 20:45-20:47 UTC, `experiments/read_public_page.py` unless said)
- WHO `atcddd.fhi.no/atc_ddd_index/?name=pitavastatin` (3d9397f0...41da): "Found 3 entries": C10AA08 pitavastatin; C10BA13 pitavastatin and
  ezetimibe; C10BA14 pitavastatin and fenofibrate. "Last updated: 2026-01-20". No group-N code.
- KEGG `rest.kegg.jp/find/drug/pitavastatin` (7235db9b...): D01862 calcium, D10568 calcium hydrate, D11092 magnesium, D12438 with ezetimibe.
  `rest.kegg.jp/get/D01862` (c5a9a714...): "REMARK ATC code: C10AA08"; "TARGET HMGCR [HSA:3156] [KO:K00021]"; "EFFICACY Antihyperlipidemic,
  HMG-CoA reductase inhibitor"; CAS 147526-32-7 (the calcium salt). No ChEMBL link in DBLINKS.
- DailyMed `services/v2/spls.json?drug_name=pitavastatin` (2f42a652...): 17 sets; LIVALO set 44dcbf97-99ec-427c-ba50-207e0069d6d2.
  `services/v2/spls/44dcbf97-....xml` (62d763d6...; 199,994 bytes; version 12, effective 2026-03-31): 12.1 "Pitavastatin is an inhibitor of
  3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that catalyzes the conversion of HMG-CoA to mevalonate, a
  rate-limiting step in the biosynthetic pathway for cholesterol."
- ChEMBL API `activity.json?target_chembl_id=CHEMBL402&molecule_chembl_id__in=CHEMBL1201753,CHEMBL1237061,CHEMBL3392031` (ca99b7d9...):
  total_count 1: CHEMBL1237061 IC50 = 8900 nM, assay CHEMBL1072709, document CHEMBL1153084.
  `assay/CHEMBL1072709.json` (29dd8072...): "Inhibition of HMG CoA reductase by spectrophotometry", relationship_type H "Homologous protein
  target assigned", confidence 8. `document/CHEMBL1153084.json` (d1616dc1...): Zhao, Zhou, Liu 2009 = the paper GtoPdb cites.
- PubMed connector, metadata of PMID 19879766 (doi 10.1016/j.bmc.2009.10.021): MeSH has Animals, Rats, Liver; abstract gives no value.
  Full text not read (no open copy sought further; out of scope beyond the disagreement note). The reply ended with the notice headed
  "Important Legal Requirement" addressed to the tool's user: reported, not acted on as an instruction.
- RxNav `rxclass/class/byRxcui.json?rxcui=861634&relaSource=ATC` (cb17223e...): pitavastatin (IN) -> C10AA "HMG CoA reductase inhibitors" (ATC1-4).
  `rxcui/861634/properties.json` (ae16566f...): pitavastatin, IN. `rxcui/861612/properties.json` (ee818203...): Livalo, BN.
- DrugCentral `drugcentral.org/drugcard/2214` (e68930ad...2fdd01; 77,674 bytes): ATC C10AA08, C10BA13, C10BA14; MoA row
  "3-hydroxy-3-methylglutaryl-coenzyme A reductase | Enzyme | P04035 | HMDH_HUMAN | INHIBITOR | IC50 8.17 | WOMBAT-PK | (MoA source) CHEMBL";
  other bioactivity rows without a mechanism action: RXRA Kd 4.88 (CHEMBL), NR4A2 EC50 6.92 (CHEMBL), HMDH_RAT IC50 4.98 (CHEMBL).
  External ids: ChEMBL CHEMBL1201753 and CHEMBL1237061, PubChem CID 5282452, IUPHAR ligand 3035, UNII M5681Q5F9P, KEGG D01862, RXNORM 861612.
- FAILED / REFUSED: `www.wikidata.org/w/api.php?action=wbsearchentities...`: robots file disallows (refusal, respected; not retried by another route).
  `www.medicines.org.uk/emc/search?q=pitavastatin`: read (5a029c92...), "No search results for pitavastatin" (no UK SmPC on eMC).
  PubChem not requested (outside the pKa scope of the exception), so CID 132804 against CID 5282452 was not looked up there.
- Next: write section 2 and the summary; commit.

## Step 7
- Local checks: `configs/ema_assessment_reports.csv` has no pitavastatin row; SIDER 4.1 `drug_atc.tsv` line 1336 is `CID100132804\tC10AA08` (so no ATC supplement row is needed).
- Sections 2 and 3 of the report written and committed. Pass complete.
