# Decision 9.151, step (3): the changed transmitter and ion reactions, the 155 reactions upstream removed, and the three merged calcium-store steps (Human-GEM v2.0.1 to v2.1.1)

Research pass P2 of the Fable queue of 8 December 2026, run on Fable 5.2 (`claude-fable-5-2`). Round 1 written 8
December 2026; round 2 (sections 13 to 17, and sections 4, 6 to 12 brought up to date) written the same day; corrected in place on 8 December 2026 after its independent check (section 19 lists every
correction). **This record is a proposal: nothing in it is ruled, built or adopted.** Every option below is the
owner's to choose; every drafted row reads "PROPOSED 2026-12-08, not ruled".

**Graph the numbers are from.** Every count here is a property of the two releases' model files (the pin v2.0.1,
`data/raw/Human-GEM/model/Human-GEM.yml`, commit `93e8d292a0cb`; and v2.1.1, the held copy
`data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/`), not of a graph. No graph has been built on
v2.1.1. Step (3)'s count is to be taken on the rebuild's own graph (the owner, 7 December 2026: "c13 after"), and
that count may differ from the counts here, because the neuronal build deletes or replaces some Human-GEM reactions
(section 2.3) and the currency tagging changes what a participant sends.

**The pass is larger than its first brief.** On 8 December 2026 the owner ruled sheet question 33 (ii) "yes. All
155": every reaction upstream removed between the pin and v2.1.1 is adjudicated one by one, not only those touching a
transmitter or ion node; and ruled question 29's three shared calcium-store steps as "one node based on the two
sources". Both rulings are in scratch (`owner_answers_1208.md`, D5 and D3) and not yet on `main`. Round 1 did not finish the 155; **round 2 did: every one of the 155 has a section** (group 1 in section 3, group 2
in section 15, group 3 in sections 16 and 17), and every changed or added reaction under the two lists has one
(sections 3, 5 and 13). Section 8 gives the counts, section 9 what is still owed to sections already written, and
section 12 every question for the owner.

Files beside this record, in `item21_9151_transmitter_calcium_changes_2026-12-08/`:

| file | what it is |
|---|---|
| `list_changes.py` | the listing script (engineering): removed, changed and added reactions from the two `Human-GEM.yml` files, name-list hits, twins by `rxnRetired` |
| `removed.tsv`, `changed.tsv`, `added.tsv`, `counts.txt` | its output |
| `removed_prs.tsv` | the upstream pull request of each removal, from the 24 November sweep's classified diff (cross-check) |
| `group_removed.py`, `table_155.tsv` | the reading-order group of each of the 155 and the full table |
| `read_reactome_reactions.py`, `pages/reactome_v98_calcium_store_reactions.txt` | the four Reactome reactions as the held v98 exports state them |
| `europepmc_abstracts.py`, `pages/europepmc/` | Europe PMC records read, each saved with address, time and SHA-256 |
| `pages/uniprot/` | UniProt REST answers, saved the same way. `uniprot_digest.py` prints only the start of each field; a quotation is to be checked against the saved row, not the digest (section 19) |
| `pages/licences/`, and five more files in `pages/europepmc_fulltext/` | the licence routes of the fix pass of 8 December 2026 (section 19.4) |
| `reaches_graph_table.py`, `reaches_graph_155.tsv` | for each of the 155 and each twin: compartments, genes, and what the vesicular-shortcut rule of `main`'s build does to it (section 19.11) |
| `pages/upstream_pr_<n>_merge_message.txt` | the squash-merge message of each upstream pull request (git read of the clone) |

## 1. Sources and their licences

| source | how read | licence sentence, and where it was read |
|---|---|---|
| Human-GEM (both releases; merge messages) | git reads of `/home/user/sysbiochalmers/human-gem` and the two model directories | `LICENSE.md` at tag `v2.1.1` (`git show v2.1.1:LICENSE.md`, read 8 December 2026) is headed "Attribution 4.0 International", the Creative Commons Attribution 4.0 International Public License. `docs/data_sources.md` gives "open" with no sentence; this is the sentence. |
| UniProtKB reviewed human entries | `rest.uniprot.org/uniprotkb/search`, read with `experiments/read_public_page.py` on 8 December 2026 (robots allowed, 200) | **Verified from the provider's own paper** (corrected 8 December 2026, section 19.4): "UniProt resources are available under a CC-BY (4.0) license via the web at https://www.uniprot.org/." (UniProt Consortium 2021, Nucleic Acids Res 49(D1), PMID 33237286, abstract; full text read through Europe PMC, PMC7778908, saved `pages/europepmc_fulltext/3197af7d4dc69ffd.txt`). `docs/data_sources.md` rows 59-62 give the same licence by name. The provider's licence page itself was not read: `rest.uniprot.org/help/license` answered HTTP 500 seven times on 8 December 2026 (03:50 to 04:15 UTC) (transient, still to be repeated), `www.uniprot.org/help/license` serves a script shell with no licence text, and `ftp.uniprot.org/pub/databases/uniprot/LICENSE` is refused by robots (section 11). |
| Reactome v98 SBML exports | held copies `data/raw/_held_copies_2026-12-04/reactome_v98/` (fetched 4 December 2026, pinned by SHA-256) | **Unverified by this record** (corrected 8 December 2026, section 19.4). `docs/data_sources.md` row 69 names CC0 without a sentence, and no sentence naming a licence for the pathway data was found by any route open to the reader. Routes tried on 8 December 2026: (1) `https://reactome.org/license`, refused by the site's robots file (respected); (2) the header of the held export, which reads only "SBML generated from Reactome version 98 on 10/28/26, 3:03 PM using JSBML version 1.5." and states no terms; (3) Reactome's own papers in Nucleic Acids Research, full texts through Europe PMC: 2024 (PMC10767911) and 2022 (PMC8689983), "Reactome is open-source and open-access."; 2020 (PMC7145712), "Reactome is open-source."; 2018 (PMC5753187), which names a licence only for the icon library ("distributed under the terms of the CC-BY license"); 2016 (PMC4702931), nothing; (4) the `reactome` organisation's source repositories through GitHub's search API, which carry software licences (Apache-2.0) and none for the data. **The address for the owner to open: `https://reactome.org/license`.** Until it is read, every use of Reactome in this record (the merged calcium-store steps of section 5, finding F4) rests on a licence named and not verified. |
| Papers | PubMed connector (metadata and abstract), Europe PMC REST for confirmation and licence field | per paper, in section 10. An abstract is read as an abstract and said so. |

Upstream's pull-request pages on GitHub were **not** read this round (bodies through GitHub's search API are owed;
the squash-merge message in the clone is the route used, and it repeats the pull request's own description). Comment
threads stay unread by either route.

## 2. The lists

### 2.1 Counts (from `counts.txt`)

v2.0.1 holds 12,877 reactions and v2.1.1 12,748. Removed (an id in v2.0.1 and not in v2.1.1): **155**, matching the
24 November sweep's 155 rows "reaction removed upstream" one for one. Added: 26. Changed in both (participants,
bounds or gene rule): 315.

| | touches either list | transmitter list | Na+ | K+ | Cl- | Ca2+ |
|---|---|---|---|---|---|---|
| removed (of 155) | 18 | 9 | 9 | 1 | 2 | 1 |
| changed (of 315) | 22 | 11 | 3 | 1 | 8 (5 of them only the retirement of MAM02144 into MAM01442) | 2 |
| added (of 26) | 7 | 0 | 2 | 0 | 0 | 5 |

A reaction can sit under more than one column. So the transmitter list alone gives 9 + 11 = 20 removed or changed
reactions; widening "calcium" to the four ions of the electrical layer adds 9 removals, 11 changes and 7 additions
(27 more), for **47 reactions under the two lists**, against the sheet's "about 28".

### 2.2 The 24 November working list against the two stated lists

Eight ids on the working list of 24 November are **not** under either stated list, because that sweep's unrecorded
filter also matched precursors and neighbours of transmitters:

| id | what it touches | why it is outside the lists |
|---|---|---|
| MAR00052 (removed) | 5-hydroxy-L-tryptophan secretion | 5-HTP is not on `NEVER_CURRENCY_NAMES` |
| MAR07634 (changed: loses SLC18A1, SLC18A2) | 5-HTP transport | same |
| MAR06793 (changed: hydroiodic acid becomes iodide), MAR08544 (removed; MAR06793 is its twin) | thyroid peroxidase, iodine and tyrosine | neither is on a list |
| MAR06813 (changed: its product moves from species MAM01739, named dopaminochrome in v2.0.1, to MAM02160, the model's aminochrome) | peroxidase, dopamine-O-quinone | dopamine-O-quinone is not dopamine |
| MAR06877 (changed: reversible to one-way) | 5-S-cysteinyldopa with L-dopaquinone | same |
| MAR08441 (changed: FAD to ubiquinone), MAR04696 (removed) | choline dehydrogenase | choline is not acetylcholine |

They are kept in this pass (MAR00052, MAR04696 and MAR08544 are among the 155 and are read in group 2; the other
five are listed in section 9 as changed reactions outside the lists, unread this round). **Question L1 for the owner
(a revision of the transmitter list is the owner's):** should step (3)'s "transmitter node" also cover the immediate
precursors the Reactome layer's synthesis steps start from (5-HTP, L-DOPA, choline, tyrosine, tryptophan)? Option
(a): no, the list stays `NEVER_CURRENCY_NAMES` (27 names), which is what row 9.151 states and what this record
counts. Option (b): yes, add the five named precursors. **Counted from the two model files on 8 December 2026** (corrected
after the check, section 19.5; exact names "5-hydroxy-L-tryptophan", "L-dopa", "choline", "tyrosine", "tryptophan"),
that adds five changed reactions to what step (3) reads: MAR06793 (thyroid peroxidase: hydroiodic acid becomes
iodide), MAR07634 (5-HTP transport loses SLC18A1 and SLC18A2; finding F1), MAR08441 (choline dehydrogenase: FAD
becomes ubiquinone), and MAR11142 ("Hydrolysis of ProHisTyr") and MAR11188 ("Hydrolysis of TrpProGly"), two
gene-less peptide reactions that each lose one H+ and are otherwise the same. It adds no removal that is not
already among the 155 (MAR00052, MAR04696, MAR08544) and no added reaction. No reaction holds L-dopa by that name
among the changed. Option (b) does **not** reach MAR06813 or MAR06877, which hold dopamine-O-quinone, L-dopaquinone
and 5-S-cysteinyldopa and none of the five names; they were on the 24 November working list by its unrecorded
filter. If the owner wants those too, that is a wider option (c): the precursors and the transmitters' oxidation
products (the quinones and their conjugates), whose reaction list this pass has not counted. The pass does not
revise the list itself; it found no error in the 27 names.

Reactions the stated lists add that the working list did not have: among the changed, MAR00035, MAR07029, MAR07092,
MAR07093, MAR07097 (chloride as the product of xenobiotic dehalogenation, the MAM02144 retirement), MAR08671
(pendrin), MAR08892 (H+/K+ ATPase), MAR09873 (betaine by BGT1), MAR10119 (hyocholate with sodium), MAR12993, MAR00119
(PMCA); among the added, MAR20209 and MAR20210 (2-hydroxyglutarate with 3 Na+, NaDC3) and MAR20212 to MAR20216.

### 2.3 What reaches the graph, as far as the code shows

- **Every Human-GEM reaction is a node of the base graph.** In the held base graph of 4 December 2026
  (`agent_ad1bb_graph_full_2026-12-04`, built on v2.0.1, no Reactome layer) all 155 removed ids are reaction nodes.
- **The neuronal build deletes the vesicular shortcuts outright.** `reactome_import.py` (lines 655 to 680 on the
  worktree's `main`) deletes, with every edge, any Human-GEM reaction that spans the cytosol and the extracellular
  space and whose catalysts are all in `VESICULAR_TRANSPORTER_GENES` (SLC18A1, SLC18A2, SLC18A3, SLC32A1, SLC17A6,
  SLC17A7, SLC17A8). That covers the eight vesicular secretion removals **and** each of their v2.1.1 twins. So for
  those eight, neither the removed reaction nor its twin is in the neuronal graph, on either release.
- **A Human-GEM ion transport joins the electrical layer only when a catalysing gene is brain-expressed** (line 682).
  Whether SLC6A12, SLC5A6, SLC5A5, ATP4A/ATP12A/ATP4B and SLC10A1/2 pass that test on the rebuild's graph depends on
  item 37b's flag and was not measured here.
- The code that will build the v2.1.1 graph is a held branch's and not `main`'s, so each "reaches the graph" below
  is a reading of `main`'s code and may differ on the rebuild.

## 3. Group 1 of the 155: the 18 removals that touch a transmitter or ion node

Each has a twin by v2.1.1's `rxnRetired` column. Equations are from `removed.tsv`; "twin unchanged" means the twin
has the same participants, bounds and gene rule in v2.0.1 and v2.1.1, so on the pin the graph already holds both the
removed reaction and its twin.

### 3.1 The seven vesicular secretion removals under the lists (and MAR00052, read with them)

**Common facts.**

- *v2.0.1 form (Recon3D).* One step from cytosol to extracellular space, 1 ATP per molecule: `X[c] + ATP[c] + H2O[c]
  -> X[e] + ADP[c] + H+[c] + Pi[c]`.
- *Twin (HMRdatabase), unchanged between the releases.* The same step with 2 ATP per 3 molecules for the amines and
  acetylcholine, and 1 ATP per 3 for GABA and glycine. Same gene rule as the removed reaction in every case but
  MAR00052 (below).
- *Upstream's reason* (`pages/upstream_pr_1041_merge_message.txt`, `pages/upstream_pr_1105_merge_message.txt`). Pull
  request 1041 first kept the Recon3D forms and removed the HMR ones: "these transporters are H+ antiporters, but
  their gradient is across the secretory-vesicle membrane, which the model does not represent, so the ATP acts as a
  proxy for the V-ATPase loading cost". Pull request 1105 reversed that: "Vesicular secretion goes back to the HMR
  stoichiometries (2 ATP per 3 amines or acetylcholine, 1 ATP per 3 GABA, glycine or beta-alanine): VMAT exchanges 2
  H+ per amine and the V-ATPase pumps about 10 H+ per 3 ATP (PMID:32165585), so 1 ATP per molecule overestimates the
  cost."
- *Second sources.* UniProt Q05940 (SLC18A2, entry version 213) and P54219 (SLC18A1, version 203): "Electrogenic
  antiporter that exchanges one cationic monoamine with two intravesicular protons across the membrane of secretory
  and synaptic vesicles. Uses the electrochemical proton gradient established by the V-type proton-pump ATPase";
  Q16572 (SLC18A3, version 189): "exchanges one cholinergic neurotransmitter, acetylcholine or choline, with two
  intravesicular protons". Abbas et al. 2020 (PMID 32165585, abstract): cryo-EM of rat brain V-ATPase "defining the
  enzyme's ATP:proton ratio as 3:10". Together: 2 H+ per amine at 10 H+ per 3 ATP is 0.6 ATP per amine; the twin's
  2/3 is 0.667 and the removed form's is 1. Neither is exact; the twin is the closer. For SLC32A1 (VGAT), UniProt
  Q9H598 (version 191) writes the activity with "n H(+)" and gives no number, so the twin's 1 ATP per 3 GABA or
  glycine **rests on upstream alone**; the primary literature on VGAT's coupling (proton antiport against chloride
  cotransport) was not read this round and is owed if the owner wants the number checked.
- *Location.* All three UniProt entries place the transporter on the synaptic or secretory vesicle membrane, not the
  plasma membrane. A one-step cytosol-to-extracellular reaction is a lumped proxy in either stoichiometry.
- *What the graph carries.* The Reactome layer carries vesicle loading, the loaded vesicle and Ca2+-triggered
  release, and `reactome_import.py` deletes these shortcuts outright (section 2.3), the removed reaction and its
  twin alike, because all their catalysts are vesicular transporters. So on the neuronal graph the removal changes
  nothing; on the base graph it removes a duplicate of a reaction that stays.
- *Closest to physiology.* The vesicle cycle of the Reactome layer, which is what the build already keeps. Between
  the two lumped forms the twin is closer for the monoamines and acetylcholine.

| removed | moves | genes | twin | twin's equation |
|---|---|---|---|---|
| MAR00058 | acetylcholine | SLC18A3 | MAR07681 | 3 acetylcholine[c] + 2 ATP + 2 H2O -> 3 acetylcholine[e] + 2 ADP + 2 H+ + 2 Pi |
| MAR00065 | adrenaline | SLC18A1 or SLC18A2 | MAR07635 | 3 adrenaline, 2 ATP |
| MAR00334 | dopamine | SLC18A1 or SLC18A2 | MAR07636 | 3 dopamine, 2 ATP |
| MAR01442 (reaction id) | histamine | SLC18A1 or SLC18A2 | MAR07633 | 3 histamine, 2 ATP |
| MAR01555 | noradrenaline | SLC18A1 or SLC18A2 | MAR07637 | 3 noradrenaline, 2 ATP |
| MAR01314 | GABA | SLC32A1 | MAR07738 | 3 GABA, 1 ATP |
| MAR01396 | glycine | SLC32A1 | MAR07737 | 3 glycine, 1 ATP |
| MAR00052 (group 2) | 5-hydroxy-L-tryptophan | SLC18A1 or SLC18A2 | MAR07634 | 3 5-HTP, 2 ATP, **no gene in v2.1.1** |

**Options, the same for each of MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314 and MAR01396** (each is
its own question; the owner may answer them together or apart):

- (i) **Accept the removal.** The step is carried by the twin on the base graph and by the vesicle cycle on the
  neuronal graph. Effect on the neuronal graph: none, as `main`'s code reads. Rests on the UniProt and Abbas 2020
  quotations above.
- (ii) **Restore the v2.0.1 reaction** by three `reaction_added` rows. No source read supports 1 ATP per molecule;
  the restored reaction would be deleted by the neuronal build anyway.
- (iii) No other form is proposed: both lumped forms are deleted by the build.

**MAR00052 and its twin MAR07634: a finding the session needs before the rebuild (F1).** In v2.0.1 MAR07634 carries
`SLC18A1 or SLC18A2`; in v2.1.1 it carries **no gene** (the sweep attributes the gene change to pull requests 1041,
1105 and 1106; none of the three merge messages states a reason for it, so upstream's reason is **not found**, and
the pull-request bodies are owed a read). The build's shortcut deletion tests the reaction's catalysts
(`genes & vesicular_transporter_genes`), so a 5-HTP secretion with no gene is **not deleted**: on v2.1.1, as
`main`'s code reads, an uncatalysed route `5-HTP[c] -> 5-HTP[e]` would stay in the neuronal graph, which is what the
module's own docstring says the deletion exists to prevent ("including Recon3D's 5-hydroxytryptophan secretion").
`tests/test_reactome_import.py` uses MAR00334 as the fixture of that deletion, and MAR00334 no longer exists in
v2.1.1. Second source on the step: UniProt Q05940's activity lines list serotonin, dopamine and histamine and its
function text "catecholamines such as dopamine, adrenaline and noradrenaline, histamine, and indolamines such as
serotonin"; 5-HTP, an amino acid and not a cationic monoamine, is not named as a substrate. Options for MAR00052:
(i) accept the removal, and separately (iii-a) delete MAR07634 by name in the build (for example through
`REPLACED_HUMAN_GEM_REACTIONS`) since no source read gives a 5-HTP secretion, or (iii-b) keep MAR07634 as upstream
gives it, uncatalysed; (ii) restore MAR00052 with its v2.0.1 genes, which the build then deletes. The choice between
(iii-a) and (iii-b) is the owner's; the fixture change is engineering.

### 3.2 MAR09604 (GABA, BGT1) and MAR09603 (betaine, BGT1), with the changed twins MAR09886 and MAR09873

- *v2.0.1.* MAR09604: `GABA[e] + 2 chloride[e] + 3 Na+[e] -> GABA[c] + 2 chloride[c] + 3 Na+[c]`, SLC6A12, one-way
  inward. Its twin MAR09886 in v2.0.1: `GABA[e] + chloride[e] + Na+[e] <=> ...` (1:1:1, reversible, electroneutral).
  MAR09603 and MAR09873 are the same pair for betaine.
- *v2.1.1.* MAR09604 and MAR09603 are removed; MAR09886 and MAR09873 become 3 Na+ : 2 Cl- : 1 substrate, **still
  reversible**. Net charge per GABA moves from 0 to +1 inward in the surviving reaction.
- *Upstream's reason.* Pull request 1041 set "3 Na+ : 1 Cl- : 1 substrate" and removed MAR09603 and MAR09604; pull
  request 1105 corrected it: "BGT1 (SLC6A12) couples 3 Na+ and 2 Cl- (human BGT-1, PMID:7589472)."
- *Sources.* Rasola et al. 1995 (PMID 7589472, abstract; human kidney BGT-1 cDNA): "a coupling to Na+ and Cl- with
  a stoichiometry 3 Na+:2 Cl-:1 GABA". UniProt P48065 (SLC6A12, version 197) writes "4-aminobutanoate(out) +
  chloride(out) + 3 Na(+)(out) = 4-aminobutanoate(in) + chloride(in) + 3 Na(+)(in)" for GABA and "glycine
  betaine(out) + 2 chloride(out) + 3 Na(+)(out)" for betaine. **Disagreement, recorded and not settled:** UniProt's
  GABA line has one chloride where the paper UniProt cites for the function has two; for betaine both give two.
  Rasola 1995's full text was not read (no PMC copy; abstract only), nor the electrophysiology of the canine
  transporter, which is the usual source of the coupling ratio; both are owed.
- *What the graph carries.* SLC6A12's tissue line: "kidney, liver, heart, skeletal muscle, placenta, and a widespread
  distribution in the brain". If SLC6A12 is flagged brain-expressed, MAR09886 loads the sodium and chloride pools and,
  with a net charge of +1, tells the membrane potential, which the v2.0.1 1:1:1 form did not. The Reactome layer's
  GABA reuptake (GAT1, SLC6A1) is a different transporter; whether Reactome also carries SLC6A12 was not checked
  this round (owed: a double-count check against the v98 exports). **Round 2 did the check: Reactome reaction
  352029 carries the same step at 3 Na+ : 2 Cl- (section 14.1, finding F4, and a further option (iv)).**
- *Closest to physiology.* A coupled 3 Na+ : 2 Cl- (or 3:1) : 1 GABA carrier, electrogenic, inward under a neuron's
  gradients; reversible in principle.
- *Options for MAR09604 / MAR09886:* (i) adopt v2.1.1: MAR09604 gone, MAR09886 at 3:2:1 reversible (Rasola 1995);
  (ii) keep v2.0.1's pair by corrections rows (restores a 1:1:1 electroneutral form no source read supports);
  (iii) MAR09886 at UniProt's 3 Na+ : 1 Cl- : 1 GABA (net charge +2), if the owner prefers UniProt's line over the
  abstract. *For MAR09603 / MAR09873:* (i) adopt v2.1.1 (3:2:1, both sources agree); (ii) keep v2.0.1's pair.
  Direction (reversible as upstream writes it, or inward only as MAR09604 was) is a separate choice under each
  option; a carrier is not a pore, so decision 9.112's orientation does not settle it.

### 3.3 MAR00094 and MAR07667 (biotin), MAR01636 and MAR08930 (pantothenate): SMVT

- *v2.0.1.* MAR00094: `ATP + biotin[e] + H2O + Na+[e] -> ADP + biotin[c] + H+ + Na+[c] + Pi` (Recon3D); MAR07667 the
  same with 2 Na+ (HMR); MAR01636 and MAR08930 the same pair for pantothenate. All SLC5A6.
- *Twins, unchanged between releases.* MAR09609 `biotin[e] + 2 Na+[e] -> biotin[c] + 2 Na+[c]` and MAR09607 the same
  for pantothenate, SLC5A6, no ATP. RHEA:73375 on MAR09609.
- *Upstream's reason* (1041): "removed the spurious ATP and modelled as Na+ symport, 2 Na+ : 1 substrate
  (PMID:25809983)", then merged the corrected Recon3D reactions into the identical HMR ones.
- *Sources.* UniProt Q9Y289 (SLC5A6, version 183): "Functions as a Na(+)-coupled substrate symporter where the
  stoichiometry of Na(+):substrate is 2:1" with activities "biotin(out) + 2 Na(+)(out) = biotin(in) + 2 Na(+)(in)"
  and the same for (R)-pantothenate. Uchida et al. 2015 (PMID 25809983, abstract), the paper upstream cites, shows
  SLC5A6 "is a major contributor to luminal uptake of biotin and pantothenic acid at the human blood-brain barrier"
  but its abstract **does not state the 2:1 ratio**; the ratio rests on UniProt (citing PubMed 10329687 and
  20980265, not read this round). So: two sources that the step is a sodium symport by SLC5A6 with no ATP; one
  source (UniProt) for 2 Na+.
- *Graph.* The twins are already nodes on the pin. The removal drops four ATP-coupled duplicates; no step is lost.
  SLC5A6 is at the brain capillary endothelium (Uchida 2015), not shown here on a neuron.
- *Closest to physiology.* The twins.
- *Options, each of the four:* (i) accept the removal (twin carries the step); (ii) restore the v2.0.1 ATP-coupled
  form (no source read supports the ATP).

### 3.4 MAR06989 (iodide, NIS)

- *v2.0.1.* `iodide[e] + Na+[e] -> iodide[c] + Na+[c]`, SLC5A5. *Twin, unchanged:* MAR08924, the same with 2 Na+,
  SLC5A5, RHEA:71207.
- *Upstream* (1106): "NIS carries 2 Na+ per iodide (MAR06989 into MAR08924)".
- *Second source.* UniProt Q92911 (SLC5A5, version 210): "iodide(out) + 2 Na(+)(out) = iodide(in) + 2 Na(+)(in)";
  "Sodium:iodide symporter that mediates the transport of iodide into the thyroid gland".
- *Graph.* Twin already on the pin; a thyroid transporter. *Closest to physiology:* the twin (2 Na+).
- *Options:* (i) accept; (ii) restore the 1 Na+ form (contradicted by UniProt).

### 3.5 MAR01444 (H+/K+ ATPase reaction that moves sodium) and the changed twin MAR08892

- *v2.0.1.* MAR01444: `ATP + H2O + K+[e] + 2 Na+[c] -> ADP + H+[c] + K+[c] + 2 Na+[e] + Pi`, `ATP12A and ATP4B`.
- *Twin.* MAR08892: `ATP + H2O + K+[e] -> ADP + H+[e] + K+[c] + Pi`, `(ATP4A and ATP4B) or (ATP12A and ATP4B)`; in
  v2.0.1 its proton was written in the cytosol, in v2.1.1 it is exported. RHEA:22044.
- *Upstream* (1106): "the H+/K+-ATPase exports its proton (MAR08892; MAR01444 merged into it)".
- *The twin is a different step.* MAR01444 exchanges sodium for potassium; MAR08892 exchanges a proton for potassium.
- *Second source.* UniProt P54707 (ATP12A, version 229) lists **both** activities: "K(+)(out) + ATP + H2O + H(+)(in)
  = K(+)(in) + ADP + phosphate + 2 H(+)(out)" and "2 K(+)(out) + 3 Na(+)(in) + ATP + H2O = 2 K(+)(in) + 3 Na(+)(out)
  + ADP + phosphate + H(+)"; "a H(+)/K(+) ATPase and/or Na(+)/K(+) ATPase pump ... across the apical membrane of
  epithelial cells". UniProt P20648 (ATP4A, version 236) lists the H+/K+ activity only. So the removal drops
  ATP12A's sodium mode, which UniProt does state, though at 3 Na+ : 2 K+ and not MAR01444's 2 : 1.
- *Graph.* ATP12A is an apical epithelial pump (kidney, colon, airway by UniProt's text); it reaches the electrical
  layer only if flagged brain-expressed, not measured here.
- *Closest to physiology.* For ATP12A, both modes; for the gastric pump, the proton mode with the proton exported
  (v2.1.1's MAR08892).
- *Options for MAR01444:* (i) accept the removal (the sodium mode is gone from the graph); (ii) restore v2.0.1's
  form (its 2 Na+ : 1 K+ matches no source read); (iii) add ATP12A's sodium mode at UniProt's ratio, `2 K+[e] + 3
  Na+[c] + ATP + H2O -> 2 K+[c] + 3 Na+[e] + ADP + Pi + H+`, gene rule `ATP12A and ATP4B`, by `reaction_added` rows.
  *For the change to MAR08892:* (i) adopt (proton exported; UniProt's line agrees); (ii) keep the proton in the
  cytosol.

### 3.6 MAR07629 (Ca2+ export with every Ca2+ ATPase family)

Read by the adjudication record of 4 December 2026 (`human_gem_v2_1_1_adjudication_2026-12-04.md`, section 2), which
this pass cites and re-read only against the model files: v2.0.1 `ATP + 2 Ca2+[c] + H2O -> ADP + 2 Ca2+[e] + H+ +
Pi` with ATP2A1-3, ATP2B1-4 and ATP2C1-2; twin MAR00119 `ATP + Ca2+[c] + H2O -> ADP + Ca2+[e] + H+[c] + Pi`,
ATP2B1-4 (PMCA), RHEA:18105, whose proton moves from [e] to [c] in v2.1.1. Upstream (1116): "MAR07629 exported 2
Ca2+ per ATP with the GPR of all Ca2+ ATPase families; it is deprecated into the PMCA reaction MAR00119". The twin
carries the plasma-membrane step with the right family; the SERCA and SPCA genes go to MAR20212 to MAR20214
(section 5). No ruling of the owner on `main` covers MAR07629 by name, so it is proposed here: (i) accept the
removal; (ii) restore it (the build already strips its SERCA and SPCA catalysis, leaving a second PMCA reaction at 2
Ca2+ per ATP, which UniProt's and Rhea's 1 Ca2+ per ATP contradict).
**Engineering note for the session (F2):** `HUMAN_GEM_CATALYSIS_REMOVED` in `build_neuronal_graph_variant.py` names
five (gene, MAR07629) pairs, and `reactome_import.py` raises "catalysis_removed names ... which the graph does not
hold" when a named pair is absent; on v2.1.1 MAR07629 is absent, so those five entries must go when the pin moves.

### 3.7 MAR09941 (glycine N-acyltransferase, phenylacetate)

- *v2.0.1.* `glycine[c] + phenylacetyl-CoA[c] -> CoA[c] + H+[c] + phenylacetylglycine[c]`, no gene (Recon3D).
  *Twin, unchanged:* MAR08796, the identical equation with GLYAT, RHEA:27850.
- *Upstream:* pull request 1090, "merge 37 duplicate metabolites and the reactions they made identical".
- *Second source.* UniProt Q6IB77 (GLYAT, version 161): "an acyl-CoA + glycine = an N-acylglycine + CoA + H(+)";
  "with a preference for benzoyl-CoA over phenylacetyl-CoA as acyl donors"; location "Mitochondrion". (The twin sits
  in the cytosol in both releases; that is not a change between the releases and is not proposed on here.)
- *Graph.* An exact duplicate goes; glycine keeps the twin's edge. *Options:* (i) accept; (ii) restore the
  uncatalysed duplicate (nothing supports having two).

### 3.8 MAR12264 (hyocholic acid with sodium) and the changed twin MAR10119

- *v2.0.1.* MAR12264 `2 Na+[e] + hyocholic acid[e] -> 2 Na+[c] + hyocholic acid[c]`, `SLC10A1 or SLC10A2`;
  MAR10119 the identical equation with SLC10A1 only. *v2.1.1:* MAR10119 with `SLC10A1 or SLC10A2`.
- *Upstream:* pull request 1090 (duplicate metabolite ids merged, gene rules joined).
- *Second source.* UniProt Q14973 (SLC10A1, version 200) and Q12908 (SLC10A2, version 203) give 2 Na+ per bile
  acid for every listed substrate; taurohyocholate is listed for SLC10A1, hyocholate itself for neither.
- *Graph.* Same step, same genes in total; liver and ileum transporters. *Options:* (i) accept the removal and the
  joined gene rule; (ii) keep MAR10119 at SLC10A1 alone and restore MAR12264.

## 4. The changed and added reactions under the two lists (22 changed, 7 added)

| id | lists | what changed (v2.0.1 -> v2.1.1) | upstream PR | read this round? |
|---|---|---|---|---|
| MAR09886 | GABA, Na+, Cl- | 1:1:1 -> 3 Na+ : 2 Cl- : 1 GABA, reversible | 1041, 1105 | yes, section 3.2 |
| MAR09873 | Na+, Cl- | betaine, 1:1:1 -> 3:2:1 | 1041, 1105 | yes, section 3.2 |
| MAR08892 | K+ | proton of the H+/K+ ATPase from [c] to [e] | 1106 | yes, section 3.5 |
| MAR00119 | Ca2+ | PMCA's hydrolysis proton from [e] to [c]; absorbs MAR07629 | 1116 | yes, section 3.6 (and the 4 December record) |
| MAR10119 | Na+ | gene rule gains SLC10A2 | 1090 | yes, section 3.8 |
| MAR11311 | Ca2+ | gains 15 channel genes | 1033, 1105 | **P1's record** (`mar11311_calcium_channels_2026-12-08.md`); not read here |
| MAR07752 | GABA | cytosol to nucleus made reversible, flagged spontaneous | 1105 | yes (round 2), section 13.1 |
| MAR04554, MAR06742, MAR06744, MAR06807 | serotonin, noradrenaline, adrenaline, dopamine | Pictet-Spengler: reversible "hydrolysis" rewritten as one-way condensation with formaldehyde | 1105 | yes (round 2), section 13.2 |
| MAR03848 | glycine | cytosol-peroxisome transport gains PXMP2 | 1100 | yes (round 2), section 13.3 |
| MAR08433 | glycine | glycine cleavage product renamed to the protein-bound aminomethyl form | 1099 | yes (round 2), section 13.4 |
| MAR08607 | glutamine, glutamate | product glutamate + 2 H+ consumed -> 2-oxoglutaramate; gains KYAT1 | 1090, 1105 | yes (round 2), section 13.5 |
| MAR10107 | taurine | a participant's id changed by the metabolite merge; the equation by name is the same | 1090 | yes (round 2), section 13.6 |
| MAR12993 | glutamate, glycine | 2 H2O added to balance | 1104 | yes (round 2), section 13.7 |
| MAR00035, MAR07029, MAR07092, MAR07093, MAR07097 | Cl- | "hydrochloride" (MAM02144) replaced by chloride (MAM01442) + H+ | 1106 | yes (round 2), section 13.9 (the chloride retirement is ruled in row 9.151, 5 December 2026; these five follow from it and are listed so the owner sees them) |
| MAR08671 | Cl- | pendrin: 2 iodide per chloride -> 1 per chloride | 1106 | yes (round 2), section 13.8 |
| MAR20209, MAR20210 (added) | Na+ | 2-hydroxyglutarate with 3 Na+, SLC13A3 | 1106 | yes (round 2), section 13.10 |
| MAR20212, MAR20214, MAR20215 (added) | Ca2+ | the three merged calcium-store steps | 1116 | yes, section 5 |
| MAR20213, MAR20216 (added) | Ca2+ | the Golgi pair | 1116 | **P6**; not read here |

Round 1 left 16 of these rows unread; round 2 read them all (section 13, options C1 to C14). The only rows not read
by this pass are MAR11311 (P1's) and the Golgi pair (P6's).

## 5. The three merged calcium-store steps (sheet question 29; the owner, 8 December 2026: "I don't mean have two nodes in the graph. I meant have one node based on the two sources obviously.")

What each source states, read side by side. Human-GEM is the held v2.1.1 copy (pull request 1116); Reactome is the
held v98 export of 4 December 2026 (`pages/reactome_v98_calcium_store_reactions.txt`). On `main` the Reactome
reactions are in the neuronal graph and the Human-GEM ones do not exist yet (the pin is v2.0.1). The graph's ER store
is the pool of decision 9.75 (`ORGANELLE_CALCIUM_STORES`, store "r", one pool for the ER and SR lumen); the cytosolic
side is the pool `NEURON_MAM01413c`. ATP, ADP, Pi, H2O and H+ are currency nodes, so they mark the node's chemistry
and do not propagate.

**Engineering note for the session (F3).** v2.1.1 adds the species Ca2+[r] (`MAM01413r`) and Ca2+[g] (`MAM01413g`)
to Human-GEM. The same base id and letter as Reactome's luminal calcium is what the store pool is keyed on, so the
importer must send Human-GEM's `MAM01413r` to the 9.75 store pool and not leave it as a second, plain metabolite node;
whether it does is not shown by `main`'s code, which has never met a Human-GEM Ca2+[r].

### 5.1 SERCA into the ER

| | Human-GEM MAR20212 | Reactome R-HSA-427910 (`RCT_427910`) |
|---|---|---|
| equation | `ATP[c] + 2 Ca2+[c] + H2O[c] -> ADP[c] + 2 Ca2+[r] + H+[c] + Pi[c]` | `2 Ca2+ [cytosol] + 2 H+ [ER lumen] -> 2 Ca2+ [ER lumen] + 2 H+ [cytosol]`, not reversible; **no ATP, ADP or Pi among its participants** |
| catalyst | ATP2A1 or ATP2A2 or ATP2A3 | DefinedSet "ATP2A1-3 [endoplasmic reticulum membrane]": O14983, P16615, Q93084 (the same three) |
| regulators | none | positive: CAMK2 heteromer:CALM:4xCa2+, SRI, p-S16-PLN pentamer; negative: SLN, PLN pentamer |
| cross-references | none (`rxnRheaID`, `rxnREACTOMEID` empty); references PMID 15189143, 7876199 | — |

- *Stoichiometry.* Both sources write 2 Ca2+ per cycle. Reactome's text: "Studies on ATP2A1 suggest that it binds two
  Ca2+ ions from the cytoplasm ... There is a counter transport of two or possibly three protons ensuring partial
  charge balancing." Yu and Inesi 1995 (PMID 7876199, abstract), which upstream cites: "a variable stoichiometry of
  Ca2+ or Sr2+ transport per ATPase cycle ... The observed ratio is commonly lower than the optimal value of 2 ... a
  progressive rise in the lumenal concentration of Ca2+ ... is accompanied by a parallel reduction of coupling
  ratios." So 2 Ca2+ per ATP is the optimum of the cycle and the measured ratio falls as the store fills. UniProt
  (O14983, P16615, Q93084) writes the generic "Ca(2+)(in) + ATP + H2O = Ca(2+)(out) + ADP + phosphate + H(+)" with
  one calcium, which is Rhea's class form and not a measured ratio. *Recorded as a disagreement of form, not settled.*
- *Proposed merged node* (PROPOSED 2026-12-08, not ruled): one reaction, `2 Ca2+[c] + ATP[c] + H2O[c] + 2 H+[r] -> 2
  Ca2+[r] + ADP[c] + Pi[c] + 3 H+[c]` (Human-GEM's hydrolysis plus Reactome's proton countertransport; the three
  cytosolic protons are one from hydrolysis and two exchanged), one-way; cytosolic side the pool `NEURON_MAM01413c`,
  luminal side **the 9.75 ER store pool**, so the store keeps its fill. Genes: ATP2A1, ATP2A2, ATP2A3, each named by
  both sources (UniProt places all three on the ER and SR membrane). Regulators: Reactome's five, kept as they are
  on `main`. Evidence: both sources named on the node.
- *Alternative the owner may prefer* (iii): the same node without the luminal protons (`2 Ca2+ + ATP + H2O -> 2
  Ca2+[r] + ADP + Pi + H+`), if Reactome's "two or possibly three" is judged too uncertain to write. In the graph
  the two forms differ only in currency edges.
- *What the merge removes.* MAR20212 as a separate node with its three catalysis edges and its two calcium edges
  (it is never imported, or is imported and folded into `RCT_427910`; which is engineering). No Reactome edge is
  removed. Without the merge each of ATP2A1-3 would catalyse two reactions for the one step.

### 5.2 SPCA into the Golgi

| | Human-GEM MAR20214 | Reactome R-HSA-936883 (`RCT_936883`) |
|---|---|---|
| equation | `ATP[c] + Ca2+[c] + H2O[c] -> ADP[c] + Ca2+[g] + H+[c] + Pi[c]` | `Ca2+ [cytosol] + ATP + H2O -> Ca2+ [Golgi lumen] + ADP + Pi`, not reversible |
| catalyst | ATP2C1 or ATP2C2 | complex "ATP2C1/2:Mg2+ [Golgi membrane]": P98194, O75185 and Mg2+ |
| cross-references | RHEA:18105; references PMID 15590060, 15831496, 20439740 | — |

- *Stoichiometry.* Both curated sources write 1 Ca2+ per ATP; they differ only in Human-GEM's hydrolysis proton. No
  primary measurement of the ratio was read in either round (a PubMed search for one returned nothing usable;
  owed); round 2 read one structural paper, and UniProt's activity line is not a source for the ratio (section
  14.3 as corrected).
- *Genes.* Both sources name ATP2C1 and ATP2C2. UniProt P98194 (ATP2C1): "ATP-driven pump that supplies the Golgi
  apparatus with Ca(2+) and Mn(2+) ions", "Found in most tissues except colon, thymus, spleen and leukocytes".
  Vanoevelen et al. 2005 (PMID 15831496, abstract) on SPCA2: "confirmed that hSPCA2 has the ability to transport
  Ca(2+)", and "The mRNA encoding hSPCA2 showed a limited tissue expression pattern mainly confined to the
  gastrointestinal and respiratory tract, prostate, thyroid, salivary, and mammary glands." Lissandron et al. 2010
  (PMID 20439740, abstract): trans-Golgi "Ca(2+) uptake depends exclusively on the activity of the secretory pathway
  Ca(2+) ATPase1 (SPCA1), whereas ... SERCA is excluded". No source says ATP2C2 does not catalyse the step, so the
  union keeps it; whether it acts in a neuron is the expression flag's question, not the merge's. Both pumps also
  carry Mn2+ (UniProt), which neither reaction writes; not proposed on here.
- *Proposed merged node* (PROPOSED 2026-12-08, not ruled): `Ca2+[c] + ATP[c] + H2O[c] -> Ca2+[Golgi lumen] + ADP[c] +
  Pi[c] + H+[c]`, one-way, genes ATP2C1 and ATP2C2 (both sources each).
- *Where the product lands.* Decision 9.75 built no Golgi store: "the graph holds its uptake pump (ATP2C1/2) and no
  release from it, so a Golgi pool would be a sink with one edge" (`reactome_import.py`, line 189 on the worktree's `main`). So on `main`
  the product is the Golgi-lumen calcium as a currency sink. **The pass does not move it.** Options: (a) the merged
  node's product stays that sink until the Golgi pair is ruled (P6); (b) if the owner creates a Golgi pool after P6,
  the product is that pool, and MAR20213 and MAR20216 are then its other edges. The merge is the same either way.
- *What the merge removes.* MAR20214 as a separate node (two catalysis edges, two calcium edges). Nothing of
  Reactome's.

### 5.3 ER release: one node or two (put to the owner, not chosen)

| | Human-GEM MAR20215 | Reactome R-HSA-169683 (`RCT_169683`) | Reactome R-HSA-2855020 (`RCT_2855020`) |
|---|---|---|---|
| equation | `Ca2+[r] -> Ca2+[c]` | `Ca2+ [ER lumen] -> Ca2+ [cytosol]` | `Ca2+ [SR lumen] -> Ca2+ [cytosol]` |
| catalyst | ITPR1 or ITPR2 or ITPR3 or RYR1 or RYR2 or RYR3 or TMCO1 | complex "ITPR:I(1,4,5)P3 tetramer": Q14643 (ITPR1), Q14571 (ITPR2), Q14573 (ITPR3), with IP3 bound | complex "RYR tetramer:FKBP1B tetramer:CASQ polymer:TRDN:junctin": P21817 (RYR1), Q92736 (RYR2), Q15413 (RYR3), P68106 (FKBP1B), P31415 (CASQ1), O14958 (CASQ2), Q13061 (TRDN), Q12797 (ASPH, junctin) |
| regulators | none | positive: I(1,4,5)P3; negative: AHCYL1:NAD+:ITPR1:IP3 tetramer | positive: cytosolic Ca2+, ATP, SRI; negative: CALM1, CLIC2 |
| cross-references | RHEA:29671 (the generic `Ca2+(in) = Ca2+(out)`); references PMID 25555684, 27212239 | — | — |

- *Genes.* For the six channel genes the two sources agree, family by family. Reactome's ryanodine complex also
  holds FKBP1B, CASQ1, CASQ2, TRDN and ASPH, which are regulatory and anchoring partners by Reactome's own text
  ("The function of RYRs are controlled by ... FKBP1B ... calsequestrin 1 and 2 ... and the anchoring proteins
  triadin and junctin"), not pore subunits; how the importer already treats complex members as catalysts on
  `main` is unchanged by the merge.
- *Do the two families differ in physiology?* Yes, by every source read. UniProt Q14643, Q14571, Q14573: "Inositol
  1,4,5-trisphosphate-gated calcium channel that upon inositol 1,4,5-trisphosphate binding transports calcium from
  the endoplasmic reticulum lumen to cytoplasm". UniProt P21817, Q92736, Q15413: "Cytosolic calcium-activated
  calcium channel"; Q15413 (RYR3): "Calcium channel that mediates Ca(2+)-induced Ca(2+) release from the endoplasmic
  reticulum in non-muscle cells", tissue "Brain, skeletal muscle ..."; P21817: "Can also mediate the release of
  Ca(2+) from intracellular stores in neurons". Mak and Foskett 2015 (PMID 25555684, abstract; upstream's citation):
  the InsP3R's "regulation by InsP3 and Ca(2+)". Reactome gives the two reactions different regulators. In the graph
  on `main` the difference is carried by edges: IP3 activates `RCT_169683` only; cytosolic calcium activates
  `RCT_2855020` only; the curated TRIC-A countercurrent activates `RCT_2855020` and TRIC-B both
  (`build_neuronal_graph_variant.py`, lines 361 to 366).
- **Question M3 for the owner.** Option A, *two nodes, each merged with Human-GEM's genes for its family*: the step
  is "release through IP3 receptors" and "release through ryanodine receptors"; `RCT_169683` keeps ITPR1-3 and
  `RCT_2855020` keeps RYR1-3, each now citing Human-GEM as a second source; MAR20215 is not imported as a third
  node. Effect: the graph's release nodes are as on `main`; Human-GEM adds no gene and no participant to either; an
  IP3 signal and a calcium-induced signal stay separable. Option B, *one release node*: `Ca2+[ER store] -> Ca2+[c]`
  with all six channel genes, the regulators of both Reactome reactions on the one node, and the SR and ER lumen
  already one pool. Effect: IP3, cytosolic calcium, TRIC-A and TRIC-B all act on one node; a perturbation of a
  ryanodine receptor and one of an IP3 receptor become the same input to release, and the two Reactome nodes with
  their separate gating edges are replaced. The owner's words "one node based on the two sources" fit either: under
  A each of two steps has one node; under B the step is all ER release. The sources differ in physiology between the
  families, which is why the pass does not choose.
- *What the merge removes.* Under A: MAR20215 (seven catalysis edges, two calcium edges). Under B: MAR20215 and one
  of the two Reactome nodes as a separate node, with their edges redrawn onto the kept one.

### 5.4 Where TMCO1 belongs

Human-GEM lists TMCO1 on MAR20215; Reactome lists it on neither release reaction.

- *UniProt Q9UM00 (entry version 191), experimental evidence codes:* "Endoplasmic reticulum (ER) calcium-selective
  channel preventing intracellular Ca2(+) stores from overfilling and maintaining calcium homeostasis in the ER
  (PubMed:27212239). In response to endoplasmic reticulum (ER) Ca2(+) overloading, assembles into a homotetramer,
  forming a functional calcium-selective channel facilitating Ca2(+) release (PubMed:27212239)." Also: "Component of
  the multi-pass translocon (MPT) complex that mediates insertion of multi-pass membrane proteins into the lipid
  bilayer of membranes (PubMed:32820719, PubMed:36261522)." Activity `Ca(2+)(in) = Ca(2+)(out)`. Location: ER
  membrane; Golgi apparatus membrane. Tissue: "Widely expressed in adult and fetal tissues, with higher levels in
  thymus, prostate, testis and small intestine and lower levels in brain, placenta, lung and kidney".
- *Wang et al. 2016 (PMID 27212239; **abstract only**: no PMC copy, and the publisher's page was not read this
  round, so the full text the brief asks for is still owed):* "TMCO1 is an ER transmembrane protein that actively
  prevents Ca(2+) stores from overfilling, acting as what we term a "Ca(2+) load-activated Ca(2+) channel" or "CLAC"
  channel. TMCO1 undergoes reversible homotetramerization in response to ER Ca(2+) overloading and disassembly upon
  Ca(2+) depletion and forms a Ca(2+)-selective ion channel on giant liposomes. TMCO1 knockout mice ... exhibit
  severe mishandling of ER Ca(2+) in cells." MeSH cell lines: COS, HEK293, HeLa.
- *Independent of that group:* McGilvray et al. 2020 (PMID 32820719, eLife, abstract): "a ~ 360 kDa
  ribosome-associated complex comprising the core Sec61 channel and five accessory factors: TMCO1, CCDC47 and the
  Nicalin-TMEM147-NOMO complex ... cytosolic and luminal funnels in TMCO1 and TMEM147, respectively, suggest routes
  into the central membrane cavity" — a different function for the same protein, from structure, and UniProt
  carries both. Bong et al. 2024 (PMID 39353922, abstract; a different laboratory): "A recently identified Ca2+
  channel of the endoplasmic reticulum is transmembrane and coiled-coil domains 1 (TMCO1)", studied in breast cancer
  cells. (Both full texts were then read; section 5.6.)
- *Brain.* Yang et al. 2022 (PMID 35927240, abstract; the Wang 2016 group): "Tmco1-/- mice exhibit severe agenesis
  of CC ... the excessive Ca2+ signals caused by TMCO1 deficiency result in upregulation of FGFs and over-activation
  of ERK, leading to an excess of glial cell migration". Developmental and glial; **no source read shows TMCO1's
  channel activity in a neuron.**
- *Gating.* By the sources, TMCO1 opens on ER luminal calcium overload, not on IP3 and not on cytosolic calcium. So
  it is neither of Reactome's two release steps.
- **Question M4 for the owner (options, not chosen).** (T1) *A node of its own*: "ER calcium leak through TMCO1",
  `Ca2+[ER store] -> Ca2+[c]`, gene TMCO1, no IP3 or calcium gating edge; the store-content dependence is what the
  store pool's mass action and the 9.75 store weight already supply. Source: Human-GEM (curated) and UniProt, both
  resting on Wang 2016. (T2) *Inside the merged release node*: possible only under option B of M3 (one node); under
  option A TMCO1 belongs to neither family's node, and adding it to either would give it IP3 or calcium gating it
  does not have. (T3) *Left out of the neuronal graph* until a full-text read of Wang 2016 and a source in neurons:
  the channel function rests on one group's line of work at the abstract level read here, an independent structure
  assigns the protein a translocon role, and expression is "lower ... in brain". Under T3 the merged node(s) cite
  Human-GEM for the six channel genes only and the exclusion is recorded as a stated departure from upstream.
  This is settled by TMCO1's own evidence; the hold-out ruled for MAR01389 on 8 December is a different case and is
  not used as precedent here.

### 5.5 Drafted description for the importer (PROPOSED 2026-12-08, not ruled; the build is the session's after the owner rules)

| step | merged node | equation | genes (source of each) | Human-GEM reaction folded in | ruling |
|---|---|---|---|---|---|
| SERCA into the ER | `RCT_427910` | 2 Ca2+[c pool] + ATP + H2O (+ 2 H+[r]) -> 2 Ca2+[ER store] + ADP + Pi + H+ (+ 2 H+[c]) | ATP2A1, ATP2A2, ATP2A3 (Reactome DefinedSet; Human-GEM MAR20212) | MAR20212 | PROPOSED 2026-12-08, not ruled |
| SPCA into the Golgi | `RCT_936883` | Ca2+[c pool] + ATP + H2O -> Ca2+[Golgi lumen, as on `main`] + ADP + Pi + H+ | ATP2C1, ATP2C2 (Reactome complex; Human-GEM MAR20214) | MAR20214 | PROPOSED 2026-12-08, not ruled |
| ER release, option A | `RCT_169683` and `RCT_2855020` | Ca2+[ER store] -> Ca2+[c pool], each | ITPR1-3 on the first, RYR1-3 on the second (Reactome complexes; Human-GEM MAR20215) | MAR20215, split by family | PROPOSED 2026-12-08, not ruled |
| ER release, option B | one node | Ca2+[ER store] -> Ca2+[c pool] | ITPR1-3 and RYR1-3 | MAR20215 | PROPOSED 2026-12-08, not ruled |
| TMCO1 | T1 own node / T2 in the option-B node / T3 none | Ca2+[ER store] -> Ca2+[c pool] | TMCO1 (Human-GEM MAR20215; UniProt Q9UM00) | part of MAR20215 | PROPOSED 2026-12-08, not ruled |

No corrections-table row is drafted for these: the corrections table edits the pinned Human-GEM model, and the merge
is between the two layers in the importer, so it has no row kind there. If the session prefers rows, the nearest is
a `reaction_gene_rule` row emptying MAR20212, MAR20214 and MAR20215 plus importer code; that choice is engineering.

### 5.6 Full texts read for TMCO1 (added as they arrived)

- **Bong et al. 2024** (PMID 39353922, PMC11445413; full text read through Europe PMC's REST service, saved as
  `pages/europepmc_fulltext/cb7376a6b3ed00e1.txt`; licence sentence in the article: "This article is licensed under a
  Creative Commons Attribution 4.0 International License"). A laboratory independent of the one that described the
  channel. In MDA-MB-231 cells: "TMCO1 silencing also increased the endoplasmic reticulum Ca 2+ levels with CPA
  treatment"; "TMCO1 silencing increased cytosolic Ca 2+ increases induced by the Ca 2+ ionophore and endoplasmic
  reticulum Ca 2+ mobilising agent ionomycin"; and "TMCO1 silencing did not significantly increase peak Ca 2+ levels
  after ATP-mediated Ca 2+ store release". Its own summary of the prior work: "TMCO1 functions as a Ca 2+
  load-activated Ca 2+ leak channel in HeLa cells and osteoblasts". So an independent group reproduces the store
  overfilling on loss of TMCO1 (a functional second source for the leak), in a cancer cell line, and finds the
  receptor-driven (IP3) release peak unchanged, which fits TMCO1 being a step apart from IP3-receptor release
  (bears on T1 against T2). It is not a neuron and not an electrophysiological measurement of the channel.
- **McGilvray et al. 2020** (PMID 32820719, PMC7505659; full text read through Europe PMC's REST service after two
  timeouts, saved as `pages/europepmc_fulltext/56c9243f3a7cb4e6.txt`; licence sentence: "This article is distributed
  under the terms of the Creative Commons Attribution License, which permits unrestricted use and redistribution
  provided that the original author and source are credited"). Independent of the channel's describers. Its one
  sentence on the channel: "Cells lacking TMCO1 show defects in Ca 2+ handling, which has led to the proposal that
  TMCO1 functions as a Ca 2+ -channel." The paper itself places TMCO1 in a Sec61 translocon for multi-pass membrane
  proteins and measures no calcium. So this independent group treats the channel as a proposal and offers a second
  function that could also disturb calcium handling indirectly (through the biogenesis of other membrane proteins);
  it neither confirms nor refutes the channel. This bears on T3.
- **Yang et al. 2022** (PMID 35927240, PMC9352667; full text read the same way, saved as
  `pages/europepmc_fulltext/c2828f43d99f886f.txt`; licence sentence: "This article is licensed under a Creative
  Commons Attribution 4.0 International License"). The Wang 2016 group. In the brain: Tmco1 expression in the
  embryonic neocortex and midline glial structures; "the dysregulation of Ca 2+ homeostasis induced by TMCO1
  deficiency over-activates the FGF/ERK signaling pathway at the midline ... which promotes an excess of glial cell
  migration". In neurons: "To further test whether TMCO1 deficiency affects the neurite outgrowth, we performed in
  vitro analyses in the primary cultures of cortical neurons ... No significant differences were observed in the
  length of the longest neurites at DIV3 and DIV7". The sentences extracted show no measurement of store calcium in
  a neuron (the text was searched by keyword, not read end to end; a full read is owed before this is relied on).
  So the brain evidence is developmental and glial, and the one neuronal experiment found is a null on morphology.
- **Wang et al. 2016**: no PMC copy; the publisher's page (cell.com) was not requested this round. Owed.

## 6. Groups 2 and 3 of the 155: how they were grouped (written in round 1; read in round 2, sections 15 to 17)

**Round 2 read every removal of groups 2 and 3**: section 15 (group 2), section 16 (the 50 of group 3 with no twin)
and section 17 (the 75 of group 3 with a twin). The two paragraphs below are round 1's description of the grouping
and are kept as written; where they say "unread" or "none has a section yet", that was the state at the end of
round 1.

**Group 2 (12 removals) is an ordering proxy and not a reading of sheet question 56.** The rule used
(`group_removed.py`): a removal that is not in group 1 and shares a non-currency participant with a group-1 removal
or with a changed or added reaction under the lists, or is one of the three precursor removals of the 24 November
working list. Nothing is left out because of it. Of the 12, MAR00052 has its section (3.1); the other 11 are unread:
MAR08543 and MAR08544 (thyroid peroxidase, iodide; twin same equation), MAR10423 and MAR10424 (phenylacetylglycine),
MAR12221, MAR12262 (hyocholic acid), MAR12230, MAR12294 (taurohyocholic acid), and MAR04696, MAR04697, MAR04698
(choline dehydrogenase and betaine aldehyde, **no twin**: the step leaves the model, and MAR08441's rerouting through
ubiquinone in pull request 1081 is where to start).

**Group 3 (125 removals)** is ordered by upstream pull request, largest first. None has a section yet. By the
mechanical comparison in the table (same species names, coefficients and direction; a flag for ordering the reading,
not an adjudication): 9 have a twin with the same equation (5 with at least the same genes, 4 where the twin lacks
genes); 66 have a twin whose equation differs (most are the metabolite-identity merges of pull requests 1090 and
1107, where a participant was renamed or re-identified, and each needs its read); and **50 have no twin**, so the
step leaves the model outright. The 50 without a twin and the twins that lack genes are where a removal can take
something out of the graph, and the next round reads those first within each pull request.

## 7. Table of all 155 removed reactions

| # | id | group | upstream PR | twin (v2.1.1) | twin against the removed reaction (mechanical) | name | section written |
|---|---|---|---|---|---|---|---|
| 1 | MAR09941 | 1 | #1090 | MAR08796 | same equation, twin has all its genes and more | Glycine N-Acyltransferase, Phenylacetate | yes |
| 2 | MAR12264 | 1 | #1090 | MAR10119 | same equation, same genes | hyocholic acid transport via sodium cotransport | yes |
| 3 | MAR01444 | 1 | #1106 | MAR08892 | different equation, twin has all its genes and more | H+/K+ Gastric/Non-Gastric P-ATPase And ABC ATPase | yes |
| 4 | MAR06989 | 1 | #1106 | MAR08924 | different equation, same genes | transport of iodide (cytosol to extracellular) | yes |
| 5 | MAR00058 | 1 | #1105 | MAR07681 | different equation, same genes | Acetylcholine Secretion via Secretory Vesicle (ATP Driven) | yes |
| 6 | MAR00065 | 1 | #1105 | MAR07635 | different equation, same genes | Adrenaline Secretion via Secretory Vesicle (ATP Driven) | yes |
| 7 | MAR00334 | 1 | #1105 | MAR07636 | different equation, same genes | Secretion of Dopamine via Secretory Vesicle (ATP Driven) | yes |
| 8 | MAR01314 | 1 | #1105 | MAR07738 | different equation, same genes | GABA Secretion via Secretory Vesicle (ATP Driven) | yes |
| 9 | MAR01396 | 1 | #1105 | MAR07737 | different equation, same genes | Secretion of Glycine via Secretory Vesicle (ATP Driven) | yes |
| 10 | MAR01442 | 1 | #1105 | MAR07633 | different equation, same genes | Histamine Secretion via Secretory Vesicle (ATP Driven) | yes |
| 11 | MAR01555 | 1 | #1105 | MAR07637 | different equation, same genes | Secretion of Noradrenaline via Secretory Vesicle (ATP Driven) | yes |
| 12 | MAR00094 | 1 | #1041 | MAR09609 | different equation, same genes | Biotin Transport via Sodium Symport | yes |
| 13 | MAR01636 | 1 | #1041 | MAR09607 | different equation, same genes | Pantothenate Sodium Symporter Ii | yes |
| 14 | MAR07667 | 1 | #1041 | MAR09609 | different equation, same genes | transport of biotin (cytosol to extracellular) | yes |
| 15 | MAR08930 | 1 | #1041 | MAR09607 | different equation, same genes | transport of pantothenate (cytosol to extracellular) | yes |
| 16 | MAR09603 | 1 | #1041 | MAR09873 | different equation, same genes | transport of betaine and chloride (cytosol to extracellular) | yes |
| 17 | MAR09604 | 1 | #1041 | MAR09886 | different equation, same genes | transport of 4-aminobutyrate and chloride (cytosol to extracellular) | yes |
| 18 | MAR07629 | 1 | #1116 | MAR00119 | different equation, twin lacks 5 of its genes | transport of Ca2+ (cytosol to extracellular) | yes |
| 19 | MAR08543 | 2 | #1090 | MAR06794 | same equation, same genes | thyroid peroxidase (3-iodo-L-tyrosine) | yes |
| 20 | MAR08544 | 2 | #1090 | MAR06793 | same equation, same genes | thyroid peroxidase (iodine) | yes |
| 21 | MAR10423 | 2 | #1090 | MAR08798 | same equation, same genes | Transport of Phenylacetylglycine, Extracellular | yes |
| 22 | MAR10424 | 2 | #1090 | MAR09449 | same equation, same genes | Exchange of phenylacetylglycine | yes |
| 23 | MAR12221 | 2 | #1090 | MAR10087 | same equation, same genes | Exchange of Hyocholic acid, gamma-Muricholate | yes |
| 24 | MAR12230 | 2 | #1090 | MAR10083 | same equation, same genes | Exchange of Taurohyocholic acid | yes |
| 25 | MAR12262 | 2 | #1090 | MAR10103 | same equation, same genes | hyocholic acid ABC bile acid transporter | yes |
| 26 | MAR12294 | 2 | #1090 | MAR10101 | same equation, same genes | taurohyocholic acid ABC bile acid transporter | yes |
| 27 | MAR04696 | 2 | #1106 | none | no twin: the step leaves the model | choline dehydrogenase (choline) | yes |
| 28 | MAR04697 | 2 | #1106 | none | no twin: the step leaves the model | p-cumic alcohol:NAD+ oxidoreductase | yes |
| 29 | MAR04698 | 2 | #1106 | none | no twin: the step leaves the model | p-Cumic alcohol:NADP+ oxidoreductase | yes |
| 30 | MAR00052 | 2 | #1105 | MAR07634 | different equation, twin lacks 2 of its genes | 5-Hydroxy-L-Tryptophan Secretion via Secretory Vesicle (ATP Driven) | yes |
| 31 | MAR01338 | 3 | #1090 | MAR01334 | different equation, same genes | 15-deoxy-delta-12,14-PGD2 hydrolysis | yes |
| 32 | MAR01784 | 3 | #1090 | MAR01762 | same equation, twin lacks 1 of its genes | cholesterol 26-hydroxylase | yes |
| 33 | MAR01797 | 3 | #1090 | MAR01765 | same equation, twin lacks 2 of its genes | cytochrome P450 (26-hydroxycholesterol) | yes |
| 34 | MAR01802 | 3 | #1090 | MAR01605 | different equation, twin lacks 1 of its genes | cytochrome P450 (5beta-cholestan-3alpha,7alpha,12alpha-triol) | yes |
| 35 | MAR01803 | 3 | #1090 | MAR01608 | different equation, twin lacks 1 of its genes | cytochrome P450 (3alpha,7alpha,12alpha-trihydroxy-5beta-cholestan-26-a | yes |
| 36 | MAR01806 | 3 | #1090 | none | no twin: the step leaves the model | cytochrome P450 (3alpha,7alpha,12alpha-trihydroxy-5beta-cholestan-27-a | yes |
| 37 | MAR03209 | 3 | #1090 | none | no twin: the step leaves the model | cytochrome P450 (5beta-cholestane-3alpha,7alpha,12alpha,26-tetrol) | yes |
| 38 | MAR03420 | 3 | #1090 | MAR01540 | different equation, twin has all its genes and more | Delta14-Sterol Reductase | yes |
| 39 | MAR03766 | 3 | #1090 | MAR01804 | same equation, twin has all its genes and more | 5beta-cholestane-3alpha,7alpha,12alpha,26-tetrol hydroxylation | yes |
| 40 | MAR03768 | 3 | #1090 | MAR01805 | same equation, twin has all its genes and more | cytochrome P450 (5beta-cholestane-3alpha,7alpha,12alpha,26-tetrol) | yes |
| 41 | MAR03815 | 3 | #1090 | MAR01611 | different equation, twin lacks 2 of its genes | Aldehyde Dehydrogenase (NAD+) | yes |
| 42 | MAR07052 | 3 | #1090 | MAR04039 | different equation, same genes | cytochrome P450 (7,12-dimethylbenz[a]anthracene) | yes |
| 43 | MAR07055 | 3 | #1090 | MAR04043 | different equation, twin has all its genes and more | microsomal epoxide hydrolase | yes |
| 44 | MAR07056 | 3 | #1090 | MAR04049 | same equation, twin lacks 8 of its genes | cytochrome P450 | yes |
| 45 | MAR08700 | 3 | #1090 | MAR06700 | different equation, twin lacks 1 of its genes | cytochrome P450 (retinoate) | yes |
| 46 | MAR09934 | 3 | #1090 | MAR01328 | different equation, same genes | Formation of 15-Keto-Prostaglandin F2A | yes |
| 47 | MAR09945 | 3 | #1090 | MAR03577 | different equation, same genes | sterol esterase (1-Timnodnoyl-Cholesterol) | yes |
| 48 | MAR09948 | 3 | #1090 | MAR00430 | different equation, twin has all its genes and more | acylcoa hydrolase, cis, cis-11, 14-eicosadienoyl-CoA | yes |
| 49 | MAR10166 | 3 | #1090 | MAR00431 | different equation, twin has all its genes and more | transport of cis, cis-11, 14-eicosadienoyl-CoA, active transport | yes |
| 50 | MAR10167 | 3 | #1090 | MAR00428 | different equation, twin has all its genes and more | transport of cis, cis-11, 14-eicosadienoyl-CoA, diffusion | yes |
| 51 | MAR10455 | 3 | #1090 | MAR01764 | different equation, same genes | Transport of 26-Hydroxycholesterol, Intracellular | yes |
| 52 | MAR11527 | 3 | #1090 | MAR10161 | different equation, same genes | Transport of 3-Hydroxy-Isovalerate, Extracellular | yes |
| 53 | MAR11528 | 3 | #1090 | MAR10224 | same equation, same genes | Exchange of 3-hydroxyisovaleric acid | yes |
| 54 | MAR13041 | 3 | #1090 | MAR10228 | same equation, same genes | Exchange of (11Z,14Z)-eicosadienoic acid | yes |
| 55 | MAR20024 | 3 | #1090, #1094 | none | no twin: the step leaves the model | MAR20024 | yes |
| 56 | MAR20028 | 3 | #1090, #1094 | none | no twin: the step leaves the model | MAR20028 | yes |
| 57 | MAR20030 | 3 | #1090, #1094 | none | no twin: the step leaves the model | MAR20030 | yes |
| 58 | MAR00751 | 3 | #1090, #1105 | MAR06346 | different equation, same genes | Beta Oxidation of Long Chain Fatty Acid | yes |
| 59 | MAR01609 | 3 | #1090, #1106 | MAR01610 | different equation, same genes | cytochrome P450 (5beta-cholestane-3alpha,7alpha,12alpha,26-tetrol) | yes |
| 60 | MAR01613 | 3 | #1090, #1106 | MAR01614 | different equation, same genes | cytochrome P450 (3alpha,7alpha,12alpha-trihydroxy-5beta-cholestan-26-a | yes |
| 61 | MAR00117 | 3 | #1106 | none | no twin: the step leaves the model | C-4 Methyl Sterol Oxidase | yes |
| 62 | MAR00118 | 3 | #1106 | none | no twin: the step leaves the model | C-4 Methyl Sterol Oxidase | yes |
| 63 | MAR01578 | 3 | #1106 | none | no twin: the step leaves the model | Cholesterol Monooxygenase | yes |
| 64 | MAR01597 | 3 | #1106 | none | no twin: the step leaves the model | Peptide (Lysine) Nuclear Transport via Diffusion | yes |
| 65 | MAR01604 | 3 | #1106 | MAR01605 | different equation, same genes | cytochrome P450 (5beta-cholestan-3alpha,7alpha,12alpha-triol) | yes |
| 66 | MAR01781 | 3 | #1106 | none | no twin: the step leaves the model | cholesterol 25-hydroxylase (cholesterol) | yes |
| 67 | MAR01783 | 3 | #1106 | none | no twin: the step leaves the model | 3beta-hydroxy-Delta(5)-steroid dehydrogenase (20-hydroxycholesterol) | yes |
| 68 | MAR01785 | 3 | #1106 | none | no twin: the step leaves the model | cholesterol 26-hydroxylase | yes |
| 69 | MAR01786 | 3 | #1106 | MAR01762 | different equation, same genes | cholesterol 26-hydroxylase | yes |
| 70 | MAR01787 | 3 | #1106 | none | no twin: the step leaves the model | 26-hydroxycholesterol oxidation | yes |
| 71 | MAR02184 | 3 | #1106 | none | no twin: the step leaves the model | Cholest-5-Ene-3Beta, 7Alpha-Diol:NAD+ 3-Oxidoreductase Bile Acid Biosy | yes |
| 72 | MAR02302 | 3 | #1106 | none | no twin: the step leaves the model | Biosynthesis of Steroids Enzyme Catalyzed | yes |
| 73 | MAR02881 | 3 | #1106 | none | no twin: the step leaves the model | Steroid Delta-Isomerase | yes |
| 74 | MAR02895 | 3 | #1106 | none | no twin: the step leaves the model | 3Alpha-Hydroxysteroid 3-Dehydrogenase (Si-Specific) | yes |
| 75 | MAR03210 | 3 | #1106 | MAR01611 | different equation, same genes | 3alpha,7alpha,12alpha-trihydroxy-5beta-cholestan-27-al oxidation | yes |
| 76 | MAR03214 | 3 | #1106 | MAR01614 | different equation, same genes | cytochrome P450 (3alpha,7alpha,12alpha-trihydroxy-5beta-cholestan-27-a | yes |
| 77 | MAR03259 | 3 | #1106 | none | no twin: the step leaves the model | N-acyl-aliphatic-L-amino acid amidohydrolase (26-hydroxycholesterol) | yes |
| 78 | MAR08193 | 3 | #1106 | none | no twin: the step leaves the model | transport of N-acetylgalactosamine (cytosol to Golgi apparatus) | yes |
| 79 | MAR08194 | 3 | #1106 | none | no twin: the step leaves the model | UDP-GlcNAc:betaGal beta-1,3-N-acetylglucosaminyltransferase (globoside | yes |
| 80 | MAR08195 | 3 | #1106 | none | no twin: the step leaves the model | transport of beta-GalNAc-globoside (cytosol to Golgi apparatus) | yes |
| 81 | MAR08196 | 3 | #1106 | none | no twin: the step leaves the model | transport of beta-GalNAc-globoside (cytosol to lysosome) | yes |
| 82 | MAR08197 | 3 | #1106 | none | no twin: the step leaves the model | beta-GalNAc-globoside to globoside conversion | yes |
| 83 | MAR08512 | 3 | #1106 | none | no twin: the step leaves the model | (R)-Lactate:NAD+ oxidoreductase | yes |
| 84 | MAR10395 | 3 | #1106 | none | no twin: the step leaves the model | Formation of Prostaglandin I2 | yes |
| 85 | MAR20031 | 3 | #1106 | MAR08034 | different equation, twin has all its genes and more | MAR20031 | yes |
| 86 | MAR00087 | 3 | #1105 | MAR07736 | different equation, same genes | B-Alanine Secretion via Secretory Vesicle (ATP Driven) | yes |
| 87 | MAR01518 | 3 | #1105 | none | no twin: the step leaves the model | Metanephrine Secretion via Secretory Vesicle (ATP Driven) | yes |
| 88 | MAR01857 | 3 | #1105 | none | no twin: the step leaves the model | transport of taurocholate (extracellular to peroxisome) | yes |
| 89 | MAR01861 | 3 | #1105 | none | no twin: the step leaves the model | transport of taurochenodeoxycholate (extracellular to peroxisome) | yes |
| 90 | MAR03161 | 3 | #1105 | none | no twin: the step leaves the model | Glutathione Transferase | yes |
| 91 | MAR03928 | 3 | #1105 | MAR06515 | different equation, same genes | 3-mercaptopyruvate:sulfide sulfurtransferase | yes |
| 92 | MAR04840 | 3 | #1105 | none | no twin: the step leaves the model | 3alpha-hydroxysteroid 3-dehydrogenase (Si-specific) (H2S2O3) | yes |
| 93 | MAR06815 | 3 | #1105 | MAR12023 | different equation, twin lacks 19 of its genes | glutathione transferase (5-S-glutathionyl-aminochrome reduced) | yes |
| 94 | MAR06817 | 3 | #1105 | MAR12020 | different equation, twin lacks 1 of its genes | crystallin zeta (dopaminochrome) | yes |
| 95 | MAR08365 | 3 | #1105 | none | no twin: the step leaves the model | transport of acetone (cytosol to mitochondria) | yes |
| 96 | MAR00595 | 3 | #1107 | MAR09320 | same equation, same genes | Exchange of Leb Glycolipid | yes |
| 97 | MAR00766 | 3 | #1107 | MAR12035 | different equation, twin lacks 2 of its genes | beta-galactosidase (galactose) | yes |
| 98 | MAR01076 | 3 | #1107 | MAR08273 | different equation, same genes | Blood Group Intracellular Transport | yes |
| 99 | MAR01078 | 3 | #1107 | MAR08272 | different equation, same genes | Blood Group Intracellular Transport | yes |
| 100 | MAR01118 | 3 | #1107 | MAR08271 | same equation, twin has all its genes and more | fucosyltransferase 3 (Lewis blood group) (GDP-L-fucose) | yes |
| 101 | MAR01141 | 3 | #1107 | MAR08287 | same equation, same genes | Alpha- (1, 3)-Fucosyltransferase | yes |
| 102 | MAR01348 | 3 | #1107 | MAR08145 | different equation, same genes | Transport of Galactosyl Glucosyl Ceramide | yes |
| 103 | MAR01349 | 3 | #1107 | MAR08202 | different equation, same genes | Transport of Galactosyl Glucosyl Ceramide | yes |
| 104 | MAR01351 | 3 | #1107 | MAR08165 | different equation, same genes | Beta-1, 4 N-Acetylgalactosaminyltransferase | yes |
| 105 | MAR12053 | 3 | #1107 | MAR00804 | different equation, same genes | Alpha-Galactosidase, Lysosomal | yes |
| 106 | MAR12065 | 3 | #1107 | MAR00826 | different equation, twin lacks 3 of its genes | Sialidase, Lysosomal (Neu1) | yes |
| 107 | MAR12132 | 3 | #1107 | MAR10027 | different equation, same genes | Exchange of Galactosyl Glucosyl Ceramide | yes |
| 108 | MAR02283 | 3 | #1041 | MAR01702 | different equation, same genes | Postulated Transport Reaction | yes |
| 109 | MAR02290 | 3 | #1041 | none | no twin: the step leaves the model | Vesicular Transport | yes |
| 110 | MAR02298 | 3 | #1041 | none | no twin: the step leaves the model | Vesicular Transport | yes |
| 111 | MAR02300 | 3 | #1041 | MAR00116 | different equation, twin has all its genes and more | Methylsterol Monooxygenase | yes |
| 112 | MAR08922 | 3 | #1041, #1105, #1106 | none | no twin: the step leaves the model | transport of L-metanephrine (cytosol to extracellular) | yes |
| 113 | MAR02129 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (calcidiol) | yes |
| 114 | MAR02131 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (23s,25-dihydroxyvitamin D3) | yes |
| 115 | MAR02133 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (23S,25,26-trihydroxyvitamin D3) | yes |
| 116 | MAR02135 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (25-hydroxyvitamin D3-26,23-lactol) | yes |
| 117 | MAR02137 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (calcidiol) | yes |
| 118 | MAR02139 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 ((24R)-24,25-dihydroxycalciol) | yes |
| 119 | MAR02142 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (calcitetrol) | yes |
| 120 | MAR02144 | 3 | #1121 | none | no twin: the step leaves the model | cytochrome P450 (24-oxo-1alpha,25-dihydroxyvitamin D3) | yes |
| 121 | MAR06426 | 3 | #1096 | MAR06427 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (alpha-tocotrienol) | yes |
| 122 | MAR06428 | 3 | #1096 | MAR06429 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (13-hydroxy-alpha-tocotrienol) | yes |
| 123 | MAR06441 | 3 | #1096 | MAR06442 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (gamma-tocotrienol) | yes |
| 124 | MAR06443 | 3 | #1096 | MAR06444 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (13-hydroxy-gamma-tocotrienol) | yes |
| 125 | MAR06464 | 3 | #1096 | MAR06465 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (gamma-tocopherol) | yes |
| 126 | MAR06466 | 3 | #1096 | MAR06467 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (13-hydroxy-gamma-tocopherol) | yes |
| 127 | MAR06476 | 3 | #1096 | MAR06477 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (alpha-tocopherol) | yes |
| 128 | MAR06478 | 3 | #1096 | MAR06479 | different equation, twin lacks 4 of its genes | leukotriene-B4 20-monooxygenase (13-hydroxy-alpha-tocopherol) | yes |
| 129 | MAR01340 | 3 | #1095 | MAR08299 | different equation, same genes | Blood Group Intracellular Transport | yes |
| 130 | MAR08279 | 3 | #1095 | MAR00081 | different equation, twin lacks 1 of its genes | UDP-GlcNAc:betaGal beta-1,3-N-acetylglucosaminyltransferase (nLc5Cer) | yes |
| 131 | MAR08300 | 3 | #1095 | MAR09646 | different equation, same genes | transport of galfucgalacglcgal14acglcgalgluside... (cytosol to extrace | yes |
| 132 | MAR09333 | 3 | #1095 | MAR09698 | different equation, same genes | Exchange of galfucgalacglcgal14acglcgalgluside heparan sulfate | yes |
| 133 | MAR10470 | 3 | #1095 | MAR10373 | different equation, same genes | 3-Hydroxyphenylpropionic Acid Uptake | yes |
| 134 | MAR10473 | 3 | #1095 | MAR10426 | different equation, same genes | Exchange of 3-hydroxyphenylpropionic acid (3-hppa) | yes |
| 135 | MAR08317 | 3 | #1095, #1105 | MAR00082 | different equation, twin lacks 1 of its genes | UDP-GlcNAc:betaGal beta-1,3-N-acetylglucosaminyltransferase (G00077) | yes |
| 136 | MAR01355 | 3 | #1040 | MAR03882 | different equation, same genes | arachidonate to 8-peroxy-(5Z,9E,11Z,14Z)-eicosatetraenoate conversion | yes |
| 137 | MAR01358 | 3 | #1040 | MAR03878 | different equation, same genes | arachidonate to 9-peroxy-(5Z,7E,11Z,14Z)-eicosatetraenoate conversion | yes |
| 138 | MAR01361 | 3 | #1040 | MAR03884 | different equation, same genes | arachidonate to 11-peroxy-(5Z,8Z,12E,14Z)-eicosatetraenoate conversion | yes |
| 139 | MAR01364 | 3 | #1040 | MAR03880 | different equation, same genes | arachidonate to 12-peroxy-(5Z,8Z,10E,14Z)-eicosatetraenoate conversion | yes |
| 140 | MAR01405 | 3 | #1040 | MAR03261 | different equation, same genes | DHA to 10-peroxy-docosahexaenoate conversion | yes |
| 141 | MAR00449 | 3 | #1028 | MAR00483 | different equation, same genes | sn-Glycerol-3-phosphate:(acceptor) 2-oxidoreductase | yes |
| 142 | MAR01169 | 3 | #1028 | MAR00483 | different equation, same genes | Glycerol-3-Phosphate Dehydrogenase (FAD), Mitochondrial | yes |
| 143 | MAR08111 | 3 | #1028 | none | no twin: the step leaves the model | Transport of Dihydroxyacetone Phosphate into Cytosol | yes |
| 144 | MAR08611 | 3 | #1028 | MAR03838 | different equation, twin lacks 1 of its genes | L-proline:(acceptor) oxidoreductase | yes |
| 145 | MAR20022 | 3 | #1094 | none | no twin: the step leaves the model | MAR20022 | yes |
| 146 | MAR20026 | 3 | #1094 | none | no twin: the step leaves the model | MAR20026 | yes |
| 147 | MAR20032 | 3 | #1094 | none | no twin: the step leaves the model | MAR20032 | yes |
| 148 | MAR09553 | 3 | #1043 | MAR06983 | different equation, same genes | procollagen-lysine 5-dioxygenase (AKG) | yes |
| 149 | MAR08703 | 3 | #1044 | none | no twin: the step leaves the model | retinoate to 4-oxo-13-cis-retinoate conversion | yes |
| 150 | MAR08706 | 3 | #1044 | none | no twin: the step leaves the model | 13-cis-retinoate to 13-cis-oxo-retinoate conversion | yes |
| 151 | MAR08610 | 3 | #1081 | none | no twin: the step leaves the model | L-proline:(acceptor) oxidoreductase | yes |
| 152 | MAR04132 | 3 | #1089 | MAR04131 | different equation, same genes | UDP-glucose:alpha-D-galactose-1-phosphate uridylyltransferase | yes |
| 153 | MAR04414 | 3 | #1089 | MAR04130 | different equation, twin lacks 1 of its genes | ATP:alpha-D-galactose 1-phosphotransferase | yes |
| 154 | MAR08514 | 3 | #1093 | none | no twin: the step leaves the model | (S)-Lactate:ferricytochrome-c 2-oxidoreductase | yes |
| 155 | MAR03138 | 3 | #1104 | MAR09550 | different equation, twin has all its genes and more | Methionine Synthase | yes |

## 8. How far the pass has got (rewritten at the end of round 2, 8 December 2026)

| part of the task | total | with a section and options | not yet read |
|---|---|---|---|
| removed, group 1 (touches a list) | 18 | **18** (section 3; round 1) | 0 |
| removed, group 2 (ordering proxy) | 12 | **12** (section 3.1 for MAR00052; section 15) | 0 |
| removed, group 3 (by pull request) | 125 | **125** (section 16: 50 with no twin; section 17: 75 with a twin, of which MAR03138 is already ruled by the owner and has no new option) | 0 |
| changed under the lists | 22 | **21** (sections 3 and 13); MAR11311 is P1's | 0 |
| added under the lists | 7 | **5** (section 5 for the three merged steps; section 13.10); MAR20213 and MAR20216 are P6's | 0 |
| the three merged calcium-store steps | 3 | **3**, with M1 to M4 put to the owner; SPCA's 1 Ca2+ per ATP rests on the two curated models and one structural paper (an inference from one binding site, not a transport measurement; UniProt's line is not a source for it; section 14.3) | the full text of Wang et al. 2016; an end-to-end read of Yang et al. 2022 |

So **all 155** removed reactions have their section, and every changed or added reaction under the two lists that
is this pass's has one. Round 1 wrote 19 of the 155; round 2 wrote the other 136. How deep each read is differs and
is said in each section: group 1 and the changed reactions were read against a second source each where one
exists; in group 3, 15 no-twin removals and a handful of twin removals rest on upstream's argument with the second
source tried and named. Whether the rebuild waits for the owner's rulings on all 155 or on group 1 alone is not
this pass's to decide; the session asks the owner.

## 9. What is left unread or owed (rewritten at the end of round 2)

No reaction on the pass's list is unread. What a later round or the session's check may still want, in order:

1. **Sources owed to sections already written:** the full text of Wang et al. 2016 (TMCO1; no PMC copy; the
   publisher's page refused the reader by robots, section 18) and of Rasola et al. 1995 (BGT1; no PMC copy; its
   publisher's page not requested); an end-to-end read of Yang et al. 2022; the diff of upstream's pull request
   1177 if the owner answers U1 that way (section 18); **Reactome's licence sentence, which is unverified**
   (section 1 lists the four routes tried; the owner's address is `https://reactome.org/license`), and UniProt's
   licence page, whose sentence is so far read only in the provider's 2021 paper (section 1).
2. **Papers upstream cites that were not read** and on which a removal's reason partly rests: PMID 14724282
   (globoside, section 16.5), 25697095 (PRODH2, 16.6), 11067870 (HSD3B7, 16.3), 6578214 and 11786541 (PGD2
   dehydration, 17.2), 25210150, 26579438, 17404808 and 19498215 (hyocholate export, 15.4), 25225291 (TST, 16.6).
3. **Second sources not found** for the removals marked "upstream alone" in sections 16 and 17 (MAR01578,
   MAR02895, MAR04840, MAR08111, MAR01518, MAR08922, MAR01597, MAR10395, MAR08703, MAR08706, MAR02283, MAR10470,
   MAR10473, and ADH1B on MAR01608, the glutathione transferases of MAR06815 and the CYP3A genes of MAR07056).
4. **The changed reactions outside the stated lists that question L1 could bring in** (corrected 8 December 2026,
   section 19.5). Under option (b): MAR06793, MAR07634, MAR08441, MAR11142 and MAR11188. Round 2 read MAR08441 and
   MAR06793 in passing (sections 15.1 and 15.2: CHDH's acceptor changed from FAD to ubiquinone, with three sources;
   the thyroid peroxidase twin's hydroiodic acid became iodide); MAR07634 is finding F1; MAR11142 and MAR11188 (a
   proton dropped from two gene-less peptide reactions) have no section and no source read. Under a wider option
   (c): MAR06813 and MAR06877, on the 24 November working list, not read, and whatever else a quinone list
   reaches, not counted.
5. **The bibliography drafts' PubMed records** (section 10).

## 10. Bibliography entries drafted

`item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib` holds round 1's 14 entries and
`references_draft_round2.bib` round 2's; none is yet in `docs/references.bib` (checked by PMID on 8 December 2026;
Farsi et al. 2016, PMID 26912364, is already there and is not drafted again).

- *Round 1.* Four have their fields from the PubMed record confirmed against Europe PMC, as commit `8ad304c`'s
  convention requires: `wang2016tmco1`, `abbas2020structure`, `rasola1995molecular`, `uchida2015major`. Ten are
  drafted from the Europe PMC record alone and say so in their note; the PubMed record of each is to be read before
  it is filed: `yu1995variable`, `toyoshima2004structural`, `vanbaelen2004ca2`, `vanoevelen2005secretory`,
  `lissandron2010unique`, `mak2015inositol`, `bong2024tmco1`, `mcgilvray2020er`, `yang2022ca2`, `baker2013role`.
  Round 2 did not read those ten PubMed records.
- *Round 2.* See the list in the file's header comment and the note of each entry: the entries whose PubMed record
  was read through the connector and confirmed against Europe PMC say so; those drafted from Europe PMC alone are
  marked DRAFT. Each note says what is held: the abstract only, except Chen et al. 2023, whose full text was read
  through Europe PMC.

All are journal articles; none is a preprint. Dode et al. 2005 and Burns et al. 1998 were read as abstracts and
nothing in this record rests on them, so no entry is drafted for them.

**Added 8 December 2026, on filing.** The drafts are now in `docs/references.bib`. A Fable pass read the PubMed
record of each of the 29 drafted works on 8 December 2026 and an independent Fable verification checked the result
(verdict sound): the fourteen drafted from Europe PMC alone are settled against PubMed, and the thirteen confirmed
above were read again. 27 entries are appended under this record's name. The other two were already there, entered
from `docs/records/2026-12/golgi_calcium_pair_2026-12-08.md` the same day: `lissandron2010unique` under the same key,
and `vanbaelen2004ca2` under the key `vanbaelen2004pumps` (same DOI, 10.1016/j.bbamcr.2004.08.018), so this record's
`vanbaelen2004ca2` is that entry. Each of the two notes there now names this record. The sentence above that none is
yet in the bibliography describes the state at writing.

## 11. Requests refused, transient or unanswered (both rounds)

- **Refused by robots (respected, not read through any other copy):**
  `https://www.rhea-db.org/rhea?query=...&columns=rhea-id,equation,ec,uniprot&format=tsv` (Rhea's REST search for
  thirteen reaction ids), refused by the site's robots file on 8 December 2026, 03:11 UTC. The second route taken
  was the Rhea cross-reference UniProt prints on its own catalytic-activity lines; where only Human-GEM's
  `rxnRheaID` column gives an id, the record says it is upstream's cross-reference and not a second source.
  `https://www.cell.com/cell/fulltext/S0092-8674(16)30496-2` (Wang et al. 2016), refused by the site's robots file
  on 8 December 2026, 03:31 UTC (section 18).
- **Permission requests left unanswered:** none in either round; no request was put to the owner (every address
  was read with `experiments/read_public_page.py`, the PubMed connector or git).
- **Transient, repeated and then read:** round 1's two Europe PMC full texts (PMC7505659 and PMC9352667, both read
  at 02:07 UTC on 8 December 2026; `pages/europepmc_fulltext_fetch.log`); in round 2
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9984183/fullTextXML` (Chen et al. 2023) timed out once and
  was read on the next attempt on the same host. Nothing transient is left outstanding.
- **Added by the fix pass of 8 December 2026 (section 19.4).** Transient and still outstanding:
  `https://rest.uniprot.org/help/license`, HTTP 500 at 03:50, 03:52 and 03:52 UTC (the check) and at 04:06:22,
  04:06:49, 04:13:58 and 04:15:44 UTC (this pass), and
  `https://rest.uniprot.org/help/search?query=license&size=3`, HTTP 500 at 04:06:52 UTC; to be repeated on the same
  host. Refused by robots (respected): `https://reactome.org/license` at 04:12:27 UTC, and
  `https://ftp.uniprot.org/pub/databases/uniprot/LICENSE` (the check). Answered 403 and taken as a refusal, not
  repeated: `https://api.github.com/repos/reactome/reactome.github.io/readme`. Read but empty of licence text:
  `https://www.uniprot.org/help/license` (the check; a script shell).
- **The Rhea address in full, and what is saved of the two refusals** (the check's minor finding 9): the refused
  Rhea request was `https://www.rhea-db.org/rhea?query=<thirteen Rhea ids joined by OR>&columns=rhea-id,equation,ec,uniprot&format=tsv`;
  the exact query string was not saved, because `experiments/read_public_page.py` saves a page it reads and prints
  a refusal to the terminal only. So neither that refusal nor cell.com's has a saved answer; each stands on the
  progress log's line (R2 steps 5 and 17).
- **Never requested, still owed:** the publisher's page for Rasola et al. 1995 (no PMC copy). GitHub's search API was read at
  the end of round 2 (section 18); one request answered HTTP 422 for its wording and was reworded and read.
- **A wrong identifier, not a refusal:** PMID 19754044 was requested from Europe PMC in round 2 on this pass's
  mistaken recollection and is an unrelated chemistry paper; it is cited nowhere.
- **Text addressed to an AI assistant:** none met on any page read in either round.

## 12. The questions for the owner, in one place (nothing here is ruled)

| # | question | options (detail in the section named) |
|---|---|---|
| L1 | Does step (3)'s transmitter list also cover the transmitters' immediate precursors? | (a) no, the 27 names; (b) yes, the five named precursors, adding 5 changed reactions (MAR06793, MAR07634, MAR08441, MAR11142, MAR11188); (c) wider, also the quinones and their conjugates, not counted (section 2.2) |
| R1-R7 | MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314, MAR01396: vesicular secretion removals | each: (i) accept, (ii) restore (section 3.1) |
| R8 | MAR00052 and the gene-less twin MAR07634 (finding F1) | (i) accept and (iii-a) delete MAR07634 by name in the build, or (iii-b) keep it uncatalysed; (ii) restore (section 3.1) |
| R9 | MAR09604 with MAR09886 (GABA by BGT1) | (i) v2.1.1's 3 Na+ : 2 Cl-; (ii) v2.0.1's pair; (iii) UniProt's 3 Na+ : 1 Cl-; direction separately (section 3.2) |
| R10 | MAR09603 with MAR09873 (betaine by BGT1) | (i) v2.1.1; (ii) v2.0.1's pair (section 3.2) |
| R11-R14 | MAR00094, MAR07667, MAR01636, MAR08930 (SMVT) | each: (i) accept, (ii) restore (section 3.3) |
| R15 | MAR06989 (NIS) | (i) accept, (ii) restore (section 3.4) |
| R16 | MAR01444, and the change to MAR08892 | (i) accept; (ii) restore; (iii) add ATP12A's sodium mode at 3 Na+ : 2 K+ (section 3.5) |
| R17 | MAR07629 | (i) accept, (ii) restore (section 3.6) |
| R18 | MAR09941 | (i) accept, (ii) restore (section 3.7) |
| R19 | MAR12264, and MAR10119's joined gene rule | (i) accept, (ii) keep apart (section 3.8) |
| M1 | SERCA merged node: with or without the luminal proton countertransport | section 5.1 |
| M2 | SPCA merged node: where its product lands | (a) as on `main` until P6 is ruled; (b) a Golgi pool if one is created (section 5.2) |
| M3 | ER release: two nodes by channel family, or one | A or B (section 5.3) |
| M4 | TMCO1 | T1 own node; T2 inside a single release node; T3 left out for now (section 5.4) |
| R9, R10 (addition) | BGT1 again, after finding F4: Reactome reaction 352029 already carries the step | a further option (iv): one node for the step, the Reactome reaction or the Human-GEM pair, not both (section 14.1) |
| C1 | MAR07752 (GABA, cytosol to nucleus) | (i) adopt reversible; (ii) keep one-way; (iii) drop as a dead end (13.1) |
| C2-C5 | MAR04554, MAR06742, MAR06744, MAR06807 (condensations with formaldehyde) | each: (i) adopt one-way condensation; (ii) keep reversible (13.2) |
| C6 | MAR03848 (glycine to peroxisome gains PXMP2); C6b: is a peroxisomal pore a "pore" under 9.112? | (i) adopt; (ii) keep uncatalysed (13.3) |
| C7 | MAR08433 (glycine cleavage product renamed) | (i) adopt; (ii) keep (13.4) |
| C8 | MAR08607 (no longer makes glutamate; KYAT1) | (i) adopt; (ii) keep (13.5) |
| C9, C10 | MAR10107, MAR12993 | (i) adopt (13.6, 13.7) |
| C11 | MAR08671 (pendrin 1:1) | (i) adopt; (ii) keep 2:1 (13.8) |
| C12 | MAR00035, MAR07029, MAR07092, MAR07093, MAR07097 (chloride + H+) | (i) adopt (13.9) |
| C13, C14 | MAR20209, MAR20210 (added: 2-hydroxyglutarate with 3 Na+) | each: (i) adopt; (ii) leave out until a second laboratory is read (13.10) |
| R20-R22 | MAR04696, MAR04697, MAR04698 (cytosolic choline to betaine; no twin) | each: (i) accept, (ii) restore; MAR04697's enzyme activity is real (15.1) |
| R23-R28 | MAR08543, MAR08544, MAR10423, MAR10424, MAR12221, MAR12230 (exact duplicates) | each: (i) accept, (ii) restore (15.2 to 15.4) |
| R29, R30 | MAR12262, MAR12294 (bile acid export; twin gains ABCC2) | (i) accept with the joined rule; (ii) accept but keep the twin at ABCB11 or ABCC3, on substrate class (UniProt gives ABCC2 sulfated bile salts only; none of the three is given these substrates by name); R29 (iii) ABCB11 only (15.4 as corrected) |
| R31-R38 | the eight cytosolic vitamin D catabolism copies | each: (i) accept, (ii) restore (16.1) |
| R39-R44 | the six intermembrane-space CYP2E1 copies | each: (i) accept, (ii) restore (16.2) |
| R45-R56 | twelve sterol side routes, among them the ER copy of C4 demethylation | each: (i) accept, (ii) restore (16.3) |
| R57, R58 | MAR01806, MAR03209 (CYP27A1 as an NAD+ dehydrogenase) | (i) accept, (ii) restore (16.4; the step survives, 17.1) |
| R59-R63 | the five beta-GalNAc-globoside reactions | each: (i) accept, (ii) restore (16.5) |
| R64-R69 | MAR08512, MAR08514, MAR08610, MAR04840, MAR08111, MAR08365 | each: (i) accept, (ii) restore (16.6) |
| R70-R77 | MAR01518, MAR08922 (metanephrine), MAR01857, MAR01861, MAR02290, MAR02298 (bile salts from the peroxisome), MAR01597, MAR10395 | each: (i) accept, (ii) restore (16.7) |
| R78-R80 | MAR03161 (dopaminochrome with glutathione, peroxisome), MAR08703, MAR08706 | each: (i) accept, (ii) restore (16.8) |
| R81-R95 | fifteen bile-acid and sterol removals with a twin | each: (i) accept, (ii) restore; R91 (iii) put the two ALDH genes back on the twin (17.1) |
| R96-R109 | fourteen merged duplicates of pull request 1090 | each: (i) accept, (ii) restore (17.2) |
| R110-R113 | MAR00087 (beta-alanine secretion), MAR03928, MAR06815, MAR06817 (aminochrome) | each: (i) accept, (ii) restore; R112 (iii) widen the twin's gene rule if a source is found; the twin is reversible, so only genes are at stake (17.3 as corrected) |
| R114-R125 | twelve glycolipid duplicates | each: (i) accept, (ii) restore; R115 (iii), R124 (iii) gene-rule rows (17.4) |
| R126, R127 | MAR02283, MAR02300 | (i) accept, (ii) restore; R126 (iii) 1 ATP for uniformity (17.5) |
| R128-R135 | eight cytosolic vitamin E omega-oxidation copies | each: (i) accept, (ii) restore (17.6) |
| R136-R142 | seven glycan and phenylpropionate duplicates | each: (i) accept, (ii) restore (17.7) |
| R143-R147 | five lipid peroxidation shortcuts | each: (i) accept, (ii) restore (17.8) |
| R148-R150 | MAR00449, MAR01169 (GPD2), MAR08611 (PRODH) | (i) accept, (ii) restore; R150 (iii) keep PRODH2 on the twin (17.9) |
| R151-R154 | MAR09553, MAR04132, MAR04414, MAR20031 | each: (i) accept, (ii) restore (17.10) |
| (none) | MAR03138 | already ruled by the owner (row 9.151 on `records-partD-1207`); not put again (17.10) |
| U1 | Upstream changed v2.1.1 again in pull request 1177 (in no release): MAR07634, MAR11311, MAR00035 and others | does "upstream's form" mean v2.1.1 as tagged, or is 1177's form put beside it reaction by reaction? (section 18, finding F5) |

Every R and C line is one question per reaction id; a line that names several ids groups them only for reading,
and the owner may answer them together or one at a time. The drafted corrections rows behind the options that
state a form of their own are in `item21_9151_transmitter_calcium_changes_2026-12-08/proposed_rows_2026-12-08.csv`
(8 rows, each "PROPOSED 2026-12-08, not ruled"); a plain "restore" is the three `reaction_added` rows of the v2.0.1
reaction, which the session can generate from `removed.tsv` for whichever removals the owner chooses, and option
R16 (iii) (ATP12A's sodium mode as a new reaction) needs a new reaction id and is described in section 3.5, not
drafted as rows.

**One question the session must put, not this pass:** whether the rebuild waits for the owner's rulings on all 155
or on group 1 and the changed reactions only.


Findings for the session that are engineering and not questions: F1's test fixture (MAR00334 is gone in v2.1.1), F2
(`HUMAN_GEM_CATALYSIS_REMOVED` names MAR07629) and F3 (Human-GEM's new Ca2+[r] and Ca2+[g] species against the 9.75
store pool). F4 (section 14.1: the Reactome layer's reaction 352029 and Human-GEM's BGT1 reactions state one step
twice, on the pin as on v2.1.1) is read from the held Reactome v98 export and from the two model files, **not
from a built graph** (corrected 8 December 2026: round 2 called it "a finding about the graph as built"; no
neuronal graph on the v98 exports was read by this pass, and the v0.4 release graphs hold no such node, so whether
the importer brings reaction 352029 in as a node is for the rebuild's graph to show). It is put to the owner as
option (iv) of R9 and R10. Two further observations for the session: MAR01518 and MAR08922 (metanephrine secretion without a gene)
are in the neuronal graph on the pin, because the vesicular-shortcut deletion tests catalysts (section 16.7); and
upstream's v2.1.1 puts PXMP2 on 40 reversible peroxisomal transports (section 13.3), which the 9.112 switch will
meet.

## 13. Round 2 (8 December 2026): the changed and added reactions under the two lists that round 1 left unread

Round 2 ran on Fable 5.2 (`claude-fable-5-2`). Forms are printed by `show_reactions.py` (beside this record) from
the two model directories. "Graph" below means `main`'s code as read in section 2.3; no v2.1.1 graph exists. Rhea's
own site refused the reader by its robots file (section 11), so a Rhea id is cited as UniProt's catalytic-activity
line prints it, or, where only Human-GEM's `rxnRheaID` column gives it, as upstream's cross-reference and not as a
second source. Nothing here is ruled.

### 13.1 MAR07752 (GABA, cytosol to nucleus)

- *v2.0.1.* `4-aminobutyrate[c] -> 4-aminobutyrate[n]`, no gene, Recon3D (`4ABUTtcn`). *v2.1.1:* the same made
  reversible and flagged spontaneous (master RHEA:35035 in upstream's column).
- *Upstream* (pull request 1105): "flagged nuclear diffusions reversible".
- *Sources.* Timney et al. 2016 (PMID 27697925, abstract; yeast, in vivo): the nuclear pore complex "forms a soft
  barrier to passive diffusion that intensifies gradually with increasing molecular mass"; the barrier concerns
  macromolecules, and a 103 Da amino acid is far below it. No source read measures GABA in a nucleus; this rests on
  one paper on the pore and on upstream.
- *Graph.* GABA[n] takes part in no other reaction in either release (`find_by_metabolite.py`), so the reaction leads
  to a dead end on both. It is a Human-GEM reaction with no gene; nothing in the Reactome layer carries it.
- *Closest to physiology.* Free exchange through nuclear pores in both directions (v2.1.1's form).
- *Options (C1):* (i) adopt v2.1.1 (reversible); (ii) keep the one-way v2.0.1 form, which nothing read supports;
  (iii) drop the reaction from the neuronal graph as a dead end. No corrections row is needed for (i).

### 13.2 MAR04554 (serotonin), MAR06742 (noradrenaline), MAR06744 (adrenaline), MAR06807 (dopamine): the condensations with formaldehyde

- *v2.0.1.* Each written as a reversible "hydrolysis" of the cyclised product: `product + H2O <=> formaldehyde +
  amine` (MAR06744 with an extra H+ on the left), no gene, reference PMID 8891913.
- *v2.1.1.* Each one-way in the direction of condensation, `amine + formaldehyde -> product + H2O`, flagged
  spontaneous, named "Pictet-Spengler condensation of ... with formaldehyde"; MAR06744 loses the stray H+.
- *Upstream* (1105): "Pictet-Spengler condensations are written as condensations".
- *Sources.* Musshoff et al. 1996 (PMID 8891913, abstract; the paper both releases cite): human urine examined for
  "formaldehyde-derived tetrahydroisoquinolines and tetrahydro-beta-carbolines generated by condensation of the
  methanol oxidation product with biogenic amines. Positive results were obtained for ... the serotonine condensation
  product 6-hydroxy-1,2,3,4-tetrahydro-beta-carboline as well as for the condensation products with tyramine,
  dopamine, adrenaline and noradrenaline". Maruyama et al. 2001 (PMID 11290381, abstract; independent group):
  "Norsalsolinol can be formed by a non-enzymatic Pictet-Spengler condensation reaction between dopamine and
  formaldehyde"; such compounds "have been found in the mammalian central nervous system". Two sources for the
  direction and for no enzyme in the dopamine case; for serotonin, noradrenaline and adrenaline the direction rests
  on Musshoff 1996 alone (the second source names dopamine only), and no source read measures the reverse reaction.
- *Graph.* Human-GEM reactions with no gene; each removes a transmitter from the cytosolic pool at a rate set by
  formaldehyde. In v2.0.1's reversible form they could also *make* a transmitter from its condensation product, a
  route no source read describes. The products have no other reaction (checked for the serotonin product).
- *Closest to physiology.* A slow, non-enzymatic, one-way condensation (v2.1.1).
- *Options, each of the four (C2 to C5):* (i) adopt v2.1.1; (ii) keep v2.0.1's reversible form by `reaction_equation`
  rows (the kind the corrections table has; round 2 wrote `reaction_changed`, which does not exist), which keeps a synthesis route for the transmitter that nothing read supports; (iii) none proposed.

### 13.3 MAR03848 (glycine, cytosol to peroxisome)

- *Change.* `glycine[c] <=> glycine[x]` unchanged; the gene rule gains PXMP2, with PMID 19352492.
- *Upstream* (1100): "add PXMP2 as the peroxisomal pore for small-solute transport"; (1105) "The 40 PXMP2 pore
  reactions note that Pxmp2 loss only partly restricts peroxisomal permeability".
- *Sources.* Rokka et al. 2009 (PMID 19352492, abstract; CC BY, PMC2662417): disruption of Pxmp2 in mice "leads to
  partial restriction of peroxisomal membrane permeability to solutes in vitro and in vivo"; the channel has "an
  estimated diameter of 1.4 nm, shows weak cation selectivity and no voltage dependence" and forms "a general
  diffusion pore". UniProt Q9NR77 (version 172): "Seems to be involved in pore-forming activity and may contribute
  to the unspecific permeability of the peroxisomal membrane." Neither names glycine; both describe an unspecific
  pore for small solutes, and the loss is partial, so PXMP2 is one route and not the only one.
- *Graph.* Adds one catalysis edge, PXMP2 to a reaction that was uncatalysed. Under decision 9.112 the session will
  want to know that upstream now attaches a pore gene to 40 reversible transports; whether a peroxisomal pore
  reaction counts as a "pore" there is not this pass's to say (question C6b).
- *Options (C6):* (i) adopt (PXMP2 catalyses); (ii) keep the reaction uncatalysed by a `reaction_gene_rule` row, on the
  ground that loss of Pxmp2 only partly restricts permeability; (iii) none.

### 13.4 MAR08433 (glycine cleavage, P protein step)

- *Change.* Product renamed from "S-aminomethyldihydrolipoamide" to "[protein]-N6-(S-aminomethyldihydrolipoyl)
  lysine"; genes `GCSH and GLDC` unchanged; MAR08434 (the T protein step) changes with it.
- *Upstream* (1099): "balance ... the H-protein lipoyl cycle"; (1105) "the aminomethyl H protein has CHEBI:83143".
- *Sources.* UniProt P23378 (GLDC, version 211): "N(6)-[(R)-lipoyl]-L-lysyl-[glycine-cleavage complex H protein] +
  glycine + H(+) = N(6)-[(R)-S(8)-aminomethyldihydrolipoyl]-L-lysyl-[glycine-cleavage complex H protein] + CO2"
  (RHEA:24304, EC 1.4.4.2). UniProt P23434 (GCSH, version 228): "The H protein (GCSH) shuttles the methylamine
  group of glycine from the P protein (GLDC) to the T protein". The product is protein-bound in both.
- *Graph.* Same reaction, same genes, same glycine edge; one metabolite node is re-identified.
- *Options (C7):* (i) adopt; (ii) keep the free-lipoamide name (contradicted by UniProt's equation).

### 13.5 MAR08607 (glutamine with 4-methylthio-2-oxobutanoate)

- *v2.0.1.* `4-methylthio-2-oxobutanoic acid[c] + glutamine[c] + 2 H+[c] -> glutamate[c] + methionine[c]`, no gene.
- *v2.1.1.* `4-methylthio-2-oxobutanoic acid[c] + glutamine[c] -> 2-oxoglutaramate[c] + methionine[c]`, KYAT1,
  named "glutamine transaminase K", RHEA:30391/30392 and EC 2.6.1.117 in upstream's columns.
- *Upstream* (1090): "MAR08607 is glutamine transaminase K, producing 2-oxoglutaramate (charge-imbalanced as
  glutamate)".
- *Sources.* UniProt Q16773 (KYAT1, version 199): "3-phenylpyruvate + L-glutamine = 2-oxoglutaramate +
  L-phenylalanine" (EC 2.6.1.64), cytosol; the entry does not list the methionine keto acid as a substrate. Cooper
  2004 (PMID 15016471, abstract; review): "Glutamine transaminase K (GTK), which is a freely reversible glutamine
  (methionine) aromatic amino acid aminotransferase, is present in most mammalian tissues, including brain ... The
  product of glutamine transamination (i.e., alpha-ketoglutaramate; alphaKGM) is rapidly removed ... Major
  biological roles of GTK are to maintain low levels of phenylpyruvate and to close the methionine salvage
  pathway." Two sources that a glutamine transamination gives 2-oxoglutaramate and not glutamate; one (Cooper) for
  this substrate.
- *Graph.* **This is the one changed reaction that takes a transmitter edge away**: the reaction no longer
  produces glutamate. Its new product is consumed by NIT2 (MAR04114, unchanged), which gives 2-oxoglutarate and
  ammonia. The reaction gains a catalysis edge from KYAT1.
- *Closest to physiology.* v2.1.1: a transaminase cannot turn glutamine's amide into glutamate in one step.
- *Options (C8):* (i) adopt; (ii) keep v2.0.1 (a glutamate source no source read supports); (iii) none.

### 13.6 MAR10107 (taurine with hyocholoyl-CoA)

By name, bounds and gene rule the reaction is the same in both releases (`taurine[c] + hyocholoyl-CoA[c] -> CoA[c]
+ H+[c] + taurohyocholic acid[c]`, no gene); only the id of a participant moved in pull request 1090's merge of
duplicate metabolite ids (the hyocholic acid family, sections 3.8 and 15). No step changes. *Option (C9):* (i)
adopt; nothing to restore. It is listed so the owner sees that the listing script counts an id change as a change.

### 13.7 MAR12993 (the paracetamol-glutathione conjugate; upstream files it under its subsystem for medication metabolism)

`acetaminophen-glutathione-conjugate[r] -> glutamate[r] + glycine[r] + cysteine-conjugate-acetaminophen[r]` gains
`2 H2O[r]` on the left. Upstream (1104): "MAR01070, MAR05427, MAR06350, MAR08993 and MAR12993 get the reactants
their corrected metabolites need to balance". Removing two amino acids from a glutathione conjugate is two peptide
hydrolyses, so two waters is what the chemistry needs; no gene in either release, in the ER, and it applies only
when the model is given paracetamol. No second source was sought for the water count beyond the arithmetic.
*Options (C10):* (i) adopt; (ii) keep the unbalanced form.

### 13.8 MAR08671 (pendrin, chloride for iodide)

- *v2.0.1.* `chloride[e] + 2 iodide[c] -> chloride[c] + 2 iodide[e]`, SLC26A4. *v2.1.1:* 1 iodide per chloride.
- *Upstream* (1106): "pendrin exchanges 1 Cl- per I- (RHEA:72379)", "Pendrin 1:1 exchange cited (PMID:18565999)".
- *Sources.* Shcheynikov et al. 2008 (PMID 18565999, abstract; oocytes): "SLC26A4 functions as a coupled,
  electroneutral I(-)/Cl(-), I(-)/HCO(3)(-) and Cl(-)/HCO(3)(-) exchanger with 1: 1 stoichiometry". UniProt O43511
  (SLC26A4, version 223): "Mediates electroneutral chloride-bicarbonate, chloride-iodide and chloride-formate
  exchange with 1:1 stoichiometry" and "iodide(in) + chloride(out) = iodide(out) + chloride(in)" (RHEA:72379).
  Yoshida et al. 2004 (PMID 15155570, abstract), which upstream also cites, shows the exchange and gives no ratio.
  Two sources agree on 1:1.
- *Graph.* A chloride edge; v2.0.1's 2:1 form moved one net charge and v2.1.1's is electroneutral, so it no longer
  tells the membrane potential. UniProt's tissue line: "High expression in adult thyroid, lower expression in adult
  and fetal kidney and fetal brain"; whether it is flagged brain-expressed was not measured. Not in the Reactome
  exports held.
- *Options (C11):* (i) adopt 1:1; (ii) keep 2:1 (contradicted by both sources).

### 13.9 MAR00035, MAR07029, MAR07092, MAR07093, MAR07097 (chloride released from halogenated xenobiotics)

In each, "hydrochloride" (MAM02144) becomes `chloride + H+` (MAM01442 and a proton); MAR00035, a lumped xenobiotic
reaction of 44 reactants, also has `2 hydrobromic acid` become `2 bromide`. Genes unchanged (the glutathione
transferases for four of them; none for MAR00035). Upstream (1106): "HCl is replaced by chloride + H+". These follow
from the retirement of MAM02144 into MAM01442 that row 9.151 records as ruled on 5 December 2026, and on v2.0.1 the
build already aliases the two (`ION_POOL_ALIASES`). So the chloride node gains nothing it did not already receive.
They run only when the model is given the xenobiotic. *Options (C12, one answer for the five unless the owner
splits them):* (i) adopt; (ii) none proposed, since restoring MAM02144 would contradict the 5 December ruling.

### 13.10 MAR20209 and MAR20210 (added: 2-hydroxyglutarate with 3 Na+, NaDC3)

- *v2.1.1.* `3 Na+[e] + (S)- or (R)-2-hydroxyglutarate[e] -> 3 Na+[c] + 2-hydroxyglutarate[c]`, SLC13A3, PMID
  18365245 and 21264516.
- *Upstream* (1106): "2-hydroxyglutarate: L- ... and D-2-hydroxyglutarate ... are separate ... OAT1/NaDC3
  transports."
- *Sources.* Hagos et al. 2008 (PMID 18365245, abstract): "Oocytes expressing the human (h) sodium-dicarboxylate
  cotransporter (NaDC3) showed sodium-dependent inward currents mediated by GA, 3OHGA, L-, and D-2OHGA." Brauburger
  et al. 2011 (PMID 21264516, abstract; the same laboratory, so one group): "D- and L-2OHGA, but not 3OHGA, showed
  affinities to NaDC3, indicating that D- and L-2OHGA impair the uptake of dicarboxylates into astrocytes". UniProt
  Q8WWT9 (SLC13A3, version 199): "a probable stoichiometry of 3 Na(+) for 1 divalent dicarboxylate, rendering the
  process electrogenic"; "Expression is highest in kidney (PubMed:16331647). Detected in placenta, brain, liver and pancreas"; its
  activity lines do not list 2-hydroxyglutarate. So: that NaDC3 carries both enantiomers rests on one laboratory's
  two papers; the 3 Na+ rests on UniProt's "probable" ratio for dicarboxylates in general.
- *Graph.* Two new sodium edges and one net positive charge inward per substrate, on an astrocyte transporter if
  SLC13A3 is flagged brain-expressed. 2-hydroxyglutarate is not a labelled or transmitter node. Not in Reactome's
  held exports.
- *Options (C13, C14):* (i) adopt each as upstream gives it; (ii) leave each out until a second laboratory's measurement is read. **Corrected 8 December 2026 (section
  19.9):** round 2 wrote "by a `reaction_removed` row"; `configs/human_gem_corrections.csv` has no kind that
  removes a reaction (its kinds are `reaction_added`, `reaction_equation`, `reaction_gene_rule`, `reaction_name`,
  `reaction_species`, `species_added`, `species_id`, `species_name` and `value`), so (ii) needs either a new kind
  or a deletion by name in the build, which is engineering for the session to choose if the owner picks (ii).
  (iii) none.

## 14. Round 2: what sections 3 and 5 owed, as now read

### 14.1 BGT1 (section 3.2): the chloride number is unsettled in the primary literature, and Reactome already carries the step (finding F4)

- Matskevitch et al. 1999 (PMID 10358010, abstract; canine BGT-1 in oocytes, the electrophysiology section 3.2
  said was owed): currents and uptake "were strictly Na+-dependent but only partially dependent on the presence of
  Cl-", and the fluxes "yielded a coupling ratio of Na+/Cl-/organic substrate of 3:1:1 or 3:2:1". So the paper does
  not choose between UniProt's 3:1 line and Rasola 1995's 3:2; the disagreement recorded in section 3.2 is in the
  literature itself. Rasola et al. 1995 has no PMC copy and its full text was not read (the PubMed record was read
  again on 8 December 2026 and holds no PMC id); the publisher's page was not requested.
- **F4.** The held Reactome v98 export `R-HSA-112316.sbml` (Neuronal System) holds reaction 352029, "SLC6A12
  (BGT-1)-mediated uptake of GABA and betaine": `ligands of SLC6A12 + 2 Cl- + 3 Na+ [extracellular] -> [cytosol]`,
  catalyst SLC6A12, its note reading "Together with each amino acid molecule, 3 sodium ions and 2 chloride ions are
  taken up" (citing Rasola 1995 and Matskevitch 1999). So the Reactome export already carries BGT1's uptake at 3:2:1
  (read from the export file; no graph built on the v98 exports was read, so "the Reactome layer" here and below
  means what the importer would be given, not a node counted in a graph),
  and Human-GEM's MAR09886 and MAR09873 state the same step a second time, on the pin (with MAR09604 and MAR09603 a
  third) and on v2.1.1. `REPLACED_HUMAN_GEM_REACTIONS` on `main` names MAR01527 only; no code or corrections row
  names these four. On v2.0.1 the duplicate was partly hidden because MAR09886 was electroneutral; at 3:2:1 it
  moves the same charge as the Reactome reaction, so SLC6A12 would load sodium, chloride and charge twice.
- **A further option for R9 and R10 (section 12), put to the owner:** (iv) one node for the step, as the owner
  ruled for the calcium stores on 8 December 2026 ("one node based on the two sources"): keep the Reactome reaction
  and delete MAR09886 and MAR09873 in the build, or keep the Human-GEM pair (which separates GABA from betaine,
  where Reactome uses one "ligands" set) and drop the Reactome reaction. The ruling of 8 December was about the
  three calcium-store steps and is not precedent here; the question is the owner's.

### 14.2 VGAT's coupling (section 3.1): disputed in the primary literature

Juge et al. 2009 (PMID 19843525, abstract; purified transporter in proteoliposomes): GABA uptake was driven by
"membrane potential (Deltapsi) (positive inside) but not DeltapH", "had an absolute requirement for Cl(-)", and "one
GABA molecule and two Cl(-) equivalents were transported during one transport cycle". Farsi et al. 2016 (PMID
26912364, abstract; single synaptic vesicles): "In contrast to glutamate, GABA was exchanged for protons, with no
other ions participating in the transport cycle." The two disagree on the mechanism, and neither abstract gives a
proton number, so upstream's 1 ATP per 3 GABA or glycine (twins MAR07738 and MAR07737) has no measured basis in
anything read; UniProt's "n H(+)" is the honest statement. This does not change the options for MAR01314 and
MAR01396: both lumped forms are deleted by the neuronal build.

### 14.3 SPCA's one Ca2+ per ATP (section 5.2): a structural primary source

Chen et al. 2023 (PMID 36867705, Sci Adv; full text read through Europe PMC, PMC9984183, licence sentence in the
article: "distributed under the terms of the Creative Commons Attribution-NonCommercial license"): "Unlike SERCA,
SPCA1 lacks another metal-binding pocket (site I), likely due to amino acid substitutions in TM6". One binding
site per pump, against SERCA's two, is the structural basis of MAR20214's 1 Ca2+ per ATP and of Reactome's 936883.
**Corrected 8 December 2026 (section 19.3): UniProt's line is not a second source for the ratio.** UniProt gives
ATP2C1 (P98194) and ATP2C2 (O75185) the line "Ca(2+)(in) + ATP + H2O = Ca(2+)(out) + ADP + phosphate + H(+)"
(RHEA:18105), and gives SERCA (ATP2A1, O14983) the identical line, though SERCA carries two; section 5.1 sets that
line aside for SERCA as Rhea's class form (this pass's reading of it, not a statement of UniProt's or Rhea's). A
line that reads the same for a 2:1 pump and a 1:1 pump says nothing about either ratio. So, as read, SPCA's 1 Ca2+
per ATP rests on the two curated models (Human-GEM MAR20214 and Reactome R-HSA-936883, which may share a source)
and on **one** primary paper, Chen et al. 2023, and that paper is a structure: one binding site is an inference to
the stoichiometry, not a transport measurement of Ca2+ moved per ATP hydrolysed. No such measurement was read. Dode
et al. 2005 (PMID 16192278, abstract) compares SPCA1's kinetics with SERCA1a's and gives no ratio.

### 14.4 Still owed from round 1's list

- **Wang et al. 2016** (TMCO1): the PubMed record holds no PMC id; the publisher's page refused the reader by its
  robots file (section 18). M4's options rest on its abstract, UniProt, and the three full texts of section 5.6.
- **Pull-request bodies through GitHub's search API**: read at the end of round 2 (section 18). MAR07634's lost
  genes have upstream's reason there ("GPRs without evidence").
- **The licences** (corrected 8 December 2026): UniProt's sentence is now quoted from the provider's 2021 paper
  and Reactome's is unverified, with the routes tried (section 1). The PubMed records behind the draft
  bibliography entries and an end-to-end read of Yang et al. 2022: not done.

## 15. Round 2: group 2 of the 155 (the 11 removals round 1 left unread)

Group 2 is the ordering proxy of section 6, not a reading of sheet question 56. Forms are in `show_group2.txt`
beside this record.

### 15.1 MAR04696, MAR04697 and MAR04698 (cytosolic choline to betaine): no twin, the step leaves the model

- *v2.0.1.* MAR04696 `choline[c] + NAD+[c] -> betaine aldehyde[c] + H+[c] + NADH[c]`, CHDH. MAR04697 `betaine
  aldehyde[c] + H2O[c] + NAD+[c] -> betaine[c] + 2 H+[c] + NADH[c]`, ALDH7A1. MAR04698 the same with NADP+, ALDH7A1.
- *v2.1.1.* All three absent, with no `rxnRetired` twin. What stays: MAR08441 in mitochondria, `choline[m] +
  ubiquinone[m] -> betaine aldehyde[m] + ubiquinol[m]`, CHDH (its acceptor changed from FAD in pull request 1081 and
  1105), and MAR08440 `betaine aldehyde[m] + H2O[m] + NAD+[m] -> betaine[m] + 2 H+[m] + NADH[m]`, ALDH7A1, unchanged.
- *Upstream* (1106): "No cytosolic NAD+ choline dehydrogenase or NAD+ D-lactate dehydrogenase exists in human:
  MAR04696 (with the cytosolic betaine aldehyde reactions MAR04697/MAR04698) and MAR08512 are deprecated ... choline
  is oxidised by CHDH in mitochondria."
- *Sources.* UniProt Q8NE62 (CHDH, version 179): "Catalyzes the dehydrogenation of choline to betaine aldehyde in
  the mitochondria (By similarity)"; "choline + A = betaine aldehyde + AH2" (EC 1.1.99.1, an acceptor that is not
  NAD+); "Mitochondrion inner membrane". Barrett and Dawson 1975 (PMID 1218095, abstract; rat liver mitochondria):
  the enzyme reacts with "phenazine methosulphate and ubiquinone-2 as electron acceptors". Banerjee et al. 2022
  (PMID 34428349, abstract; review): ubiquinone "serves as the electron acceptor for nine mitochondrial inner
  membrane dehydrogenases", choline dehydrogenase among them. So for MAR04696 three sources agree with upstream: the
  human enzyme is mitochondrial and does not use NAD+.
- *For MAR04697 the sources do not agree with upstream's reason taken alone.* UniProt P49419 (ALDH7A1, version 232)
  lists "betaine aldehyde + NAD(+) + H2O = glycine betaine + NADH + 2 H(+)" (EC 1.2.1.8, RHEA:15305) and places
  "[Isoform 2]: Cytoplasm, cytosol"; Brocker et al. 2010 (PMID 20207735, abstract): "Purified recombinant ALDH7A1
  efficiently metabolized ... the osmolyte precursor, betaine aldehyde" and "ALDH7A1 protein was found in the
  cytosol, nucleus, and mitochondria". So a cytosolic NAD+ betaine aldehyde dehydrogenase does exist; what the
  cytosolic reaction lacks once MAR04696 goes is a source of betaine aldehyde in the cytosol (no reaction of either
  release moves betaine aldehyde between compartments). For MAR04698 (NADP+) no source read gives ALDH7A1 an NADP+
  activity on betaine aldehyde.
- *Graph.* Choline is the acetylcholine precursor; the removal takes away a cytosolic sink of choline that no
  source supports, and leaves betaine made only in mitochondria. None of the three is in the Reactome exports held
  (no file names CHDH).
- *Closest to physiology.* Choline oxidised in mitochondria by CHDH with ubiquinone; betaine aldehyde oxidised by
  ALDH7A1 where it is made. A cytosolic ALDH7A1 step is real enzymology but has no substrate supply in the model.
- *Options.* **MAR04696 (R20):** (i) accept the removal; (ii) restore (contradicted by three sources). **MAR04697
  (R21):** (i) accept, on the ground that its substrate has no cytosolic source; (ii) restore it by `reaction_added`
  rows (it would then be a dead end, catalysed by ALDH7A1); (iii) none. **MAR04698 (R22):** (i) accept; (ii) restore
  (no source read supports NADP+).

### 15.2 MAR08543 and MAR08544 (thyroid peroxidase)

- *v2.0.1.* MAR08544 `iodine[c] + tyrosine[c] -> 3-iodo-L-tyrosine[c] + H+[c] + iodide[c]`, TPO; MAR08543 the same
  from 3-iodo-L-tyrosine to 3,5-diiodo-L-tyrosine. Their twins MAR06793 and MAR06794 had "hydroiodic acid" where
  these have iodide; in v2.1.1 the twins use iodide, so twin and removed reaction are the same equation with the
  same gene.
- *Upstream.* Pull request 1090 (duplicate metabolite ids merged, here hydroiodic acid into iodide, "and the
  reactions they made identical"); 1105: "TPO iodination (MAR06793/MAR06794) is tyrosine metabolism".
- *Second source.* UniProt P07202 (TPO, version 269): "[thyroglobulin]-L-tyrosine + iodide + H2O2 + H(+) =
  [thyroglobulin]-3-iodo-L-tyrosine + 2 H2O" and "2 iodide + H2O2 + 2 H(+) = diiodine + 2 H2O". UniProt's enzyme
  iodinates tyrosines of thyroglobulin with iodide and peroxide; the model's free-tyrosine, molecular-iodine form
  is a simplification in both releases and in twin and removed reaction alike, so the removal neither adds nor
  repairs it.
- *Graph.* An exact duplicate goes; thyroid only. *Options (R23, R24), each:* (i) accept; (ii) restore the duplicate.

### 15.3 MAR10423 and MAR10424 (phenylacetylglycine transport and exchange)

Recon3D's `phenylacetylglycine[c] <=> phenylacetylglycine[e]` and its exchange `phenylacetylglycine[e] <=>`, both
without a gene, are merged into the identical HMR reactions MAR08798 and MAR09449 (pull request 1090: the
metabolite existed under two ids; section 3.7's MAR09941 is the same merge). Twin and removed reaction have the
same equation, direction and no gene. No second source is needed to see that two identical uncatalysed transports
are one; none was sought for the transport itself, which has no gene in either release. An exchange reaction is a
model boundary and not a biochemical step. *Options (R25, R26), each:* (i) accept; (ii) restore the duplicate.

### 15.4 MAR12221 and MAR12230 (exchange of hyocholic and taurohyocholic acid), MAR12262 and MAR12294 (their ATP-driven export)

- *v2.0.1.* MAR12221 and MAR12230 are Recon3D's exchange reactions, duplicated by HMR's MAR10087 and MAR10083.
  MAR12262 `ATP + H2O + hyocholic acid[c] -> ADP + H+ + Pi + hyocholic acid[e]`, `ABCC2 or ABCB11 or ABCC3`, and
  MAR12294 the same for taurohyocholic acid; their twins MAR10103 and MAR10101 had `ABCB11 or ABCC3`.
- *v2.1.1.* The twins carry `ABCC2 or ABCB11 or ABCC3`, the union. Same equations.
- *Upstream* (1090): duplicate metabolite ids merged and gene rules joined; (1105) "duplicate genes removed from
  joined GPRs".
- *Second source.* UniProt O95342 (ABCB11, version 216): "Catalyzes the transport of the major hydrophobic bile
  salts, such as taurine and glycine-conjugated cholic acid across the canalicular membrane of hepatocytes in an
  ATP-dependent manner"; its activity lines list cholate, taurocholate and other bile salts at 1 ATP each, not
  hyocholate by name; "Expressed predominantly, if not exclusively in the liver". **Corrected 8 December 2026
  (section 19.1; round 2 read these two entries through a digest that cut each field short, and said neither
  names a taurine-conjugated bile acid, which is wrong).** UniProt O15438 (ABCC3, version 220), read whole in
  `pages/uniprot/ddfa00f336014698.txt`: "Can transport various bile acid conjugates such as taurocholate,
  glycocholate, taurochenodeoxycholate-3-sulfate and taurolithocholate-3-sulfate. Does not contribute substantially
  to bile acids physiology, but provides an alternative route for the export of bile acids and glucuronate
  conjugates from cholestatic hepatocytes", with activity lines for taurocholate, glycocholate,
  taurochenodeoxycholate 3-sulfate and taurolithocholate 3-sulfate at 1 ATP each. UniProt Q92887 (ABCC2, version
  229): "Displays selective transporter activity toward sulfated conjugates, transports sulfated bile salts such
  as taurolithocholate sulfate", with one bile-salt activity line, "taurolithocholate 3-sulfate(in) + ATP + H2O =
  taurolithocholate 3-sulfate(out) + ADP + phosphate + H(+)". So for the bile-acid family UniProt supports all
  three transporters, unequally: ABCB11 for unconjugated cholate and for taurine and glycine conjugates; ABCC3 for
  taurine and glycine conjugates (taurocholate, glycocholate) and sulfated ones, as an alternative route in
  cholestasis; ABCC2 for sulfated bile salts only. **Hyocholate and taurohyocholate are named for none of the
  three.** Of the two substrates here, taurohyocholate (MAR12294) is a taurine conjugate, the class UniProt gives
  ABCB11 and ABCC3 and does not give ABCC2; unconjugated hyocholate (MAR12262) is of the class UniProt gives
  ABCB11 alone (cholate). The papers the reactions cite (PMID 25210150, 26579438, 17404808 and 19498215) were not
  read.
- *Graph.* The same step survives; the twins gain ABCC2. Liver and intestine transporters; hyocholic acid is a
  minor human bile acid.
- *Options.* MAR12221 (R27), MAR12230 (R28): (i) accept; (ii) restore the duplicate exchange. MAR12262 (R29),
  MAR12294 (R30): (i) accept the removal and the joined gene rule; (ii) accept the removal but keep the twin at
  `ABCB11 or ABCC3` by a `reaction_gene_rule` row. **Option (ii)'s ground as corrected on 8 December 2026:** no
  source read names hyocholate or taurohyocholate for *any* of the three, so "no source gives ABCC2 this
  substrate" holds equally of ABCB11 and ABCC3 and cannot by itself single out ABCC2. What does distinguish ABCC2
  is the class: UniProt gives it sulfated bile salts only, and neither substrate here is sulfated, while it gives
  ABCB11 and ABCC3 unsulfated taurine conjugates. That is an argument from substrate class in one database, not a
  measurement on these substrates. (iii) Added on the same correction, for MAR12262 only: by that same class
  argument UniProt names an unconjugated bile acid (cholate) for ABCB11 alone, so a stricter rule for unconjugated
  hyocholate would be `ABCB11` only; it is not drafted as a row, because v2.0.1's twin already carried ABCC3 and
  nothing read says ABCC3 does not carry it.

## 16. Round 2: group 3 of the 155, the 50 removals with no twin (the step leaves the model)

These are read first within group 3 because only a removal without a twin can take a step out of the graph.
`compact_group3.txt` holds every removed form; `siblings_no_twin.txt` lists, for each, the v2.1.1 reactions that
still connect the same main participants (in another compartment or with another cofactor), found mechanically by
species name. The UniProt lines are from `pages/uniprot/196ddfe4169397bc.txt` (read 8 December 2026). None of the
50 touches a transmitter or ion node. **Whether each reaches the graph**, id by id, is in `reaches_graph_155.tsv`
(section 19.11): all 50 are reaction nodes of the held base graph on the pin, and none is deleted or altered by
the neuronal build's vesicular-shortcut rule on `main` (MAR01518 and MAR08922, gene-less, are untouched by it,
section 16.7). Each id has its own options; "accept" means the removal stands, "restore"
means `reaction_added` rows in `configs/human_gem_corrections.csv` re-creating the v2.0.1 reaction against
upstream, each such row to read "PROPOSED 2026-12-08, not ruled". Where a line says "upstream alone", no second
source was found in what was read, and the sources tried are named.

### 16.1 Vitamin D catabolism, the cytosolic copies (pull request 1121; 8 removals)

- *Removed.* MAR02129, MAR02131, MAR02133, MAR02135, MAR02142 and MAR02144 (`COQ6 or CYP2E1 or CYP4V2`) and
  MAR02137 and MAR02139 (CYP24A1), all in the cytosol: the C-23 and C-24 oxidation steps from calcidiol and
  calcitetrol onwards.
- *What survives.* The mitochondrial copy of each step: MAR02130, MAR02132, MAR02134, MAR02136, MAR02138, MAR02140
  (and MAR08006). Reaction by reaction, from the two model files (corrected 8 December 2026, section 19.8; round 2
  said of all of them that the gene rule became CYP24A1 and the cofactor NADPH "where it was NADH", which holds of
  MAR02132 alone): MAR02130, MAR02143 and MAR02145 change gene rule from `COQ6 or CYP2E1 or CYP4V2` to CYP24A1 and
  already used NADPH (MAR02130 also goes from reversible to one-way); MAR02132 changes gene rule the same way and
  NADH to NADPH; MAR02134 and MAR02136 change gene rule the same way and gain NADPH, having had no nicotinamide
  cofactor; MAR02138 and MAR02140 already carried CYP24A1 and are unchanged, MAR02140 keeping NADH in v2.1.1;
  MAR08006 has no gene in either release and is unchanged.
- *Upstream* (1121): "vitamin D C-23 pathway to CYP24A1 ... take the vitamin D C-23 and 24-oxo biomass catabolites
  from mitochondria and drop the cytosolic CYP24A1 pathway copies".
- *Second source.* UniProt Q07973 (CYP24A1, version 213): "A cytochrome P450 monooxygenase with a key role in
  vitamin D catabolism and calcium homeostasis. Via C24- and C23-oxidation pathways, catalyzes the inactivation of
  both the vitamin D precursor calcidiol ... and the active hormone"; location "Mitochondrion"; its activities are
  written with adrenodoxin. UniProt Q9Y2Z9 (COQ6, version 207) is a ubiquinone-biosynthesis monooxygenase and
  Q6ZWL3 (CYP4V2, version 187) a fatty-acid omega-hydroxylase "in the eye"; neither lists a vitamin D substrate.
  So the enzyme is mitochondrial and the three genes of the removed copies have no support.
- *Graph.* Eight cytosolic reactions and their catalysis edges from COQ6, CYP2E1, CYP4V2 and CYP24A1 go; the
  mitochondrial pathway stays with CYP24A1. Kidney, mostly.
- *Options, each of MAR02129 (R31), MAR02131 (R32), MAR02133 (R33), MAR02135 (R34), MAR02137 (R35), MAR02139
  (R36), MAR02142 (R37), MAR02144 (R38):* (i) accept; (ii) restore the cytosolic copy (contradicted by UniProt's
  location, and for six of them by the genes).

### 16.2 CYP2E1's intermembrane-space copies (pull request 1094; 6 removals)

- *Removed.* MAR20022 (mead acid), MAR20024 (EPA), MAR20026 (DHA), MAR20028 (lauric acid), MAR20030 (myristic acid)
  and MAR20032 (4-nitrophenol), each a CYP2E1 hydroxylation written in the mitochondrial intermembrane space, the
  fatty-acid ones with FMNH2 as the reductant.
- *What survives.* The ER copies MAR20021, MAR20023, MAR20025, MAR20027 and MAR20029, rewritten with NADPH, and the
  cytosolic MAR08034 for 4-nitrophenol (the ER copy MAR20031 is removed too, section 17).
- *Upstream* (1094): "use NADPH in CYP2E1 fatty-acid hydroxylations, deprecate their intermembrane-space copies".
- *Second source.* UniProt P05181 (CYP2E1, version 236): "Endoplasmic reticulum membrane ... Microsome membrane";
  activities with "reduced [NADPH--hemoprotein reductase]", listing the 19-hydroxylation of
  (5Z,8Z,11Z)-eicosatrienoate and of eicosapentaenoate. An ER enzyme fed by NADPH, not an intermembrane-space
  enzyme fed by FMNH2.
- *Graph.* Six reactions in a compartment the enzyme is not in go; the ER step stays.
- *Options, each of MAR20022 (R39), MAR20024 (R40), MAR20026 (R41), MAR20028 (R42), MAR20030 (R43), MAR20032
  (R44):* (i) accept; (ii) restore (contradicted by UniProt).

### 16.3 Sterol side routes without an enzyme basis (pull request 1106; 12 removals)

- *MAR01781* `cholesterol[r] -> 20-hydroxycholesterol[r]`, CH25H, and *MAR01785* `cholesterol[r] ->
  26-hydroxycholesterol[r]`, CH25H. Upstream: "CH25H only 25-hydroxylates cholesterol: the ER 26- and
  20-hydroxylations MAR01785/MAR01781 (and MAR01783, which followed from 20-hydroxycholesterol) are deprecated."
  UniProt O95992 (CH25H, version 170): "Catalyzes the formation of 25-hydroxycholesterol from cholesterol"; its
  two activity lines give 25-hydroxycholesterol only. 26-hydroxycholesterol is still made in mitochondria by
  CYP27A1 (MAR01762); 20-hydroxycholesterol by CYP11A1 (MAR01932). *Options MAR01781 (R45), MAR01785 (R46):* (i)
  accept; (ii) restore (contradicted by UniProt).
- *MAR01783* `20-hydroxycholesterol[r] + NAD+ -> 7alpha-hydroxycholest-4-en-3-one[r]`, `HSD3B1 or HSD3B2`;
  *MAR02881* the same in mitochondria; *MAR01787* and *MAR03259* `26-hydroxycholesterol + NAD+ ->
  7alpha-hydroxycholest-4-en-3-one` in the ER and in mitochondria, no gene; *MAR02184* `25-hydroxycholesterol[r] +
  NADP+ <=> 7alpha-hydroxycholest-4-en-3-one[r]`, HSD3B7. Upstream: "MAR01787, MAR03259, MAR02184 and MAR02881
  turned sterols without a 7alpha-hydroxyl into 7alpha-hydroxycholest-4-en-3-one; HSD3B7 acts only on
  7alpha-hydroxylated sterols (PMID:11067870); deprecated." UniProt Q9H2F3 (HSD3B7, version 189): "HSD VII is
  active against four 7-alpha-hydroxylated sterols"; its activities start from 7alpha-hydroxycholesterol,
  7alpha,25-dihydroxycholesterol and the 7alpha,26-triol. The product named has a 7alpha-hydroxyl the substrate
  lacks, so each removed equation is not a dehydrogenation at all; that is arithmetic on the names and needs no
  further source. *Options MAR01783 (R47), MAR02881 (R48), MAR01787 (R49), MAR03259 (R50), MAR02184 (R51):* (i)
  accept; (ii) restore (chemically inconsistent).
- *MAR01578* `cholesterol[m] + NADPH + O2 <=> 20-hydroxycholesterol[m]`, no gene, and *MAR02895*
  `5beta-cholestane-3alpha,7alpha-diol[m] + 2 NADP+ <=> 7alpha-hydroxycholest-4-en-3-one[m] + 2 NADPH`, no gene.
  Upstream: "Deprecations left dead ends ... MAR01578/MAR02895 (20-hydroxycholesterol and
  7alpha-hydroxycholest-4-en-3-one in mitochondria, each in one reaction only) are deprecated with their
  metabolites." **Upstream alone**: these go because the removals above left them unconnected, not because a source
  says the step does not occur; CYP11A1's mitochondrial 20-hydroxylation is real biochemistry that the model keeps
  only in the cytosol (MAR01932). No gene was attached to either. Second source tried: UniProt (the entries read
  hold no enzyme for these exact forms). *Options MAR01578 (R52), MAR02895 (R53):* (i) accept; (ii) restore (a
  gene-less reaction to a dead end).
- *MAR00117* and *MAR00118* `3-keto-4-methylzymosterol[r] + NAD(P)+ + O2 -> CO2 + Zymosterol Intermediate 2[r]`,
  NSDHL (and MSMO1), and *MAR02302* `4alpha-methylzymosterol[r] + 2 H2O -> CO2 + 6 H+ + zymosterol[r]`, no gene.
  Upstream: "The Recon3D ER copy of the second C4 demethylation lumped it ... and had a gene-less hydrolytic
  demethylation (MAR02302), which bypassed HSD17B7 and MSMO1; these are deprecated", then "The MSMO1 and NSDHL
  steps in the ER ... are dropped: the cytosolic and ER copies of the pathway are to be reconciled into one, and
  cholesterol is made by the complete cytosolic copy." UniProt Q15800 (MSMO1, version 206): "Catalyzes the
  three-step monooxygenation required for the demethylation of 4,4-dimethyl and 4alpha-methylsterols" with
  cytochrome b5 and 3 O2, giving the 4alpha-carboxy sterol; Q15738 (NSDHL, version 208): "oxidative decarboxylation
  of the C4 methyl groups of 4-alpha-carboxysterols"; P56937 (HSD17B7, version 219): "3-dehydro-4alpha-methylzymosterol
  + NADPH + H(+) = 4alpha-methylzymosterol". So the real route is three enzymes in the ER, and the removed
  reactions lumped or bypassed them. **Note for the owner:** all three enzymes sit on the ER membrane by UniProt,
  while upstream keeps the complete pathway in the model's cytosol and has, by its own words, left the ER copy
  incomplete. That is a compartment simplification upstream chose, not a finding about physiology. *Options
  MAR00117 (R54), MAR00118 (R55), MAR02302 (R56):* (i) accept; (ii) restore; (iii) none proposed here (rebuilding
  the ER copy step by step would be new curation beyond a removal's adjudication).

### 16.4 CYP27A1 written as an NAD+ dehydrogenase (pull requests 1090 and 1106; 2 removals)

*MAR01806* and *MAR03209*: `3alpha,7alpha,12alpha-trihydroxy-5beta-cholestan-27-al[m] + H+ + NADH <=> the
27-tetraol[m] + NAD+` and its Recon3D mirror, CYP27A1, reversible. Upstream (1106): "CYP27A1 steps are
mitochondrial monooxygenations" and "CYP27A1 is mitochondrial (UniProt Q02318): duplicate and cytosolic copies of
its steps are merged into the mitochondrial reactions". UniProt Q02318 (CYP27A1, version 226): "Hydroxylates (with
R stereochemistry) the terminal methyl group of cholesterol side-chain in a three step reaction", activities with
"reduced [adrenodoxin] + O2"; "Mitochondrion inner membrane". A P450 oxidises the alcohol to the aldehyde with O2
and adrenodoxin, not reversibly with NAD+. `siblings_no_twin.txt` finds no surviving reaction with exactly these two
participants, so **whether v2.1.1 still connects the 27-tetraol to the 27-al was not confirmed** by the mechanical
check (the monooxygenation may be lumped into a longer step). **Answered in section 17.1:** the step survives as
MAR01610 (mitochondria, CYP27A1, NADPH and O2) and MAR01608 (cytosol), the aldehyde's "26-al" and "27-al" names
having been merged. *Options MAR01806 (R57), MAR03209 (R58):* (i) accept; (ii) restore (a reversible NADH form
UniProt contradicts). Round 2 also listed an option (iii), to add the step if it were missing from v2.1.1; it is
withdrawn (8 December 2026), because section 17.1 found the step present.

### 16.5 beta-GalNAc-globoside (pull request 1106; 5 removals)

*MAR08194* `globoside[g] + N-acetylgalactosamine[g] -> beta-GalNAc-globoside[g] + H2O`, B3GNT3; *MAR08195* and
*MAR08196*, its transports to the Golgi and the lysosome; *MAR08197*, its "conversion" back to globoside in the
lysosome with UDP; *MAR08193*, N-acetylgalactosamine from cytosol to Golgi. Upstream: "No human enzyme makes
beta-GalNAc-globoside (para-Forssman): B3GALNT1 only makes globoside and B3GALNT2 does not act on glycolipids
(PMID:14724282); its synthesis, reversed lysosomal breakdown and transports are deprecated", and "the Golgi GalNAc
transport MAR08193 ... deprecated" as a dead end left behind. UniProt O75752 (B3GALNT1, version 200): "Transfers
N-acetylgalactosamine onto globotriaosylceramide" (Gb3 to Gb4 only). UniProt Q9Y2A9 (B3GNT3, version 195), the gene
on MAR08194: "Beta-1,3-N-acetylglucosaminyltransferase involved in the synthesis of poly-N-acetyllactosamine", a
GlcNAc transferase with no globoside activity listed. PMID 14724282 was not read. So the gene on the removed
synthesis is contradicted by UniProt; that no human enzyme makes the compound rests on upstream and the unread
paper. *Options MAR08194 (R59), MAR08195 (R60), MAR08196 (R61), MAR08197 (R62), MAR08193 (R63):* (i) accept; (ii)
restore.

### 16.6 Lactate, proline, thiosulfate, DHAP, acetone (pull requests 1106, 1093, 1081, 1105, 1028; 6 removals)

- *MAR08512* `D-lactate[c] + NAD+ <=> pyruvate[c] + NADH`, LDHD. Upstream (1106): "No cytosolic ... NAD+ D-lactate
  dehydrogenase exists in human". UniProt Q86WU2 (LDHD, version 171): "The mitochondrial D-lactate dehydrogenase";
  "(R)-lactate + FAD + H(+) = FADH2 + pyruvate"; location "Mitochondrion". The surviving MAR03859 is moved into
  mitochondria (pull request 1093). Two sources agree. *Options (R64):* (i) accept; (ii) restore (contradicted).
- *MAR08514* `2 ferricytochrome C[m] + L-lactate[c] -> 2 ferrocytochrome C[m] + pyruvate[c]`, CYB5D1. Upstream
  (1093): "deprecate MAR08514", no reason given in the merge message. UniProt Q6P9G0 (CYB5D1, version 148): "Radial
  spoke stalk protein that binds heme under oxidizing conditions"; cilium axoneme; no catalytic activity. An
  L-lactate:cytochrome c oxidoreductase is a yeast enzyme (flavocytochrome b2), which is this pass's recollection
  and not a source read. L-lactate keeps its NAD+ dehydrogenases (MAR04388 and others). So the gene is contradicted
  by UniProt; the absence of the activity in human rests on upstream. *Options (R65):* (i) accept; (ii) restore.
- *MAR08610* `FAD[c] + proline[c] -> 1-pyrroline-5-carboxylate[c] + FADH2[c]`, PRODH2. Upstream (1081): "PRODH2 is a
  hydroxyproline dehydrogenase ... with a turnover on proline too low to carry physiological flux ... MAR08610's
  only gene was PRODH2 ... deprecated accordingly", and PRODH2 is given its own ubiquinone-linked hydroxyproline
  reaction (PMID 25697095, not read). UniProt Q9UF12 (PRODH2, version 153): "converts trans-4-L-hydroxyproline to
  delta-1-pyrroline-3-hydroxy-5-carboxylate (Hyp) using ubiquinone-10 as the terminal electron acceptor. Can also
  use proline as a substrate but with a very much lower efficiency"; UniProt O43272 (PRODH, version 210): "L-proline
  + a quinone = (S)-1-pyrroline-5-carboxylate + a quinol", "Mitochondrion matrix". Proline oxidation stays in
  mitochondria with PRODH (MAR03838). Two sources agree that a cytosolic, FAD-pool PRODH2 proline step is wrong.
  Proline is not on the transmitter list. *Options (R66):* (i) accept; (ii) restore.
- *MAR04840* `H2O[c] + H2S2O3[c] -> 2 H+ + H2S[c] + sulfate[c]`, no gene. Upstream (1105): "thiosulfate hydrolysis
  ... has no chemical or enzymatic basis and is deprecated; H2S2O3 is merged into thiosulfate; mitochondrial TST
  transfers sulfur from GSSH to sulfite (MAR20203, RHEA:55976, PMID:25225291)". UniProt Q16762 (TST, version 202):
  a mitochondrial sulfurtransferase ("thiosulfate + hydrogen cyanide = thiocyanate + sulfite"), which is what
  handles thiosulfate; nothing read describes a hydrolysis to sulfide and sulfate. **Upstream, with UniProt only
  indirectly.** *Options (R67):* (i) accept; (ii) restore (a gene-less source of H2S).
- *MAR08111* `DHAP[m] -> DHAP[c]`, no gene. Upstream (1028): removing the FAD-linked GPD2 reaction "left MAM01690m
  (mitochondrial DHAP) without a producer ... The metabolite and its only remaining reaction, the export transport
  MAR08111, are a MACAW dead-end and are removed". The mitochondrial glycerol-3-phosphate dehydrogenase faces the
  intermembrane space and releases DHAP outside the matrix; this is textbook knowledge and no source was read for
  it here, so **upstream alone**. *Options (R68):* (i) accept; (ii) restore (a transport of a metabolite nothing
  makes).
- *MAR08365* `acetone[c] + H+[i] -> acetone[m] + H+[m]`, SLC16A1. Upstream (1105): "acetone diffuses mitochondria
  <=> cytosol <=> extracellular (MAR02222, MAR08364) and is not an MCT1 substrate (MAR08365 deprecated)". UniProt
  P53985 (SLC16A1, version 229): "Bidirectional proton-coupled monocarboxylate transporter ... lactate, pyruvate,
  acetate and the ketone bodies"; acetone, a neutral ketone and not a monocarboxylate, is not among the activity
  lines read, and the transporter is on the cell membrane, not the inner mitochondrial membrane. The diffusion
  MAR02222 carries the step. *Options (R69):* (i) accept; (ii) restore (contradicted on substrate and location).

### 16.7 Secretion and transport shortcuts (pull requests 1041, 1105, 1106; 8 removals)

- *MAR01518* `L-metanephrine[c] + ATP -> L-metanephrine[e] + ADP` (Recon3D) and *MAR08922*, the HMR form with 2 ATP
  per 3: vesicular-style secretion of metanephrine, **no gene** in either. Pull request 1041 kept MAR01518 and
  removed MAR08922; 1105 or 1106 then removed MAR01518 too (the merge messages give no line for it). Metanephrine
  is the O-methylated product of adrenaline by COMT (MAR06746, unchanged), made outside the vesicle; no source read
  describes its vesicular secretion, and the plain transport MAR10480 `L-metanephrine[e] <=> L-metanephrine[c]`
  stays. Because these two have no gene, the neuronal build's shortcut deletion (section 2.3) never applied to
  them: on the pin both are in the neuronal graph as uncatalysed ATP-driven exports of an adrenaline metabolite.
  **Upstream alone**, with no stated reason for MAR01518. Second source tried: UniProt's VMAT entries (section 3.1),
  which do not name metanephrine. *Options MAR01518 (R70), MAR08922 (R71):* (i) accept; (ii) restore.
- *MAR01857* and *MAR01861* (HMR: taurocholate and taurochenodeoxycholate "from the peroxisome" to the
  extracellular space with 2 ATP, no gene) and *MAR02290* and *MAR02298* (their Recon3D forms with 1 ATP). Pull
  request 1041 kept the HMR pair and removed the Recon3D pair; 1105 removed the HMR pair too: "MAR01857/MAR01861
  exported bile salts straight from the peroxisome with 2 ATP and no gene; ABCB11 uses 1 ATP (RHEA:50052/50064), as
  in MAR01870/MAR01872." UniProt O95342 (ABCB11, version 216): "taurocholate(in) + ATP + H2O = taurocholate(out) +
  ADP + phosphate + H(+)" at the canalicular membrane, 1 ATP. A peroxisome does not border the extracellular
  space. The steps survive as peroxisome-to-cytosol transport (MAR01732, MAR01734) and ABCB11 export (MAR01870,
  MAR01872). *Options MAR01857 (R72), MAR01861 (R73), MAR02290 (R74), MAR02298 (R75):* (i) accept; (ii) restore.
- *MAR01597* `[protein]-L-lysine[e] <=> [protein]-L-lysine[n]`, no gene ("Peptide (Lysine) Nuclear Transport via
  Diffusion"), from the extracellular space straight into the nucleus. Upstream (1106) deprecates it; histone
  import is now MAR08024 by importin-4 (1105). The extracellular space and the nucleus share no membrane. **Upstream
  alone** beyond that geometry. *Options (R76):* (i) accept; (ii) restore.
- *MAR10395* `prostaglandin I2[c] <=> 15-Keto-Prostaglandin F2A[c]`, no gene, filed under transport. Upstream (1106)
  deprecates it; (1105) "Prostacyclin ... hydrolysis [is] one-way (PMID:29320)". Prostacyclin hydrolyses to
  6-keto-PGF1alpha; an interconversion with 15-keto-PGF2alpha is not a known reaction as far as this pass knows,
  and no source was read for it. **Upstream alone.** *Options (R77):* (i) accept; (ii) restore.

### 16.8 Dopaminochrome with glutathione in the peroxisome, and the two retinoate oxidations (pull requests 1105 and 1044; 3 removals)

- *MAR03161* `dopaminochrome[x] + GSH[x] <=> 5-S-glutathionyl-aminochrome reduced[x]`, GSTK1. Upstream (1105):
  aminochrome's id was corrected "and the two resulting duplicates are merged into the NQO1 and GSTM2 reactions";
  this peroxisomal copy is dropped without a twin. UniProt Q9Y2Q3 (GSTK1, version 210): "Significant glutathione
  conjugating activity is found only with the model substrate, 1-chloro-2,4-dinitrobenzene"; peroxisome. UniProt
  P28161 (GSTM2, version 230) is the cytosolic transferase the surviving reaction uses. Dopaminochrome is a
  dopamine oxidation product, not dopamine, so this is outside the transmitter list; it is the nearest of the 50
  to a transmitter. *Options (R78):* (i) accept; (ii) restore (GSTK1's activity on this substrate has no support in
  UniProt).
- *MAR08703* `O2 + 2 retinoate[c] -> 2 4-oxo-13-cis-retinoate[c]` and *MAR08706* `2 13-cis-retinoate + O2 -> 2
  13-cis-oxo-retinoate`, no gene. Upstream (1044): "MAR08703 and MAR08706 (Recon ORETNF/ORETNF2, 2 retinoate + O2
  -> 2 products without a reductant) duplicate these CYP reactions and are removed." A P450 oxidation needs a
  reductant, so the removed forms cannot be the mechanism; the CYP26 reactions (MAR06681, MAR06682) carry the
  steps. UniProt's CYP26 entries were not read this round, so this rests on **upstream and the chemistry**.
  *Options MAR08703 (R79), MAR08706 (R80):* (i) accept; (ii) restore.

**Count for section 16:** 50 removals, options R31 to R80. For 33 a second source (UniProt) agrees with the
removal; for MAR01806 and MAR03209 the look round 2 owed was made in section 17.1 (the step survives as MAR01610
and MAR01608, and UniProt agrees the removed NAD+ form is not CYP27A1's mechanism), so 35 have a second source;
15 rest on upstream's argument with the second source tried
and named (MAR01578, MAR02895, MAR04840, MAR08111, MAR01518, MAR08922, MAR01597, MAR10395, MAR08703, MAR08706, and
the five globoside reactions in part).

## 17. Round 2: group 3 of the 155, the 75 removals that have a twin

Each block of `compact_group3.txt` spells out how the twin (v2.1.1's `rxnRetired` holder) differs from the removed
reaction. Three kinds recur and are said for each id: **same step** (the twin has the same participants once a
merged metabolite's two names are read as one compound, the same or a wider gene rule, and a direction at least as
wide); **same step, genes lost** (the twin carries the step but one or more of the removed reaction's genes are no
longer on it); **different form** (the twin states the step with another cofactor, compartment, stoichiometry or
direction). "Accept" and "restore" mean what they mean in section 16; a third option is given where the sources
support one. UniProt lines are from `pages/uniprot/196ddfe4169397bc.txt` and `7a574b6d174e79d4.txt` (read 8
December 2026). None of the 75 touches a transmitter or ion node. A removal whose twin is the identical equation
under a merged metabolite id needs no source to see that two copies are one; where that is the whole content it is
said, and no second source was sought. **Whether each reaches the graph**, id by id for removal and twin, is in
`reaches_graph_155.tsv` (section 19.11): all 75 are reaction nodes of the held base graph on the pin; the neuronal
build's vesicular-shortcut rule on `main` deletes MAR00087 and its twin MAR07736 and touches no other removal or
twin of this section.

### 17.1 Pull request 1090, bile acid synthesis by CYP27A1 and CYP7B1 (10 removals, with 1106's five beside them)

Upstream (1090, 1105, 1106): metabolites that existed under two ids were merged (the "26-" and "27-" names of the
cholestane tetrol and aldehyde are one compound each), "CYP27A1 steps are mitochondrial monooxygenations", "CYP27A1
is mitochondrial (UniProt Q02318): duplicate and cytosolic copies of its steps are merged into the mitochondrial
reactions", and "#1090 GPR unions: MAR01762 and MAR01605 are CYP27A1 only, MAR01765 is CYP7B1 (CH25H only
25-hydroxylates, CYP2E1 and CYP27A1 do not 7alpha-hydroxylate)". Second sources: UniProt Q02318 (CYP27A1, version
226), "Hydroxylates ... the terminal methyl group of cholesterol side-chain in a three step reaction", activities
with "reduced [adrenodoxin] + O2", mitochondrion inner membrane; UniProt O75881 (CYP7B1, version 208),
"(25R)-cholest-5-ene-3beta,26-diol + reduced [NADPH--hemoprotein reductase] + O2 = (25R)-cholest-5-en-3beta,7alpha,26-triol";
UniProt O95992 (CH25H), 25-hydroxylation only; UniProt P05181 (CYP2E1) lists no sterol 7alpha-hydroxylation.

| removed | its form | twin | kind | what is lost or changed |
|---|---|---|---|---|
| MAR01784 | cholesterol[m] to 26-hydroxycholesterol, **CH25H** | MAR01762 (CYP27A1) | same step, genes lost | CH25H, which UniProt does not give this activity |
| MAR01786 | the same in the cytosol, CYP27A1 | MAR01762 [m] | different form (compartment) | the cytosolic copy; UniProt places CYP27A1 in mitochondria |
| MAR01797 | 26-hydroxycholesterol[c] to the 3beta,7alpha,27-triol, **CYP2E1 or CYP27A1** | MAR01765 (CYP7B1) | same step, genes lost | CYP2E1 and CYP27A1, neither a 7alpha-hydroxylase by UniProt |
| MAR01802 | triol[m] to tetrol, CYP2E1 or CYP27A1, reversible | MAR01605 (CYP27A1, one-way) | same step, genes lost | CYP2E1; reversibility |
| MAR01604 | the same in the cytosol, CYP27A1 | MAR01605 [m] | different form (compartment) | the cytosolic copy |
| MAR01803 | tetrol[c] to aldehyde written from the aldehyde side with NADH, CYP27A1, reversible | MAR01608 (tetrol + NAD+ to aldehyde, one-way, **ADH1B**; it carried CYP27A1 in v2.0.1) | same step, genes lost | CYP27A1 on the cytosolic NAD+ form, replaced by ADH1B; no source was read for ADH1B on this sterol, so the new gene rests on upstream; reversibility |
| MAR01609 | tetrol[m] to aldehyde with NAD+, CYP27A1 | MAR01610 (NADPH + O2, 2 H2O, CYP27A1) | different form | dehydrogenase form replaced by a monooxygenation |
| MAR01613 | aldehyde[m] to the cholestanate with NADH + O2, CYP27A1 | MAR01614 (NADPH) | different form | NADH for NADPH |
| MAR03214 | aldehyde[m] to cholestanate with NADP+ and water, CYP27A1, reversible | MAR01614 | different form | hydration-dehydrogenation form; reversibility |
| MAR03210 | the same in the cytosol, no gene, reversible | MAR01611 (NAD+, one-way; **no gene in v2.1.1, CYP27A1 in v2.0.1**, so the twin itself lost its gene between the releases; added 8 December 2026) | different form | NADP+ for NAD+; reversibility |
| MAR03815 | cholestanate[c] from the aldehyde, **ALDH3A1 or ALDH9A1**, reversible | MAR01611 (no gene in v2.1.1; it carried CYP27A1 in v2.0.1) | same step, genes lost | both genes: "Genes without evidence removed from #1090 unions: ... ALDH3A1/ALDH9A1 (MAR01611)" (1105) |
| MAR03766 | tetrol[c] to the 27,27-pentaol, no gene | MAR01804 (CYP2E1 or CYP27A1) | same step | nothing; the twin has genes |
| MAR03768 | the same in mitochondria, CYP27A1 | MAR01805 (CYP2E1 or CYP27A1) | same step | nothing |
| MAR10455 | 26-hydroxycholesterol m to c, no gene | MAR01764 | same step | nothing |
| MAR03420 | C14 sterol reduction, TM7SF2, reversible | MAR01540 (LBR or TM7SF2, one-way) | same step | reversibility; UniProt O76062 and Q14739 give both genes the C14 reductase activity |

This also settles what section 16.4 owed: the tetrol-to-aldehyde step of MAR01806 and MAR03209 survives in v2.1.1
as MAR01610 (mitochondria) and MAR01608 (cytosol), so those two removals lose a form and not a step. For the
NAD(P)H-against-adrenodoxin question, UniProt writes all of CYP27A1's steps with adrenodoxin, which the model
approximates by NADPH in every surviving form; that approximation is upstream's and applies to twin and removed
reaction alike. Residual copies in the cytosol (MAR01608, MAR01611, MAR01765, MAR01804) show upstream did not move
everything to the compartments UniProt gives; that is not a change between the releases.

*Options, each of MAR01784 (R81), MAR01786 (R82), MAR01797 (R83), MAR01802 (R84), MAR01604 (R85), MAR01803 (R86),
MAR01609 (R87), MAR01613 (R88), MAR03214 (R89), MAR03210 (R90), MAR03815 (R91), MAR03766 (R92), MAR03768 (R93),
MAR10455 (R94), MAR03420 (R95):* (i) accept; (ii) restore the v2.0.1 reaction beside its twin. For MAR03815 a
further option (iii): accept the removal but put `ALDH3A1 or ALDH9A1` back on MAR01611 by a `reaction_gene_rule` row
(MAR01611 has no gene in v2.1.1, having lost CYP27A1, so without (iii) the cytosolic step is uncatalysed); UniProt
P30838 (ALDH3A1) gives a generic "an aldehyde + NAD(+) + H2O = a carboxylate" activity in the cytosol and names no
bile-acid aldehyde, so (iii) rests on the generic activity only.

### 17.2 Pull request 1090, the other merged duplicates (14 removals)

| removed | its form | twin | kind | what is lost or changed |
|---|---|---|---|---|
| MAR01338 | `15-deoxy-delta-12,14-PGD2 + H2O <=> prostaglandin D2`, no gene | MAR01334, `PGD2 -> 15-deoxy-PGD2 + H2O`, one-way, spontaneous | different form (direction) | the hydration direction; upstream (1106): "15-deoxy-PGD2 forms by dehydration of PGD2 (one-way, spontaneous)", citing PMID 6578214 and 11786541 (not read) |
| MAR07052 | 7,12-dimethylbenz[a]anthracene to its 3,4-oxide, CYP1B1 | MAR04039 (CYP1B1) | same step | nothing (the oxide had two names) |
| MAR07055 | hydrolysis of that oxide, EPHX1 | MAR04043 (EPHX1 or EPHX2) | same step | nothing; the rule widens |
| MAR07056 | the diol to its diol-epoxide, CYP3A43 or CYP3A5 or others | MAR04049 (CYP1B1 or CYP1A1) | same step, genes lost | the CYP3A genes; upstream (1105): "MAR04049 keeps CYP1A1 and CYP1B1" |
| MAR08700 | retinoate to 4-hydroxyretinoate, **CYP2J2** or CYP2C9 or CYP2C8 | MAR06700 (CYP26A1 or CYP2C9 or CYP2C8 or CYP26C1) | same step, genes lost | CYP2J2: "Genes without evidence removed from #1090 unions: CYP2J2 (MAR06700)"; UniProt P51589 lists no retinoate activity, and O43174 (CYP26A1) lists "all-trans-retinoate ... = all-trans-(4S)-hydroxyretinoate" |
| MAR09934 | `PGF2alpha + NAD+ <=> 15-keto-PGF2alpha`, HPGD | MAR01328 (HPGD) | same step | nothing (written from the other side); UniProt P15428: NAD-dependent 15-hydroxyprostaglandin dehydrogenase |
| MAR09945 | cholesteryl eicosapentaenoate hydrolysis, LIPA or CEL | MAR03577 (LIPA or CEL) | same step | nothing |
| MAR09948 | (11Z,14Z)-eicosadienoyl-CoA hydrolysis, no gene | MAR00430 (ACOT1 or BAAT or ACOT6) | same step | nothing |
| MAR10166 | ATP-driven export of the eicosadienoic acid, no gene | MAR00431 (ABCA1) | same step | nothing |
| MAR10167 | its diffusion, reversible, no gene | MAR00428 (the fatty-acid transporters, one-way) | different form | the uncatalysed reversible diffusion |
| MAR11527 | 3-hydroxyisovalerate c to e, one-way | MAR10161, reversible | same step | nothing; the twin is wider |
| MAR11528, MAR13041 | exchange reactions | MAR10224, MAR10228 | same step | nothing (model boundaries) |
| MAR00751 (also 1105) | beta-oxidation step of 4,8-dimethylnonanoyl-CoA with NAD+ only, ACADM | MAR06346 (adds FAD to FADH2, ACADM) | different form | upstream: "MAR00751 is merged into MAR06346 with its gene"; UniProt P11310 (ACADM) transfers to the electron-transfer flavoprotein, which the twin's FAD stands for |

*Options, each of MAR01338 (R96), MAR07052 (R97), MAR07055 (R98), MAR07056 (R99), MAR08700 (R100), MAR09934
(R101), MAR09945 (R102), MAR09948 (R103), MAR10166 (R104), MAR10167 (R105), MAR11527 (R106), MAR11528 (R107),
MAR13041 (R108), MAR00751 (R109):* (i) accept; (ii) restore beside the twin. For MAR07056 the CYP3A genes'
activity on this substrate was not checked against a second source (the xenobiotic is not made in the body); it
rests on upstream.

### 17.3 Pull request 1105: beta-alanine secretion, thiosulfate, aminochrome (4 removals)

- *MAR00087* `beta-alanine[c] + ATP -> beta-alanine[e]`, SLC32A1 (Recon3D); twin MAR07736, 3 beta-alanine per ATP,
  SLC32A1, unchanged. The same case as section 3.1's GABA and glycine reactions: both lumped forms are deleted
  outright by the neuronal build (all catalysts are vesicular transporters), section 14.2 applies to the ratio, and
  beta-alanine is not on the transmitter list (it is a glycine-receptor and GABA-receptor agonist; whether it
  belongs on the list is part of question L1's kind and is the owner's). *Options (R110):* (i) accept; (ii) restore.
- *MAR03928* `mercaptopyruvate + sulfite + H+ -> H2S2O3 + pyruvate`, MPST or TST; twin MAR06515, the same with
  "thiosulfate" as the product, same genes, unchanged. Upstream: "H2S2O3 is merged into thiosulfate". UniProt
  P25325 (MPST, version 214): "required for thiosulfate biosynthesis". Same step. *Options (R111):* (i) accept; (ii)
  restore.
- *MAR06815* `5-S-glutathionyl-aminochrome reduced[c] <=> dopaminochrome[c] + GSH[c]`, twenty glutathione
  transferases; twin MAR12023, `GSH + 2,3-Dihydro-1H-Indole-5,6-Dione <=> 5-S-glutathionyl-aminochrome reduced` in v2.1.1 (the
  first species is MAM02160, the model's aminochrome), **GSTM2 only**,
  **reversible in both releases** (lower bound -1000, upper bound 1000 in each `Human-GEM.yml`; corrected 8 December
  2026, section 19.2: round 2 wrote "one-way"). Between the releases the twin's product species changed (MAM03270,
  "4-S-Glutathionyl-5,6-Dihydroxyindoline", to MAM01136, "5-S-glutathionyl-aminochrome reduced", the removed
  reaction's own species); its gene and bounds did not change.
  Upstream: "MAM01739 is 5,6-dihydroxyindole ...; the reactions that used it as aminochrome now use aminochrome
  (MAM02160); the two resulting duplicates are merged into the NQO1 and GSTM2 reactions". UniProt P28161 (GSTM2,
  version 230) is a cytosolic transferase of "exogenous and endogenous hydrophobic electrophiles"; its lines read
  do not name aminochrome. Same step, 19 genes lost; no direction is lost, since removed reaction and twin are
  both reversible. This is dopamine's oxidation
  chemistry (neuromelanin route), one step from a transmitter. The paper that assigns aminochrome conjugation to
  GSTM2 was not read; the narrowing rests on **upstream**. *Options (R112):* (i) accept; (ii) restore the
  twenty-gene form beside the twin (it differs from the twin in its genes only, both being reversible); (iii) accept the removal and widen MAR12023's gene rule to the cytosolic mu-class
  transferases, only if a source the owner accepts gives them the activity (none read).
- *MAR06817* `dopaminochrome + NADPH + H+ <=> leukoaminochrome + NADP+`, CRYZ; twin MAR12020, the same from
  aminochrome, **NQO1**, one-way, unchanged. UniProt P15559 (NQO1, version 244): "two-electron reduction of quinones
  to hydroquinones"; UniProt Q08257 (CRYZ, version 216): "2 a quinone + NADPH + H(+) = 2 a 1,4-benzosemiquinone +
  NADP(+)", a one-electron reductase, so it would not give the two-electron product leukoaminochrome. Same step,
  CRYZ lost, with UniProt agreeing. *Options (R113):* (i) accept; (ii) restore.

### 17.4 Pull request 1107, glycolipid duplicates (12 removals)

Upstream's 1107 message was read in round 1 (`pages/upstream_pr_1107_merge_message.txt`); it merges Recon3D's
"Galactosyl Glucosyl Ceramide" into HMR's "LacCer pool" and Recon3D's Leb and Ley glycolipid reactions into HMR's.

| removed | twin | kind | note |
|---|---|---|---|
| MAR00595 (exchange of Leb glycolipid) | MAR09320 | same step | model boundary |
| MAR01076, MAR01078 (Leb glycolipid transports) | MAR08273, MAR08272 | same step | no gene in either |
| MAR01118 (Leb synthesis, FUT3) | MAR08271 (FUT3 or FUT5; was FUT5 or FUT6 or FUT3) | same step | the *twin* loses FUT6; UniProt P21217 (FUT3) and Q11128 (FUT5) list the alpha-(1->4) fucosylation of type 1 chains, P51993 (FUT6) lists alpha-(1->3) on type 2 chains only |
| MAR01141 (Ley synthesis, FUT9) | MAR08287 (FUT9) | same step | nothing lost |
| MAR01348, MAR01349 (lactosylceramide transports) | MAR08145, MAR08202 | same step | no gene in either |
| MAR01351 (GA2 synthesis, B4GALNT1) | MAR08165 (B4GALNT1) | same step | nothing lost; UniProt Q00973 gives GA2 synthesis |
| MAR12053 (Gb3 to lactosylceramide, `GLA and PSAP`) | MAR00804 (`GLA and PSAP`; was HEXB or HEXD or HEXA) | same step | the twin's gene rule is corrected to the removed reaction's; UniProt P06280 (GLA): "a globoside Gb3Cer ... + H2O = [lactosylceramide] + D-galactose" |
| MAR12065 (GM3 to lactosylceramide, `CTSA and GALNS and GLB1 and NEU1`) | MAR00826 (NEU2 or NEU3 or NEU4 or NEU1), unchanged | same step, genes lost | the lysosomal multienzyme complex partners CTSA, GALNS and GLB1; UniProt Q99519 (NEU1, version 235): "To be active, it is strictly dependent on its presence in the multienzyme complex" (the line is whole in the saved row; round 2 read it cut short by its digest; the row names no partner of the complex) |
| MAR12132 (exchange) | MAR10027 | same step | model boundary |
| MAR00766 (`galactose[e] + glucosylceramide[e] -> H2O + LacCer[e]`, LCT or GLB1L or GLB1) | MAR12035, the hydrolysis `LacCer + H2O -> galactose + glucosylceramide`, GLB1 | different form (direction), genes lost | the removed reaction ran a beta-galactosidase backwards as a synthesis; UniProt P09848 (LCT), P16278 (GLB1) and Q6UWU2 (GLB1L) are all hydrolases. LCT and GLB1L are lost from the step; UniProt gives LCT glycosylceramidase activity ("a beta-D-galactosyl-N-acylsphingosine + H2O = a ceramide + beta-D-galactose") at the intestinal brush border |

*Options, each of MAR00595 (R114), MAR00766 (R115), MAR01076 (R116), MAR01078 (R117), MAR01118 (R118), MAR01141
(R119), MAR01348 (R120), MAR01349 (R121), MAR01351 (R122), MAR12053 (R123), MAR12065 (R124), MAR12132 (R125):* (i)
accept; (ii) restore beside the twin. For MAR12065 (iii): accept, and record NEU1's complex partners on MAR00826
by a `reaction_gene_rule` row (`(CTSA and GLB1 and NEU1) or NEU2 or NEU3 or NEU4`). **Corrected 8 December 2026
(section 19.7):** UniProt's NEU1 row as saved supports that NEU1 needs "the multienzyme complex" and names no
partner in the fields saved, so CTSA and GLB1 as the partners rest on the removed reaction's own gene rule and on
no source read here; GALNS as a partner was not checked either. Option (iii) therefore has one source for the
dependence and none for the membership. For MAR00766 (iii): accept, and add LCT to MAR12035's
rule; whether extracellular lactosylceramide is an LCT substrate in vivo was not read.

### 17.5 Pull request 1041: MAR02283 and MAR02300 (2 removals)

- *MAR02283* `25(R)DHCA-CoA[r] + ATP -> 25(R)DHCA-CoA[x] + ADP`, no gene (Recon3D "Postulated Transport Reaction");
  twin MAR01702, the same with 2 ATP, no gene, unchanged. Upstream: "Bile acid / bile-acid-CoA transport (ABC
  transporters, 2 ATP): kept the HMR 2-ATP form, removed the Recon3D 1-ATP duplicate." No gene and no measured
  ratio in either; an ABC transporter is conventionally taken to hydrolyse 2 ATP per cycle, and pull request 1105
  itself moved the *plasma-membrane* bile salt export to 1 ATP on Rhea's authority, so upstream is not uniform
  here. **Upstream alone.** *Options (R126):* (i) accept (2 ATP form stays); (ii) restore the 1 ATP form beside it;
  (iii) keep one reaction and set it to 1 ATP for uniformity with MAR01870, which no source read decides.
- *MAR02300* `14-demethyllanosterol + NADPH + 2 O2 -> the 4alpha-carboxy sterol + 2 H2O`, no gene; twin MAR00116,
  3 NADPH and 3 O2, MSMO1, unchanged. Upstream: "kept MAR00116 (3 NADPH/3 O2, the correct 3-step monooxygenation)".
  UniProt Q15800 (MSMO1, version 206): "three-step monooxygenation", activity with "3 O2". Two sources agree with
  the twin. *Options (R127):* (i) accept; (ii) restore.

### 17.6 Pull request 1096, vitamin E omega-oxidation in the cytosol (8 removals)

MAR06426, MAR06428 (alpha-tocotrienol), MAR06441, MAR06443 (gamma-tocotrienol), MAR06464, MAR06466
(gamma-tocopherol), MAR06476 and MAR06478 (alpha-tocopherol): the 13-hydroxylation and the further oxidation to
the 13-carboxy form, written in the cytosol with `CYP4F11 or CYP4F22 or CYP4F2 or CYP4F8 or CYP4F3`. Twins
MAR06427, MAR06429, MAR06442, MAR06444, MAR06465, MAR06467, MAR06477 and MAR06479: the same equations in the ER
with **CYP4F2** only. Upstream's 1096 message (round 1's saved page) merges the cytosolic copies into the ER
ones; 1105 adds "references and notes for ... the CYP4F2 13'-carboxylation steps". UniProt P78329 (CYP4F2, version
214): "involved in the metabolism of various endogenous substrates, including fatty acids, eicosanoids and
vitamins", microsome membrane; Q6NT55 (CYP4F22, version 175): "epidermal ceramide biosynthesis ... ultra-long-chain
fatty acyls (C28-C36)"; CYP4F3, CYP4F8 and CYP4F11's lines read name fatty acids, oxylipins and vitamin K
(CYP4F11: phylloquinone and menaquinone-4), not tocopherols. Different form (compartment), genes lost; UniProt
agrees on the compartment and names CYP4F2 as the vitamin E hydroxylase directly (corrected 8 December 2026,
section 19.7; round 2's digest cut the line off): P78329, "Catalyzes omega-hydroxylation of the phytyl chain of
tocopherols (forms of vitamin E), with preference for gamma-tocopherols over alpha-tocopherols, thus promoting
retention of alpha-tocopherols in tissues". So these eight removals have direct UniProt support for the surviving
gene. *Options, each of MAR06426 (R128), MAR06428 (R129), MAR06441 (R130),
MAR06443 (R131), MAR06464 (R132), MAR06466 (R133), MAR06476 (R134), MAR06478 (R135):* (i) accept; (ii) restore
the cytosolic five-gene copy.

### 17.7 Pull request 1095, glycan and phenylpropionate duplicates (7 removals)

- *MAR01340*, *MAR08300*, *MAR09333*: transport and exchange of a glycolipid that had two names
  ("galfucgalacglcgal14acglcgalgluside heparan sulfate" and G00083); twins MAR08299, MAR09646, MAR09698. Same step;
  no genes. *Options MAR01340 (R136), MAR08300 (R137), MAR09333 (R138):* (i) accept; (ii) restore.
- *MAR08279* `nLc5Cer[g] + UDP-galactose -> nLc6Cer[c]`, B3GNT3, and *MAR08317* `G00077[g] + UDP-galactose ->
  iso-nLc8Cer[c]`, B3GNT3; twins MAR00081 and MAR00082, the products left in the Golgi, **B4GALT1 to B4GALT4**.
  Upstream (1105): "MAR08317 into MAR00082 with B4GALT1-4". UniProt Q9Y2A9 (B3GNT3): a
  beta-1,3-N-acetylglucosaminyltransferase, which transfers GlcNAc and not galactose; UniProt P15291 (B4GALT1,
  version 248): "Catalyzes the transfer of galactose (Gal) from UDP-alpha-D-galactose in beta(1->4) linkage to the
  non-reducing terminal N-acetylglucosamine". A reaction that uses UDP-galactose is a galactosyltransferase's.
  Same step, the wrong gene replaced, and a product that crossed a membrane inside one reaction put back in the
  Golgi. *Options MAR08279 (R139), MAR08317 (R140):* (i) accept; (ii) restore (contradicted by UniProt).
- *MAR10470* `3-hydroxyphenylpropionate[e] <=> [c]`, no gene, and *MAR10473*, its exchange; twins MAR10373 (the same
  with a proton, `H+[e]` to `H+[c]`, no gene) and MAR10426, unchanged. Different form for the transport (proton
  symport against plain diffusion); no gene in either and nothing read decides between them. **Upstream alone.**
  *Options MAR10470 (R141), MAR10473 (R142):* (i) accept; (ii) restore.

### 17.8 Pull request 1040, the lipid peroxidation shortcuts (5 removals)

MAR01355, MAR01358, MAR01361, MAR01364 (arachidonate to its 8-, 9-, 11- and 12-peroxy forms) and MAR01405 (DHA to
10-peroxy-DHA): each `fatty acid + O2 (or superoxide) -> peroxy acid + H+`, 1:1, no gene. Twins MAR03882, MAR03878,
MAR03884, MAR03880 and MAR03261, unchanged: the same conversion with balanced non-unit stoichiometry (for example
`3 arachidonate + 5 O2- + 5 H+ -> 3 peroxy acid + 4 H2O`), no gene. Upstream's 1040 message (round 1's saved page)
removes the unbalanced 1:1 duplicates. These are non-enzymatic radical reactions lumped into one line; neither
form is a mechanism, and the twin's is the one that balances. No second source was sought for the lumped
stoichiometry. *Options, each of MAR01355 (R143), MAR01358 (R144), MAR01361 (R145), MAR01364 (R146), MAR01405
(R147):* (i) accept; (ii) restore the unbalanced form.

### 17.9 Pull request 1028, flavoenzymes coupled to ubiquinone (3 removals)

- *MAR00449* `FAD[m] + sn-glycerol-3-phosphate[m] -> DHAP[m] + FADH2[m]`, GPD2, and *MAR01169*, the same with the
  substrate and product in the cytosol; twin MAR00483 (new id in v2.1.1 for the kept reaction),
  `sn-glycerol-3-phosphate[c] + ubiquinone[m] -> DHAP[c] + ubiquinol[m]`, GPD2. Upstream (1028): "couple non-ETF
  flavoenzymes directly to ubiquinone". UniProt P43304 (GPD2, version 222): "a quinone + sn-glycerol 3-phosphate =
  dihydroxyacetone phosphate + a quinol" (EC 1.1.5.3), mitochondrion. Two sources agree; the twin also puts the
  substrate on the cytosolic face. This is the glycerol-phosphate shuttle, which matters to a neuron's redox
  balance; the step is kept in a better form. *Options MAR00449 (R148), MAR01169 (R149):* (i) accept; (ii) restore
  the FAD-pool form.
- *MAR08611* `FAD[m] + proline[m] -> 1-pyrroline-5-carboxylate[m] + FADH2[m]`, PRODH or PRODH2; twin MAR03838, with
  ubiquinone, **PRODH** only. UniProt O43272 (PRODH): "L-proline + a quinone = (S)-1-pyrroline-5-carboxylate + a
  quinol"; Q9UF12 (PRODH2): proline "with a very much lower efficiency". Same step in a better form; PRODH2 lost
  with UniProt's support (section 16.6). *Options (R150):* (i) accept; (ii) restore; (iii) accept and keep PRODH2
  on MAR03838 by a `reaction_gene_rule` row, on UniProt's "can also use proline".

### 17.10 Pull requests 1043, 1089, 1106 and 1104 (5 removals)

- *MAR09553* `AKG + O2 + procollagen-L-lysine -> CO2 + procollagen-5-hydroxy-L-lysine + succinate`, PLOD1 or PLOD3
  or PLOD2; twin MAR06983, the same from "[protein]-L-lysine", same genes, unchanged. UniProt Q02809 (PLOD1,
  version 253): "L-lysyl-[collagen] + 2-oxoglutarate + O2 = (5R)-5-hydroxy-L-lysyl-[collagen] + succinate + CO2".
  Same step; the substrate's name is generalised from procollagen lysine to protein lysine, which is less specific
  than UniProt's. *Options (R151):* (i) accept; (ii) restore.
- *MAR04132* `galactose-1-phosphate + UDP-glucose -> glucose-1-phosphate + UDP-galactose`, GALT, one-way; twin
  MAR04131, the same with "alpha-D-galactose-1-phosphate", reversible, GALT. UniProt P07902 (GALT, version 254):
  "alpha-D-galactose 1-phosphate + UDP-alpha-D-glucose = alpha-D-glucose 1-phosphate + UDP-alpha-D-galactose". Same
  step. *Options (R152):* (i) accept; (ii) restore.
- *MAR04414* `ATP + galactose -> ADP + galactose-1-phosphate`, **GALK1 or GALK2 or FAM227B**; twin MAR04130, GALK1
  or GALK2, unchanged. UniProt Q96M60 (FAM227B, version 143) has no function and no activity; P51570 (GALK1) is
  the galactokinase; Q01415 (GALK2) "Exhibits very low galactokinase activity in vitro". Same step, FAM227B lost
  with UniProt's support. *Options (R153):* (i) accept; (ii) restore.
- *MAR20031* `4-nitrophenol[r] + NADPH + O2 -> 4-nitrocatechol[r]`, CYP2E1; twin MAR08034, the same in the cytosol,
  CYP2E1 or CYP3A4. Upstream (1106): "MAR20031 is MAR08034 ... in the ER, where PNP and 4-nitrocatechol have no
  other reaction or transport, so it cannot carry flux." By UniProt P05181 the enzyme is on the ER membrane, so the
  copy upstream kept is the one in the compartment the model can connect, not the one where the enzyme sits; a
  xenobiotic step. *Options (R154):* (i) accept; (ii) restore the ER copy.
- *MAR03138* `cob(II)alamin + SAM -> SAH + methylcobalamin`, no gene; twin MAR09550 (MTRR, enzyme-bound cofactor).
  **Already ruled by the owner and not put again**: row 9.151 on the branch `records-partD-1207` records the
  owner's "option c with a flag for sourcing it separately (option b) eventually" (4 December 2026 record, section
  4), restoring MAR03138 and its product through `configs/human_gem_corrections.csv`, because the cytosolic
  methylcobalamin node carries the label CHEBI:28115. UniProt Q9UBK8 (MTRR, version 222), read here only to check:
  "reductive methylation of MTR-bound cob(II)alamin", which agrees with upstream on the biochemistry and does not
  bear on the owner's reason. No option is drafted.

**Count for section 17:** 75 removals; 74 with options R81 to R154, and MAR03138 already ruled by the owner. The
kind of each (same step; same step, genes lost; different form) is on its own line above.

## 18. Round 2, last step: upstream's pull-request bodies through GitHub's search API, and finding F5

Read with `experiments/read_public_page.py` on 8 December 2026 (03:31 UTC; `api.github.com` serves no robots
file), two searches of the upstream repository's pull requests, saved in `pages/other/`: `q=MAR07634
repo:SysBioChalmers/Human-GEM is:pr` (`bc994fe1bf7d2b8e.txt`, 2 hits) and the same for MAR01518
(`231e39bd3b7e1ae6.txt`, 1 hit). The search API returns bodies only; comment threads stay unread. A first request
with the terms in another order answered HTTP 422 and was reworded; that is not a refusal.

- **MAR07634's lost genes (finding F1) now have upstream's stated reason.** Pull request 1123 ("chore: version
  2.1.0", the release notes): "remove GPRs without evidence for the reaction (MAR01611, MAR03819, MAR03820,
  MAR04535, MAR07634, MAR08096, MAR08476)". That agrees with section 3.1's reading of UniProt (5-HTP is not a
  listed VMAT substrate). The same body, on the vesicular reactions: "Reinstate the vesicular neurotransmitter
  transports (MAR07633, MAR07634, MAR07635, MAR07636, MAR07637, MAR07681, MAR07736, MAR07737, MAR07738) and remove
  the reactions they had been merged into".
- **MAR01518's removal (section 16.7) has its reason too**, in the same body: "Remove reactions without evidence,
  or duplicates (MAR00751 (into MAR06346), MAR01518, MAR01857, MAR01861, MAR03161, MAR03928 (into MAR06515),
  MAR04840, MAR06815 (into MAR12023), MAR06817 (into MAR12020), MAR08317 (into MAR00082), MAR08365)". Still
  upstream's word and no second source.
- **F5: upstream has already corrected v2.1.1, in a pull request that is in no release, and some corrections touch
  reactions this record reads.** Pull request 1177, "fix: errors from v2.0.0 to v2.1.1 and the checks that missed
  them", merged into upstream's `develop` on 31 October 2026 (commit `6d540fec` in the clone; v2.1.1 was tagged on
  7 October 2026 and `develop` is 280 commits past it). Its body says: "Thirteen changes have weak support: they
  remove or correct an activity that no source shows, and no source shows the previous form either." From its
  tables, as they bear on this record (read from the body only; the diff was not read, and nothing here was
  checked against a second source):
  - `MAR07634`: "ATP-driven 5-HTP secretion" becomes `5-HTP[c] <=> 5-HTP[e]`. That is a fourth form for question
    R8, beside (iii-a) and (iii-b): a plain reversible transport without ATP or gene.
  - `MAR11311`: "reversible" becomes "one-way". **This is P1's reaction**, and the reversibility of that pore is
    what the 9.112 switch stops at; P1's record should be read with this.
  - `MAR00035`: "consumes chloride and H+" becomes "does not" (section 13.9).
  - `MAR04721`, `MAR08889`, `MAR04691` merged "into `MAR09607`, `MAR09873`, `MAR09613`": further duplicates of the
    SMVT pantothenate, BGT1 betaine and GAT reactions of sections 3.2 and 3.3.
  - `MAR04130`: "GALK1 or GALK2" becomes GALK1 (section 17.10, R153's twin); `MAR06515`: "MPST or TST" becomes
    MPST (section 17.3, R111's twin); `MAR01798` merged into `MAR01574`; `MAR06700` to `MAR06703` take "the same
    CYP26/CYP3A/CYP2C sets" in both compartments (section 17.2, R100's twin); `MAR06983` to `MAR06985`, collagen
    lysine modification, move from the cytosol to the ER (section 17.10, R151's twin); `MAR05429` gains `ATP12A and
    ATP4B` (compare section 3.5); 21 COMT reactions change LRTOMT to TOMT (the metanephrine synthesis MAR06746
    among the COMT reactions, if it is one of the 21, which the body does not list).
  - `MAR01389`, `MAR02559`: "hydroxy acid + H2O <=> hydroperoxide + 2 H+" becomes "hydroperoxide + 2 GSH => hydroxy
    acid + GSSG + H2O, GPX GPR", with the "GPX/PRDX6 set of `MAR00960`". **These are the reactions of sheet question
    32** (the owner: "option b", and "hold out" for MAR01389), which P10 and the session handle; this pass only
    reports that upstream now writes both, MAR01389 included, as glutathione peroxidase reactions.
  So a ruling to "adopt upstream's v2.1.1 form" for any of these adopts a form upstream itself has since changed.
  **Question U1 for the owner (new):** for the reactions pull request 1177 changes again, does "upstream's form"
  mean v2.1.1 as tagged (the pin decision 9.151 names), or may the pass or the session read 1177's diff and put its
  form beside v2.1.1's as a further option, reaction by reaction? This pass did not read the diff and proposes
  nothing from it.
- **Wang et al. 2016's full text is closed to the reader.** `https://www.cell.com/cell/fulltext/S0092-8674(16)30496-2`
  was requested on 8 December 2026 (03:31 UTC) and refused by the site's robots file; the refusal is respected.
  Routes tried for the full text: PubMed's record (no PMC id, read twice), Europe PMC (no full text), the
  publisher's page (robots). The paper is cited from its abstract, with UniProt and three other full texts beside
  it (section 5.6). If the owner wants the full text read, the address above is the one to open.

## 19. Corrections after the independent check (8 December 2026)

The independent check of this record (`item21_9151_transmitter_calcium_changes_2026-12-08.check.md`, verdict "fix")
made five blocking and eleven minor findings. A fix pass on Fable 5.2 (`claude-fable-5-2`) re-checked each against
the saved source or the model files on 8 December 2026 and found every one of them real; none is disputed. The
record had been read only by the check and is not yet filed, so the text is corrected in place, each correction
marked with its date where it stands, and listed here. Nothing below is ruled. The fix pass's scripts are in
scratch (`fable_queue_1208/P2_fix_work/`), its steps in the progress log ("Fix pass after the independent check").

**The common cause of four of them.** Round 2 read UniProt through `uniprot_digest.py`, which prints the first
characters of each field, and wrote "in the lines read" for what was only the start of a field. The saved rows in
`pages/uniprot/` are whole. Every UniProt statement corrected below was re-read in the saved row itself. The other
UniProt quotations in the record were matched against the saved rows by the check ("every quotation was found
where the record says it is"); statements of *absence* ("names no ...", "do not list ...") made through the digest
elsewhere in sections 13 to 17 were not all re-read by this pass and carry that caveat (19.12).

### 19.1 Section 15.4 and the rows for MAR10103 and MAR10101 (blocking A)

Re-read `pages/uniprot/ddfa00f336014698.txt`. ABCC3 (O15438) is given taurocholate and glycocholate, and sulfated
taurine conjugates; ABCC2 (Q92887) is given sulfated bile salts only; ABCB11 (O95342) is given cholate and taurine
and glycine conjugates. None of the three is given hyocholate or taurohyocholate by name. Section 15.4's
second-source paragraph and option (ii) of R29 and R30 are rewritten; an option (iii) for R29 is added (ABCB11
only, by substrate class; not drafted as a row); section 12's line is brought into step. The `source_2` cell and
the note of the two drafted rows in `proposed_rows_2026-12-08.csv` are corrected. The rows' proposed value
(`ABCB11 or ABCC3`) is unchanged; what changed is its ground, which is now an argument from substrate class and
no longer "no source gives ABCC2 this substrate".

### 19.2 Section 17.3, MAR06815 and its twin MAR12023 (blocking B)

Both `Human-GEM.yml` files give MAR12023 lower bound -1000 and upper bound 1000, gene ENSG00000213366 (GSTM2). So
the twin is reversible, as the removed MAR06815 was, and the removal loses 19 genes and no direction. The
description and option (ii) of R112 are corrected, with the twin's change of product species between the releases
stated. The check compared direction and gene rule of all 102 removal and twin pairs and found this the only
direction error; this pass did not repeat that comparison.

### 19.3 Section 14.3, SPCA's ratio (blocking C)

UniProt's activity line is the same for SERCA and SPCA (`pages/uniprot/7edc2e0966f4bdda.txt`: O14983, P98194 and
O75185 all carry RHEA:18105 with one Ca2+), so it is withdrawn as a source for SPCA's 1 Ca2+ per ATP. Sections
14.3, 5.2 and 8 now say what the ratio rests on: two curated models and one structural paper, no transport
measurement. Section 5.1's phrase "Rhea's class form and not a measured ratio" is this pass's reading and is now
marked as such in 14.3. **This weakens the basis of the proposed merged SPCA node's stoichiometry (section 5.2)
and the owner should read M2 knowing it**; a measured ratio is owed (section 9).

### 19.4 Section 1, the licences (blocking D)

- **UniProt: verified from the provider's own paper.** "UniProt resources are available under a CC-BY (4.0)
  license via the web at https://www.uniprot.org/." (UniProt Consortium, "UniProt: the universal protein
  knowledgebase in 2021", Nucleic Acids Res 49(D1), PMID 33237286, PMC7778908; found by a Europe PMC search, saved
  `pages/europepmc/d10d14fbd303305c.txt`; full text saved `pages/europepmc_fulltext/3197af7d4dc69ffd.txt`; the
  article is itself CC BY 4.0). The 2025 paper (PMC11701636, saved `218edb5235bda38f.txt`) holds no sentence on
  the data's licence. The provider's licence page was not read: `rest.uniprot.org/help/license` answered HTTP 500
  to this pass at 04:06:22, 04:06:49, 04:13:58 and 04:15:44 UTC, after three such answers to the check. That is
  transient under CLAUDE.md and stays outstanding; it is to be asked again on the same host. The paper is cited
  here for that one sentence and no bibliography entry is drafted for it.
- **Reactome: unverified, every route open to the reader closed.** Section 1 lists the four routes (licence page
  refused by robots at 04:12:27 UTC; no statement in the export's header; five of the provider's papers, saved
  `996ac12c6cce1e10.txt`, `7dc578440cb35d39.txt`, `78ad679db735a97f.txt`, `8a0220abe6ef61a0.txt` and
  `87d3475a48895d05.txt` in `pages/europepmc_fulltext/`, which say "open-source and open-access" and name no
  licence for the data; the source repositories, saved `pages/licences/b9dea3a9206c7c5c.txt`, which license
  software). A Europe PMC search for a Reactome-authored paper naming CC0 (saved
  `pages/europepmc/a68b90af2d45bc37.txt`) returned none. `docs/data_sources.md` row 69 names CC0; that name is not
  contradicted by anything read and is not confirmed by a sentence. **For the owner to open:**
  `https://reactome.org/license`. Whether the record's use of Reactome may stand on row 69 until then is the
  owner's or the session's to say, not this pass's.
- Human-GEM's licence stands as section 1 quotes it (the check confirmed it).
- **Papers read as abstracts** (the check's minor finding 9): for these the record holds Europe PMC's licence field
  and no licence sentence. Only an abstract was read and quoted, with its PMID, and no text or data was taken from
  them into a file; the four full texts read carry their article's licence sentence (section 10 and 5.6).

### 19.5 Section 2.2 and question L1 (blocking E)

Counted from the two model files with the pass's own `read_model` and the five exact names: changed MAR06793,
MAR07634, MAR08441, MAR11142, MAR11188; removed MAR00052, MAR04696, MAR08544 (all among the 155); added none.
Option (b) is restated with that list, a wider option (c) is named for the quinones (MAR06813 and MAR06877, which
hold none of the five names), section 2.2's table says for each of the eight ids whether it was removed or
changed (MAR06793 is changed, not removed), and sections 9 and 12 follow. MAR11142 and MAR11188 are new to the
record and have no section; each is a gene-less tripeptide reaction that loses one H+.

### 19.6 Section 16 (minor 1 and 2)

16.3's heading says 12 removals (it lists R45 to R56). Section 16's closing count is 35 with a second source and
15 on upstream's argument. 16.4's option (iii) is withdrawn, the step being present in v2.1.1 (17.1).

### 19.7 CYP4F2 and NEU1 (minor 3 and 4), and one thing the check did not list

17.6 now quotes CYP4F2's tocopherol line (P78329), which gives the eight vitamin E removals direct support. 17.4
now quotes NEU1's line whole (Q99519). **Found by this pass while re-reading that row:** the saved NEU1 row names
"the multienzyme complex" and no partner, so round 2's statement that UniProt's text supports CTSA and GLB1 as
partners "in part" had no basis in the row; 17.4's option R124 (iii) and the drafted row for MAR00826 now say
that the membership of the complex rests on the removed reaction's own gene rule.

### 19.8 Sections 16.1 and 17.1 (minor 5 and 6)

16.1's "what survives" now gives each surviving vitamin D reaction's change from the model files (only MAR02132
goes from NADH to NADPH). 17.1's table and option R91 (iii) now say the twin MAR01611 lost CYP27A1 between the
releases and has no gene in v2.1.1.

### 19.9 Row kinds (minor 7)

The prose now names `reaction_gene_rule` and `reaction_equation`, the kinds `configs/human_gem_corrections.csv`
has (13.2, 13.3, 15.4, 17.1, 17.4, 17.9). No kind removes a reaction, so option (ii) of C13 and C14 says it would
need a new kind or a deletion in the build. The eight drafted rows already used existing kinds.

### 19.10 F4, the line reference, a quotation, the Rhea address (minor 8 and 9)

F4 is now said to be read from the held export and the model files, not from a built graph (sections 12 and
14.1). The `reactome_import.py` comment is at line 189. The SLC13A3 tissue quotation in 13.10 is given as the
saved row has it. Section 11 gives the Rhea request's form and says that neither refusal has a saved answer. Of
the 29 drafted bibliography entries, 16 are DRAFT (Europe PMC alone) and cannot be filed under the `8ad304c`
convention until their PubMed records are read; section 10 said so and that is unchanged.

### 19.11 Whether each reaction of sections 16 and 17 reaches the graph (minor 10)

`reaches_graph_table.py` applies the vesicular-shortcut rule of `reactome_import.py` on the worktree's `main` to
each removed reaction and each twin, from the model files, and writes `reaches_graph_155.tsv` (257 rows: 155
removals and 102 twins). This is a reading of `main`'s code on the two releases' files, **not a count on a built
graph**; no graph on v2.1.1 exists.

- *Base graph.* Each of the 155 is a reaction node of the held base graph on the pin (section 2.3); each twin is a
  Human-GEM reaction of v2.1.1 and would be a node of a base graph built on it.
- *Neuronal build, group 3.* Of the 125 removals of sections 16 and 17, one is deleted by the rule on the pin:
  MAR00087 (beta-alanine, SLC32A1 only, cytosol to extracellular), and its twin MAR07736 is deleted the same way
  on v2.1.1 (as 17.3 says). The other 124 removals and 74 twins are untouched by the rule: none has a vesicular
  transporter among its genes on a reaction spanning cytosol and extracellular space.
- *Electrical layer.* No group-3 removal and no group-3 twin holds Na+, K+, Cl- or Ca2+, so none joins the
  electrical layer by the brain-expression test, on either release.
- *Groups 1 and 2* (sections 3 and 15, which already say it reaction by reaction): eight removals are deleted by
  the rule (the seven of section 3.1 and MAR00052), as section 2.3 says.

### 19.12 What the fix pass did not do

It did not re-read every UniProt statement of absence made through the digest in sections 13 to 17 (the check
matched the quotations, and found the misstatements corrected above); a row drafted from such a statement should
have its entry re-read in the saved row before it is relied on. It did not read the papers the hyocholate
reactions cite, Rasola et al. 1995, Wang et al. 2016, or any PubMed record for the DRAFT bibliography entries. It
changed no option's substance except where a correction above says so, and it ruled nothing.
