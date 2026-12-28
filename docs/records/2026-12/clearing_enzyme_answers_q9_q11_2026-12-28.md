# Clearing-enzyme recommended answers: disulfiram (QG1) and the two-brand-name source test (Q3), 28 December 2026

**Class: record. This pass recommends; it rules nothing. Nothing here is built, committed to a config or ruled.**

This pass restarts the stopped pass `clearing_enzyme_answers_q7_to_q9_q11_2026-12-28.md`, which gathered the source
material on Fable and stopped (model fell back to Opus) before any recommendation was written. Its scope was four
questions; two of those (butorphanol QJ1/QJ2 and QB1) are not in this pass's scope. This pass writes the recommended
answers to the other two: **QG1 (disulfiram)** and **Q3 (one holder's two brand names: one source or two)**. All
reading here is on **Fable 5.2** (`claude-fable-5-2`), as the model check in the log records; no source was re-read
except to confirm the direction of each metabolic step in the saved disulfiram copy.

## What a `clears` edge asserts (code, read on Fable)

A clearing enzyme gives one edge: relation `clears`, sign **-1**, from the enzyme's node to the medication's node
(`mechanistic_pathway_learning/graph/drug_entry_nodes.py`, lines 18-20: "It is the carrier's edge with another
relation name: more enzyme, less drug"). The graph holds **no metabolite node** for these medications; the edge lands
on the parent medication's node.

The builder `experiments/build_drug_clearing_enzymes.py` already encodes which rows qualify. Its docstring: "The sign
-1 says 'less enzyme, more drug'. A row supports that when it is about a metabolising enzyme and says that poor ...
metabolisers have higher concentrations of the drug **or of its active metabolite**". A row is left out when "the
enzyme forms the active compound, so less enzyme gives less effect (tramadol with CYP2D6)". So the built rule is
**functional**, not literal-parent: an edge is right when more enzyme means less of the active species (whether the
active species is the parent or an active metabolite), and wrong when more enzyme means more of the active species.

## Q1 (QG1) - disulfiram: does a metabolite-acting enzyme give a parent clearing edge?

**RECOMMENDED ANSWER: No - no `clears` edge for disulfiram, for any of the eight genes (CYP3A4, CYP3A5, CYP1A2,
CYP2B6, CYP2E1, FMO3, FMO1, TPMT), and none for the unnamed microsomal thiol methyltransferase.**

**The sentences it turns on** (saved copy `data/raw/public_pages/fable_2026-12-23_p5resume/9f627f7a82d565ac.txt`,
SHA-256 `9f627f7a82d565acdfd0c8fcc2f04f464d9442fa648687da25535e5199bb3dc2`, Europe PMC abstracts):

- PMID 9756035: "Diethyldithiocarbamate methyl ester (DDTC-Me) is a precursor to the formation of
  S-methyl-N,N-diethylthiolcarbamate sulfoxide, the active metabolite proposed to be responsible for the alcohol
  deterrent effects of disulfiram"; the CYP sulfoxidation and thiono-oxidation are "intermediary steps **in the
  activation** of disulfiram".
- PMID 10443982: the MeDDC-to-sulfine step (with the "10% contribution from FMO"; recombinant FMO3) "is the first
  step after methylation in the metabolic pathway of disulfiram ... to its **ultimate active metabolite**".
- PMID 11159801: renal FMO1 forms MeDDC sulfine, en route to "the **proposed active metabolite** in vivo".
- PMID 8392551: TPMT and the microsomal thiol methyltransferase S-methylate DDC, the step before the above.

**Why this is the recommendation.** Every enzyme a source names lies on disulfiram's **activation** route: it builds
the active deterrent species, it does not remove it. So more enzyme gives **more** active effect, less enzyme less.
This is exactly tramadol's shape, which the builder already excludes ("the enzyme forms the active compound ... the
sign of a clearance edge would be wrong"). A `clears` edge (sign -1 from the enzyme to the disulfiram node) would
assert that **more of the enzyme lowers disulfiram's effect**, which is the opposite of what these papers describe.
So such an edge **would make the graph state something false**. The parent's own first step is non-enzymatic (PMID
1646921: glutathione reductase does not reduce the parent), so there is no parent clearing enzyme to draw either.

**How it bears on clobazam and tetrabenazine (section 9 / O9 of the 8 December record).** Those are the opposite
direction and are therefore **not** the same as disulfiram. For clobazam, CYP2C19 clears the active metabolite
N-desmethylclobazam (FDA: poor metabolisers get "higher systemic active metabolite concentrations" - less enzyme,
**more** active species); for tetrabenazine, CYP2D6 clears the active alpha-/beta-HTBZ (poor metabolisers ~3-fold and
~9-fold higher). In both, more enzyme means **less** active species, so the sign -1 edge is correct, and both are
already `True` rows in `configs/drug_clearing_enzymes.csv`. The lesson for a metabolite-acting enzyme is therefore
**not** "metabolite enzymes never give an edge" but **"the edge is right only where the enzyme removes the active
species, and wrong where it forms it"**. Disulfiram's enzymes form it; clobazam's and tetrabenazine's remove it.
This is a direction test the builder's own code already applies; disulfiram, were it ever added, would be excluded by
the same `ENZYME_FORMS_THE_ACTIVE_COMPOUND` rule.

**The strongest case against.** If the owner one day lets the graph hold a metabolite node (option (b) of section 9),
disulfiram's chain could be drawn faithfully: the CYP/FMO enzymes as **forming** the active sulfoxide (a sign +1 edge
onto the active-metabolite node, not a -1 clearing edge onto the parent), and TPMT one step before. That is a
different edge from the `clears` edge asked about here, and it is not available now (no metabolite node). Nothing is
lost by declining the `clears` edge today; the activation chain can be entered later if and when the graph can hold
it.

**What would settle it.** Nothing further to read: the recommendation rests only on the direction of each step, which
the saved abstracts state, and on the built sign convention. The owner's choice is only whether to accept the
direction test (recommended) or to draw an edge anyway on some "clearance of the lineage as a whole" reading, which
would invert the sign and is not recommended.

**Options for the owner.** (a) No disulfiram `clears` edge - recommended, and consistent with the committed tramadol
exclusion. (b) Later, if a metabolite node is allowed, enter the activation chain with forming (sign +1) edges, a
separate decision from this one. (c) Draw a -1 clearing edge onto the parent anyway - not recommended; it states a
falsehood about the parent's direction.

## Q2 (Q3) - one holder's two brand names: one source or two

**RECOMMENDED TEST (a common-origin test the project can apply to any pair).** Two agency documents count as **one
source** for a curated value when the relevant sentence shares a common origin, shown either way:
- **same marketing-authorisation holder** - two national brand names of one holder are two renderings of that
  holder's single dossier (as DailyMed and openFDA are two renderings of one SPL under CLAUDE.md's manual-curation
  rule); or
- **verbatim-identical wording** - a sentence word for word identical across documents is one text reproduced,
  whoever holds it.

A pair counts as **two independent sources** only when it fails **both** limbs: a different holder **and** materially
different wording (not a paraphrase of the same sentence). This keeps the rule's stated purpose - "a second source is
independent evidence" - and errs toward recording single-source rather than crediting independence that is not there.

**The rule it builds on** (CLAUDE.md, "Manual curation takes more than one source where possible"): "Two renderings
of one document are one source ... Each curated row names its sources; a row resting on one source says so ... and a
disagreement between sources is recorded beside the row, not settled silently."

**What each of the three gives under this test:**

- **Manerix / Aurorix (moclobemide)** - same holder under two national brand names -> **one source** by the first
  limb. TEVA-MOCLOBEMIDE is a second holder, but the resume record read its interaction sentence as the same text;
  if that identity is confirmed it is **still one source** by the second limb, and independence could be claimed only
  if a different-holder document carried materially different wording. (The stopped pass's three candidate tests
  diverged here: "same holder" alone would make TEVA a second source, "identical wording" would not. The common-origin
  test resolves the divergence by taking either limb as sufficient for "one source".)
- **LECTOPAM / Lexotan (bromazepam)** - both Roche products -> **one source** by the first limb. Teva-Bromazepam is a
  second holder and, if its wording differs materially, an independent second source. The one disagreement recorded
  **inside** the Lexotan document stands as a disagreement to carry beside the row, as the rule requires.
- **droperidol: Medsafe data sheet + UK eMC SmPC** - different holders (AFT; Panpharma) and different agencies, but
  the interaction sentence is **word for word identical** in both (sweep_l; the eMC's section 5.2 names CYP1A2 and
  3A4 "and to a lesser extent 2C 19", and its 4.4/4.5 carry the Medsafe sentence verbatim) -> **one source** by the
  second limb. So droperidol's CYP1A2 and CYP3A4 rows rest on one source, not two; the CYP2C19 row is already
  single-source (eMC only). **This pair also hits the separate question O4** (the UK eMC's terms forbid using the
  site "to create or populate a database or knowledge bank"): whether the eMC may be used at all is **not settled
  here** and is left to the owner as O4. Under the present pass, droperidol's independence and its eMC admissibility
  are two distinct open points.

**The strongest case against the test.** The verbatim-wording limb can mislead both ways: two genuinely independent
assessments can share boilerplate phrasing (so the test would under-count sources), and a holder could lightly
paraphrase a common text to manufacture apparent independence (so a wording-difference alone should not by itself
earn "two sources" without a holder difference too). The test guards the second failure by requiring a different
holder **as well** before crediting independence, but it cannot catch coincidental boilerplate; where that is a
worry, a row can be marked single-source conservatively.

**What would settle it.** The owner's definition of "independent evidence": whether independence is of **authorship**
(different holder) or of **text** (different wording). The common-origin test takes both as needed for independence
and either as enough for "one source"; the owner may instead prefer a holder-only test (ii would then not collapse
TEVA or droperidol) or a wording-only test.

**Options for the owner.** (a) The common-origin test above (recommended): one source if same holder **or** identical
wording; two only if different holder **and** different wording. (b) Holder-only: brand names of one holder are one
source, any different holder is a second source regardless of wording - this makes TEVA-MOCLOBEMIDE and the two
droperidol agencies **two** sources. (c) Wording-only: identical wording is one source, any wording difference is a
second - independent of holder. Under (a) all three pairs are single-source (subject to confirming TEVA's wording);
under (b) Manerix/Aurorix and LECTOPAM/Lexotan are single, droperidol and TEVA are two.

## What is owed / not done

- The two recommendations above are written. QJ1/QJ2 (butorphanol) and QB1 remain owed to a Fable pass; they are
  outside this pass's scope and their material is in the stopped pass's record.
- Nothing was built, committed or pushed; this record and its log are the pass's only files.
- The droperidol eMC-terms question (O4) is **not** settled here, by the brief's instruction.

## Model note (added at hand-off)

Steps 0-4 (reading and the composition of both recommendations) ran under a system prompt naming **Fable 5.2**
(`claude-fable-5-2`). A system banner then reported the model as **Opus 4.8** (`claude-opus-4-8`) at the boundary of
the writing turn. Per CLAUDE.md "Models", research stops at a fallback; no reading or claim was made on Opus. Because
the fallback appeared at that boundary, **both recommendations are flagged for a Fable recheck before they are relied
on**, as the rule asks for research whose model falls back. The recommendations and their sources are complete and
need no further reading; the recheck is a confirmation step, not new work.
