# Human-GEM v2.1.1: the adjudication of decision 9.151, step (3)

Research pass of 4 December 2026, on Fable 5.2 throughout (no fallback). It edits no code, config or decision row;
every row or value below is a proposal, and each ruling it names is the owner's. Step log:
`human_gem_v2_1_1_adjudication_2026-12-04.progress.md`. Saved sources:
`human_gem_v2_1_1_adjudication_2026-12-04/` (five upstream commit messages, two ChEBI check outputs, and `pages/`,
every page read with `experiments/read_public_page.py`, each with its address, time and SHA-256).

**Graphs and files the statements here are about.** Human-GEM v2.0.1 (tag commit `93e8d292a0cb`; the files in the
main checkout's `data/raw`, yml sha256 `3b944902...`) and v2.1.1 (tag commit `6812be2a5c15`; the files the
engineering pass fetched, SHA-256 as in its step 5); ChEBI release 258 (`chebi_core.obo.gz`, header date 04:12:2026,
sha256 `24b3211e...`); Reactome release 98 (15 pathway exports). **No graph was built or read in this pass**: every
statement is about the model files and the code, and a count on the v2.1.1 graph is still owed where a section says
so. The v5 measurements quoted from decision rows are history, taken on v2.0.1.

**Sources and their limits.**
- Upstream's own record was read from git, not from GitHub's pages: the squash-merge commit message of each pull
  request (which is the pull request's description as merged), the model tables' `metRetired`/`rxnRetired` columns,
  and `data/deprecatedIdentifiers/`. The read-only clone is `/home/user/sysbiochalmers/human-gem`.
- **GitHub's API and pages were not readable, and that is not a finding about them.** `api.github.com` answered 403
  with this session's proxy message ("GitHub access to this repository is not enabled for this session"); the
  repository tool grants git reads only. So the **release notes** (the text of the GitHub releases v2.1.0 and v2.1.1)
  and the **comment threads** of the pull requests and issues are unread. Addresses for the owner to open, if they
  want them read: `https://github.com/SysBioChalmers/Human-GEM/releases/tag/v2.1.1`, `.../releases/tag/v2.1.0`,
  `.../pull/1088`, `/pull/1090`, `/pull/1104`, `/pull/1106`, `/pull/1116`, `/issues/1000`, `/issues/1085`,
  `/issues/1119`. The release merge commit itself says only "chore: version 2.1.1".
- Second sources: ChEBI 258 (structures and conjugate relations), KEGG's ChEBI cross-links (`rest.kegg.jp`), UniProt
  (`rest.uniprot.org`), PubMed abstracts through the connector. HMDB refused by its robots file (respected).
- Upstream's `develop` is unchanged since 18 November 2026 (`3c5fe86d`), and changes none of the items below.

## 1. The five rows left as written against v2.0.1

Row numbers are the lines of `configs/human_gem_corrections.csv` on `main` (the v2.0.1 table).

### 1a. Line 8, `value,MAM03787c,metChEBIID,CHEBI:137735,CHEBI:30245` (ruling Q1): drop the row

- **Why the row exists.** MAM03787c "Octadecadienoate (N-C18:2)" carried CHEBI:137735, which ChEBI names "Linoleic
  acid(d4)", a deuterated standard (item 37o, Q1/Q2); the row gave it linoleate's id.
- **What upstream did.** #1090 (`bc91e552`, 26 September 2026): "merge 37 duplicate metabolites and the reactions they
  made identical". v2.1.1 has no MAM03787; `metRetired` of **MAM02387c** ("linoleate") lists `MAM03787c;ocdcya_c`,
  and MAR00729, MAM03787c's only reaction, now produces MAM02387c.
- **ChEBI 258.** MAM02387 holds CHEBI:17351 "linoleic acid" in both releases (3-star, "is conjugate acid of
  linoleate" CHEBI:30245; InChIKey skeleton `OYHQOLUKZRVURQ-HZJYTTRNSA`, the same as MAM03787c's own row). Not
  isotopically labelled, and present in the release, so both guards pass. **Second source:** KEGG C01595 (the KEGG id
  on both rows) links to CHEBI:17351 and CHEBI:30245.
- **Proposal: drop the row.** Its target is gone and its successor carries a correct, unlabelled id. No new row is
  proposed to move MAM02387 from the acid (17351) to the anion (30245): the bridge treats conjugates as one, and
  MAM02387 held 17351 under v2.0.1 with no row. This is the case the engineering pass already handled for lines 13
  and 14 (corrected value held upstream at the successor id). **Settled by the sources.**

### 1b. Line 60, `species_added,MAM20076l,copy_of,,MAM20076n`: re-anchor the template to MAM20076c

- **Why the row exists.** Ruling "accept the five NAAA verdicts" (20 November 2026): MAR20096 (C16 ceramide
  hydrolysis) moves to the lysosome, and needs a lysosomal copy of its substrate.
- **What upstream did.** #1088 (`7f3709c0`, 27 September 2026): "MAM20076n (N-hexadecanoylsphing-4-enine) was
  cytosolic but had an n suffix, a typo from addAAnewRxn20230518.m whose input lists it in c: renamed to MAM20076c,
  and MAM20076n added to the deprecated metabolites." v2.1.1's MAM20076c has `metRetired` MAM20076n and the same
  name, formula, charge, HMDB, CHEBI:72959 ("N-hexadecanoylsphingosine", exact InChIKey match in ChEBI 258) and
  InChI as v2.0.1's MAM20076n. It is the same species under a corrected id; nothing else about it changed.
- **Proposal:** `species_added,MAM20076l,copy_of,,MAM20076c`, sources and ruling cells unchanged. In the note, the
  passage from "a copy of MAM20076n, the pinned model's only row" to the end becomes, as a proposal: "a copy of
  MAM20076c, the pinned model's only row of N-hexadecanoylsphingosine, in compartment l. Under the v2.0.1 pin the
  template was MAM20076n, an id ending in n on a cytosolic species; upstream renamed it MAM20076c in v2.1.1 (PR
  #1088: 'a typo'), re-anchored 4 December 2026 (decision 9.151). MAM20076c, whose only reaction MAR20096 is, is then
  in no reaction and keeps its row." The sentence about "the alternative ... not chosen" goes: upstream made that
  rename itself, and the ruling (the reaction is lysosomal) stands beside it. **Settled by the sources; mechanical.**

### 1c. Line 70, `reaction_species,MAR20096,MAM20076n,MAM20076n,MAM20076l`: re-anchor the participant

- v2.1.1 writes MAR20096 as `MAM02040c + MAM20076c -> MAM02674c + MAM02929c`.
- **Proposal:** `reaction_species,MAR20096,MAM20076c,MAM20076c,MAM20076l`, other cells unchanged. In the note, "Its
  pinned id ends in n but its compartment field is c ... renamed MAM20076c there), so the pinned reaction is wholly
  cytosolic and nothing is taken from the nucleus. With the move the species becomes MAM20076l, a new species (as
  MAM20076n, compartment l)" becomes "The pinned id is MAM20076c since v2.1.1 (MAM20076n under v2.0.1, an n suffix
  on a cytosolic species; PR #1088). With the move the species becomes MAM20076l, a new species (as MAM20076c,
  compartment l)". The row's first note sentence already quotes v2.1.1's rule and stays true; `develop` still has it.
- The owner's ruling against upstream's cytosol stands (9.151 (2)). Nothing upstream has published since changes
  the evidence: `develop` keeps both reactions in the cytosol, and issue #1119 (as the item 21 record quotes it,
  24 November) still says no ceramidase acts there. **Settled; mechanical.**

### 1d. Lines 74 and 79, `reaction_gene_rule` of MAR20096 and MAR20097: re-anchor the pinned value only

- **Why the rows exist.** v2.0.1 had NAAA alone; the accepted verdict was "two ceramide reactions move with a
  two-gene rule" (item 37o), ASAH1 or NAAA, with ASAH2 and ACER2 "left off because they are not lysosomal and work
  at neutral to alkaline pH" (the rows' own notes).
- **What upstream did.** #1088: "MAR20096 and MAR20097 (C16 and C12 ceramide hydrolysis) had NAAA only. UniProt
  assigns RHEA:38891 and RHEA:41291 to NAAA, ASAH1, ASAH2 and ACER2: the GPR is now ASAH1 or ASAH2 or ACER2 or NAAA."
  v2.1.1 yml, both reactions: `ENSG00000104763 or ENSG00000138744 or ENSG00000177076 or ENSG00000188611` (ASAH1,
  NAAA, ACER2, ASAH2 by v2.1.1's `genes.tsv`).
- **Re-read on 4 December 2026, UniProt** (`pages/177690f1202c806f.txt`): upstream is right that all four carry both
  Rhea reactions, and the place is what separates them. ASAH1 Q13510 "Lysosome", "Optimum pH is 3.8-5.0"; NAAA
  Q02083 "Lysosome", "Optimum pH is 4.5 with N-palmitoylethanolamine"; ACER2 Q5QJU3 "Golgi apparatus membrane",
  "Optimum pH is 7.5-9.0"; ASAH2 Q9NR71 "Cell membrane", "Optimum pH is 7.5-9.5 for N-hexadecanoylsphing-4-enine".
  So the rows' reason holds for a lysosomal reaction, on two sources (UniProt, and upstream's own issue #1119).
- **Nothing is lost by leaving the two off:** ASAH2 and ACER2 stay on the generic ceramidase reactions MAR00716 and
  MAR00753 in v2.1.1, with the same rule as in v2.0.1.
- **Proposal:** in each row only `pinned_value` changes, to
  `ENSG00000104763 or ENSG00000138744 or ENSG00000177076 or ENSG00000188611` (to be taken in the exact form the
  reader of `human_gem_corrections.py` yields, yml or SBML order); `corrected_value` stays
  `ENSG00000104763 or ENSG00000138744`. The notes' "Adds ASAH1 (ENSG00000104763) ..." / "Adds ASAH1, whose best
  ceramide substrate this is" need one dated clause, since on v2.1.1 the row no longer adds ASAH1 but removes two
  genes: "Since the v2.1.1 pin (4 December 2026) upstream's rule already holds ASAH1 and NAAA, and the row removes
  ASAH2 and ACER2 from it for the reason that follows." **Settled by the standing ruling; the only new fact is that
  the row's effect is now a removal, which the owner may want to see once.**

## 2. MAR07629 (five SERCA/SPCA rows of `HUMAN_GEM_CATALYSIS_REMOVED`)

- **Where it went.** #1116 (`b95a2951`, 29 September 2026): "MAR07629 exported 2 Ca2+ per ATP with the GPR of all
  Ca2+ ATPase families; it is deprecated into the PMCA reaction MAR00119, which gets its ATP-hydrolysis proton in the
  cytosol and EC 7.2.2.10. SERCA pumps Ca2+ into the ER and Golgi, SPCA into the Golgi, and IP3 receptors, ryanodine
  receptors and TMCO1 release it again (new Ca2+[r], Ca2+[g], MAR20212-MAR20216 and seven genes)." `rxnRetired` of
  MAR00119 lists MAR07629.
- **The records.** v2.0.1 had two plasma-membrane calcium ATPase reactions: MAR07629 (2 Ca2+ per ATP; ATP2A1-3,
  ATP2B1-4, ATP2C1-2) and MAR00119 "Ca ATPase" (1 Ca2+ per ATP; ATP2B1-4). v2.1.1 has one, MAR00119 "transport of
  Ca2+ (cytosol to extracellular), PMCA", 1 Ca2+ per ATP, ATP2B1-4 alone. The five genes the project removed from
  MAR07629 are on no plasma-membrane reaction in v2.1.1.
- **Second source.** UniProt (`pages/fbfd0d943d5ff182.txt`): ATP2B1-4 "Cell membrane", RHEA:18105 (one Ca2+ per ATP);
  ATP2A1-3 "Endoplasmic reticulum membrane"/"Sarcoplasmic reticulum membrane"; ATP2C1-2 "Golgi apparatus,
  trans-Golgi network membrane". Reactome v98 has the same split (`reaction_418309`, `reaction_427910`,
  `reaction_936883`). Upstream now agrees with what decision 9.75 (4) did.
- **Proposal, settled by the sources:** delete the five `(gene, "MAR07629")` rows of `HUMAN_GEM_CATALYSIS_REMOVED`
  and rewrite the comment above the table (it describes MAR07629 as the PMCA reaction; from v2.1.1 that is MAR00119,
  with the v2.0.1 state kept as dated history). The `("SLC8B1", "MAR09580")` row stays: v2.1.1's MAR09580 is unchanged
  (SLC8B1 alone). `tests/test_reactome_import.py` line 771 asserts both reaction ids and changes with it. A side
  effect worth knowing: on v2.0.1 graphs each PMCA gene catalysed two extrusion reactions (the v5 counts in decisions
  9.113, 9.114 and 9.127 name "`MAR00119` and `MAR07629`"); on v2.1.1 it is one.
- **Not settled, and the owner's: the five new store reactions.** They touch calcium nodes, so 9.151 (3) asks for
  them one by one.

  | v2.1.1 reaction | what it states | genes | the project already has | sources read |
  |---|---|---|---|---|
  | MAR20212 | 2 Ca2+[c] -> 2 Ca2+[r] per ATP, SERCA | ATP2A1-3 | Reactome `RCT_427910`, into the ER store pool | UniProt: ER/SR membrane |
  | MAR20213 | 2 Ca2+[c] -> 2 Ca2+[g] per ATP, SERCA | ATP2A1-3 | nothing | UniProt gives SERCA no Golgi location; Van Baelen 2004 (review) and Vanoevelen 2005, abstracts: Golgi uptake "by ... SERCAs and by ... SPCAs"; Lissandron 2010, abstract: in the trans-Golgi SERCA "is excluded" |
  | MAR20214 | Ca2+[c] -> Ca2+[g] per ATP, SPCA | ATP2C1-2 | Reactome `RCT_936883` | UniProt: trans-Golgi network membrane |
  | MAR20215 | Ca2+[r] -> Ca2+[c] | ITPR1-3, RYR1-3, TMCO1 | Reactome `RCT_169683` (IP3R) and `RCT_2855020` (RYR), from the ER store pool; TMCO1 nowhere | UniProt: ER (ITPR, TMCO1), SR (RYR); Wang 2016, abstract (TMCO1) |
  | MAR20216 | Ca2+[g] -> Ca2+[c] | ITPR1-3, RYR1-3 | nothing | UniProt gives neither a Golgi location; Pinton 1998, abstract (HeLa): Golgi "a bona fide IP3-sensitive intracellular Ca2+ store"; Lissandron 2010: in the trans-Golgi IP3 "causes Ca(2+) uptake rather than release", ryanodine receptors release it "in cells endowed with robust expression" |

  What this means: **MAR20212, MAR20214 and MAR20215 restate steps the Reactome layer already carries**, so each
  SERCA, SPCA, IP3-receptor and ryanodine-receptor gene would catalyse two reactions for one step, the kind of
  duplicate Q4 merged for H+. **MAR20213 and MAR20216 are new to the graph** (a Golgi store filled by SERCA and
  emptied by the IP3 and ryanodine receptors); the papers behind them are HeLa and cardiac-myocyte work read as
  abstracts, with a sub-compartment split (cis/medial against trans-Golgi) one Golgi node cannot carry, and nothing
  neuron-specific was read. `ORGANELLE_CALCIUM_STORES` has no Golgi store, so as the code stands Ca2+[g] would stay a
  currency node. Options for the owner, each needing the count on the v2.1.1 build first (how many edges each
  duplicate adds, and whether the import routes the Human-GEM copies to the store pools):
  1. keep upstream's five as they come, and accept the doubled SERCA, SPCA and release edges;
  2. keep one statement of each step: remove MAR20212, MAR20214 and MAR20215's catalysts (or the reactions) where
     Reactome carries the step, keeping TMCO1's release, which Reactome lacks, as its own curated row; and rule
     MAR20213 and MAR20216 on their own (keep with a Golgi store pool, keep on the currency node, or leave out until
     a neuronal source is read);
  3. the reverse of 2: let Human-GEM's reactions carry the steps and drop Reactome's four.
  My reading, for what it is worth: 2 is closest to how 9.75 and Q4 were ruled, and the Golgi pair wants a full-text
  read before it is believed for neurons. That is a recommendation, not a finding.

## 3. MAM02144 and MAM01442: chloride, hydrogen chloride, and decisions 9.4 and 9.17

**What upstream did, in three commits.**
- #1104 (`ca86002b`, 28 September 2026): "Structure of a different compound replaced (e.g. ... neutral atoms on
  chloride and K+), and the cross-references that belonged to that compound removed"; "Chloride uses MNXM735978".
  MAM01442 "chloride" (charge -1, formula Cl in both releases) had CHEBI:29311, SMILES `[Cl]`, InChI=1S/Cl in
  v2.0.1; v2.1.1 gives it CHEBI:17996, `[Cl-]`, InChI=1S/ClH/h1H/p-1, HMDB0000492.
- #1106 (`6ce747e6`, 28 September 2026): "HCl is replaced by chloride + H+"; "chloride records the HMR id of the
  merged HCl". MAM02144c "hydrochloride" (charge 0, HCl, CHEBI:17883; cytosol only) is gone; `metRetired` of
  MAM01442c lists MAM02144c; its five reactions (MAR00035, a xenobiotics lump, and the glutathione transferase
  dechlorinations MAR07029, MAR07092, MAR07093, MAR07097) now write `MAM01442c + MAM02039c` where they wrote
  MAM02144c.
- #1090: MetaNetX id of hydrogen chloride (superseded by the above).

**What ChEBI and KEGG say.** ChEBI 258: CHEBI:29311 is "chlorine(.)", a radical, charge 0; CHEBI:17996 is
"chloride", charge -1, InChIKey `VEXZGXHMUGYJMC-UHFFFAOYSA-M`, equal to the v2.1.1 row's; CHEBI:17883 "hydrogen
chloride" "is conjugate acid of chloride". KEGG C00698 (MAM01442's KEGG id in both releases) links to CHEBI:17996.
So upstream's correction of MAM01442 is right on two sources: the v2.0.1 annotation contradicted the model's own
name and charge.

**How it bears on 9.4 and 9.17.** Under v2.0.1 the bridge could not map Reactome's chloride (CHEBI:17996) to
MAM01442, whose id was the radical's, and mapped it through the conjugate relation to MAM02144, hydrogen chloride.
Decision 9.4 kept the two entities apart and gave MAM02144 chloride's charge (the owner: "Definitely the second fix
for chloride so it's separate from hcl"); decision 9.17 records that the remap to MAM01442 "was not made, because
MAM01442 is CHEBI:29311, 'chlorine(.)', a radical at charge 0, so the remap 'would have traded one mis-annotation
for another'"; 9.75 (4) then let Reactome's chloride load the chloride pool through `ION_POOL_ALIASES` "without
being merged". On v2.1.1 both premises are gone: there is no hydrogen chloride entity, and MAM01442 is annotated
chloride. The bridge maps Reactome's CHEBI:17996 to MAM01442 by exact id. No Reactome v98 export holds CHEBI:17883,
so nothing in the Reactome layer is hydrogen chloride; "the two entities become one" means Reactome's chloride and
Human-GEM's chloride, not chloride and HCl. Three places in the code name MAM02144 and would name a base the model
no longer has: `IONS_WITHOUT_A_HUMAN_GEM_CHARGE`, `ION_POOL_ALIASES`, `ION_CHEBI_TERM_OF_BASE`; and 22 rows of
`configs/brenda_metabolite_enzyme_regulation.csv` carry BRENDA's "Cl-" on MAM02144 while 5 carry BRENDA's "chloride"
on MAM01442, a split that was never physiology.

**Options (the ruling is the owner's).**
- **A. One chloride.** Reactome's chloride lands on MAM01442, as v2.1.1 and ChEBI give it; the three MAM02144
  entries are retired (the charge is then read from MAM01442's own -1 and from CHEBI:17996, which agree); the BRENDA
  table is regenerated, its 22 "Cl-" rows moving to MAM01442. Chloride stays separate from HCl in the only sense
  left, since no HCl node exists. This is the remap 9.17 called the fix and could not make. Closest to physiology:
  one ion, one node per compartment, and the same logic as the H+ merge of Q4. To check when it is built: the
  arithmetic 9.4 fixed (GABA-A -1, NKCC1 0, KCC2 0) must come out the same with MAM01442 as the participant
  (`tests/test_chloride_charge_fix.py`), and myeloperoxidase P05164 has "chloride" activating and "Cl-" inhibiting,
  which meet on one node.
- **B. Keep two entities by restoring MAM02144** through the corrections table (the species, and the five
  reactions' participant) and keeping Reactome's chloride on it. This keeps 9.4 to the letter and goes against
  upstream, ChEBI and KEGG: it puts Reactome's chloride back on a node annotated hydrogen chloride, the naming
  artefact 9.4 itself described. It would need the justification CLAUDE.md asks of a non-physiological choice.
- **C. Keep Reactome's chloride as a node of its own**, apart from MAM01442 (an alias as now): two chloride nodes for
  one ion in each compartment, the state Q4 ruled out for H+.
- My recommendation is A, with 9.4 and 9.17 each given a dated addition saying the v2.1.1 pin removed the entity
  the separation was from. Whether A honours "separate from hcl" is for the owner to say.

## 4. The vanished ids

| id (v2.0.1) | upstream | v2.1.1 successor | where the project names it | proposal |
|---|---|---|---|---|
| MAM00653 "2-hydroxyglutarate" [c], CHEBI:17084 (no stereo) | #1090 merge; then #1106: "L- (MAM03188) and D-2-hydroxyglutarate (MAM20012) are separate; L2HGDH oxidises L-2HG in mitochondria ..., PHGDH makes D-2HG" | **MAM03188** "(S)-2-hydroxyglutarate" [c,e,m], CHEBI:16782; `metRetired` of MAM03188c lists MAM00653c | `MANUAL_HUMAN_GEM_MAPPINGS`: `"CHEBI:32797": {"MAM00653"}`, "(the L2HGDH substrate; the R form is MAM20012)" | `"CHEBI:32797": frozenset({"MAM03188"})`. CHEBI:16782 "is conjugate base of (S)-2-hydroxyglutaric acid" (32797) in ChEBI 258, and KEGG C03196 links to both, so the bridge now finds MAM03188 unaided and the entry is redundant but right; keep or drop is the coordinator's. L2HGDH's reaction MAR00718 is on MAM03188m in v2.1.1, so the comment's reason holds. Settled by the sources |
| MAM03322 "Methylcobalamin" [c], no ChEBI id | #1104: "MAR03138 methylated free cob(II)alamin with SAM, duplicating the MTRR reactivation of methionine synthase already modelled with the enzyme-bound cofactor (MAR09550); its product methylcobalamin had no other reaction. Both are deprecated." | **none**; the nearest is MAM00189c "[methionine synthase]-methylcob(I)alamin" (KEGG C06410, no ChEBI id), in MAR09550 (MTRR) alone | `"CHEBI:28115": {"MAM03322"}`; one BRENDA row (cofactor of MTR, Q99707) | **the owner's**, below |
| MAM00625 "27-hydroxycholesterol" [c,m], CHEBI:76591 | #1090 merge | **MAM00623** "26-hydroxycholesterol", CHEBI:76591 "(25R)-cholest-5-ene-3beta,26-diol", the same InChIKey as MAM00625's row (one compound under two names) | one BRENDA row (inhibits SMPD2, O60906, "27-Hydroxycholesterol") | regenerate the BRENDA table; the row moves to MAM00623. Settled |
| MAM01391 "beta-GalNAc-globoside" [c,g,l] | #1106: "No human enzyme makes beta-GalNAc-globoside (para-Forssman): B3GALNT1 only makes globoside and B3GALNT2 does not act on glycolipids (PMID:14724282); its synthesis, reversed lysosomal breakdown and transports are deprecated" | **none** | one BRENDA row (inhibits NPEPPS, P55786), ligand "**penicillin**" | drop with the regeneration. The v2.0.1 row carried CHEBI:18208 and the InChI of **benzylpenicillin**, so BRENDA's penicillin was mapped onto a glycolipid: the edge was false on every graph built on v2.0.1, and v2.1.1 removes its cause. Settled; PMID 14724282 was not read |

**MAM03322, the options.** v2.0.1's methylcobalamin node had one reaction, without a gene, so the label
(CHEBI:28115) sat on a node no gene reached directly. On v2.1.1: (a) drop the mapping, and the label has no node;
(b) map CHEBI:28115 to MAM00189, the methionine-synthase-bound methylcobalamin, which MTRR's reaction makes; (c)
restore MAM03322 and MAR03138 by the corrections table, against upstream's stated reason. For (b), one source read,
abstract only: Watkins and Rosenblatt 1988 (PMID 3384945, doi:10.1172/JCI113507) describe patients "with low levels
of methylcobalamin synthesis in cultured cells" and call methionine synthase "the methylcobalamin-dependent enzyme",
so the measured quantity is the cell's cofactor form; that the HPO term means this assay was not checked
(`hp-base.owl` is not on disk here, so the term behind CHEBI:28115 was not read). (b) is a curated mapping of a free
compound onto a protein-bound one and needs the owner's ruling and a second source; (a) is the conservative default
until then. Decision 9.68's sentence "Human-GEM holds methylcobalamin" was true of v2.0.1 and wants a dated addition
either way.

## 5. Q3 of item 37o: the 17 ids, one by one

Q3: "The 17 metabolites whose ids are not in ChEBI 257 ... take upstream's replacements, each checked individually
rather than as a batch." Checked against ChEBI 258 by structure (an InChIKey computed with RDKit from each row's own
`metInChI`, compared with ChEBI's), name, formula and charge; full output in `q3_chebi258_check.md`. All 17 v2.0.1
ids are neither a primary id nor an alt_id in ChEBI 258. KEGG is the second source where the row has a KEGG id.

| base | model name (charge) | v2.1.1 id, ChEBI 258 name | match to the row's structure | KEGG's ChEBI link | verdict |
|---|---|---|---|---|---|
| MAM00341 | 13,16,19-docosatrienoic acid (-1) | 80549 "13,16,19-Docosatrienoic acid" (2-star) | same skeleton and stereo; ChEBI holds the acid, no anion record linked | C16534 -> 80549 | confirmed, conjugate acid |
| MAM00604 | 21-hydroxyallopregnanolone (0) | 34461 "5-alpha-THDOC" (2-star) | exact InChIKey | C13713 -> 34461 | confirmed |
| MAM00623 | 26-hydroxycholesterol (0) | 76591 "(25R)-cholest-5-ene-3beta,26-diol" | exact InChIKey | C15610 -> 17703 "26-hydroxycholesterol", C25 unspecified | confirmed; KEGG names the stereo-unspecified parent, recorded as a difference of specificity |
| MAM00664 | 2-methylbutyrylglycine (-1) | 86366 "N-(2-methylbutanoyl)glycine" | same skeleton; acid for the anion | no KEGG id | confirmed on ChEBI alone |
| MAM00821 | 3-methoxytyramine (+1) | 192089 "3-methoxytyraminium" | exact InChIKey | C05587 -> 1582, its conjugate base | confirmed |
| MAM01161 | 6-hydroxymelatonin (0) | 2198 "6-hydroxymelatonin" | exact InChIKey | C05643 -> 2198 | confirmed |
| MAM01315 | alloxan (-2) | 76451 "alloxan" (charge 0) | same skeleton as the v2.1.1 row; the v2.0.1 row carried alloxanthine's InChI (#1104: "oxypurinol on alloxan"), and its KEGG C07599 links to 28315 "alloxanthine" | KEGG id removed in v2.1.1 | confirmed on ChEBI alone; the model's charge of -2 on formula C4N2O4 is upstream's and was not examined |
| MAM01450 | cholesterol (0) | 16113 "cholesterol" | exact InChIKey | C00187 -> 16113 | confirmed |
| MAM01597 | CoA (-4) | 57287 "coenzyme A(4-)" | exact InChIKey | C00010 -> 15346, its conjugate acid | confirmed |
| MAM01766 | ecgonine (-1) | 4743 "ecgonine" | same connectivity; the row leaves one stereocentre undefined; acid for the anion | C10858 -> 4743 and 176716 (a 2-star record with exactly the row's stereo layer) | confirmed; 4743 is the curated record |
| MAM02744 | phylloquinone (0) | 18067 "phylloquinone" | same connectivity; ChEBI specifies the side chain's (7R,11R), the row does not | C02059 -> 18067 | confirmed |
| MAM03136 | vanillylmandelate (-1) | 20106 "vanillylmandelic acid" | same skeleton; ChEBI also has the anion, 27622 | C05584 -> 20106 and 27622 | confirmed, conjugate acid; `MANUAL_HUMAN_GEM_MAPPINGS` already maps 20106 to MAM03136, now redundant |
| MAM03142 | vitamin D3 (0) | 28940 "calciol" | exact InChIKey | C05443 -> 28940 | confirmed |
| MAM03155 | xylitol (0) | 17151 "xylitol" | exact InChIKey | C00379 -> 17151 | confirmed |
| MAM03569 | cis,cis-11,14-eicosadienoic acid (-1) | **not blank: the base id is gone**, merged by #1090 into MAM00008 "(11Z,14Z)-eicosadienoic acid", 77220 "(11Z,14Z)-icosadienoate" | exact InChIKey with MAM03569's own row | C16525 -> 73731, its conjugate acid | confirmed as a merge; on `main` only the guard test's list of the 17 names MAM03569 (`tests/test_human_gem_identifier_guards.py` line 72), and one BRENDA row already sits on MAM00008 |
| MAM03630 | Glycylproline (0) | 70744 "Gly-Pro" | exact InChIKey, v2.1.1 having given the row its L stereo (#1107: peptides to all-L) | no KEGG id | confirmed on ChEBI alone |
| MAM03813 | 1-Heptadecanoylglycerophosphocholine (0) | 74340 "1-heptadecanoyl-sn-glycero-3-phosphocholine" | the row has no InChI; name, formula C25H52NO7P and charge 0 agree | C04230 -> 17504 and 183975, a class and another lysophosphatidylcholine: KEGG does not confirm | confirmed by name and formula on ChEBI alone |

**Result.** All 16 replacements name the model's compound, and the 17th is a merge into an id that does. Eleven are
confirmed by KEGG's own cross-link (nine to the same id, two to its conjugate), one by KEGG to the
stereo-unspecified parent, and **four rest on ChEBI alone** (MAM00664, MAM01315, MAM03630, MAM03813): the second
sources tried were KEGG (no id, or a class id) and HMDB (`hmdb.ca` refused by robots). Five of the 16 are a
conjugate acid of the charge state the model holds, which the bridge treats as the same compound; none is
isotopically labelled. The correction to the engineering log's "MAM03569 blank" is the one thing that differs from
what was handed over. Nothing here needs a corrections row. **Settled by the sources**, with the four single-source
rows said so.

## 6. The licence of v2.1.1

**CC BY 4.0, verified.** `LICENSE.md` at tag v2.1.1, read 4 December 2026 at
`https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.1.1/LICENSE.md` (`pages/bb5e0179a1e9bdb5.txt`, sha256
`bb5e0179a1e9bdb55634a4303784cf73c297a1dcee27b92cd546bf398075531c`): the file is headed "Attribution 4.0
International" and its operative title is "Creative Commons Attribution 4.0 International Public License". The same
bytes are `LICENSE.md` in the git objects of the tag (second route), and at v2.0.1 (same SHA-256), so the terms did
not change with the pin; the file's last change is commit `b6a8caef`, 6 April 2018, "fix: replace MIT license with
CC-BY". A second place the provider states it: the Zenodo record of the archive DOI (10.5281/zenodo.4099692, which
resolves to v1.19.0; the page the engineering pass saved, sha256 `355c7df3...`) gives rights "Creative Commons
Attribution 4.0 International", SPDX `cc-by-4.0`. `README.md`, `citation.cff` and `pyproject.toml` at the tag state
no licence. Proposal for row 8 of `docs/data_sources.md`, whose licence cell reads "open": "**CC BY 4.0, verified**:
`LICENSE.md` at tag v2.1.1, 'Creative Commons Attribution 4.0 International Public License' (read 4 December 2026,
sha256 bb5e0179...; identical at v2.0.1)", with the quote and addresses added to `docs/label_source_review.md`
section 11. Attribution is the condition; the project already cites the model.

## 7. Summary

**Settled by the sources (mechanical to apply):**
- Corrections table: drop line 8 (MAM03787c; its successor MAM02387 is correctly annotated); re-anchor line 60's
  template and line 70's participant from MAM20076n to MAM20076c; re-anchor the `pinned_value` of lines 74 and 79 to
  upstream's four-gene rule, the two-gene `corrected_value` standing on the owner's ruling and on UniProt's
  locations and pH optima.
- MAR07629 was deprecated into MAR00119, now PMCA alone: the five SERCA/SPCA rows of `HUMAN_GEM_CATALYSIS_REMOVED`
  go, upstream having done what they did.
- Successors: MAM00653 -> MAM03188 (repoint the manual mapping of CHEBI:32797), MAM00625 -> MAM00623, MAM02144 ->
  MAM01442; MAM01391 and MAM03322 have none. The BRENDA table is regenerated on v2.1.1 (the MAM01391 row was a
  penicillin mis-mapping and goes).
- Q3: the 16 replacements and the MAM03569 merge all check out against ChEBI 258; of the 16, eleven have KEGG's
  cross-link to the same id or its conjugate, one to the stereo-unspecified parent, and four rest on ChEBI alone.
- The licence is CC BY 4.0, verified at the tag.

**Left for the owner:**
1. **Chloride (9.4, 9.17):** option A (one chloride on MAM01442, the three MAM02144 entries retired), B or C.
2. **The five new calcium store reactions MAR20212 to MAR20216:** keep, de-duplicate against Reactome, or hold the
   Golgi pair; the count on the v2.1.1 graph comes first.
3. **Methylcobalamin's label (CHEBI:28115):** no node, the enzyme-bound MAM00189, or MAM03322 restored.
4. To see once: lines 74 and 79 now remove ASAH2 and ACER2 from upstream's rule instead of adding ASAH1 to it.
5. Whether to open the GitHub release notes and threads this session could not reach (addresses at the top).

**Not done here:** no graph was built; the counts 9.151 (3) asks for (changes on routes to labelled nodes) are still
owed on the v2.1.1 build. This record and its log are not yet in `configs/documentation_registry.json`, which the
pass was told not to edit. Text that goes stale with these changes and was not touched: the comments above
`IONS_WITHOUT_A_HUMAN_GEM_CHARGE`, `ION_POOL_ALIASES` and `HUMAN_GEM_CATALYSIS_REMOVED` in
`experiments/build_neuronal_graph_variant.py`, the comment on line 84 of
`mechanistic_pathway_learning/evidence/laboratory_abnormality_labels.py`, and the v2.0.1 sentences of decisions 9.4,
9.17, 9.68 and 9.75 (dated additions, the owner's wording first).
