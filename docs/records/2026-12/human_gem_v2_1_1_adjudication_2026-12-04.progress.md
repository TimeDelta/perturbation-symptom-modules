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
