# Item 37a, the Nax recording: settled text (8 December 2026)

Settled on Fable (Fable 5.2, `claude-fable-5-2`). Read-only in the worktree `land-partD-1208` (branch
`file-queue-1208`, head `a317d31f`); nothing in any checkout was edited. Progress log: `final.progress.md` beside
this file. Working files: `work_final/` (the text wrapped and unwrapped, the comment's old and new text, `q.py`).
No commit message is written here.

## 1. The amendment text

Insert as a new paragraph directly after the line of `docs/preregistration.md` that ends the 7 December second
amendment (anchor, occurs once): `stays as it was" (the reason a held build gave on 4 December 2026), is not used. Not built.`

**Added 8 December 2026: what the sources show for Nax, and the choice about what is built that waits on the owner.**
The pass the amendment above names is filed, with its check and recheck
(`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`; where the recheck corrects the record this text follows
the recheck, and the wording the record's section 10 offers is not used). The two sources, each read in full text
(supplementary files not read), are Noland et al. 2022 (PMC8931054; the human channel in HEK293T cells, oocytes and
Neuro-2a cells) and Matsumoto et al. 2015 (PMC4427406; the mouse channel in Neuro-2a and C6 cells, another
laboratory). On permeability, neither gives a permeability ratio for the wild-type channel. Noland et al.'s
"non-selective among monovalent cations" is said of an engineered triple mutant, NaX-QTT, made so that the pore
conducts at all (its ratios are drawn in their Fig. 3f and are not held), and of the wild type they write that "future
studies are required to define the biophysical properties of wild-type channels". Matsumoto et al. give the sequence
"Na+ ≈ Li+ > Rb+ > Cs+" by current size, with potassium not tested and no ratios ("we could not measure precise
reversal potentials because the currents were very small"). On conduction at resting extracellular sodium, neither
measures it. Noland et al. "failed to reconstitute Na+-activated currents in cells expressing human NaX", and in their
structure the gate residues form a barrier "defining a nonconductive state". Matsumoto et al. measure a current at 160
and 190 mM that is half-maximal near 160 mM, see none on a step down ("No inward currents were observed when [Na+]o
was lowered from the control amount of 140 mM to 130 mM") and restate, citing their laboratory's first report (Hiyama
et al. 2002, PMID 11992118, not read), "a threshold of ~150 mM". Both papers also restate, from that laboratory's
Hiyama et al. 2013 (PMID 23541371, held as an abstract only), that endothelin signalling brings the opening into the
physiological range (Matsumoto et al.: "A certain level of endothelins (ETs) has been shown to activate Nax under
physiological [Na+]o conditions"); neither measures it. That is no measured current at rest and not a measurement that
the channel is closed at rest: Noland et al.'s wild-type channel gave no current attributable to it under any
condition tried (sodium stepped from 140 to 190 mM), and they "speculate that the described Na+-sensing mechanism must
be contributed by an exogenous factor or pathway"; Matsumoto et al. do not isolate a standing current at their 140 mM
baseline. A third source stands beside the two: Salgado-Mozo et al. 2023 (PMID 37783507; rat supraoptic neurons, a
third laboratory), whose abstract reports "a cell-autonomous increase in Na+ conductance" on added sodium and that the
evoked current was "significantly reduced by shRNA-mediated knockdown of Scn7A expression"; the abstract speaks only
of the response to added sodium. The article itself was read only as posted on its corresponding author's site, after
the journal and two other hosts refused, its licence not verified on a licence sentence; whether that copy may be read
is put to the owner (No. 70 of the question sheet named below), and nothing in this text rests on it. A fourth line,
held as abstracts only and contested (Grob et al. 2004, PMID 15102913; Tremblay et al. 2011, PMID 21084682; rat median
preoptic neurons), is the only one that reports a standing sodium leak. Its abstracts tie the leak to Nax by
expression and labelling and mention no knockdown, and Matsumoto et al. write that they "did not detect any Nax
signals in the MnPO in the rat or mouse brain" (the legend of their S4 Fig is worded the other way; the record's
section 2 and the recheck's 3.2 hold how it reads), so nothing is asserted from it. What the record states for the
build, under the test the session's brief set for the pass (no conductance edge where the sources show Nax does not
carry a standing conductance at resting sodium, or are too weak to support any conductance): the node of Nax would
keep its own population and take no conductance edge and no weight, flagged as sourced with no current at resting
sodium shown in any source read (option (c) of No. 69 of `docs/records/2026-12/owner_question_sheet_2026-12-08.md`).
That reading rests on the threshold Matsumoto et al. restate, on their half-maximal values near 160 mM and on the
brief's rule for weak sources, not on a measurement of a closed channel. NALCN's class is not used under either
option, since its one support was the sentence about the mutant. If an edge is built for Nax, under option (b) below
or later, what the wild-type measurements give for its form is Matsumoto et al.'s sequence, in which rubidium and
caesium also pass ("Nax passed certain amounts of Rb+ and Cs+") and potassium was not tested, and the rat abstract's
"Na+ conductance"; against a sodium-only reading stands the mutant's non-selectivity (Noland et al.: "This finding
challenges prior suggestions that NaX is Na+-selective"). No source read gives the potassium permeability of a
wild-type channel. What stays open is the choice the test does not cover. Item 37's build as coded
(`pores_and_clamped_pools`, which no graph carries yet) gives its other gated pores a conductance edge although they
are closed at rest (the Nav, NMDA and nicotinic classes; and every single-ion pore takes its ion's unit whatever gates
it). Treated the same way, Nax would be a sodium pore gated by extracellular sodium (and, in the line of Matsumoto et
al.'s laboratory, by endothelin-3) and carry the sodium-only unit (option (b) of No. 69). Option (c) would leave one
population without the weight of part (iv) and the counted unit of part (vii), which the amendment above foresaw ("or
its having no conductance edge"). Which of the two is built is the owner's question and is not answered. The owner's
"built" of 7 December 2026 was given before the pass raised this choice and is not read as settling it, so what is
built for Nax waits on that answer. Not built.

Mechanical checks (run 8 December 2026 on the worktree): the anchor occurs once; the text is 54 lines, longest 118
characters (the neighbouring lines run to 119); one pair of `**`, both on the heading line; backticks paired; no line
starts with a markdown list, quote or table sign; the word the brief bans does not occur. Each of its 16 quotations
was found in the saved pages (`b0789f1605c116e4.txt`, `51afbe5f26349de8.txt`, `69aa8fa3f595fe29.txt`) once XML or
HTML markup is removed; none has a reference number inside it.

## 2. What changed from the draft, by finding

Sources check:
1. Endothelin not mentioned (blocking): applied. Both saved XMLs carry it (Matsumoto et al., citing their references
   18 and 40; Noland et al., reference 17 = Hiyama et al. 2013). A sentence is added, and option (b)'s gate names
   endothelin-3.
2. The sodium-only sentence (blocking): applied. Matsumoto et al.'s own words on rubidium and caesium are quoted,
   potassium not tested is said, the rat reversal potential is gone with the author-site clauses (registration 2),
   and Noland et al.'s sentence against sodium selectivity is quoted.
3. The threshold is the Introduction's, cited to Hiyama et al. 2002, not read: applied ("restate, citing ...").
4. "at any sodium concentration": applied ("under any condition tried (sodium stepped from 140 to 190 mM)").
5. "suggest" for "speculate": applied, as a quotation.
6. "read in full": applied ("in full text (supplementary files not read)"; the mutant's ratios not held).
7. The fourth line's ground: applied (expression and labelling, no knockdown mentioned; the S4 legend).
8. The abstract's subject: applied (the evoked current was reduced).
9. Bibliography keys: rejected as a change to the text (no entry exists to cite); the entries stay owed.
10. Placing before No. 69 is answered: applied as a named reading of the owner and a dated note for the sheet.
11. The brief's test: applied, in the brief's words.
12. Markup in quotations: no change to the text; owed to the record's note after section 4.

Registration check:
1. The recording ahead of No. 69 (blocking): applied as above; the text is shown to the owner before any commit.
2. The clauses resting on the author-site copy alone (blocking): applied; both clauses and the bracket are out.
3. Indicative wording leaning to option (c): applied ("would keep", "That reading rests on", "If an edge is built
   ... under option (b) below or later", the heading).
4. "The build gives its other gated pores ...": applied (item 37's build as coded, `pores_and_clamped_pools`, which
   no graph carries; parts (iv) and (vii)).
5. The S4 legend: applied with 7 above.
6. "Amended" in the heading: applied, "Added" (lines 1531 and 2727 are the file's form for an addition without a
   ruling).
7. Four registry entries, not one, go stale with the comment edit: applied (section 4).
8. A decision row: rejected. No ruling is taken, row 9.132 did not take the 7 December pass either, and an addition
   there would be one more reading of the owner. It stays the session's choice.
9. The session's "Still open" note omits Nax: applied as a text for the session to correct (scratch, not on `main`).
10. Short answer 4 of the record: applied as a correction owed.

## 3. Phrases that rest on reading the owner

See the structured result (`owner_readings`); six in all, the first being that an interim recording may go in before
No. 69 is answered.

## 4. Other texts

- `mechanistic_pathway_learning/graph/membrane_potential.py`, lines 449-450 (old text occurs once): the comment's
  "which is consistent with Noland et al. 2022 ..." is corrected (old and new in `work_final/mp_old.txt` and
  `mp_new.txt`). The file is depicted by four registry entries, fingerprinted whole.
- `docs/records/2026-12/owner_question_sheet_2026-12-08.md`, No. 69, "Note for this sheet" (occurs once): a dated
  addition if the text lands before No. 69 is answered.
- `owner_answers_1208.md` in the session's scratch (`questions1207/`), "Still open": add Nax (No. 69, from P3).
- Generated pages: regenerate in their own commit.
- No change: `docs/open_decisions.md`, `configs/registered_rules.json`, `configs/decision_status.json`,
  `docs/study_sheet.md`, `docs/research_summary.md`, `docs/exploration_queue.md`,
  `docs/membrane_potential_constants.md` line 603, the rest of item 37a and item 37i, the rulings draft of 13
  November. (`grep -i nax` matches in the decision log and the queue are "ganaxolone".)

Registry entries to check and re-stamp: `88631e83-33d4` (the only one listing item 37a) in any case; with the
comment edit also `236f9823-56fb`, `7d950678-d77c` and passage `mtp7zsmsxgy.37074`.

## 5. Corrections owed to the filed record (none applied by any pass)

The recheck's 3.1 to 3.8, and from this round: section 2.1 (the threshold sentence is the Introduction's, cited to
reference 12, Hiyama et al. 2002, not read; the abstract has "a gating threshold of ~150 mM" without a reference);
section 7.1 item 3 (i) ("at any sodium concentration" to "under any condition tried (140 to 190 mM)"); section 7.1
item 2 and short answers 1 and 4 (the sodium-only support without Matsumoto et al.'s words on rubidium and caesium
and without section 3.2's caveat; short answer 4 states option (c) flatly, as section 10 does); the note after
section 4 (removed markup not declared); section 2.4 or 2.1 (Matsumoto et al.'s endothelin sentence cites their
references 18 and 40, the second, Unezaki et al. 2014, PMID 24730033, not read); the proposed bib note of
`matsumoto2015channel`.

## 6. Owed to the build

In the structured result (`owed_to_the_build`). Nothing is built until No. 69 is answered.
