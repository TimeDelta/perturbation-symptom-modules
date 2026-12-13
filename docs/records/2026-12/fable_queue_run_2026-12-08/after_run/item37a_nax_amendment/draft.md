# Draft of the recording owed to item 37a: what the sources show for Nax (8 December 2026)

Fable pass (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`), second run; the first stopped at the
usage limit after its step 4. Read-only in the repository: nothing was edited in any checkout. Read in the worktree
`/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208` (branch `file-queue-1208`, head
`cb96c447`). Progress log: `draft.progress.md` beside this file. No commit message is written here.

## 1. The text, for item 37a of `docs/preregistration.md`

One paragraph, in the form of the two amendments of 7 December 2026 (bold dated heading, run on in the item, ending
"Not built."), wrapped at 118. The wrapped copy is also in `work/amendment_wrapped.md`.

**Amended 8 December 2026: what the sources show for Nax, and the one choice that waits on the owner.** The pass the
amendment above names is filed, with its check and recheck (`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`;
where the recheck corrects the record, this text follows the recheck). The two sources, each read in full, are Noland
et al. 2022 (PMC8931054; the human channel in HEK293T cells, oocytes and Neuro-2a cells) and Matsumoto et al. 2015
(PMC4427406; the mouse channel in Neuro-2a and C6 cells, another laboratory). On permeability, neither gives a
permeability ratio for the wild-type channel. Noland et al.'s "non-selective among monovalent cations" is said of an
engineered triple mutant, NaX-QTT, made so that the pore conducts at all, and of the wild type they write that "future
studies are required to define the biophysical properties of wild-type channels". Matsumoto et al. give the sequence
"Na+ ≈ Li+ > Rb+ > Cs+" by current size, with potassium not tested and no ratios ("we could not measure precise
reversal potentials because the currents were very small"). On conduction at resting extracellular sodium, neither
shows it. Noland et al. "failed to reconstitute Na+-activated currents in cells expressing human NaX", and in their
structure the gate residues form a barrier "defining a nonconductive state". Matsumoto et al. measure a current at 160
and 190 mM that is half-maximal near 160 mM, see none on a step down ("No inward currents were observed when [Na+]o
was lowered from the control amount of 140 mM to 130 mM") and state "a threshold of ~150 mM". That is no measured
current at rest and not a measurement that the channel is closed at rest: Noland et al.'s wild-type channel gave no
current at any sodium concentration, which they suggest reflects a missing factor or pathway, and Matsumoto et al. do
not isolate a standing current at their 140 mM baseline. A third source stands beside the two: Salgado-Mozo et al.
2023 (PMID 37783507; rat supraoptic neurons, a third laboratory), whose abstract reports "a cell-autonomous increase
in Na+ conductance" on added sodium, "significantly reduced by shRNA-mediated knockdown of Scn7A expression". Two
further points rest on the article as posted on its corresponding author's site alone, read after the journal and two
other hosts refused, its licence not verified on a licence sentence: that the evoked current reverses near the sodium
equilibrium potential, and that the paper measures no Nax current at baseline. Whether that copy may be read is put to
the owner (No. 70 of the question sheet named below), and the choice below does not rest on it. A fourth line, held as
abstracts only and contested (Grob et al. 2004, PMID 15102913; Tremblay et al. 2011, PMID 21084682; rat median
preoptic neurons), is the only one that reports a standing sodium leak. It ties the leak to Nax by co-labelling
without a knockdown and Matsumoto et al. report no Nax signal in that nucleus, so nothing is asserted from it. What
the record states for the build, under the test the session's brief set for the pass (no conductance edge where the
sources show no standing conductance at resting sodium, or are too weak to support one): the node of Nax keeps its own
population and takes no conductance edge and no weight, flagged as sourced with no current at resting sodium shown in
any source read (option (c) of sheet No. 69). This stands on the threshold Matsumoto et al. state and on the brief's
rule for weak sources, not on a measurement of a closed channel. NALCN's class is not used, since its one support was
the sentence about the mutant. If an edge is ever built for Nax, the form the wild-type measurements support is the
sodium-only pore (Matsumoto et al.'s sequence, and the rat reversal potential held as above), against which stands the
mutant's non-selectivity. What stays open is one choice the test does not cover. The build gives its other gated pores
a conductance edge although they are closed at rest (the Nav, NMDA and nicotinic classes, and every single-ion pore
takes its ion's unit whatever gates it). Treated the same way, Nax would be a sodium pore gated by extracellular
sodium and carry the sodium-only unit (option (b) of sheet No. 69). Which of the two is built is the owner's question
and is not answered (the sheet is `docs/records/2026-12/owner_question_sheet_2026-12-08.md`). The owner's "built" of 7
December 2026 was given before the pass raised this choice and is not read as settling it, so what is built for Nax
waits on that answer. Not built.

**Where it goes.** Directly after the last line of the second amendment of 7 December 2026 and before "(vi) **A pore
catalyst is classed ...". The anchor, which occurs once in the worktree's copy (line 2910):

`stays as it was" (the reason a held build gave on 4 December 2026), is not used. Not built.`

The text starts on a new line after it, with no blank line (the item is one running paragraph).

**The heading says "Amended".** It follows the item's two existing headings. The addition does change what the 7
December amendment said would happen ("is built directly, without coming back to the owner first"), so "Amended" is
exact; if the session prefers "Added 8 December 2026", nothing else in the text changes.

## 2. Each source, how it was read, and the quotations kept

All 20 files of the pages folder match the pinned manifest (`sha256sum -c` against
`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages_manifest.tsv`, 8 December 2026). Quotations were checked
against the saved copy with tags stripped (`work/q.py` and a second script run in this pass). In the two Europe PMC
XMLs "Na+", "NaX" and "[Na+]o" carry superscript and subscript markup, which the quotations render as plain
characters, as the record does; no reference number falls inside any quotation kept here.

| Source | How read | Quotations kept in the text | Found in |
|---|---|---|---|
| Noland et al. 2022, Nat Commun 13:1416, PMID 35301303, PMC8931054 | full text (Europe PMC XML, and the PubMed connector); licence CC BY 4.0 on the article | "non-selective among monovalent cations"; "future studies are required to define the biophysical properties of wild-type channels"; "failed to reconstitute Na+-activated currents in cells expressing human NaX"; "defining a nonconductive state" | `b0789f1605c116e4.txt`, all four |
| Matsumoto et al. 2015, PLoS One 10(5):e0126109, PMID 25961826, PMC4427406 | full text (Europe PMC XML, and the connector); licence CC BY 4.0 on the article | "Na+ ≈ Li+ > Rb+ > Cs+"; "we could not measure precise reversal potentials because the currents were very small"; "No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to 130 mM"; "a threshold of ~150 mM" | `51afbe5f26349de8.txt`, all four |
| Salgado-Mozo et al. 2023, J Neurosci 43(49):8306-8316, PMID 37783507, PMC10711705 | abstract in the saved Europe PMC core record; full text only in the PDF on the corresponding author's site, licence not verified on a licence sentence (Europe PMC and Crossref metadata give CC BY-NC-SA) | "a cell-autonomous increase in Na+ conductance"; "significantly reduced by shRNA-mediated knockdown of Scn7A expression" (both from the abstract) | `69aa8fa3f595fe29.txt` |
| Grob et al. 2004, PMID 15102913; Tremblay et al. 2011, PMID 21084682 | abstracts only | none | (their abstracts are in `d10b1df509b2df5f.txt` and `97acd1be6472e7e9.txt`) |

Statements in the text that are not quotations, and where each stands:

- "half-maximal near 160 mM": the XML has "the half maximums of the curves for N2a-Mf1, C6Mf4, and C6M16 were 159.8,
  161.4, and 160.4". "a current at 160 and 190 mM": "When the "high Na+ solution" ([Na+]o = 160 and 190 mM) was
  applied to the cells, inward currents were observed".
- "which they suggest reflects a missing factor or pathway": Noland et al., "speculate that the described Na+-sensing
  mechanism must be contributed by an exogenous factor or pathway".
- "Matsumoto et al. do not isolate a standing current at their 140 mM baseline": the absence of any such measurement
  in the saved XML ("holding current" and "outward" do not occur). The record's sentence that the 140 mM current "is
  the zero from which the evoked currents are measured" is the pass's reading (recheck 3.7) and is not used.
- "Matsumoto et al. report no Nax signal in that nucleus": "We did not detect any Nax signals in the MnPO in the rat
  or mouse brain (S4 Fig)". The legend of S4 Fig reads the other way and the record reads it as a slip (record
  section 2; recheck 3.2); the text does not rest on that reading beyond "contested".
- **What rests on the author-site PDF alone** (`44df0f63523f6263.pdf`), and is marked so in the text: that the evoked
  current reverses near the sodium equilibrium potential (PDF: "an ERev of 17.5 ± 2.5 mV ... a value equivalent to
  ENa under our conditions (19.9 mV ...)", the signs restored as the record declares), that the paper measures no Nax
  current at baseline (an absence in the full text), and the bracket "and the rat reversal potential held as above"
  in the sentence on the sodium-only form. Nothing else in the text needs the PDF. If the owner answers No. 70
  against reading that copy, those three clauses go and the rest stands.
- **The two-source claim** is Noland et al. 2022 and Matsumoto et al. 2015, both read in full with the licence on the
  article. The statement of what the record gives for the build cites those two and the brief's test only.

## 3. Keys in `docs/references.bib`

None. The worktree's `docs/references.bib` has no entry for any of the works (searched by first author and by PMID).
The text therefore cites by PMCID or PMID. The record's section 11 proposes eight entries (`noland2022structure`,
`matsumoto2015channel`, `salgadomozo2023nax`, `hiyama2024brain`, `tremblay2011neuronal`, `grob2004specific`,
`hiyama2013endothelin`, `gautron2001genetic`); they are still owed, and when they are added the citations in the
text can take the keys.

## 4. Phrases that rest on reading the owner

1. "The owner's "built" of 7 December 2026 was given before the pass raised this choice and is not read as settling
   it, so what is built for Nax waits on that answer." The registered text of 7 December says the class the pass
   supports "is built directly, without coming back to the owner first". This addition reads "built" as not covering
   a choice the pass itself brought back, on the check's caution ("the session should not read 'built' as closing
   7.3"). The owner has not said so.
2. The heading's "the one choice that waits on the owner", and "Which of the two is built is the owner's question":
   the same reading.
3. "under the test the session's brief set for the pass": the test is the session's wording of the owner's "option d.
   physiology first not continuity", not the owner's words. The text names it as the brief's so that it is not taken
   for a ruling.
4. "NALCN's class is not used": already registered on 7 December from "physiology first not continuity"; repeated
   here with the pass's reason.
5. "Whether that copy may be read is put to the owner (No. 70 ...)": the text keeps two clauses from the author-site
   copy while that question is open. That is a reading of the rule "A refusal by the site is respected" (an author's
   own posting is not a cache or mirror of the refusing site), which the owner has not ruled on.
6. "The two sources": that the 7 December amendment's "both sources" means Noland et al. 2022 and the second source
   the pass chose, Matsumoto et al. 2015.

Nos. 69 and 70 are not among the owner's answers of 8 December 2026 (the sheet's last section covers Nos. 1 to 4 and
sends 5 to 36 to Fable; "Nos. 37 to 210 are not answered yet"), and the owner's other answers of that day
(`questions1207/owner_answers_1208.md`, read in full by the first run and searched again) say nothing of Nax, SCN7A,
pores or item 37a. Nothing is quoted from that file.

## 5. Other texts

### 5.1 Changes with this recording

| File | Where | Change | Why |
|---|---|---|---|
| `configs/study_sheet_diagrams.json` | diagram `88631e83-33d4`, "Membrane potential, as decided (9.112, 9.113)", the only entry whose `items` list "37a" (fingerprint `item:37a` `c8f429c8...`, checked 2026-12-08 at `26e4976f`) | check and re-stamp; no change to the diagram | the item's text changes, so `tests/test_study_sheet_diagrams_current.py` fails until the stamp is renewed. The diagram's one line on the item, "Pore populations (item 37a): one node and one unit per co-assembled population, from a curated same-pore table", stays true while No. 69 is open; under option (c) Nax would be a population without a unit, which is for the ruling's turn |
| Generated pages | `docs/status.md`, `docs/registered_core.md`, `docs/file_index.md` and the others the generators write | regenerate after the commit | the usual step after a change to the registration |
| `mechanistic_pathway_learning/graph/membrane_potential.py` | lines 448 to 453 on the worktree (the same on `main`) | see below; the session's choice whether in this commit or noted as stale in it | the comment gives Noland et al.'s sentence as support for the NALCN class, and the recording states that the sentence is about the mutant. The record's section 9 item 4 says this sentence "is stale already and is independent of" the build. The code rule asks that a corrected claim's comments be corrected in the same turn or the staleness recorded. A change to this file also changes its fingerprint for the same diagram |

Old (lines 449 to 450, in part):

```
# takes the NALCN class through the curated reaction MAR_SODIUM_LEAK it shares with NALCN, which is consistent with
# Noland et al. 2022 (PMC8931054) finding the Nax construct "non-selective among monovalent cations". Since 23 November
```

New:

```
# takes the NALCN class through the curated reaction MAR_SODIUM_LEAK it shares with NALCN. Until 8 December 2026 this
# comment gave Noland et al. 2022 (PMC8931054), "non-selective among monovalent cations", as consistent with that; the
# words are said of an engineered mutant, NaX-QTT, and the paper reports no current from the wild-type channel
# (docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md, section 1.2). Since 23 November
```

The lines after it ("2026 that choice is no longer the registered one ... on the current build SCN7A still takes the
NALCN class as described here.") stay true and are not changed.

### 5.2 Checked, no change needed

- `docs/open_decisions.md`: no row names Nax, SCN7A or `MAR_NAX_SODIUM` (0 matches each). The three rows that name
  37a (9.129, 9.132, 9.151) do so for other parts of it and say nothing this recording makes untrue. No ruling is
  taken here, so no row is owed; the open choice is No. 69 of the sheet.
- `configs/decision_status.json`: no entry names Nax; its two "37a" strings are inside row hashes.
- `configs/registered_rules.json`: no value for Nax, the sodium leak or NALCN; nothing registered changes, so the
  session's commit needs no change to this file.
- `docs/study_sheet.md`: no mention of Nax, SCN7A, NALCN or a sodium leak in the prose; no passage entry lists 37a.
- `docs/research_summary.md`, `docs/exploration_queue.md`, `docs/status.md`: no mention.
- `docs/membrane_potential_constants.md` line 603 ("The NALCN class also reaches `MAR_SODIUM_LEAK`, which SCN7A
  shares with NALCN, until 37a's split of SCN7A out of it is built"): true as it stands.
- `docs/preregistration.md`, item 37a (v) ("with its conductance flagged") and item 37i (lines 3183 to 3187,
  "PROTEIN:SCN7A catalyses `MAR_SODIUM_LEAK`, so these edges were acting on the sodium leak"): both describe the
  graph as it is and stay.
- `docs/item37_rulings_draft_2026-11-13.md` lines 348 to 349 and 789 to 790: a dated draft of the rulings, kept.
- The 7 December amendment's sentence "is built directly, without coming back to the owner first" stays as it was
  written; the addition beside it says what happened next. Changing it in place would need the owner's word.

### 5.3 Owed to the build only (the record's section 9), not changed by this recording

On the held branch `worktree-agent-abd4b2171043eaba3` unless `main` is named: `experiments/build_neuronal_graph_variant.py`
(the `MAR_NAX_SODIUM` node's `pore_class="NALCN"` and note, the comment above `POPULATION_SPLITS`, the display name
"sodium leak into the cytosol through Nax (SCN7A)", and the comment "NALCN and the atypical SCN7A are a leak", which
is at line 278 on `main`; the display name is sheet No. 176); the branch's part of the Nax comment in
`membrane_potential.py` ("is GIVEN the NALCN class by the split's row ..."); the branch's Nax paragraph in
`docs/membrane_potential_constants.md`; `tests/test_item37a_structure.py::test_nax_keeps_the_nalcn_weight_it_carried_flagged_and_waiting_on_p1`;
and the searches of section 9 item 7. One engineering point from the record: removing the class alone builds option
(b), since a node without a class takes the single-ion sodium weight, so option (c) needs its own mechanism.

## 6. Corrections owed to the filed record (the recheck's 3.1 to 3.8, none applied)

The text above already follows each; the filed record does not.

| Recheck | Passage of the record | Correction owed | Bears on the recording? |
|---|---|---|---|
| 3.1 | 7.1 item 3 (iii) and 7.3: the driving-force reading carried to "the 147 mM baseline" | the parallel I-V curves are from isolated cells at a 60 mM baseline; the knockdown was in slices from 147 mM; that the Scn7a-dependent conductance is open at 147 mM is the pass's inference | no: the text does not carry the driving-force reading. It bears on how No. 69 is put to the owner |
| 3.2 | section 2 and the bib note of `matsumoto2015channel`: the legend sentence called the Correction's | the same sentence is in the original article's S4 Fig legend, in the saved XML; the Correction replaced the image only | no: the text says only that Matsumoto et al. report no signal |
| 3.3 | section 3, "Everything in this record that rests on the PDF alone" | four places are missing, among them section 10's clause "that reverses at the sodium equilibrium potential" | yes: the text marks that clause as resting on the author-site copy |
| 3.4 | 7.2, "By the test the brief sets ..., finding 3 gives" | the choice stands on Matsumoto et al.'s stated threshold and on the brief's rule for weak sources, in that order, not on a finding that says it is not a measurement | yes: the text says so |
| 3.5 | section 5: "`data/raw/` is not present in the worktree" | it is `data/raw/hpa/` that is absent | no |
| 3.6 | section 12: Tremblay et al. 2011, "no full-text route was tried" | name the route in its saved record and the publisher's robots refusal of 8 December 2026, with `https://doi.org/10.1152/jn.00417.2010` for the owner | no: the text holds that line as abstracts only |
| 3.7 | 2.1: "The current at the basal 140 mM is the zero from which the evoked currents are measured" | mark as the pass's reading of the method | yes: the text says only that no standing current is isolated |
| 3.8 | lines 258, 387 and 556 unwrapped; the sidecar of `c5a8fe3673543275.txt` names a scratch path; section 10 states option (c) flatly and ends "Built directly" | wrap; note or regenerate the sidecar; section 10's wording is superseded by the text above and should say that 7.3 is open and nothing is built | yes: the text ends on the open question and "Not built." |

Section 10's offered wording against the corrected sections, sentence by sentence: the Noland sentence, the
Matsumoto sentence (already corrected by the fix to "no response to a step from 140 down to 130 mM ... they do not
isolate a standing current at 140 mM") and the two "no source read" statements hold. Changed here: "a closed pore in
the structure" is given in the paper's words; the Salgado-Mozo sentence is split into what the abstract carries and
what the author-site copy alone carries; "So `MAR_NAX_SODIUM` takes no conductance edge" becomes what the record
states under the brief's test, with its two grounds; "Built directly (the owner, 7 December 2026, answer 7:
"built")" is removed and replaced by the open question and "Not built."

## 7. What this pass did not do

No source was fetched; nothing new was read outside the repository and the saved pages. The owner's rulings were not
extended. The figures of Noland et al.'s Fig. 3f (sheet No. 175), the display name (No. 176) and the licence address
(No. 204) are untouched by the text. No permission request was made and none went unanswered; no text addressed to an
AI assistant was met.
