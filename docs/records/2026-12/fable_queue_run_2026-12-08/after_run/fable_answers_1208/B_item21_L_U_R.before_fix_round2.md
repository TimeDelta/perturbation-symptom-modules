# Answers to sheet questions 10 to 23 (item 21 record: L1, U1, the group 1 removals R1 to R7 and R9 to R19, and MAR00052 of group 2 at R8)

Written 8 December 2026 on Fable 5.2 (`claude-fable-5-2`), as the owner asked ("5-36 ask Fable"). **Every answer
here is a recommendation for the owner to confirm or change. Nothing is ruled, recorded, built or committed.** The
owner chose "Back to me first (Recommended)", so these come back to the owner before anything is recorded.

The sheet is `owner_questions_1208.md` (scratch, `fable_queue_1208/after_run/owner_questions/`). The record is
`docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md` (read in the worktree
`land-partD-1208`), with its folder, its check and its recheck. The progress log is
`B_item21_L_U_R.progress.md` beside this file; pages read for these answers are in `B_work/pages/` beside it.

**The owner's answers this builds on** (8 December 2026, in chat, quoted from the brief, not yet in any row):
"1 group 1 and the changed reactions only"; "2 have Fable answer the cyclase questions"; "3 accept suggestions",
confirmed as "Yes, option (i)"; "4 confirm"; "5-36 ask Fable".

**Graph the numbers are from.** As in the record: counts are properties of the two releases' model files (v2.0.1,
the pin, `data/raw/Human-GEM/model/Human-GEM.yml`; v2.1.1, the held copy of 4 December 2026). No graph has been
built on v2.1.1. Where a gene's brain flag is given below it is **history**: it is read from the held base graph of
4 December 2026 (`data/raw/_held_copies_2026-12-04/agent_ad1bb_graph_full_2026-12-04`, built on v2.0.1, no
Reactome layer), and item 37b may change it on the rebuild's graph. The current graph is not available.

**One thing done here that question U1 asks about.** To answer Nos. 12 to 23 I read twelve reaction entries
in upstream's model file at commit `6d540fec` (the merge of pull request 1177, in the local clone
`/home/user/sysbiochalmers/human-gem`; a git read, no request sent): MAR07634, MAR09886, MAR09873, MAR05429 and
MAR08892, which bear on an answer, and MAR00119, MAR07681, MAR07738, MAR09609, MAR08924, MAR08796 and MAR10119,
the twins, to see whether they had changed again (none has, in equation, bounds or genes; two carry a new note). I
did not read the diff itself or any other reaction. Nothing below is recommended on upstream's later form: where
1177's form is named (Nos. 12, 14 and 20) it is named as an option and said to be 1177's. **The owner has not yet
answered U1, which asks whether this reading may be done at all; the session should point the owner to this
paragraph and to No. 12, section 6, when it brings these answers.**

**Corrected after verification round 1** (8 December 2026, Fable 5.2). The corrections are listed at the end of this
file. The answers as first written are kept beside it as `B_item21_L_U_R.before_fix_round1.md`.

## Sources and licences

| source | how read for these answers | licence sentence and where it was read |
|---|---|---|
| Human-GEM (v2.0.1, v2.1.1, and `6d540fec` for twelve reactions) | model files on disk; git reads of the clone | `LICENSE.md` at tag `v2.1.1` and at `6d540fec` (git read, 8 December 2026) is headed "Attribution 4.0 International" (CC BY 4.0). |
| UniProtKB | the record's saved row re-opened (`pages/uniprot/7edc2e0966f4bdda.txt`, read 8 December 2026 01:51 UTC); one new read of Q01650, Q9UHI5, P20020, P23634 (`B_work/pages/uniprot/`, `rest.uniprot.org`, 16:41 UTC, robots allowed) | "UniProt resources are available under a CC-BY (4.0) license via the web at https://www.uniprot.org/." (UniProt Consortium 2021, PMID 33237286; found again in the record's saved full text `pages/europepmc_fulltext/3197af7d4dc69ffd.txt`). The provider's licence page itself is still unread (the record's section 11). |
| Reactome v98 export `R-HSA-112316.sbml` | held copy of 4 December 2026, re-opened | **Unverified**, as the record says (its section 1, four routes tried). The address for the owner to open is `https://reactome.org/license` (refused to the reader by robots, respected). No. 17 rests on this export. |
| Kempson, Zhou and Danbolt 2014 (PMID 24795654) | full text, PubMed connector and Europe PMC (PMC4006062) | "This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY)." (licence element of the Europe PMC full text, link to CC BY 3.0) |
| Gong et al. 2018 (PMID 30190470) | full text, Europe PMC (PMC6127144) | "This article is licensed under a Creative Commons Attribution 4.0 International License" (licence element of the full text) |
| Other papers (listed in each section) | abstract only, PubMed connector, fields confirmed against Europe PMC | No open licence is stated for Zhou 2012, Lehre 2011, Tiedje 2010, Gomes 1999 and Larsen 1978 (Europe PMC licence field empty), nor for Meier 2002 (PubMed connector's copyright record: "Copyright © 2002 European Molecular Biology Organization", no licence; Europe PMC licence field empty). Each is quoted by one or two sentences of its abstract. |
| The Journal of Biological Chemistry papers: Wang 1999, Grishin 1998, Eskandari 1997, Matskevitch 1999 | abstract only, PubMed connector | Crossref's record of each DOI (`api.crossref.org/works/<DOI>`, read 8 December 2026 with `experiments/read_public_page.py`; saved in `B_verify1_pages/3d5b9077445ed8b6.txt` and `B_fix1_pages/`) carries, in the licence field the publisher deposits, `http://creativecommons.org/licenses/by/4.0/` for the version of record, from 8 October 2020 (Wang), 1 October 2020 (Grishin), 14 October 2020 (Eskandari) and 8 October 2020 (Matskevitch). Europe PMC's field reads "cc by" for the same papers. So the licence is CC BY 4.0 by two indexes, one of them the publisher's own deposit. The licence line on the article page itself was not read (no page of `www.jbc.org` was requested), and that is the route left for the owner: `https://doi.org/10.1074/jbc.274.21.14875` and the three others. |

No page read carried text addressed to an AI assistant. No request was refused. One request timed out (Europe PMC,
PMC6127144) and was read on the second attempt on the same host. In the correction round Crossref answered 429 twice
for Matskevitch 1999 (once on its robots file, once on the record) and the record was read on the third request to
the same host.

---

## 10. Item 21 transmitter and calcium record: L1

**1. The question.** "**Question L1 for the owner (a revision of the transmitter list is the owner's):** should
step (3)'s "transmitter node" also cover the immediate precursors the Reactome layer's synthesis steps start from
(5-HTP, L-DOPA, choline, tyrosine, tryptophan)?" (section 12: "Does step (3)'s transmitter list also cover the
transmitters' immediate precursors?")

**2. Recommended answer.** A stated alternative between (a) and (b): **add the three committed precursors, 5-HTP,
L-DOPA and choline, and not tyrosine or tryptophan.** If the owner wants one of the listed options as written, (b)
is closer to physiology than (a), and nothing in (b) would be left unread (below). Not (c).

**3. Reasoning and evidence.**

- *What the list is for.* Row 9.151 makes step (3) read "the changes that touch transmitter or calcium nodes or lie
  on a route to a labelled node". The amount of a monoamine or of acetylcholine that a neuron can release is set
  one step above the transmitter: tryptophan hydroxylase makes 5-HTP, tyrosine hydroxylase makes L-DOPA, and choline
  is taken up and acetylated. The main fate of 5-HTP and of L-DOPA in such a cell is to become serotonin or dopamine (in the model:
  MAR04545, aromatic amino acid decarboxylase). A change to a reaction that holds one of
  them changes the transmitter's supply even when the transmitter's own name is not in the reaction. That is the
  physiological case for going one step up.
- *Why not tyrosine and tryptophan by name.* They are protein amino acids. Naming them brings in peptide and
  protein chemistry and not transmitter synthesis: the only changed reactions the two names add are MAR06793
  (thyroid peroxidase, iodine on tyrosine) and two tripeptide hydrolyses (MAR11142, MAR11188). The hydroxylase
  steps that matter already hold 5-HTP or L-DOPA as their product, so naming the products covers them.
- *The same objection applies to choline, and the three-name list is not uniform on it.* Choline is also a
  phospholipid precursor and a methyl source, and the one changed reaction its name adds, MAR08441, is not
  acetylcholine synthesis: in v2.1.1 it is `choline[m] + ubiquinone[m] -> betaine aldehyde[m] + ubiquinol[m]`
  (choline dehydrogenase, CHDH), mitochondrial choline oxidation. So "the name brings in unrelated chemistry" would
  leave choline out as well. What keeps it in here is the other test, distance from the transmitter: choline is one
  enzyme step from acetylcholine, as 5-HTP and L-DOPA are from serotonin and dopamine, while tyrosine and tryptophan
  are two. 5-HTP and L-DOPA pass both tests; choline passes one. A list uniform on both would be 5-HTP and L-DOPA
  only, and the difference in effect is MAR08441 alone, which already has a reading (the record's section 15.1).
- *What each choice adds, counted on the two model files with the record's own functions (`list_changes.py`,
  rerun 8 December 2026; it reproduces 12,877, 12,748 and 155).* The three-name list adds two changed reactions,
  **MAR07634** (5-HTP; it is No. 14) and **MAR08441** (choline dehydrogenase, FAD to ubiquinone; read in the
  record's section 15.1 with three sources), and no removal outside the 155 (MAR00052 and MAR04696 are in it). No
  reaction holding L-dopa changed. Option (b) as written adds three more: MAR06793 (read in section 15.2), MAR11142
  and MAR11188. I read those two in both model files: each is a gene-less tripeptide hydrolysis that loses one H+
  and nothing else (v2.1.1: `Prolyl-Histidyl-Tyrosine + 2 H2O -> histidine + proline + tyrosine`). Hydrolysis of
  a peptide bond between zwitterions releases no net proton at neutral pH, so upstream's form is the balanced one.
  No literature source was read for them, and none is needed for a proton count.
- *Why not (c).* The quinones and their conjugates are oxidation products downstream of dopamine. The reactions
  that make them from dopamine hold dopamine by name and are already under the list; the reactions among the
  quinones themselves (MAR06813, MAR06877) do not change how much transmitter reaches a receptor. They stay under
  step (3)'s other clause (a route to a labelled node, counted on the rebuild's graph) or step (4).
- *Delegation.* Row 9.151: "the Fable pass may revise either list and says why". The record's pass found "no
  error in the 27 names" and I agree: L1 changes nothing in `NEVER_CURRENCY_NAMES`, whose job is the currency
  tagging. What is revised here is only which reactions step (3) reads; the precursors are **not** proposed for
  `NEVER_CURRENCY_NAMES` (a precursor does not reach a receptor, which is that list's test). No. 11 is a separate
  question and does propose one name for that list, beta-alanine, by that list's own test.

Sources: the two model files (CC BY 4.0); row 9.151 on `origin/main`; the record's sections 2.2, 15.1, 15.2, 19.5.

**4. Confidence.** Moderate. It is a scoping choice more than a fact. It would change if the owner means step (3)
to be the receptor-reaching species only (then (a)), wants the list to follow the Reactome layer's synthesis
steps literally (then (b)), or wants a list that passes both tests above (then 5-HTP and L-DOPA without choline).

**5. Moot or conditional.** Nearly moot in effect whichever way it goes: under "1 group 1 and the changed
reactions only", every reaction any of (a), the three-name list or (b) brings in already has a reading (MAR07634
at No. 14; MAR08441 and MAR06793 in the record; the two tripeptides above). It decides only whether those rulings
are owed before the rebuild.

**6. For the owner beyond confirming.** If the three-name list or (b) is chosen, MAR08441 and MAR06793 need the
owner's "adopt" (the record's sections 15.1 and 15.2 support adopting both), and under (b) the two tripeptide
reactions too.

---

## 11. Item 21 transmitter and calcium record: unlabelled (beta-alanine)

**1. The question.** "beta-alanine is not on the transmitter list (it is a glycine-receptor and GABA-receptor
agonist; whether it belongs on the list is part of question L1's kind and is the owner's)"

**2. Recommended answer.** The record lists no options. **Yes, beta-alanine belongs on the list, by the same test
that put taurine there**; for step (3) it changes nothing, so it can be recorded with No. 10 and built whenever
the list is next touched.

**3. Reasoning and evidence.**

- Tiedje et al. 2010 (PMID 20540981, review, abstract only): "beta-alanine occurs naturally in the CNS, is
  released by electrical stimulation through a Ca(2+) dependent process, has binding sites, and inhibits neuronal
  excitability", with five receptor sites named, among them the glycine receptor and the GABA-A receptor; and the
  limit: "unique beta-alaninergic neurons with no GABAergic properties remain unidentified".
- UniProt Q9H598 (SLC32A1, VGAT, version 191; the record's saved row): "May also transport beta-alanine (By
  similarity)", with the activity "beta-alanine(out) + n H(+)(in) = beta-alanine(in) + n H(+)(out)". So the same
  vesicular carrier that loads GABA and glycine is given beta-alanine, by similarity to the rodent protein.
- `NEVER_CURRENCY_NAMES` already holds taurine and adenosine, which are agonists and modulators without neurons of
  their own. The list's stated test is "a neurotransmitter or signalling molecule whose amount reaching a receptor
  is the mechanism" (`tag_currency_metabolites.py`). Beta-alanine meets it as taurine does; leaving it off is an
  inconsistency, not a judgement that it differs.
- *Effect.* Counted on the model files: the only removed, changed or added reaction that holds beta-alanine is
  **MAR00087**, which is already among the 155 (R110, the record's section 17.3). So nothing new is read. On the
  held base graph of 4 December 2026 (v2.0.1; history) no beta-alanine node is tagged currency (degrees 13, 8 and
  3), so adding the name changes no tag there either; it only stops the degree rule from ever catching it.

**4. Confidence.** Moderate. One source says that it acts at inhibitory receptors (Tiedje 2010, a review read as
its abstract), and one, by similarity to the rodent protein, that VGAT carries it (UniProt Q9H598, which speaks to
vesicular transport and not to receptors); a second source for the receptor action was not read. That it is a
transmitter in its own right in the human brain is not shown, and the review says so. The answer would change if the owner reads the list as "established transmitters only", but then taurine's
place needs the same look.

**5. Moot or conditional.** Not touched by Nos. 1 to 4. No effect on the rebuild.

**6. For the owner beyond confirming.** Whether a name is added to `NEVER_CURRENCY_NAMES` is a change to code that
a registered description may depend on; the session should check `configs/registered_rules.json` before building
it. That is engineering once the owner says yes.

---

## 12. Item 21 transmitter and calcium record: U1

**1. The question.** "**Question U1 for the owner (new):** for the reactions pull request 1177 changes again, does
"upstream's form" mean v2.1.1 as tagged (the pin decision 9.151 names), or may the pass or the session read 1177's
diff and put its form beside v2.1.1's as a further option, reaction by reaction? This pass did not read the diff
and proposes nothing from it."

**2. Recommended answer.** Both halves, which do not conflict: **"upstream's form" means v2.1.1 as tagged; and
for a reaction the owner is ruling one by one, 1177's form may be read and put beside it as a further option,
which stands or falls on its own sources like any other form.** That is the sheet's second option, limited to the
reactions under adjudication.

**3. Reasoning and evidence.**

- *What 9.151 already fixes.* Row 9.151's recorded step (1), which is the row's prose and not the owner's words:
  "(1) the pin moves to the latest upstream release then published, not `develop`". The owner's own words quoted in
  that passage of the row are "Agreed. Keep the pin temporarily but it should be updated and new rows adjudicated
  before final experiment", "b with the justification of time constraints" and "B: Before the draw"; the five steps
  are written under the last. Pull request 1177 is in no release (merged into `develop` on 31 October 2026, commit `6d540fec`;
  v2.1.1 was tagged on 7 October 2026). So the pin, and step (4)'s adoption "on upstream's authority", are v2.1.1
  as tagged. Reading 1177 does not move the pin.
- *Why read it anyway, reaction by reaction.* The project's rule is that the version closest to physiology is
  used, and step (3) adjudicates "one by one through the corrections table, two sources where possible". A form
  is not more or less physiological for being inside or outside a release. Where upstream has itself withdrawn
  v2.1.1's form, a ruling to "adopt upstream" adopts something its own curators no longer hold, and the owner
  should see that before ruling. Three cases among Nos. 14 to 20 show it matters: MAR07634 (v2.1.1's ATP-driven
  5-HTP secretion; `develop` writes `5-HTP[c] <=> 5-HTP[e]` with the note "5-HTP is not a VMAT substrate that is
  secreted with ATP coupling; the plasma-membrane carrier is not assigned."; No. 14 names that form as an option and
  recommends another); MAR05429, the Na+/K+ ATPase, which
  gains "(ATP12A and ATP4B)" (the sodium mode that MAR01444's removal dropped, No. 20); and MAR09886 and MAR09873,
  which 1177 leaves at 3 Na+ : 2 Cl- (so No. 15's and No. 16's option (i) is not a form upstream has moved on
  from).
- *The caution.* The pull request's own body: "Thirteen changes have weak support: they remove or correct an
  activity that no source shows, and no source shows the previous form either." (the record's saved GitHub search
  answer, `pages/other/bc994fe1bf7d2b8e.txt`, re-opened). So 1177's form is an option to be sourced, never an
  authority. That is why it should enter only where a reaction is being read against sources anyway.

Sources: row 9.151 on `origin/main`; the upstream clone (CC BY 4.0); the saved GitHub search answer.

**4. Confidence.** High on the first half (it is what row 9.151 records as step (1) on `origin/main`; the row
carries the owner's rulings, and the step's wording is the row's). Moderate on the second (a judgement of
how much reading the adjudication is worth). It would change if the owner wants the adjudication closed on a fixed
upstream text for auditability; then 1177 is disclosed as a limitation and read at the next pin move.

**5. Moot or conditional.** "3 accept suggestions" with "Yes, option (i)" settles MAR11311 without Q-B, so 1177's
change to MAR11311's direction no longer needs U1. Under "1 group 1 and the changed reactions only", U1's reach
before the rebuild is small: of the reactions 1177 touches, those that matter to Nos. 13 to 36 are MAR07634,
MAR05429 (as a route for No. 20), MAR00035 (No. 35) and the further SMVT, BGT1 and GAT duplicates (MAR04721,
MAR08889, MAR04691).

**6. For the owner beyond confirming.** I read twelve reaction entries at `6d540fec` to answer these questions
(stated at the top), before the owner has answered this question; that is disclosed here and the session should
point the owner to it. If the owner answers U1 "v2.1.1 as tagged, and do not read 1177", the passages below that
name `develop`'s form are to be disregarded: the second-choice form of No. 14 (plain `5-HTP[c] <=> 5-HTP[e]`, which
is 1177's) and the MAR05429 route of No. 20 then fall away, and no first recommendation changes.

---

## 13. Item 21 transmitter and calcium record: R1-R7

**1. The question.** "MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314, MAR01396: vesicular secretion
removals"; "**Options, the same for each of MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314 and
MAR01396** (each is its own question; the owner may answer them together or apart)".

**2. Recommended answer.** **Keep removed, each of the seven: option (i).**

| removed | moves | carrier | by its own case |
|---|---|---|---|
| MAR00058 | acetylcholine | SLC18A3 (VAChT) | keep removed: VAChT exchanges 2 H+ per acetylcholine; 1 ATP each overstates the cost; the twin is closer |
| MAR00065 | adrenaline | SLC18A1 or SLC18A2 | keep removed: 2 H+ per amine |
| MAR00334 | dopamine | SLC18A1 or SLC18A2 | keep removed: 2 H+ per amine |
| MAR01442 | histamine | SLC18A1 or SLC18A2 | keep removed: histamine is a named VMAT2 substrate; 2 H+ per amine |
| MAR01555 | noradrenaline | SLC18A1 or SLC18A2 | keep removed: 2 H+ per amine |
| MAR01314 | GABA | SLC32A1 (VGAT) | keep removed: no source supports 1 ATP per GABA; the twin's number is not measured either (below) |
| MAR01396 | glycine | SLC32A1 (VGAT) | keep removed: as for GABA |

**3. Reasoning and evidence.**

- *The step in a brain cell.* Transmitter leaves a neuron by exocytosis of a loaded vesicle, triggered by calcium.
  The carrier sits on the vesicle membrane, not the plasma membrane, and ATP is spent by the V-ATPase, not by the
  carrier. A one-step "cytosol to extracellular, with ATP" reaction is a bookkeeping proxy in either stoichiometry.
  The neuronal build already replaces it by the vesicle cycle and deletes both the removed reaction and its twin
  (`reactome_import.py`; the seven twins keep their vesicular gene rules in v2.1.1, so the deletion still catches
  them). So restoring any of the seven would add a reaction the build deletes again.
- *Monoamines and acetylcholine.* UniProt Q05940 and P54219 (re-opened in the saved row): "Electrogenic antiporter
  that exchanges one cationic monoamine with two intravesicular protons across the membrane of secretory and
  synaptic vesicles." Q16572: "exchanges one cholinergic neurotransmitter, acetylcholine or choline, with two
  intravesicular protons". Abbas et al. 2020 (PMID 32165585, abstract): rat brain V-ATPase, "defining the enzyme's
  ATP:proton ratio as 3:10". Two protons at 0.3 ATP each is 0.6 ATP per molecule; the twin's 0.667 is nearer than
  the removed form's 1.
- *GABA and glycine.* The mechanism is disputed and no proton number is measured: Juge et al. 2009 (PMID 19843525,
  abstract) "one GABA molecule and two Cl(-) equivalents were transported during one transport cycle", driven by
  membrane potential "but not DeltapH"; Farsi et al. 2016 (PMID 26912364, abstract) "GABA was exchanged for
  protons, with no other ions participating in the transport cycle". UniProt writes "n H(+)". So the twin's 1 ATP
  per 3 is upstream's estimate (its note on MAR07738 at `6d540fec`: "about one charge per molecule ... rounded to 1
  ATP per 3 molecules"). That weakness is
  in the twin, which the build deletes; it is no reason to restore a removed form that no source supports at all.

**4. Confidence.** High for all seven. It would change only if the build stopped deleting the lumped forms; then
the twin's number for VGAT would need a real source.

**5. Moot or conditional.** Not moot: these are group 1, which "1 group 1 and the changed reactions only" keeps
before the rebuild. Not touched by Nos. 2 to 4.

**6. For the owner beyond confirming.** Nothing. F1's test fixture (MAR00334 is gone in v2.1.1) is the session's
engineering.

---

## 14. Item 21 transmitter and calcium record: R8

**1. The question.** "MAR00052 and the gene-less twin MAR07634 (finding F1)"; "The choice between (iii-a) and
(iii-b) is the owner's; the fixture change is engineering."

**2. Recommended answer.** **MAR00052: keep removed (option (i)). MAR07634: restore corrected as an exchange
without ATP**, `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, on the pattern v2.1.1 already uses for L-dopa
(MAR06859), no gene for now. This form is not on the sheet. It is the one closest to the carrier the evidence
names, and it is weakly supported: one rat-cell abstract for the substrate, two sources for the carrier's mechanism,
and a counter-substrate (leucine) that is taken from MAR06859 and that no source shows for 5-HTP.

Second choice: the sheet's fourth form, plain `5-HTP[c] <=> 5-HTP[e]`. **That form is pull request 1177's**, so it
leans on U1, and it writes an obligatory exchanger as if it carried 5-HTP alone; the reason to take it in place of
the exchange would be one of evidence (it asserts no counter-substrate that nobody measured), and that reason is to
be recorded with it if the owner chooses it. If the owner prefers to stay inside (iii-a) and (iii-b): (iii-a),
delete by name. Not (iii-b), and not (ii).

**3. Reasoning and evidence.**

- *5-HTP is not a vesicular substrate.* UniProt Q05940 and P54219 list serotonin, dopamine, histamine, adrenaline
  and noradrenaline; "5-hydroxy" occurs nowhere in the saved row. Upstream agrees twice: pull request 1123,
  "remove GPRs without evidence for the reaction (... MAR07634 ...)", and `develop`'s note on the reaction, "5-HTP
  is not a VMAT substrate that is secreted with ATP coupling". 5-HTP is an amino acid made in the cytosol of a
  serotonergic neuron and decarboxylated there; it is not packed into vesicles and not secreted with ATP. So
  MAR00052 stays removed, and (ii) would restore a step that does not exist.
- *v2.1.1's MAR07634 is wrong three ways.* It spends ATP, runs one way outward, and has no carrier:
  `3 5-HTP[c] + 2 ATP -> 3 5-HTP[e]`. Because it has no gene, the build's shortcut deletion (which tests
  catalysts) no longer removes it, so under (iii-b) the neuronal graph would hold an ATP-driven export of 5-HTP
  that no source supports and that the module's own docstring says the deletion exists to prevent.
- *What does move 5-HTP across a plasma membrane.* The sodium-independent L-type amino acid carrier. Gomes and
  Soares-da-Silva 1999 (PMID 10350540, abstract; rat brain capillary endothelial cell line): the cells "are
  endowed with the L-type amino acid transporter through which L-DOPA and L-5-HTP can be taken up", and L-DOPA uptake
  was the same without sodium (abstract re-read 8 December 2026: 5-HTP and BCH raised the Km of L-DOPA uptake and left
  Vmax unchanged, which is competition for one carrier). That is a carrier with no ATP and no sodium. In v2.1.1
  nothing else connects 5-HTP[e] to the cell (I checked: the only reactions holding MAM01107e are MAR07634 and the
  exchange MAR09094), so deleting MAR07634 (iii-a) leaves extracellular 5-HTP with no way in, which is also not the
  physiology the one source describes (a carrier that takes it up).
- *The L-type carrier is an exchanger, not a uniporter* (added after verification; the first version of this answer
  recommended the plain form and did not say this). UniProt Q01650 (SLC7A5, LAT1; my own saved page,
  `B_work/pages/uniprot/7c25bffaffd62ca4.txt`): "Functions as an obligatory amino acid antiporter, mediating the
  exchange of amino acids and amino acid-related compounds across the plasma membrane". Meier et al. 2002 (PMID
  11847106, abstract; human LAT1-4F2hc and LAT2-4F2hc in oocytes): "Quantification of amino acid influx and efflux
  by HPLC demonstrated an obligatory amino acid exchange with 1:1 stoichiometry." So where LAT1 takes up one 5-HTP
  it gives up one neutral amino acid from the cytosol. v2.1.1 writes the sister substrate exactly so: MAR06859,
  `L-dopa[e] + leucine[c] -> L-dopa[c] + leucine[e]`, gene rule SLC7A5 and SLC3A2. The recommended form follows it,
  with two differences that are my judgement: it is written reversible, because an exchanger has no ATP and no ion
  gradient to give it a direction (Meier 2002: "relatively symmetrical substrate selectivities"), where MAR06859 is
  one-way inward; and it carries no gene yet (below).
- *What the exchange form does not rest on.* (1) Gomes 1999 measured uptake only; no efflux or exchange of 5-HTP was
  measured, and the abstract names the system by function ("the L-type amino acid transporter") and no gene. That
  the carrier in those cells is LAT1 is my inference from the brain-capillary setting. Whether every carrier of
  system L is an exchanger was not read here; if 5-HTP entered by one that is not, the plain form would be the right
  one. (2) Leucine as the partner is MAR06859's choice. In the cell the partner is whichever large neutral amino
  acid is on the other side; one reaction with one named partner stands in for that. (3) Human-GEM is itself not
  uniform on this carrier: among the 210 reactions of v2.1.1 whose rule holds SLC7A5 there are plain forms (MAR05080,
  `tryptophan[c] <=> tryptophan[e]`) beside exchange forms (MAR05462, glycine for tryptophan). So the plain form has
  precedent in the model for the parent amino acid; it is still the less physiological statement of this carrier.
- *Why no gene yet.* The carrier would be LAT1 (SLC7A5 with SLC3A2), but I have **one** source for 5-HTP through
  system L (a rat cell line, abstract only) and none naming the human gene: UniProt Q01650 (SLC7A5, read 8
  December 2026) names L-dopa and L-tryptophan and not 5-HTP, and three PubMed searches (two in the first pass, one
  in the correction round: "5-hydroxytryptophan AND (LAT1 OR SLC7A5 OR "system L") AND transport", one hit, PMID
  24988527, on fluoroethoxy-tryptophan tracers and not on 5-HTP transport) found nothing more.
  A curated gene needs a second source (CLAUDE.md, manual curation). So the form is recommended uncatalysed, with
  the gene owed.

Sources and licences: UniProt (CC BY 4.0); Human-GEM (CC BY 4.0); Gomes 1999 and Meier 2002, abstracts, no open
licence stated for either; the saved GitHub search answer.

**4. Confidence.** High that MAR00052 stays removed and that v2.1.1's ATP-driven form is wrong. Low to moderate on
the corrected form: that 5-HTP crosses by the L-type carrier rests on one primary source, in rat cells, read as an
abstract; that the carrier exchanges rests on two sources (UniProt and Meier 2002) but for LAT1 and LAT2 in general,
not for 5-HTP; the partner and the direction are choices. It would change to (iii-a) if the owner wants no reaction
in the graph that rests on a single abstract; (iii-a) is defensible and errs toward leaving out.

**5. Moot or conditional.** Not moot, and the ground is finding F1, not No. 1. MAR00052 is **group 2** in the
record (its section 3 table: "MAR00052 (group 2)"; the sheet: "the group 1 removals and MAR00052 of group 2 at No.
14"), so under "1 group 1 and the changed reactions only" its removal does not hold the rebuild. MAR07634 is a
changed reaction, but it is under step (3)'s lists only if No. 10 is answered beyond (a), since 5-HTP is not among
the 27 names. What makes this a matter before the rebuild either way is F1 (the record: "a finding the session needs
before the rebuild"): as the code stands, v2.1.1's gene-less MAR07634 survives the shortcut deletion, so a rebuild
with nothing decided gives (iii-b), the one outcome not recommended here. The recommended exchange form does not
depend on U1; the second-choice plain form does, being 1177's.

**6. For the owner beyond confirming.** (1) Which of the three: the exchange form (closest to the carrier named,
weakest in evidence for its details), the plain form (1177's; simpler, asserts no partner, less physiological), or
deletion until a second source is read. (2) If the exchange form: whether leucine as the partner and a reversible
arrow are acceptable. (3) Either corrected form needs a corrections row (a `reaction_equation` row; not drafted
here). (4) The second source and the gene are owed to a later pass.

---

## 15. Item 21 transmitter and calcium record: R9

**1. The question.** "MAR09604 with MAR09886 (GABA by BGT1)"

**2. Recommended answer.** **Option (i) for the ratio: MAR09604 stays removed and the step is carried at 3 Na+ :
2 Cl- : 1 GABA. Direction: inward only**, as MAR09604 was and as Reactome writes it. Whether the node that
carries it is MAR09886 or Reactome's reaction is No. 17. Not (ii), not (iii).

**3. Reasoning and evidence.**

- *The ratio.* The only measurement on the human transporter is Rasola et al. 1995 (PMID 7589472, abstract): "a
  coupling to Na+ and Cl- with a stoichiometry 3 Na+:2 Cl-:1 GABA". The dog transporter in oocytes, Matskevitch et
  al. 1999 (PMID 10358010, abstract), "yielded a coupling ratio of Na+/Cl-/organic substrate of 3:1:1 or 3:2:1",
  which allows both and chooses neither. The same abstract reports that the currents and tracer uptake "were
  strictly Na+-dependent but only partially dependent on the presence of Cl-". That line speaks for a looser
  chloride coupling in the dog transporter, which is the kind of evidence that would favour one chloride over two;
  it gives no number, and the abstract's own ratio leaves both open. The recommendation stays on the one
  measurement made on the human protein. A PubMed search for further measurements of BGT1's coupling found none.
- *UniProt's one-chloride line is not an independent vote for 3:1.* Re-opened in the saved row: the GABA line
  ("... chloride(out) + 3 Na(+)(out) ...") carries "Evidence={ECO:0000269|PubMed:7589472}", that is, Rasola 1995,
  whose abstract says two chlorides. The same entry writes betaine with two chlorides (by similarity to the dog
  protein). One carrier with one binding cycle does not take one chloride with GABA and two with betaine; the
  one-chloride line contradicts the paper it cites. Option (iii) would put that inconsistency between two nodes of
  the same protein, which is the false difference the uniform-method rule warns against.
- *v2.0.1's pair (option (ii))* restores a 1:1:1 electroneutral form that no source read supports.
- *Direction.* A carrier is reversible in principle, but with three sodium ions per cycle BGT1 cannot run backward
  in a living cell. My own arithmetic, not a source: with sodium about 12-fold and chloride about 12-fold higher
  outside and -65 mV, a 3:2:1 carrier with net charge +1 holds GABA against a gradient of about 12^3 x 12^2 x 12
  (roughly three million). UniProt marks both lines "PhysiologicalDirection=left-to-right", Reactome's reaction is
  one-way inward, and Human-GEM writes the GAT1-3 reaction MAR09613 (2 Na+ : 1 Cl-), which reverses far more
  easily, one-way inward. Writing BGT1 reversible beside a one-way GAT1 would state the opposite of the physiology.
- *How much it matters in a brain cell.* Little. Zhou et al. 2012 (PMID 22071246, abstract; mice, with knockout
  controls): "There is some BGT1 in the leptomeninges, but brain parenchyma, brain blood vessels, ependymal cells
  ... are virtually BGT1 deficient". Kempson, Zhou and Danbolt 2014 (full text, CC BY): "BGT1 is expressed at
  levels 2–3 orders of magnitude lower than those of GAT1 in mice ... and that most of BGT1 is located at the
  surface of the brain, in the leptomeninges, rather than in brain tissue proper". Lehre et al. 2011 (PMID
  21459558, abstract): BGT1 mRNA in brain "several hundred times lower than those of GAT1 mRNA", and mice without
  it have normal seizure thresholds. **All three are mouse data, and where the human protein sits is not shown by
  anything read here.** Rasola 1995 and UniProt report the human transcript "in brain" from bulk tissue, which a
  meningeal signal would also give. On the held base graph (v2.0.1, 4 December 2026; history) the human bulk
  figures are SLC6A12 19.8 TPM against SLC6A1 (GAT1) 62.6 TPM, about 1 to 3, nowhere near the mouse "several
  hundred times lower"; the two are measured by different methods in different species, so the difference is
  recorded as method- and species-dependent and not read as physiology.

**4. Confidence.** Moderate on 3:2 (one human measurement read as an abstract, one dog study that allows it and
also reports only partial chloride dependence, Reactome agreeing but citing the same two papers). Moderate on
direction. It would change if Rasola 1995's full text (not read; no PMC copy; the publisher's page never requested)
showed the chloride dependence to be weak in the human protein as Matskevitch 1999 reports it for the dog's, or if a
later measurement gave 3:1.

**5. Moot or conditional.** Not moot: MAR09604 is group 1 and MAR09886 a changed reaction. If No. 17 is answered
"keep the Reactome reaction", the ratio and direction recommended here are what Reactome already states, and
MAR09886 is deleted in the build. U1 does not bear: `develop` keeps 3:2.

**6. For the owner beyond confirming.** (1) One-way needs a corrections row on MAR09886 (upstream writes it
reversible); not drafted. (2) A point outside this question: SLC6A12 is flagged brain-expressed on the held base
graph (19.8 TPM; history), so the carrier would load the neuronal sodium and chloride pools although, in the
mouse, the protein is on the meninges and scarcely in neurons or glia (Zhou 2012, Lehre 2011, Kempson 2014). For the
human brain the localisation is not shown by any source read here. Whether a bulk-tissue flag should admit it to the
electrical layer is item 37b's matter and the owner's.

---

## 16. Item 21 transmitter and calcium record: R10

**1. The question.** "MAR09603 with MAR09873 (betaine by BGT1)"

**2. Recommended answer.** **Option (i): MAR09603 stays removed and the step is carried at 3 Na+ : 2 Cl- : 1
betaine. Direction: inward only.** Whether the node is MAR09873 or Reactome's is No. 17.

**3. Reasoning and evidence.** Decided on betaine's own case. The evidence is thinner than GABA's: there is no
measurement of betaine transport on the human protein.

- UniProt P48065 (saved row): "glycine betaine(out) + 2 chloride(out) + 3 Na(+)(out) = glycine betaine(in) + 2
  chloride(in) + 3 Na(+)(in)" (by similarity to the dog protein, physiological direction left to right).
  UniProt's evidence tag on that line is "ECO:0000250|UniProtKB:P27799", similarity to the dog protein, not a
  human measurement. Matskevitch et al. 1999 measured betaine as well as GABA fluxes and currents on the dog
  transporter and gives "3:1:1 or 3:2:1" for both, with uptake "only partially dependent on the presence of Cl-"
  (No. 15). Reactome's reaction 352029 states two chlorides. No source read gives v2.0.1's 1:1:1. What carries
  betaine to 3:2 is therefore the human GABA measurement (Rasola 1995) together with the point of No. 15 that one
  carrier with one binding cycle does not couple differently to its two substrates; that is an inference from
  GABA's case to betaine's, and it is said here because the two are decided one by one.
- *Direction.* Betaine is an osmolyte: cells take it up and hold it against a large gradient (Kempson et al. 2014,
  abstract: BGT1 "mediates cellular uptake of betaine and GABA in a sodium- and chloride-dependent process"). The
  thermodynamic argument of No. 15 applies unchanged. Inward only.
- *In brain.* The same carrier at the same sites as No. 15: brain surface, very little in parenchyma. Betaine
  transport by BGT1 is a liver and kidney function in the main ("BGT1 plays its main role in the liver", Zhou et
  al. 2012).

**4. Confidence.** Moderate on 3:2, and a little below No. 15's, not above it: no source disagrees for betaine,
but there is no human measurement, the two-chloride line is by similarity, and the one measurement, on the dog
protein, leaves 3:1 and 3:2 both open. Moderate on direction.

**5. Moot or conditional.** As No. 15: not moot; superseded in form if No. 17 keeps the Reactome reaction.

**6. For the owner beyond confirming.** The one-way row for MAR09873, as for MAR09886.

---

## 17. Item 21 transmitter and calcium record: R9, R10 (addition)

**1. The question.** "BGT1 again, after finding F4: Reactome reaction 352029 already carries the step". "**A
further option for R9 and R10 (section 12), put to the owner:** (iv) one node for the step, as the owner ruled for
the calcium stores on 8 December 2026 ("one node based on the two sources"): keep the Reactome reaction and delete
MAR09886 and MAR09873 in the build, or keep the Human-GEM pair (which separates GABA from betaine, where Reactome
uses one "ligands" set) and drop the Reactome reaction. The ruling of 8 December was about the three
calcium-store steps and is not precedent here; the question is the owner's."

**2. Recommended answer.** **One node per substrate, not two statements of the step: keep the Human-GEM pair
(MAR09886 for GABA, MAR09873 for betaine, at 3:2:1, inward) and leave Reactome's reaction 352029 out of the
import.** Conditional on the rebuild's graph showing that the importer does bring 352029 in as a reaction.

**3. Reasoning and evidence.**

- *F4 holds as read.* Re-opened in the held export: reaction 352029, "SLC6A12 (BGT-1)-mediated uptake of GABA and
  betaine", one-way, `ligands of SLC6A12 (BGT-1) + 2 Cl- + 3 Na+` from the extracellular region to the cytosol,
  catalyst SLC6A12, note "Together with each amino acid molecule, 3 sodium ions and 2 chloride ions are taken up."
  At 3:2:1 Human-GEM's pair states the same step, so with both in the graph one carrier loads sodium, chloride and
  charge twice. Two statements of one step is a physiological error, not a stylistic one.
- *Which to keep, by the physiology of this step.* GABA and betaine are different molecules with different fates
  (an inhibitory transmitter; an osmolyte and methyl donor), and they compete for one carrier. Human-GEM gives
  each its own reaction on the graph's own GABA and betaine nodes. Reactome moves a set, "ligands of SLC6A12
  (BGT-1)", which is not the GABA node, and the importer does not resolve it (read in the correction round, in
  `mechanistic_pathway_learning/graph/reactome_import.py` of `land-partD-1208`; code read, not a built graph). In the
  held export, species 352007 is noted "Derived from a Reactome DefinedSet"; its identity (`bqbiol:is`) is only
  `reactome:R-ALL-352007`, and its four members' ChEBI ids (CHEBI:48950, 59888, 57966, 17750) sit under
  `bqbiol:hasPart`. The parser takes a species' ChEBI ids from the identity part alone (lines 297 to 301), so this
  species has none, and lines 554 to 566 then make it a `protein_entity` node `RCTE_352007`, not the GABA or the
  betaine node. So as the code stands the Reactome reaction moves sodium and chloride without moving GABA or
  betaine, which is the case this answer feared and the stronger reason to keep the Human-GEM pair. What Reactome
  adds (two chlorides, one-way inward) is taken into the kept pair by Nos. 15 and 16, so the kept node does rest on
  both sources.
- *The recommended side needs new engineering.* `import_reactome_layer` can delete a Human-GEM reaction in favour of
  a curated one (`replaced_human_gem_reactions`) but has no parameter that leaves a Reactome reaction out. Dropping
  352029 needs that added; keeping 352029 and deleting the pair needs none, but leaves the step without its
  substrate. This is a cost of the recommended side, stated so the owner weighs it; it is not a reason of physiology.
- *Each case by itself.* The owner's words on the calcium stores are not used as precedent. The reason here is
  this step's own: one carrier, one cycle, stated twice.
- *Not unique to BGT1, and reported so the owner sees it.* The same export holds "GAT1-3 mediate Na+/Cl- dependent
  GABA transport" (1 GABA + 1 Cl- + 2 Na+, one-way), and Human-GEM v2.1.1 holds MAR09613 (the same, SLC6A1 or
  SLC6A11 or SLC6A13) and MAR04691 (GABA with 2 Na+, SLC6A12 among its genes). Read from the files, not from a
  built graph. GAT1's mRNA is several hundred times BGT1's in mouse brain (Lehre et al. 2011; mouse, and the human
  bulk ratio on the held base graph is about 3 to 1, No. 15, so how much larger GAT1's share is in the human brain is
  not shown), so if double statement is a fault for BGT1 it is at least as large a one there. That is not on this sheet and I recommend nothing on it;
  it needs its own reading on the rebuild's graph.

Sources: the held Reactome v98 export (**licence unverified**, as the record says); the two model files.

**4. Confidence.** Moderate that one statement is right. Moderate on which to keep (raised from "low to moderate"
after the importer was read): the code makes Reactome's set a node of its own, so only the Human-GEM pair puts GABA
and betaine on the step. It is a reading of code and not of a built graph; if the rebuild's graph shows the set
expanded onto the GABA and betaine nodes after all, either choice is sound and the simpler build decides.

**5. Moot or conditional.** Conditional on the rebuild's graph (F4 "is for the rebuild's graph to show"). Under
"1 group 1 and the changed reactions only" this is a changed-reaction question and stays before the rebuild; but
the answer can only be applied after a first build shows the node, so the owner may prefer to rule it in
principle now ("one statement of the step") and let the session report which node the build holds.

**6. For the owner beyond confirming.** (1) Reactome's licence page, `https://reactome.org/license`, is still
unread by any route; this answer leans on the export. (2) Whether the GAT1-3 double statement is to be read and
put to the owner as its own question. (3) The recommended side asks the session for a new way to leave one Reactome
reaction out of the import (engineering, once the owner says yes).

---

## 18. Item 21 transmitter and calcium record: R11-R14

**1. The question.** "MAR00094, MAR07667, MAR01636, MAR08930 (SMVT)"

**2. Recommended answer.** **Keep removed, each of the four: option (i).**

| removed | moves | v2.0.1 form | by its own case |
|---|---|---|---|
| MAR00094 | biotin | 1 Na+, with ATP | keep removed: wrong sodium number and an ATP no source supports |
| MAR07667 | biotin | 2 Na+, with ATP | keep removed: right sodium number, unsupported ATP; the twin MAR09609 is the same step without it |
| MAR01636 | pantothenate | 1 Na+, with ATP | keep removed: as MAR00094 |
| MAR08930 | pantothenate | 2 Na+, with ATP | keep removed: as MAR07667; twin MAR09607 |

**3. Reasoning and evidence.**

- SMVT (SLC5A6) is a secondary active carrier driven by the sodium gradient; it hydrolyses no ATP. Wang et al.
  1999 (PMID 10329687, abstract; the cloned human transporter): "The relationship between the cDNA-specific uptake
  rate of pantothenate or biotin and Na+ concentration is sigmoidal with a Na+:vitamin stoichiometry of 2:1", and
  it "induces inward currents in the presence of pantothenate, biotin, and lipoate". This is the primary paper the
  record said was not read; it gives the ratio for both substrates, each in its own right.
- UniProt Q9Y289: "the stoichiometry of Na(+):substrate is 2:1". UniProt cites Wang 1999 for it, so the two are
  one line of evidence for the number, not two; that the step is a sodium symport without ATP also has Uchida et
  al. 2015 (the record) behind it.
- The twins MAR09609 and MAR09607 (2 Na+, no ATP, one-way inward) are unchanged and already in the graph. No step
  is lost.
- *In brain.* SLC5A6 is at the blood-brain barrier (Uchida 2015, the record) and is flagged brain-expressed on
  the held base graph (36.7 TPM; history), so its reactions would join the electrical layer. On the pin that is
  three sodium-moving reactions per vitamin for one carrier; after the removal it is one. The removal is the
  better physiology on that count too.

**4. Confidence.** High. It would change only if a source showed SMVT to be ATP-coupled, which nothing suggests.

**5. Moot or conditional.** Not moot (group 1). Pull request 1177 merges a further pantothenate duplicate
(MAR04721) into MAR09607, which only strengthens the same direction and is not needed for the answer.

**6. For the owner beyond confirming.** Nothing.

---

## 19. Item 21 transmitter and calcium record: R15

**1. The question.** "MAR06989 (NIS)"

**2. Recommended answer.** **Keep removed: option (i).** The twin MAR08924 (2 Na+ per iodide) carries the step.

**3. Reasoning and evidence.**

- Eskandari et al. 1997 (PMID 9341168, abstract; rat NIS in oocytes, electrophysiology and tracer uptake): "NIS
  activity was found to be electrogenic and Na+-dependent" and "Stoichiometry of Na+/anion cotransport was 2:1."
  This is a direct measurement, new to the record.
- UniProt Q92911 (saved row): "iodide(out) + 2 Na(+)(out) = iodide(in) + 2 Na(+)(in)" (RHEA:71207), with its own
  list of evidence papers. Two sources, both 2:1; the removed 1 Na+ form is electroneutral, which the measured
  inward current contradicts.
- *In brain.* UniProt: "Sodium:iodide symporter that mediates the transport of iodide into the thyroid gland".
  On the held base graph
  SLC5A5 is flagged brain-expressed at 3.9 TPM (history), so the reaction may join the electrical layer; that is a
  reason to have it once at the right ratio, not twice.

**4. Confidence.** High.

**5. Moot or conditional.** Not moot (group 1). Untouched by Nos. 2 to 4 and by U1.

**6. For the owner beyond confirming.** Nothing.

---

## 20. Item 21 transmitter and calcium record: R16

**1. The question.** "MAR01444, and the change to MAR08892"

**2. Recommended answer.** **MAR01444: keep removed (option (i)) for the rebuild; not (ii).** Option (iii) is true
to the protein and can be taken later without a new reaction (below). **MAR08892: adopt (option (i)), the proton
exported.**

**3. Reasoning and evidence.**

- *MAR01444 as written matches nothing.* 2 Na+ out per 1 K+ in per ATP: no source read gives that ratio. Restoring
  it (ii) restores a wrong number.
- *ATP12A does have a sodium mode.* Grishin and Caplan 1998 (PMID 9774385, abstract; human ATP1AL1, which is
  ATP12A, with the gastric beta subunit in HEK 293 cells): the enzyme "mediates primarily Na+,K+ rather than
  H+,K+ exchange". UniProt P54707 lists both activities. So the removal may drop something real; the second paper
  UniProt cites does not agree that it does. Adams et al. 2001 (PMID 11341842, abstract; the same human complex
  in insect-cell membranes): assays of the ouabain-sensitive ATPase activity "revealed inhibitory effects of Na(+)",
  the enzyme is a "K(+)-dependent ATPase sensitive to ouabain, SCH 28080, and Na(+)", and "It differs from
  Na,K-ATPase in cation dependence". Sodium inhibiting the enzyme's activity does not fit sodium being an ion it pumps, though the abstract reports
  no transport measurement. So
  the sodium mode has one source for (ion fluxes in HEK 293 cells) and one against (ATPase activity in insect-cell
  membranes); the two differ in preparation and in what was measured, and the disagreement is recorded, not settled
  here. And the 3 Na+ : 2 K+ of UniProt's line is the class equation of the Na+/K+ ATPase (RHEA:18353, EC
  7.2.2.13); neither paper measures a ratio for ATP12A. So (iii)'s mode is disputed and its ratio is borrowed, not
  measured, which strengthens (i).
- *In a human brain cell it is absent.* UniProt's tissue line for ATP12A: "Expressed in airway epithelial cells
  (at protein level) (PubMed:29391451). Found in skin and kidney. Detected in prostate basal cells (at protein
  level)". On the held base graph ATP12A
  is at 0.23 TPM in brain and ATP4B, its partner in the gene rule, at 0.37; neither is flagged brain-expressed
  (history). An apical epithelial pump of colon, kidney and airway has no part in a neuron's or glial cell's ion
  balance. So for the question as the brief sets it, by the physiology of the reaction in a human brain cell, the
  sodium mode's absence loses nothing, and adding a new reaction at an unmeasured ratio for it is not warranted
  before the rebuild.
- *The route for (iii), if the owner wants the protein complete.* Upstream's `develop` (pull request 1177) adds
  "(ATP12A and ATP4B)" to the gene rule of MAR05429, the existing Na+/K+ ATPase reaction at 3 Na+ : 2 K+. That
  carries ATP12A's sodium mode by one gene-rule row and no new reaction id. It rests on the same single paper for
  the mode, against Adams 2001, and on the same borrowed ratio, so it is an option and not a recommendation, and a
  weaker one than the first version of this answer made it.
- *MAR08892.* The H+/K+ ATPase pumps protons out of the cell; that is its function (gastric acid). v2.0.1 wrote
  the proton into the cytosol, which is a hydrolysis proton and not the transported one. UniProt P20648 and P54707:
  "K(+)(out) + ATP + H2O + H(+)(in) = K(+)(in) + ADP + phosphate + 2 H(+)(out)". Adopt. (Upstream writes one
  proton out per potassium and says in its note at `6d540fec` that Rhea's line has "2 H+ out per H+ in"; whether
  the second, hydrolysis proton should also be written outside was not examined here and is not what v2.1.1
  changed.)

**4. Confidence.** High for MAR08892. High that (ii) is wrong. Moderate on (i) over (iii): it rests on ATP12A not
being in brain, which is a bulk-expression reading from an earlier graph and UniProt's tissue line. It would
change if the rebuild's graph flags ATP12A brain-expressed, or if the owner wants every protein's known modes
carried regardless of tissue.

**5. Moot or conditional.** Not moot (group 1, and MAR08892 a changed reaction). The MAR05429 route depends on
U1 in that it is upstream's later form; proposed apart from 1177 it would rest on Grishin 1998 alone, with Adams
2001 against it.

**6. For the owner beyond confirming.** (1) Whether (iii) is wanted at all, now or later. (2) An observation for
the session, not a question: on the held base graph ATP4A is flagged brain-expressed (8.5 TPM; history) while its
obligate partner ATP4B is not. If the build admits a reaction to the electrical layer when any one gene of its
rule is flagged, MAR08892, a gastric proton pump, would move potassium in the neuronal graph. Worth a look on the
rebuild's graph.

---

## 21. Item 21 transmitter and calcium record: R17

**1. The question.** "MAR07629"; "No ruling of the owner on `main` covers MAR07629 by name, so it is proposed
here".

**2. Recommended answer.** **Keep removed: option (i).** MAR00119 (PMCA, 1 Ca2+ per ATP, ATP2B1 to ATP2B4)
carries the step.

**3. Reasoning and evidence.**

- *The plasma-membrane calcium pump moves one calcium per ATP.* Larsen, Hinds and Vincenzi 1978 (PMID 691040,
  abstract; human red cell ghosts, three methods of measuring calcium): "the stoichiometry of the Ca2+-pump of the
  RBC plasma membrane is one Ca2+ pumped per ATP hydrolyzed" (ratio 0.91 to 1 after correction). This is a
  transport measurement, the kind the record could not find for SPCA.
- *And the structure says why.* Gong et al. 2018 (PMID 30190470, full text, CC BY 4.0; human PMCA1): "The
  Ca2+-binding site I is not preserved in PMCAs due to substitution of the essential acidic residue E771 in TM5 and
  E908 in TM8 of SERCA by A866 and Q983 in hPMCA1". One site, one ion, against SERCA's two. Two independent
  sources of different kinds.
- *What MAR07629 was.* 2 Ca2+ per ATP out of the cell, with SERCA, PMCA and SPCA genes together. Two per ATP is
  SERCA's ratio and SERCA does not sit on the plasma membrane. Restoring it leaves, after the build strips the
  SERCA and SPCA catalysis, a second PMCA extrusion at twice the true ratio beside MAR00119. ATP2B1 is strongly expressed in brain (75 TPM on the held base
  graph; history), so in a neuron that would be a doubled and mis-scaled extrusion path.
- UniProt's lines for ATP2B1 and ATP2B4 (read 8 December 2026) are the class equation RHEA:18105 and are not used
  as a ratio source here, for the reason the record gives for SERCA and SPCA.

**4. Confidence.** High.

**5. Moot or conditional.** Not moot (group 1). Consistent with "4 confirm" and "3 accept suggestions": MAR11311
taking no genes and MAR07629 going leave calcium entry to the pores and extrusion to MAR00119 and the exchangers.

**6. For the owner beyond confirming.** Nothing. F2 (the five `(gene, MAR07629)` pairs of
`HUMAN_GEM_CATALYSIS_REMOVED` must go when the pin moves) is the session's engineering.

---

## 22. Item 21 transmitter and calcium record: R18

**1. The question.** "MAR09941"

**2. Recommended answer.** **Keep removed: option (i).**

**3. Reasoning and evidence.** MAR09941 and MAR08796 are the same equation, `glycine + phenylacetyl-CoA -> CoA +
H+ + phenylacetylglycine`; MAR09941 has no gene and MAR08796 has GLYAT. UniProt Q6IB77 (saved row): "an acyl-CoA +
glycine = an N-acylglycine + CoA + H(+)", "with a preference for benzoyl-CoA over phenylacetyl-CoA as acyl
donors". There is one enzyme and one step; an uncatalysed copy says the conjugation also runs without the enzyme,
which nothing supports, and gives glycine a second edge to the same product. In brain the step is nearly absent
anyway: GLYAT is a mitochondrial enzyme by UniProt, at 0.02 TPM in brain against 92.8 in its highest body tissue
on the held base graph (not flagged; history). The removed copy, having no gene, would have stayed in the graph regardless of expression, so removing
it also removes a glycine sink from brain cells that has no enzyme there.

One source for the enzyme's activity (UniProt) beside the model; a second was not sought, because the question is
whether to keep an exact duplicate, not whether the step exists.

**4. Confidence.** High.

**5. Moot or conditional.** Not moot (group 1; glycine is on the list). Untouched by Nos. 2 to 4.

**6. For the owner beyond confirming.** Nothing. (The twin sits in the cytosol where UniProt says mitochondrion;
that is the same in both releases and is not this question.)

---

## 23. Item 21 transmitter and calcium record: R19

**1. The question.** "MAR12264, and MAR10119's joined gene rule"

**2. Recommended answer.** **Keep removed, and accept the joined gene rule `SLC10A1 or SLC10A2` on MAR10119:
option (i).**

**3. Reasoning and evidence.**

- The two reactions were the identical equation, `2 Na+ + hyocholic acid` from outside to cytosol; only the gene
  rules differed, and v2.1.1's joined rule holds exactly the genes the pair held between them. No gene gains or
  loses the step.
- UniProt Q14973 (SLC10A1) and Q12908 (SLC10A2), saved row: 2 Na+ per bile acid on every listed substrate;
  "taurohyocholate(out) + 2 Na(+)(out) = taurohyocholate(in) + 2 Na(+)(in)" is listed for SLC10A1 (by similarity);
  hyocholate itself for neither. So the sodium number has a source and the substrate, for both genes, rests on the
  model's annotation and on substrate class. That weakness is the same before and after the merge; option (ii)
  would not cure it, it would only keep two copies.
- *In brain.* Neither carrier is there: SLC10A1 0.46 TPM and SLC10A2 0.0 on the held base graph, neither flagged
  (history). They are the liver and ileum bile-acid carriers. The reaction reaches the sodium node by name only.

One source (UniProt) beside the model; the reactions' own citations (PMID 17404808, 19498215) are listed in the
record as unread and were not read here, since the choice does not turn on them.

**4. Confidence.** High that one reaction with the joined rule is right. Low that either gene carries unconjugated
hyocholic acid in particular (not shown by anything read); that doubt is not what is asked.

**5. Moot or conditional.** Not moot (group 1, with MAR10119 a changed reaction). Untouched by Nos. 2 to 4.

**6. For the owner beyond confirming.** Nothing.

---

## Summary

| No. | label | recommended answer | confidence |
|---|---|---|---|
| 10 | L1 | A narrowed (b): add 5-HTP, L-DOPA and choline for step (3), not tyrosine or tryptophan, not the quinones; if a listed option is wanted, (b). Choline is in by distance from the transmitter though its name, like tyrosine's, brings in unrelated chemistry (MAR08441). L1 changes nothing in `NEVER_CURRENCY_NAMES` (No. 11 proposes one name for it). Adds MAR07634 and MAR08441, both already read | moderate |
| 11 | unlabelled (beta-alanine) | Yes, it belongs on the transmitter list (`NEVER_CURRENCY_NAMES`) by taurine's test; changes nothing step (3) reads (only MAR00087, already R110) | moderate |
| 12 | U1 | "Upstream's form" is v2.1.1 as tagged; for a reaction being ruled one by one, 1177's form may be read and put beside it as an option that needs its own sources | high / moderate |
| 13 | R1-R7 | Keep removed, each of MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314, MAR01396 (option (i)) | high |
| 14 | R8 | MAR00052 (group 2) keep removed; MAR07634 restore corrected as an exchange, `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, no ATP, gene owed; second choice the plain `5-HTP[c] <=> 5-HTP[e]` (pull request 1177's form, leans on U1, simplifies an obligatory exchanger); failing both (iii-a) delete; not (iii-b). Held before the rebuild by finding F1, not by No. 1 | high / low to moderate |
| 15 | R9 | Option (i): 3 Na+ : 2 Cl- : 1 GABA, MAR09604 stays removed; inward only | moderate |
| 16 | R10 | Option (i): 3 Na+ : 2 Cl- : 1 betaine, MAR09603 stays removed; inward only | moderate (a little below No. 15: no human measurement for betaine) |
| 17 | R9, R10 (addition) | One statement of the step: keep the Human-GEM pair, leave Reactome 352029 out (the importer makes Reactome's ligand set its own node, not GABA or betaine; leaving 352029 out needs new engineering); conditional on the rebuild's graph; the same pattern exists for GAT1-3 and is reported, not answered | moderate / moderate |
| 18 | R11-R14 | Keep removed, each of MAR00094, MAR07667, MAR01636, MAR08930 (option (i)) | high |
| 19 | R15 | Keep removed, MAR06989 (option (i)); twin at 2 Na+ | high |
| 20 | R16 | MAR01444 keep removed (option (i)); the sodium mode has one source for and one against; (iii) optional later through MAR05429's gene rule (1177's form); MAR08892 adopt, proton exported | moderate / high |
| 21 | R17 | Keep removed, MAR07629 (option (i)); PMCA is 1 Ca2+ per ATP on two sources | high |
| 22 | R18 | Keep removed, MAR09941 (option (i)) | high |
| 23 | R19 | Keep removed, MAR12264, and accept `SLC10A1 or SLC10A2` on MAR10119 (option (i)) | high |

---

## Corrections after verification round 1

Made on 8 December 2026 on Fable 5.2 (`claude-fable-5-2`), against `B_item21_L_U_R.verify_round1.md`. Each finding
was re-checked at its source before the answer was changed; what was re-opened is in
`B_item21_L_U_R.fix_round1.progress.md`, pages read in this round are in `B_fix1_pages/`, and the answers as first
written are kept as `B_item21_L_U_R.before_fix_round1.md`. All thirteen findings (three blocking, ten minor; fourteen rows below, No. 10's two points being separate rows)
were found to be real; none is disputed. One is made more exact (No. 17, below). Nothing is ruled, recorded or committed.

According to PubMed (connector, `get_article_metadata`, 8 December 2026), the abstracts re-read or newly read in this
round are: Matskevitch 1999 ([DOI](https://doi.org/10.1074/jbc.274.24.16709)), Rasola 1995
([DOI](https://doi.org/10.1016/0014-5793(95)01052-g)), Adams 2001 ([DOI](https://doi.org/10.1021/bi010191y)), Tiedje
2010 ([DOI](https://doi.org/10.1016/j.neuint.2010.06.001)), Gomes and Soares-da-Silva 1999
([DOI](https://doi.org/10.1016/s0006-8993(99)01387-6)), Grishin and Caplan 1998
([DOI](https://doi.org/10.1074/jbc.273.43.27772)), Eskandari 1997 ([DOI](https://doi.org/10.1074/jbc.272.43.27230)),
Wang 1999 ([DOI](https://doi.org/10.1074/jbc.274.21.14875)), and, new, Meier 2002
([DOI](https://doi.org/10.1093/emboj/21.4.580)), Simmons-Willis 2002 ([DOI](https://doi.org/10.1042/BJ20020841))
and Chiotellis 2014 ([DOI](https://doi.org/10.1021/mp500312t)); the last two were read and are not relied on.

| # | finding (severity, No.) | re-checked at | correction |
|---|---|---|---|
| 1 | Blocking, No. 14: the plain form is not the carrier named; system L is an obligatory exchanger; the exchange form was neither recommended nor mentioned | My saved UniProt page for Q01650 ("Functions as an obligatory amino acid antiporter ..."); held v2.1.1 file, MAR06859 (`L-dopa[e] + leucine[c] -> L-dopa[c] + leucine[e]`, SLC7A5 and SLC3A2); `6d540fec`, MAR07634 (the plain form); a second source read for the mechanism, Meier 2002 (PMID 11847106, abstract: "obligatory amino acid exchange with 1:1 stoichiometry") | **The recommendation for MAR07634 is changed** to the exchange form, `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, gene owed. The plain form is now the second choice, said to be pull request 1177's, to lean on U1 and to simplify an obligatory exchanger, with the reason that would have to be recorded if it is chosen. What the exchange form does not rest on is stated (uptake only measured, no gene named, leucine and the reversible arrow are choices, Human-GEM itself writes this carrier both ways). Confidence on the form lowered from moderate to low to moderate. Sections 2, 3, 4 and 6 of No. 14, the header paragraph, No. 12 sections 3 and 6, and the summary row. "MAR00052 keep removed" and the fallback (iii-a) are unchanged |
| 2 | Blocking, No. 14 section 5 and the title: MAR00052 is group 2 | Record lines 121, 171 and 738; sheet line 199 | Section 5 restated on finding F1; "No. 1's answer keeps group 1 with MAR00052" and "the removal of MAR00052 still forces the choice" removed; the title corrected; "(group 2)" added to the summary row |
| 3 | Blocking, No. 12: row text called the owner's wording | `origin/main`, row 9.151 | Section 3 now cites "Row 9.151's recorded step (1), which is the row's prose and not the owner's words" and quotes the owner's three quoted sentences of that passage separately; section 4 rests the confidence on the row |
| 4 | Minor, No. 15: Matskevitch's chloride line left out | PubMed, PMID 10358010 | The line "strictly Na+-dependent but only partially dependent on the presence of Cl-" added to section 3 with what it does and does not show; section 4 names it. Recommendation unchanged |
| 5 | Minor, No. 16: confidence the wrong way round | PubMed, PMIDs 7589472 and 10358010; saved UniProt row (betaine line "ECO:0000250|UniProtKB:P27799") | "the evidence is cleaner than GABA's" replaced by "thinner"; confidence changed from "moderate to high" to "moderate, a little below No. 15's"; the inference from GABA's human measurement to betaine is stated as an inference. Recommendation unchanged |
| 6 | Minor, No. 15 section 6 (2) and No. 17: species not given | Held base graph `nodes.parquet` (history): SLC6A12 19.83, SLC6A1 62.57 TPM | Both passages now say the localisation is mouse data and the human one is not shown; the human bulk ratio (about 1 to 3) is given beside the mouse figure and marked method- and species-dependent; No. 17's "a larger one" changed to "at least as large" |
| 7 | Minor, No. 17: the importer settles the open point; new engineering needed | `reactome_import.py` lines 297 to 301 and 554 to 566 and the signature of `import_reactome_layer` (`land-partD-1208`); held export, species 352007 | "was not read here" replaced by the reading: the set becomes `protein_entity` node `RCTE_352007`. **Made more exact than the finding:** the export does list the four members' ChEBI ids, under `bqbiol:hasPart`; the species has no ChEBI *identity*, and the parser reads ChEBI ids from the identity part only. A bullet says the recommended side needs a new way to omit a Reactome reaction. Confidence on which to keep raised from "low to moderate" to "moderate". Recommendation unchanged |
| 8 | Minor, No. 20: Adams 2001 speaks against the sodium mode | PubMed, PMID 11341842 | Quoted ("revealed inhibitory effects of Na(+)", "It differs from Na,K-ATPase in cation dependence"); "So the removal does drop something real" changed to "may drop", with one source for and one against recorded as a disagreement; the MAR05429 route marked weaker; section 5 corrected ("can equally be proposed on Grishin 1998 alone" now adds "with Adams 2001 against it"). Recommendation unchanged, and strengthened |
| 9 | Minor, No. 20: quotation dropped a parenthesis | Saved UniProt row `7edc2e0966f4bdda.txt` | Quotation now reads in full, with "(PubMed:29391451)" and the closing "(at protein level)" |
| 10 | Minor, No. 11: "Two sources agree" overcounts | PubMed, PMID 20540981; saved UniProt row, Q9H598 | Section 4 now says one source for the receptor action and one, by similarity, for the vesicular carrier, and that no second source for the receptor action was read |
| 11 | Minor, No. 10 (1): `NEVER_CURRENCY_NAMES` wording against No. 11 | The two answers read together | No. 10's delegation bullet and both summary rows now say L1 changes nothing in that list and No. 11 separately proposes one name for it |
| 12 | Minor, No. 10 (2): the reason for leaving out tyrosine and tryptophan applies to choline | Held v2.1.1 file, MAR08441 (`choline[m] + ubiquinone[m] -> betaine aldehyde[m] + ubiquinol[m]`, CHDH) | A bullet says so: the three-name list is uniform on distance from the transmitter (one enzyme step) and not on "the name brings in unrelated chemistry"; a list uniform on both is 5-HTP and L-DOPA only; section 4 names that as a third way the answer could go. Recommendation unchanged |
| 13 | Minor, No. 12: 1177 was read before U1 is answered; the session should point the owner to the disclosure | The answers file | The header paragraph and No. 12 section 6 now say in bold or in terms that the owner has not answered U1 and that the session should point the owner there; section 6 lists what falls away if the owner answers "do not read 1177" |
| 14 | Minor, No. 18 (and Nos. 19, 20): licence of the Journal of Biological Chemistry abstracts unverified with no routes listed | Crossref records read with `experiments/read_public_page.py`: Wang 1999 (the verifier's page re-opened), Eskandari 1997 and Grishin 1998 (new, `B_fix1_pages/a983c6da195c6747.txt`, `1b0d524e49492f14.txt`), and Matskevitch 1999 as well (`98002ea7e36bbe45.txt`, read on the third request after two 429 answers) | The licence table now gives CC BY 4.0 for the version of record of all four from Crossref's publisher-deposited field, with dates, agreeing with Europe PMC's field; it says the article page's own licence line was not read and gives the address. The three draft bibliography notes are corrected to match |

Also changed, not asked by a finding: in No. 14 "uptake was the same without sodium" now reads "L-DOPA uptake",
which is what Gomes 1999's abstract measured without sodium; a draft bibliography entry for Meier 2002 was added to `B_item21_L_U_R.bib`
(fields from the PubMed record, confirmed against Europe PMC, `B_fix1_pages/3aeb7839e68341e7.txt`), and the licence
table gained its row. The earlier `.bib` is kept as `B_item21_L_U_R.before_fix_round1.bib`.

Reading notes for this round: no page carried text addressed to an AI assistant; no request was refused; Crossref
answered 429 twice (robots file, then the record) for one DOI and was read on the same host on the third request.
