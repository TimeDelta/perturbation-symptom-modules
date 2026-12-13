# Human-GEM v2.1.1 adjudication (decision 9.151, step 3): progress log

Research pass started 4 December 2026 on Fable 5.2 (worktree branch `worktree-agent-a58a050f4b27a0be9`, from `main` at
`850da4c`). Report beside this log: `human_gem_v2_1_1_adjudication_2026-12-04.md`. The pass edits no code, config or
decision row; it proposes text in the report. This log is appended after every source read or measurement.

## Log

- Step 1. Read the engineering pass's log, `docs/drafts/human_gem_update_2026-12-04.progress.md` on branch
  `worktree-agent-ade24a78065bb4d74` (its worktree), all 21 steps. It leaves for this pass: five corrections rows
  (lines 8, 60, 70, 74, 79 of the v2.0.1 table), MAR07629, MAM02144/MAM01442, the vanished MAM00653, MAM03322,
  MAM00625, MAM01391, and Q3's 17 ids. It names a read-only upstream clone at `/home/user/sysbiochalmers/human-gem`
  (checked out at `6812be2a`, tag v2.1.1), v2.1.1 model files in that worktree's ignored `data/raw/Human-GEM/model/`,
  and ChEBI release 258 (`chebi_core.obo.gz`, sha256 24b3211e...) in its `data/raw/chebi/`. Next: read row 9.151, item
  37o, the item 21 sweep record, and the upstream clone's history.
- Step 2. Read row 9.151 of `docs/open_decisions.md` to its last cell ("ruled, not built"; step (3): changes touching
  transmitter or calcium nodes or on a route to a labelled node "adjudicated one by one through the corrections table,
  two sources where possible"; step (2): the owner's earlier rulings "stand against upstream"). Read
  `docs/records/2026-11/item21_human_gem_sweep_2026-11-24.md` sections 1 to 6, and lines 8, 60, 70, 74, 79 of
  `configs/human_gem_corrections.csv` on `main` (the v2.0.1 table).
- Step 3. Upstream's own record, from the read-only clone `/home/user/sysbiochalmers/human-gem` at tag `v2.1.1`
  (`6812be2a`), `git log -S<id> v2.0.1..v2.1.1 -- model/Human-GEM.yml`: MAM03787, MAM00653, MAM00625 left in `bc91e552`
  (#1090, 26 Sep 2026); MAM02144 and MAM01391 in `6ce747e6` (#1106, 28 Sep 2026); MAM03322 in `ca86002b` (#1104, 28 Sep
  2026); MAR07629 in `b95a2951` (#1116, 29 Sep 2026); MAM20076n in `7f3709c0` (#1088, 27 Sep 2026). The five commit
  messages saved whole in `human_gem_v2_1_1_adjudication_2026-12-04/upstream_commit_<hash>_pr<n>.txt`. What they say:
  #1088: MAM20076n "was cytosolic but had an n suffix, a typo from addAAnewRxn20230518.m whose input lists it in c:
  renamed to MAM20076c"; MAR20096/MAR20097 "had NAAA only. UniProt assigns RHEA:38891 and RHEA:41291 to NAAA, ASAH1,
  ASAH2 and ACER2: the GPR is now ASAH1 or ASAH2 or ACER2 or NAAA". #1116: "MAR07629 exported 2 Ca2+ per ATP with the
  GPR of all Ca2+ ATPase families; it is deprecated into the PMCA reaction MAR00119 ... SERCA pumps Ca2+ into the ER
  and Golgi, SPCA into the Golgi, and IP3 receptors, ryanodine receptors and TMCO1 release it again (new Ca2+[r],
  Ca2+[g], MAR20212-MAR20216 and seven genes)". #1106: "HCl is replaced by chloride + H+"; "chloride records the HMR
  id of the merged HCl"; "No human enzyme makes beta-GalNAc-globoside (para-Forssman) ... its synthesis, reversed
  lysosomal breakdown and transports are deprecated"; "2-hydroxyglutarate: L- (MAM03188) and D-2-hydroxyglutarate
  (MAM20012) are separate". #1104: "MAR03138 methylated free cob(II)alamin with SAM ... its product methylcobalamin
  had no other reaction. Both are deprecated"; "neutral atoms on chloride and K+" (structures replaced). #1090: "merge
  37 duplicate metabolites and the reactions they made identical". `data/deprecatedIdentifiers/` holds the retired
  rows but no successor column for metabolites; successors are in the `metRetired`/`rxnRetired` columns of the model
  tables. Next: read those columns and the diffs for each id.
- Step 4. v2.1.1 model tables (the engineering worktree's `data/raw/Human-GEM/model/`, the SHA-256 of its step 5),
  `metRetired`/`rxnRetired` columns: MAM03787c is retired into **MAM02387c** (linoleate, metChEBIID CHEBI:17351);
  MAM00625c/m into **MAM00623c/m** (CHEBI:76591); MAM00653c into **MAM03188c** (BiGG `S2hglut`, CHEBI:16782, the L
  form; D-2-hydroxyglutarate is MAM20012, CHEBI:15801, in c, m, e); MAM02144c into **MAM01442c** (chloride, now
  CHEBI:17996, SMILES `[Cl-]`); MAM20076n into **MAM20076c**; MAR07629 into **MAR00119**. MAM03322 and MAM01391 are in
  no `metRetired` cell: no successor. v2.0.1 rows of the same (main checkout's `data/raw`, yml sha256 3b944902...):
  MAM01442 "chloride", charge -1, formula Cl, but CHEBI:29311, SMILES `[Cl]`, InChI=1S/Cl; MAM02144c "hydrochloride",
  charge 0, HCl, CHEBI:17883. The five v2.0.1 reactions on MAM02144c (MAR00035, MAR07029, MAR07092, MAR07093, MAR07097:
  a xenobiotics lump and four glutathione transferase dechlorinations) write `MAM01442c + MAM02039c` (chloride + H+)
  in v2.1.1 where they wrote MAM02144c. No Reactome v98 export of the 15 pathways holds CHEBI:17883 (grep); chloride
  CHEBI:17996 is in R-HSA-112316 (9 lines), R-HSA-426117 (2), R-HSA-1222556 (1).
- Step 5. Calcium ATPases, yml of both releases. v2.0.1: MAR07629 "transport of Ca2+ (cytosol to extracellular)", 2
  Ca2+ per ATP, nine genes (ATP2A1-3, ATP2B1-4, ATP2C1-2); MAR00119 "Ca ATPase", 1 Ca2+ per ATP, ATP2B1-4, proton
  written in e, EC 7.1.2.1. v2.1.1: MAR07629 absent; MAR00119 "transport of Ca2+ (cytosol to extracellular), PMCA", 1
  Ca2+ per ATP, ATP2B1-4 (ENSG00000058668, 67842, 70961, 157087; symbols from v2.1.1 genes.tsv), proton in c, EC
  7.2.2.10; new MAR20212 "(cytosol to endoplasmic reticulum), SERCA" 2 Ca2+[c] -> 2 Ca2+[r] per ATP, ATP2A1-3;
  MAR20213 "(cytosol to Golgi apparatus), SERCA" 2 Ca2+ per ATP, ATP2A1-3; MAR20214 "(cytosol to Golgi apparatus),
  SPCA" 1 Ca2+ per ATP, ATP2C1-2; MAR20215 "(endoplasmic reticulum to cytosol)" ITPR1-3, RYR1-3, TMCO1; MAR20216
  "(Golgi apparatus to cytosol)" ITPR1-3, RYR1-3; new species MAM01413r and MAM01413g. So none of the five genes of
  `HUMAN_GEM_CATALYSIS_REMOVED` sits on a plasma-membrane reaction in v2.1.1; they sit on the three new store-filling
  reactions. Next: decision 9.75 (the stores), ChEBI 258 for every id, item 37o Q3.
- Step 6. ChEBI release 258 (`chebi_core.obo.gz`, "data-version: chebi/258", sha256 24b3211e..., the engineering
  worktree's copy) read for Q3's 17 base ids, with both releases' rows and an InChIKey computed by RDKit from each
  row's own metInChI. Output saved whole: `human_gem_v2_1_1_adjudication_2026-12-04/q3_chebi258_check.md`. All 17
  v2.0.1 ids are neither a primary id nor an alt_id in ChEBI 258. 16 replacements: 10 match the row's InChIKey
  exactly (MAM00604 CHEBI:34461, MAM00623 76591, MAM00821 192089, MAM01161 2198, MAM01450 16113, MAM01597 57287,
  MAM03142 28940, MAM03155 17151, MAM03630 70744 after v2.1.1 also gave the row its L stereo; MAM03813 has no InChI
  and matches by name, formula C25H52NO7P and charge 0); 4 are the conjugate acid of the anion the model holds, same
  skeleton and stereo (MAM00341 80549, MAM00664 86366, MAM03136 20106 where ChEBI also has the anion CHEBI:27622,
  MAM01315 76451 alloxan, model charge -2); 2 have the same connectivity with stereo the row leaves undefined
  (MAM01766 ecgonine 4743, also acid for anion; MAM02744 phylloquinone 18067). **MAM03569 is not blank in v2.1.1: the
  base id is gone**, merged by #1090 into MAM00008 "(11Z,14Z)-eicosadienoic acid" (CHEBI:77220, "(11Z,14Z)-
  icosadienoate", exact InChIKey match; `metRetired` of MAM00008c/e names MAM03569c/e). MAM01315's v2.0.1 row carried
  the InChI of another compound (C5H4N4O2, oxypurinol per #1104); v2.1.1's is alloxan's.
- Step 7. The same script for items 1, 3 and 4 (`items_1_3_4_chebi258_check.md`). MAM03787 v2.0.1 CHEBI:137735 is
  "Linoleic acid(d4)"; its successor MAM02387 "linoleate" holds CHEBI:17351 "linoleic acid" (conjugate acid of
  CHEBI:30245 linoleate; not labelled) in both releases, same InChIKey skeleton as MAM03787's row. MAM20076: same
  row in both releases but for id and compartment (n -> c), CHEBI:72959 "N-hexadecanoylsphingosine", exact match.
  MAM01442 v2.0.1: CHEBI:29311 "chlorine(.)", charge 0, against the model's own name "chloride" and charge -1; v2.1.1:
  CHEBI:17996 "chloride", charge -1, InChIKey VEXZGXHMUGYJMC-UHFFFAOYSA-M equal to the row's. MAM02144 v2.0.1:
  CHEBI:17883 "hydrogen chloride", "is conjugate acid of chloride". 2-hydroxyglutarate: v2.0.1 had MAM00653
  "2-hydroxyglutarate" [c] (CHEBI:17084, no stereo; product of MAR00718 L2HGDH and MAR00719 PHGDH), MAM03188
  "2-Hydroxy-Glutarate" [c,e] (CHEBI:11596, no stereo) and MAM20012 "(R)-2-hydroxyglutarate" [m]; v2.1.1 has MAM03188
  "(S)-2-hydroxyglutarate" [c,e,m] (CHEBI:16782, conjugate base of CHEBI:32797) and MAM20012 [m,c,e] (CHEBI:15801),
  MAR00718 now "(S)-2-hydroxyglutarate:ubiquinone oxidoreductase" in m on MAM03188m (L2HGDH, ENSG00000087299) and
  MAR00719 "phosphoglycerate dehydrogenase ((R)-2-hydroxyglutarate)" on MAM20012c. MAM00625 "27-hydroxycholesterol"
  [c,m] and MAM00623 "26-hydroxycholesterol" both held the one compound CHEBI:76591 (same InChIKey). MAM03322
  "Methylcobalamin" [c] was the product of MAR03138 alone (no gene); v2.1.1 keeps only the enzyme-bound MAM00189c
  "[methionine synthase]-methylcob(I)alamin". MAM01391 "beta-GalNAc-globoside" carried CHEBI:18208, which is
  **benzylpenicillin**, with benzylpenicillin's InChI.
- Step 8. Where the project names the vanished ids (this worktree, `main` at 850da4c). `MANUAL_HUMAN_GEM_MAPPINGS`
  (`evidence/laboratory_abnormality_labels.py`): `"CHEBI:28115": {"MAM03322"}` (methylcobalamin) and `"CHEBI:32797":
  {"MAM00653"}` with the comment "(S)-2-hydroxyglutaric acid -> 2-hydroxyglutarate (the L2HGDH substrate; the R form
  is MAM20012)". `configs/brenda_metabolite_enzyme_regulation.csv` (written by
  `experiments/map_brenda_regulation_to_graph.py`): 22 rows MAM02144 with ligand "Cl-" and 5 rows MAM01442 with ligand
  "chloride"; MAM03322 cofactor_of Q99707 (MTR, "methylcobalamin"); MAM00625 inhibits O60906 ("27-Hydroxycholesterol");
  MAM01391 inhibits P55786 with ligand "**penicillin**", so that row came from the mis-annotation of step 7 and was
  never about the globoside. Decision 9.68's sentence "Human-GEM holds methylcobalamin" was true of v2.0.1 only.
  `hp-base.owl` is not on disk here, so the HPO terms behind the two manual mappings were not read. Next: upstream
  pull-request and issue texts and the release notes (api.github.com), the licence, UniProt and Reactome for the
  calcium reactions, a second source for the ChEBI ids.
- Step 9. Licence. `https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.1.1/LICENSE.md` read with
  `experiments/read_public_page.py` (4 December 2026, 22:18Z; saved `pages/bb5e0179a1e9bdb5.txt`, 17,068 bytes, sha256
  bb5e0179a1e9bdb55634a4303784cf73c297a1dcee27b92cd546bf398075531c): headed "Attribution 4.0 International", body
  "Creative Commons Attribution 4.0 International Public License". The same bytes (same SHA-256) are `LICENSE.md` in
  the git objects of tag v2.1.1 in the upstream clone (second route, git protocol). `README.md`, `citation.cff` and
  `pyproject.toml` at the tag state no licence of their own (grep "licen": only a Gurobi line in the README).
  `docs/data_sources.md` row 8 on `main` has the licence column "open", not a named licence.
- Step 10. GitHub's API is closed to this session, by the session's proxy and not by GitHub:
  `api.github.com/repos/SysBioChalmers/Human-GEM/releases/tags/v2.1.1` and `.../v2.1.0` answered HTTP 403 through
  `experiments/read_public_page.py` (22:18Z), and the body (one curl) is the proxy's own message, "GitHub access to
  this repository is not enabled for this session". The session's repository tool gives git reads only for this
  public repository. So the release notes (the text of the GitHub release) and the comment threads of the pull
  requests and issues were NOT read; this is not a finding about them. Addresses for the owner:
  `https://github.com/SysBioChalmers/Human-GEM/releases/tag/v2.1.1`, `.../releases/tag/v2.1.0`,
  `.../pull/1088`, `/pull/1090`, `/pull/1104`, `/pull/1106`, `/pull/1116`, `/issues/1119`, `/issues/1000`,
  `/issues/1085`. What was read instead: the squash-merge commit message of each pull request (the PR's own
  description as merged; step 3), the release merge commits (`6812be2a` "Merge pull request #1146 from
  SysBioChalmers/release/2.1.1 / chore: version 2.1.1", no notes in it), and issue #1119's body as the item 21 record
  quotes it from the search API on 24 November. `git fetch --depth=400 origin develop` in the upstream clone:
  `develop` is still `3c5fe86d` (18 November 2026), 280 commits past v2.1.1; on it MAR20096 and MAR20097 are named
  "ceramidase (N-hexadecanoylsphing-4-enine)" / "(N-dodecanoylsphing-4-enine)" and keep the cytosol and the four-gene
  rule, and no commit after v2.1.1 touches MAR00119, MAR20212-MAR20216, MAM20076 or MAM00189c.
- Step 11. UniProt, `rest.uniprot.org/uniprotkb/search` (TSV, 16 reviewed human entries, fields subcellular location
  and catalytic activity; read 22:20Z, saved `pages/fbfd0d943d5ff182.txt`, sha256 fbfd0d94...). ATP2B1-4 (P20020,
  Q01814, Q16720, P23634): "Cell membrane", RHEA:18105 "Ca(2+)(in) + ATP + H2O = Ca(2+)(out) + ADP + phosphate +
  H(+)", EC 7.2.2.10. ATP2A1-3 (O14983, P16615, Q93084): "Endoplasmic reticulum membrane", "Sarcoplasmic reticulum
  membrane" (ATP2A3 also "Nucleus membrane"); no Golgi location on any of the three. ATP2C1 (P98194): "Golgi
  apparatus, trans-Golgi network membrane", "Golgi stack membrane"; ATP2C2 (O75185): trans-Golgi network membrane and
  "Cell membrane". ITPR1-3: "Endoplasmic reticulum membrane" and secretory vesicle membrane; RYR1-3: "Sarcoplasmic
  reticulum membrane"; TMCO1 (Q9UM00): ER membrane, "Golgi apparatus membrane"; all seven RHEA:29671 "Ca(2+)(in) =
  Ca(2+)(out)". So UniProt agrees with v2.1.1's MAR00119 (PMCA alone), MAR20212 (SERCA to ER), MAR20214 (SPCA to
  Golgi) and MAR20215 (ER release); it gives no Golgi location for SERCA (MAR20213) or for the IP3 and ryanodine
  receptors (MAR20216), which rest on the papers upstream cites (PMIDs 15590060, 20439740, 9736609), not yet read.
- Step 12. PubMed (connector, abstracts only, 4 December 2026) for the papers v2.1.1 cites on the Golgi reactions.
  Van Baelen et al. 2004, PMID 15590060, doi:10.1016/j.bbamcr.2004.08.018 (review): "the Golgi complex contains
  Ca(2+)-uptake mechanisms consisting of the well-known sarco/endoplasmic reticulum Ca(2+)-transport ATPases (SERCA)
  and the much less characterized secretory-pathway Ca(2+)-transport ATPases (SPCA)". Lissandron et al. 2010, PMID
  20439740, doi:10.1073/pnas.1004702107: in the trans-Golgi "Ca(2+) uptake depends exclusively on the activity of the
  secretory pathway Ca(2+) ATPase1 (SPCA1), whereas the sarco-endoplasmic reticulum Ca(2+) ATPase (SERCA) is
  excluded; (ii) IP(3) generated by receptor stimulation causes Ca(2+) uptake rather than release; (iii) Ca(2+)
  release can be triggered by activation of ryanodine receptors in cells endowed with robust expression of the latter
  channels (e.g., in neonatal cardiac myocyte)". Pinton et al. 1998, PMID 9736609, doi:10.1093/emboj/17.18.5298 (HeLa):
  "The Golgi apparatus can thus be regarded as a bona fide IP3-sensitive intracellular Ca2+ store". Vanoevelen et al.
  2005, PMID 15831496, doi:10.1074/jbc.M501026200: "Accumulation of Ca(2+) into the Golgi apparatus is mediated by
  sarco(endo)plasmic reticulum Ca(2+)-ATPases (SERCAs) and by secretory pathway Ca(2+)-ATPases (SPCAs)". Wang et al.
  2016, PMID 27212239, doi:10.1016/j.cell.2016.04.051: "TMCO1 is an ER transmembrane protein that actively prevents
  Ca(2+) stores from overfilling". So the Golgi reactions MAR20213 and MAR20216 have literature behind them, with a
  sub-compartment qualification (SERCA and the IP3-evoked release are of the cis/medial Golgi, not the trans-Golgi)
  that one Golgi compartment cannot carry. No neuron-specific statement was read.
- Step 13. Decision 9.75 (row read to its end) and the Reactome v98 exports: the project already carries each of
  these steps from Reactome, `reaction_427910` "ATP2A1-3 transport Ca2+ from cytosol to ER lumen", `reaction_936883`
  "ATP2C1/2:Mg2+ transport cytosolic Ca2+ to Golgi lumen", `reaction_169683` "IP3R:I(1,4,5)P3 tetramer transports Ca2+
  from ER lumen to cytosol", `reaction_2855020` "RYR tetramers transport Ca2+ from sarcoplasmic reticulum lumen to
  cytosol", and `reaction_418309` "ATP2B1-4 transport cytosolic Ca2+ to extracellular region" (names grepped from the
  SBMLs). `ORGANELLE_CALCIUM_STORES` (`graph/reactome_import.py` line 176) has stores for r, m, i and l and none for
  g. So v2.1.1's MAR20212 and MAR20215 state again what RCT_427910, RCT_169683 and RCT_2855020 state (each SERCA,
  IP3 receptor and ryanodine receptor gene would catalyse two reactions for one step), MAR20214 states again what
  RCT_936883 states, and MAR20213 and MAR20216 are steps Reactome's exports do not hold. Whether the import routes
  the Human-GEM copies to the store pools was not measured (it needs the v2.1.1 build of 9.151 step 3).
- Step 14. KEGG, `rest.kegg.jp/conv/chebi/...` (two requests, 22:20Z and 22:21Z; saved `pages/d1c3abaf66d6b28c.txt` and
  `pages/9bfc9c6c2ed3f017.txt`), as a second source for the ChEBI ids, by the KEGG id each v2.1.1 row carries: C16534
  -> 80549; C13713 -> 34461; C15610 -> **17703** ("26-hydroxycholesterol", C25 stereo unspecified in ChEBI 258, where
  v2.1.1 gives 76591, the (25R) form whose InChIKey the row has); C05587 -> 1582 (neutral 3-methoxytyramine, conjugate
  base of v2.1.1's 192089); C05643 -> 2198; C00187 -> 16113; C00010 -> 15346 (neutral coenzyme A, conjugate acid of
  v2.1.1's 57287); C10858 -> 4743 and 176716 (the latter a 2-star record with exactly the row's stereo layer); C02059
  -> 18067; C05584 -> 20106 and 27622; C05443 -> 28940; C00379 -> 17151; C16525 -> 73731 (conjugate acid of 77220);
  C04230 -> 17504 and 183975, a class and another lysophosphatidylcholine, so KEGG does not confirm MAM03813's
  74340; C00698 -> **17996** (chloride); C01595 -> 17351 and 30245; C03196 -> 16782 and 32797; C01087 -> 15801 and
  32796; C07599 (alloxan's KEGG id in v2.0.1, removed in v2.1.1) -> 28315, which ChEBI 258 names "alloxanthine", the
  compound whose InChI the v2.0.1 row carried; C06340 no ChEBI link. MAM00664, MAM01315 and MAM03630 carry no KEGG id
  in v2.1.1. HMDB as the second source for those four: `hmdb.ca/metabolites/HMDB0000339.xml` refused by the site's
  robots file (22:21Z); respected, not retried.
- Step 15. UniProt for the four ceramidases (`rest.uniprot.org`, 22:22Z, saved `pages/177690f1202c806f.txt`, sha256
  177690f1...): ASAH1 Q13510 "Lysosome", "Optimum pH is 3.8-5.0 for the hydrolysis of N-dodecanoylsphing-4-enine",
  RHEA:38891 (PubMed:12764132, 15655246) and RHEA:41291; NAAA Q02083 "Lysosome", "Optimum pH is 4.5 with
  N-palmitoylethanolamine as substrate", RHEA:38891 and RHEA:41291 each on PubMed:15655246 alone; ACER2 Q5QJU3 "Golgi
  apparatus membrane", "Optimum pH is 7.5-9.0", both Rhea ids; ASAH2 Q9NR71 "Cell membrane", "Optimum pH is 7.5-9.5
  for N-hexadecanoylsphing-4-enine", both Rhea ids. So upstream's statement in #1088 ("UniProt assigns RHEA:38891 and
  RHEA:41291 to NAAA, ASAH1, ASAH2 and ACER2") is right about catalysis and silent about place, and the rows' reason
  for leaving ASAH2 and ACER2 off a lysosomal reaction still reads as written. v2.1.1 yml: ASAH2 and ACER2 stay on the
  generic ceramidase reactions MAR00716 and MAR00753 (both releases, same rule), MAM20076c is in MAR20096 alone, and
  MAR08211 (lysosomal ceramide pool) is ASAH1 alone. Next: write the report.
- Step 16. Smaller checks before the report. `configs/brenda_metabolite_enzyme_regulation.csv`: the 22 MAM02144 rows
  ("Cl-") and the 5 MAM01442 rows ("chloride") share one enzyme, P05164 (myeloperoxidase): "chloride" activates,
  "Cl-" inhibits. `LICENSE.md` at v2.0.1 has the same SHA-256 as at v2.1.1; its last change is `b6a8caef` (6 April
  2018, "fix: replace MIT license with CC-BY"). The Zenodo page the engineering pass saved (v1.19.0, sha256
  355c7df3...) states rights "Creative Commons Attribution 4.0 International", `cc-by-4.0`. MAM00189c
  "[methionine synthase]-methylcob(I)alamin" (KEGG C06410, no ChEBI id) is in MAR09550 (MTRR) alone in both
  releases. PubMed, abstract only: Watkins and Rosenblatt 1988, PMID 3384945, doi:10.1172/JCI113507, "low levels of
  methylcobalamin synthesis in cultured cells", "the methylcobalamin-dependent enzyme, methionine synthase". Decisions
  9.113, 9.114 and 9.127 name "`MAR00119` and `MAR07629`" as the PMCA's two reactions on v5 (history, v2.0.1). On
  `main`, MAM03569 is named only by the guard test's list of the 17.
- Step 17. Report written: `human_gem_v2_1_1_adjudication_2026-12-04.md`, sections 1 to 7. Not registered in
  `configs/documentation_registry.json` (no config edited, as briefed). Pass complete; no model fallback occurred.
