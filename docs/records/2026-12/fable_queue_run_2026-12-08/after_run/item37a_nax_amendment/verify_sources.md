# Independent check of the draft recording for item 37a (Nax), against the sources

Fable pass (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`), 8 December 2026. Read-only in the
repository; nothing edited in any checkout. Progress log: `verify_sources.progress.md` beside this file. Scratch
scripts: `work/vq.py`, `work/salgado_vs.txt` (own `pdftotext` of the saved PDF). No commit message is written here.

No measurement on a graph is reported; this is a reading of saved sources and of repository text in the worktree
`land-partD-1208` (branch `file-queue-1208`).

## 1. What was checked and how

- All 28 files of `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages_manifest.tsv` hash-match their copies in
  `data/raw/public_pages/fable_queue_2026-12-08/nax_scn7a_pore_class_2026-12-08_pages/`.
- The ten quotations of the draft, in the saved copies:

| Quotation | Saved file | Result |
|---|---|---|
| "non-selective among monovalent cations" | `b0789f1605c116e4.txt` (Noland, XML) | byte-exact (abstract; said of NaX-QTT) |
| "future studies are required to define the biophysical properties of wild-type channels" | same | byte-exact; the dropped reference number 13 sits before the quotation, not inside |
| "failed to reconstitute Na+-activated currents in cells expressing human NaX" | same | exact once `<sup>`/`<sub>` markup is removed |
| "defining a nonconductive state" | same | byte-exact |
| "Na+ ≈ Li+ > Rb+ > Cs+" | `51afbe5f26349de8.txt` (Matsumoto, XML) | exact once markup is removed and `&gt;` unescaped |
| "we could not measure precise reversal potentials because the currents were very small" | same | byte-exact |
| "No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to 130 mM" | same | exact once markup is removed |
| "a threshold of ~150 mM" | same | byte-exact; see finding 2 for whose result it is |
| "a cell-autonomous increase in Na+ conductance" | `69aa8fa3f595fe29.txt` (Europe PMC core record, abstract) | exact once `<sup>` is removed |
| "significantly reduced by shRNA-mediated knockdown of Scn7A expression" | same | exact once `<i>` round Scn7A is removed |

  No reference number falls inside any of the ten. The record's note after section 4 declares dropped reference
  numbers; it does not declare removed markup (the recheck's table mentions "markup"), which is the only difference
  from byte-exact in five of the ten.
- Identifiers: PMC8931054 / PMID 35301303 (Noland), PMC4427406 / PMID 25961826 (Matsumoto), PMID 37783507
  (Salgado-Mozo), PMID 15102913 (Grob), PMID 21084682 (Tremblay) each agree with the saved Europe PMC core records.
- `docs/references.bib` in the worktree: no entry for any of the works (no match for noland, matsumoto2015, salgado,
  hiyama, tremblay2011, grob2004, gautron or the PMIDs). The draft uses no key, so no key is wrong; the entries are
  owed (finding 9).
- The owner: `owner_answers_1208.md` (94 lines) has no word on Nax, SCN7A, the sodium leak, No. 69 or No. 70. The
  sheet's answers section covers Nos. 1 to 4 and sends 5 to 36 to Fable ("Nos. 37 to 210 are not answered yet, except
  as section 5 states"). No. 69's options are labelled (c) and (b) as the draft gives them. No. 70 is the author-site
  question. The insert anchor occurs once in `docs/preregistration.md` (line 2910).

## 2. Findings

### Blocking

**1. Conduction at physiological sodium under endothelin is left out, and both named sources state it.** The draft
says "On conduction at resting extracellular sodium, neither shows it" and never mentions endothelin. Matsumoto et
al. (read in full) write: "A certain level of endothelins (ETs) has been shown to activate Nax under physiological
[Na+]o conditions [18, 40]", and Noland et al.: "Na+-sensitivity can be shifted into the physiological range (135–145
mM) through a mechanism involving the endothelin receptor" (reference 17 dropped). Both cite Hiyama et al. 2013, whose
abstract the record holds (section 2.4: "opened fully at a physiological [Na+]o (135-145 mM) with 1 nM ET-3"; abstract
only, same laboratory as Matsumoto). The record carries this as reason (ii) of finding 3 in 7.1 and in 7.3 ("and, in
the Noda laboratory's line, by endothelin-3"). The 7 December amendment asks exactly "whether it conducts at resting
extracellular sodium", so the draft is stronger than the record on the registered question. Neither paper measures
it; they restate it. Fix: add one sentence, for example: "Both papers restate, from the Noda laboratory's 2013 paper
held here as an abstract only (PMID 23541371), that endothelin signalling brings the opening into the physiological
range (Matsumoto et al.: "A certain level of endothelins (ETs) has been shown to activate Nax under physiological
[Na+]o conditions"); neither measures it." And in the option (b) sentence, "gated by extracellular sodium (and, in
that laboratory's line, by endothelin-3)".

**2. "the form the wild-type measurements support is the sodium-only pore (Matsumoto et al.'s sequence, ...)" is
stronger than Matsumoto et al. and than the record's own caveats.** Matsumoto et al. did not test potassium (the
draft says so earlier) and say of their own sequence: "Nax passed certain amounts of Rb+ and Cs+ (Fig 4B), while the
permeability of Nav for Rb+ and Cs+ was nearly negligible", "the relatively larger permeability to Rb+ and Cs+ in
Nax". A sequence without potassium, in which rubidium and caesium pass, does not tell a sodium-only pore from a
mixed-cation one; what separates the two units in the build is potassium. The other support, the rat reversal
potential, is from the author-site PDF alone, and the record's section 3.2 (the pass's own arithmetic) finds it
"does not exclude a non-selective pore at the 0.05 level" (12.5 mV for an equal-permeability pore against 17.5 ±
2.5 mV measured). The draft drops both caveats. If No. 70 is answered against the PDF, the drafter's note says "the
rest stands"; it would then stand on the sequence alone, which cannot carry it (the abstract's "increase in Na+
conductance" is all that remains). Fix: weaken to what the sources carry, for example: "If an edge is ever built for
Nax, the NALCN class has no source; the wild-type measurements call the current a sodium current (Matsumoto et al.'s
sequence, in which rubidium and caesium also pass and potassium was not tested; the rat reversal potential held as
above, which by the pass's arithmetic favours sodium selectivity without excluding a non-selective pore), and the
mutant's non-selectivity stands against that. No source read gives the potassium permeability of a wild-type
channel."

### Minor

**3. The "~150 mM" threshold is not a result of Matsumoto et al. 2015; it restates Hiyama et al. 2002, which was not
read.** In the saved XML the sentence is in the Introduction and ends "in vitro [12]"; reference 12 is Hiyama et al.
2002 (PMID 11992118; the record, section 2.4: "has no abstract in PubMed and was **not read**"). The abstract repeats
it without a reference ("a gating threshold of ~150 mM"). What the 2015 paper itself measures is the current at 160
and 190 mM, none on the step to 130 mM and half-maximal values near 160 mM. The draft's "and state "a threshold of
~150 mM"" is true as worded, but "This stands on the threshold Matsumoto et al. state" then rests the ground of
option (c) on an unread paper restated by its own laboratory (the 2013 abstract, "began to open when [Na+]o exceeded
~150 mM without ET-3", is the same laboratory again). Fix: "and restate, from their laboratory's 2002 report (not
read), "a threshold of ~150 mM""; and in the grounds sentence, "on the threshold Matsumoto et al. restate and their
own half-maximal value near 160 mM". Owed to the record too (section 2.1 calls it "the paper's framing sentence"
without saying it is cited to reference 12).

**4. "gave no current at any sodium concentration" (Noland et al.).** The steps tried were "from 140 to 190 mM" in
Neuro-2a cells, and currents were seen ("small and flickery inward currents") that cells expressing NaV1.7 also
showed. Fix: "gave no current attributable to the channel under any condition tried (sodium stepped from 140 to 190
mM)". The record's 7.1 (i) has the same "at any sodium concentration".

**5. "which they suggest reflects a missing factor or pathway".** Noland et al.'s verb is "speculate" ("speculate
that the described Na+-sensing mechanism must be contributed by an exogenous factor or pathway"). Fix: "which they
speculate".

**6. "each read in full".** The full text of each was read; the record lists as not read Noland et al.'s
supplementary files and the numbers of Fig. 3f, and the corrected S4 Fig image of Matsumoto et al. Fix: "each read
in full text (supplements not read)". Since the 7 December amendment asks for permeability, a clause that the
mutant's ratios are drawn in Fig. 3f and are not held would be exact.

**7. The fourth line: "It ties the leak to Nax by co-labelling without a knockdown".** Held from two abstracts. Grob
et al. 2004's abstract ties it by in situ hybridisation with a neuronal marker (expression in the nucleus, "might
represent the molecular basis"); Tremblay et al. 2011's by "A high correlation between the electrophysiological
recordings and immunofluorescent labeling". That no knockdown was done is an absence in abstracts, the full texts
unread. Fix: "The abstracts tie the leak to Nax by expression and labelling and report no knockdown". Also, the
sentence "Matsumoto et al. report no Nax signal in that nucleus" is byte-verifiable in the main text ("We did not
detect any Nax signals in the MnPO in the rat or mouse brain (S4 Fig)"), but the S4 Fig legend in the same saved XML
reads literally the other way (recheck 3.2); nothing is asserted from this line, so a pointer to the record suffices.

**8. The Salgado-Mozo abstract clause.** In the abstract it is "The Na+-evoked current" that "was ... significantly
reduced by shRNA-mediated knockdown of Scn7A expression", not the conductance increase of the preceding sentence. The
draft's apposition reads as if the conductance increase were reduced. Fix: "... on added sodium, and that the evoked
current was "significantly reduced by shRNA-mediated knockdown of Scn7A expression"".

**9. Bibliography.** The amendment cites five works by PMCID or PMID, none with an entry in `docs/references.bib`
(the rule since 27 October 2026 puts papers there). The drafter lists the eight entries as owed; they should go in
with, or before, this text. Not a fault of wording.

**10. The recheck (3.8) and the sheet's No. 69 note ask that 7.3 go to the owner before amendment wording goes into
the preregistration.** The draft is not section 10's wording and leaves the choice open, and the 7 December
amendment says the result "is recorded here with both sources", so this is the session's and the owner's to weigh,
not a fault of the text; it should be said to the owner when the text is shown, and the sheet's No. 69 entry ("What
waits on it ... the section 10 amendment wording") takes a dated note once the text lands.

**11. "under the test the session's brief set for the pass (no conductance edge where the sources show no standing
conductance at resting sodium, or are too weak to support one)".** The brief's words (lines 117 and 146-147): "If
the sources show Nax **does not carry a standing conductance at resting sodium** (it is a sensor that opens above a
threshold)" and "Where the sources are too weak to support any conductance (neither a class nor a clear "no edge")
... leave the node without a conductance edge as the conservative reading". "show no standing conductance" can be
read as "do not show one", which is weaker than the brief's "show Nax does not carry". Fix: "where the sources show
Nax does not carry a standing conductance at resting sodium, or are too weak to support any conductance".

## 3. What held

- "Both sources": Noland et al. 2022 is the source the amendment names; Matsumoto et al. 2015 is a different
  laboratory, a different species and preparation, peer reviewed, licence verified on the article (CC BY), read in
  full text and saved. It is a valid second source for the sequence, the step to 130 mM and the half-maximal value.
  It is not independent for the threshold (finding 3) or for endothelin (finding 1), which it restates.
- Licences: Noland (CC BY 4.0) and Matsumoto (CC BY) are verified on the articles in the saved XMLs. Salgado-Mozo:
  the PDF prints "Copyright © 2023 the authors" (own `pdftotext`); Europe PMC and Crossref metadata give CC BY-NC-SA;
  "not verified on a licence sentence" is exact.
- What rests on the author-site PDF alone in the draft: the reversal clause, the no-baseline-current clause and the
  bracket "the rat reversal potential held as above". Nothing else: "rat supraoptic neurons", the conductance
  increase and the knockdown are in the abstract. "read after the journal and two other hosts refused" matches the
  record (www.jneurosci.org 403; europepmc.org robots; pmc.ncbi.nlm.nih.gov refusal or human check). The ERev passage
  and "Because there are no selective blockers of NaX channels" are in the PDF; "holding current" occurs nowhere.
- "no current at resting sodium": the draft words it as no current shown in any source read and says outright "not
  a measurement that the channel is closed at rest", with the brief's rule for weak sources as the ground (recheck
  3.4). It does not use "the zero from which the evoked currents are measured" (recheck 3.7) or the driving-force
  passage (recheck 3.1). It does not say the node is built and does not settle No. 69.
- "NALCN's class is not used, since its one support was the sentence about the mutant": record 7.1 item 1; the
  comment at `membrane_potential.py` lines 448-453 on this branch reads as the drafter quotes it.
- Option (b)'s description matches record 7.3 and the docstring of
  `single_ion_pore_conductance_microsiemens_per_square_centimetre`, bar the endothelin bracket (finding 1).

## 4. Corrections owed to the filed record (none applied by any pass)

Recheck 3.1 (7.1 item 3 (iii) and 7.3: two experiments joined), 3.2 (section 2 and the bib note: the legend sentence
is in the original article's saved XML), 3.3 (section 3's list: four places missing), 3.4 (7.2's opening sentence),
3.5 (section 5: it is `data/raw/hpa/` that is absent), 3.6 (section 12: Tremblay et al. 2011's route and refusal),
3.7 (2.1: the pass's reading), 3.8 (three unwrapped lines; the sidecar's scratch path; section 10 superseded). Found
by this check in addition: section 2.1 should say the threshold sentence is cited to reference 12, Hiyama et al.
2002, not read (finding 3); section 7.1 (i) "at any sodium concentration" (finding 4); section 7.1 item 2 and short
answers 1 and 4 state the sodium-only support without Matsumoto et al.'s own words on rubidium and caesium (finding
2); the note after section 4 should declare removed markup beside dropped reference numbers.

## 5. Other texts

The drafter's list was read against a `git grep` for Nax, SCN7A, MAR_SODIUM_LEAK and Noland over the worktree. One
place is not on it: `experiments/build_neuronal_graph_variant.py` lines 323-324 on `main`, the curated reaction
`MAR_SODIUM_LEAK` with catalysts ("NALCN", "SCN7A") and evidence "sodium leak channel, not voltage-gated (PMID
33199904)", which states for SCN7A what the sources read do not show; it belongs with the build's list (the split
replaces it). And the sheet's No. 69 entry takes a dated note when the text lands (finding 10). Nothing else found.

## 6. Refusals, unanswered requests, text addressed to an AI assistant

No page was requested by this check; it read saved copies only. No permission request was made. No text addressed
to an AI assistant was met.
