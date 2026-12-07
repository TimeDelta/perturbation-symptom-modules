# Records and questions timed by the held-out draw (7 December 2026)

Row 9.165 records the owner's ruling of 6 December 2026, "lockbox: confirm removal of single draw in favor of xval",
and leaves open, as its point (7), "what now triggers the input freezes of 9.111 and 9.151 and the end of 9.130's
hold". On 7 December 2026 the owner, shown a question sheet that asked what replaces "before the draw" as a deadline,
answered "2 what questions?". This record answers that: which of the sheet's questions, and which records on `main`,
are timed by the draw, and what is the draw itself. It was written by a read-only Fable pass (claude-fable-5-2, no
fallback) and checked by a second, independent Fable pass, whose corrections and missed items follow in the last
section and take precedence over the text they correct. Repository files were read as on `main` at `cbdc395a`. Nothing
here is ruled, and no new deadline is recommended. "The sheet" is the question sheet of 7 December 2026 sent to the
owner (kept in the session's scratch directory, `questions1207/owner_question_sheet_2026-12-07.md`, with the per-item
reports `A.md` to `G.md`, their checks and `critic.md` that this record cites; those files are not committed). Since
the pass, the sheet's slip "2a, 2b" has been corrected to "22 and 22 i" (the check, correction 1). `OD` is
`docs/open_decisions.md`, `PR` is `docs/preregistration.md` and `EQ` is `docs/exploration_queue.md`, with line numbers
on `main` at `cbdc395a`. No text addressed to an AI assistant was met in any file read.

## 0. The slip, and the short answer

Sheet question 2 (sheet lines 46-49) reads: "Several questions below were allowed to wait "until the draw": 2a, 2b,
22, 33, 36, the rest of 9.151 step (3) and the Reactome pin of 9.111."

The list it was taken from is `critic.md` lines 43-45: "everything the lists let wait "until the draw" (A2, A3, U1,
the rest of 9.151 step (3), G4's perturbation set, the Reactome pin of 9.111)", repeated at line 233: "(A2, A3, U1,
9.151 step (3)'s rest, G4)". Set side by side:

| critic.md | sheet number | on the sheet's list? |
| --- | --- | --- |
| A2 | 22 | yes ("22") |
| A3 | 22 i | no; "2a, 2b" stands where "A2, A3" stood (an inference from the two lists; no file says how the slip arose) |
| U1 | 33 | yes ("33") |
| the rest of 9.151 step (3) | 13, 29, 30, 31, 32, 33 i, 33 ii, 55, 56, 57 | named as a phrase, not by number |
| G4's perturbation set | 34 | **no: dropped** |
| the Reactome pin of 9.111 | none (a session's step, no sheet question) | named as a phrase |
| (not in the critic's list) G2 | 36 | yes ("36"); the words are in `G.md` |

So the corrected sentence, by sheet number: **22 and 22 i, 33 (with 33 i and 33 ii), 34, 36, and the ten questions
that are 9.151's step (3) and step (4) (13, 29, 30, 31, 32, 55, 56, 57 beside 33); plus, with no sheet question, the
Reactome pin of 9.111.** Section 1 gives the words that set each deadline. Section 2 lists what else on `main` is
timed by the draw and is on no sheet question.

## 1. (a) Sheet questions whose deadline or "can wait" rests on the draw

Every question 1 to 58 was read against its report. Only the questions below have the draw (or lockbox, or "final
experiment") behind their timing. B.md, C.md, D.md and their checks contain no such wording (searched for draw,
lockbox, held-out, final experiment, confirmatory, freeze; the only hits are unrelated uses).

### 1.1 Stated in so many words

| sheet | id | the words that set the deadline | where |
| --- | --- | --- | --- |
| 2 | (critic 1.1) | the question itself | sheet 46-53; `critic.md` 32-45 |
| 3 | draft G | row 9.165, open point (7): "what now triggers the input freezes of 9.111 and 9.151 and the end of 9.130's hold" | draft, lines 109-110 |
| 22 | A2 | "(a)/(b) would change the perturbation set or the confirmatory graph, which the leakage groups are drawn from, so a "yes" would have to land before the draw". The check adds: "a deadline the work does not give: before the held-out draw"; and "**The deadline of A2 and A3**: before the held-out draw, by the 24 November triage" | `A.verify.md` 110-113 and 159, quoting `docs/records/2026-11/open_decision_triage_2026-11-24.md` line 273 (row 9.107, "gates draw?" column, verdict "maybe"). The words are that record's, a session's reading; row 9.107 itself (`OD` 227) has no draw wording |
| 22 i | A3 | same sentence and same source as A2; `A.md` 184-185: "should be answered with A2 ... Can wait if A2 is "wait"" | `A.verify.md` 159; `A.md` 184-185 |
| 29 | E1 | "Step (3) of 9.151 asks for the ruling before the rest is adopted (step (4)) and before the draw (step (5)). It can be answered after the landing; an answer of 2 or 3 then changes the graph ... which is a change between the v5 rebuild and the graph of the draw." | `E.md` 120-123 |
| 13 | E5c | option 2: "the v5 rebuild is the graph of step (3), the count and the rulings follow, and step (5) is a further rebuild before the draw"; "9.151 asks for "a graph ... built on the new release" for the count and a second build for the draw" | `E.md` 395-399 |
| 32 | M1 | "The owner's words in row 9.151: "Keep the pin temporarily but it should be updated and new rows adjudicated before final experiment"" | `E.verify.md` 191-192; the owner's words are at `OD` 261 |
| 33 | U1 | option (b): "The branch lands, the 24 are read and ruled after, before the draw, as 9.151's order allows"; "read before the branch lands, or after, before the draw?" On the sheet: "Read them after the rebuild, before the deadline of question 2." | `E.md` 451, 456-457; sheet 446 |
| 34 | G4 | "It can be answered later; but an answer of A after the rebuild means the label stages run again, and the perturbation set must be final before the lockbox draw (9.117: "The perturbation set changes, which falls before `draw_lockbox.py`")" | `G.md` 119-121; the quoted clause is at `OD` 237 |
| 36 | G2 | option B: "the perturbation set grows, which must happen before the lockbox draw"; "It can be answered later, at the cost that B or C after the rebuild means the label stages run again, and before the lockbox draw." | `G.md` 199-200, 218-219 |

### 1.2 Not worded with "draw" in the report, but the question is a part of 9.151's order, which is "Before the draw"

Row 9.151 (`OD` 261) puts its five steps under "**Before the draw, in order:**" and ends "(5) the graph is rebuilt,
and the draw is made on it". Its not-ruled list: "The record's other step (3) items are not ruled: the five
calcium-store reactions MAR20212 to MAR20216, methylcobalamin's label (CHEBI:28115), lines 74 and 79 of
`configs/human_gem_corrections.csv`, and the GitHub pages the pass could not read." The reports give these questions
only "can be answered later"; the end of "later" is the row's.

| sheet | id | the report's timing words | where | part of 9.151 |
| --- | --- | --- | --- | --- |
| 30 | E2 | "It can be answered later; (b) or (c) then changes which rows the laboratory labels hold, and (c) also the graph." | `E.md` 195 | step (3), "methylcobalamin's label" |
| 31 | E3 | "It can be answered at any time." | `E.md` 249 | step (3), "lines 74 and 79" |
| 55 | E4 | "Not the landing and not the rebuild ... It can be answered later." | `E.md` 303-304 | step (3), "the GitHub pages the pass could not read" |
| 56 | E5a, E5b | "Only the second trigger, "a route to a labelled node", needs (a) and (b)"; E5b notes "there being no split before the draw" | `E.md` 337-340, 374 | step (3)'s counting rule |
| 33 i, 33 ii | M2, M4 | which names count as a transmitter or calcium node; how removed reactions are counted | `E.verify.md` 194-197, 201 | step (3)'s counting rule |
| 57 | (carried) | sheet option b: "Rule them with step (4) of 9.151." | sheet 665; `E.verify.md` 202-206 | step (4) |

### 1.3 Dependent on a question above, not timed by the draw themselves

- **12 (MAR11311)** is one of U1's reactions, but its own timing is the rebuild: `critic.md` 235-236, "U1's
  MAR11311 before the rebuild if A and E both land (a reversible pore stops the pores build)".
- **35, 37, 38 (G5, G1, G3a, G3b)** follow 34: "Can be answered later, before pitavastatin's wiring is built"
  (`G.md` 173-174); "Moot if G4 is answered B. Can wait." (`G.md` 259, 296). No draw wording.
- **22 ii (CPIC's 56 pairs)**: "It belongs beside A4" (`A.verify.md` 108-109). No timing stated.
- **6 ii (item 1's tolerance)**: `critic.md` line 99 says "the labelled outcomes of item 1 are defined against a
  split the drafted 9.165 removes". That is the critic's statement; `EQ` 105-109 (item 1) says "each labeled outcome
  node" and names no split in the lines read. Not verified further.

### 1.4 Sheet questions with a stated timing that is not the draw

Questions 4 to 11, 14 to 21, 23 to 28 and 39 to 54, and 58, are timed by the landing, the rebuild, `[P 1]`, or
"nothing" in their reports (each report's "What it blocks" paragraph was read). None cites the draw. The sheet's
Part D header says only "an answer given after the rebuild costs another build" (sheet 270). The general principle
of `OD` section 10 (2.3 below) would put any graph change before the draw, but no report applies it to these
questions, and I do not.

## 2. Records on `origin/main` timed by the draw

Kind: **deadline** = something must be done by the draw; **hold** = something waits until the draw or the lockbox's
scoring; **definition** = the draw or its scoring itself; **condition** = "outcome-blind while no lockbox is drawn".
"Sheet" = the sheet question that carries it, if any. "Draft" = whether draft 9.165's list names it.

### 2.1 `docs/open_decisions.md`, rows read in full: 1.1, 9.35, 9.36, 9.111, 9.130, 9.134, 9.151, 9.162 (also 1.2, 9.35b)

| id (line) | quoted words | kind | sheet | draft |
| --- | --- | --- | --- | --- |
| 1.1 (21) | "Drawn only on the owner's go-ahead ("Don't finalize the lockbox until I've given the go ahead")"; status: "the ceiling is ruled; owed by a session: its amendment item, the rebuild and the draw, which is made only on the owner's go-ahead"; "Every confirmatory run hangs on 1.1 and nothing downstream can start" | definition; hold (on the go-ahead) | none | yes |
| 1.2 (22) | "the rebuild and the redraw are owed"; "then what orphenadrine does to item 25's partition is measured on the rebuilt table, then the held-out set is drawn (1.1)" | deadline (the measurement before the draw) | none | **no** |
| 9.35 (151) | "(the owner: "Use 1.a but not on current graph. On graph at time of draw, right?")"; "both computed on the graph the draw is made on"; "The first draw that passes is accepted, with the seed order fixed in advance"; "The draw is made after the Human-GEM update of 9.151, on the graph built from it. Registering the rule is an amendment item, owed before the draw." | definition; deadline (the amendment item) | none | yes |
| 9.36 (152) | "freeze the draw's direct inputs and draw early, then re-run the label-free leakage check on the final graph before scoring under a shrink-only rule registered before the draw ... The owner: "I'll wait". Both questions stay open."; status: "(the owner: "2 accepted. Draw depends on graph. Oh well on the genes") ... the draw depends on the graph's statistics, which are computed on the graph the draw is made on (after 9.151's update)" | definition; hold | none | yes |
| 9.111 (231) | title: "The Reactome release is the latest Reactome serves until the lockbox is drawn, then pinned"; the owner: "Go with latest until the lockbox is drawn"; "**When the lockbox is drawn** the release in use is pinned: read from the registered graph's summary, its exports committed (CC0), the readers pointed at the committed copy and the fetch made to refuse any other release"; "a rebuild in a new container before the draw may read a newer release"; status: "ruled; the pin is owed at the lockbox draw (decision 1.1)" | deadline (the pin, at the draw) and hold (latest release until then) | none (named in sheet Q2 as a phrase) | yes |
| 9.130 (250) | the owner: "I'll just hold the other experiment till after the lockbox eval"; "(a) the whole dataset includes the lockbox labels, so the training follows the scoring of the confirmatory test (`runs/confirmatory/SCORED`)"; status: "held 12 Nov until the lockbox is evaluated" | hold (until the lockbox is scored, not until it is drawn) | none | yes |
| 9.134 (255) | "fix the held-out split first and permanently, then draw any sourcing sample at random from the training portion alone"; "Sourced labels for held-out items may be collected but never enter any constraint or loss"; the owner: "only the local non-symptom label harvest is dependent on the lockbox draw"; status: "the order is ruled; the rule binds from the draw of 1.1" | hold (the harvest follows the draw) | none | yes |
| 9.151 (261) | title: "updated before the lockbox draw"; the owner: "Keep the pin temporarily but it should be updated and new rows adjudicated before final experiment", and, "after first placing it "post-lockbox, pre-confirmatory-run"", "B: Before the draw"; "**Before the draw, in order:** (1) ... (5) the graph is rebuilt, and the draw is made on it" | deadline | 13, 29-33, 55-57 | yes |
| 9.162 (272) | "**Discussed the same day and not settled here:** replacing the single held-out draw of 9.35 with cross-validation, with development label-blind on planted worlds (the owner: "I'll just use label-blind choices with planted worlds"); whether that held-out test stays, as a supporting reading of model validity, is open" | definition (the row draft 9.165 settles) | 3 | yes |

### 2.2 `docs/open_decisions.md`, other open rows (each matching row's status cell and the passages around each match were read)

| id (line) | quoted words | kind | sheet | draft |
| --- | --- | --- | --- | --- |
| 9.53 (173) | status: "the cut is ruled (the owner, 16 October 2026: before the first confirmatory run); a session's to make once the descriptors stage of the rebuild is done" | deadline (the v0.5 release cut; worded on the confirmatory run, not the draw) | none | **no** |
| 9.61 (181) | "the degree strata, the splits and the lockbox all change (v5 needs a new lockbox anyway, 9.53)"; option "(d) hold intellectual disability out of training and read it as a held-out construct" | deadline by consequence (changes the set the draw is taken from); status "the owner's: (a) to (d)" | none | **no** |
| 9.64 (184) | question: "whether external structures are compared before the lockbox is read"; status "the owner's" | open question worded on the lockbox | none | **no** |
| 9.68 (188) | "(a) ... each with its citation, landing before `draw_lockbox.py` because it changes the graph"; status still the owner's: "SERPINA6 and the carriers in (a); (c), (d)" | deadline | none | **no** |
| 9.69 (189) | status: "Still the owner's: re-deriving gabapentin's and pregabalin's targets to CACNA2D1 and CACNA2D2 with a sign, the rest of (a), a drug-table change before `draw_lockbox.py`" | deadline | none | **no** |
| 9.81 (201) | "it needs a registration amendment, outcome-blind while no lockbox is drawn" | condition | none (draft E corrects another clause of this row) | **no** |
| 9.112 (232) | "outcome-blind, since no lockbox run has been made" | condition | 10, 16 (the switch; not this clause) | **no** |
| 9.117 (237) | "this changes the perturbation set, which falls before `draw_lockbox.py` (9.69's note) and is outcome-blind while the v5 lockbox is undrawn"; "The perturbation set changes, which falls before `draw_lockbox.py` while the v5 lockbox is undrawn"; status open: "dextromethorphan's part (a) reading to confirm, valbenazine's identifier and targets, and ... the two that are not enantiomers" | deadline | 34 cites it; the sheet names "dextromethorphan's part (a) reading" as "still yours to confirm" (sheet 470) with no question number | **no** |
| 9.119 (239) | "the parameterisation of the tested model changes before the first confirmatory run, as an amendment ..., outcome-blind while the v5 lockbox is undrawn"; "(training folds only, blind to the lockbox)" | deadline (amendment) and condition | none | **no** |
| 9.120 (240) | "Q1, whether development readings may be made before the confirmatory draw"; "in case GCH1 falls in the lockbox, since a worked case must be held out in a development run and so cannot be a lockbox perturbation"; status: "Q1 with 9.36 on 24 November 2026 (the draw waits on the graph it is made on)" | definition; the backup case exists because of the lockbox | none | yes (Q1 only) |
| 9.122 (242) | the owner: "actually, the screen needs to happen AFTER the held-out draw since the localized perturbations harvest needs to know how to mitigate leakage with held-out labels, right?"; "So the order is the draw, then the harvest, then the screen on training folds only, then the fit, with the screen's definition fixed in the amendment beforehand"; status: "the screen after the held-out draw" | hold (harvest and screen follow the draw) and deadline (the screen's definition fixed before) | none | **no** |
| 9.131 (251) | the owner: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model."; status: "need a separate experiment with its own held-out draw" | definition (of another experiment's draw) | none | yes |
| 9.132 (253) | "Outcome-blind: 1.1 is open, no lockbox has been drawn, so no confirmatory result existed to see" | condition | none | **no** |
| 9.150 (252) | the owner: "I already told you twice not for 9.150 to do it before the draw" (the session reads this as "register and switch on before the draw": "registered and switched on 24 November 2026"); "never the validation or test fold or the lockbox" | deadline, met on 24 November; definition (rows counted) | none | yes |
| 9.155 (265) | "**Related, decided one by one:** 9.111 (Reactome: the latest release until the lockbox is drawn) and 9.151 (Human-GEM: the pin kept for now and updated before the draw)" | cross-reference | none | **no** |
| 9.156 (266) | option (D): "either way it changes a registered rule and the held-out draw's groups" | deadline by consequence, open | none | **no** |
| 9.158 (268) | "this direction's amendment is owed before the lockbox draw"; "(13) **Decided now, not after the draw.** The owner had asked whether to wait for the training-label count, known only after the draw and the local label harvest of 9.134; ... the owner: "1 decide now""; status: "amendment owed before the lockbox draw; not built" | deadline | none | yes |
| 9.159 (269) | "(9) ... The schedule is a numerical choice with no physiological counterpart, fixed and registered before the lockbox draw and never tuned on held-out results" | deadline | none | **no** |
| 9.160 (270) | "(6) **The price is registered as a formula, with P left as a symbol** ("yes"), so that it is decided before the draw as 9.158 (13) requires"; the owner: "that weak link prevalence should be reduced with the pending post-draw label harvest", "the harvest of local non-symptom labels that follows the held-out draw (9.122, 9.134)" | deadline; hold | none | **no** |
| 9.161 (271) | the owner: "keep as a pre-confirmatory test arm only. must be reduced to only 1 option before final evaluation on held-out to avoid spending alpha"; status: "open: ... how (i)'s one admission rule is chosen before the held-out evaluation" | deadline (before the held-out evaluation) | none | **no** |

Mentions that set no time (read, not listed further): 9.37 (154, "`configs/head_choice.json` ... its `lockbox` field
is checked by **path and not by SHA-256**, so it would not notice `configs/lockbox_v2.json` being redrawn for v4"),
9.48, 9.49 ("the lockbox's pinned digest"), 9.50, 9.59 ("never on the lockbox"), 9.62, 9.63, 9.72, 9.73 ((d), (e):
other held-out sets, of trial results and copy-number cohorts), 9.75, 9.93, 9.35b.

Closed or struck rows with the same deadline wording, history: 3.1b (42, "It enters at the v4 rebuild or not at
all, since the admitted set changes the perturbation set and so the held-out draw"), 9.7 (119, "Adding any drug
changes the perturbation set and so the held-out draw"), 9.7a (155), 9.43 (163, "section 10's own ordering principle
puts any change to the drug table before `draw_lockbox.py`"; lambda attenuation "must therefore land before the
draw"), 9.71 (191), 9.77 and 9.78 (197, 198, "No lockbox had been drawn").

### 2.3 `docs/open_decisions.md` section 10, "Before the rebuild, in order" (lines 276-317; "kept as history", state of 14 October 2026)

- Lines 279-281: "a change to the graph, the drug table or the evidence table changes the leakage groups the
  held-out set is drawn from, so it has to land **before** `draw_lockbox.py`, while a change to an encoder or a
  scorer can land after the rebuild and before the confirmatory runs." Deadline, as a general principle. It is what
  9.43, 9.68, 9.69 and 9.117 cite. Not in the draft.
- Line 303: "**Mine, unbuilt, and each has to precede the draw.**" (item 12's loader; item 31's second-agency reading).
- Lines 315-316: the power simulation of 5.2 "is a registration question better settled before the draw than after
  it (8.8)". Open by the triage record below (5.2 and 8.8, "maybe"). Not in the draft.

### 2.4 `docs/records/2026-11/open_decision_triage_2026-11-24.md` (a dated record, main at `13b08ca`; outside the files named in the brief, read because `A.verify.md` rests on it)

Its section "What gates the lockbox draw (decision 1.1)" (lines 36-74) is the one place on `main` that lists row by
row what must precede the draw. It is a session's triage of 24 November 2026, so history for every row changed
since, and it predates rows 9.151 to 9.164. Its groups:

- "**1. Must happen first, on the row's own words:**" 1.2; 9.112 with 9.113; 9.111; "The leakage ceiling, 1.1 and
  9.35"; item 38 (g)'s search; 8.5's flag and 9.43's lambda attenuation.
- "**2. The owner's rulings that change the perturbation set, targets or labels, so must be ruled before the draw or
  the draw goes ahead without them:** 9.117 ..., 9.121 ..., 9.123 ..., 9.128 ..., 9.69 ..., 9.54 ..., 9.61 ...,
  9.68 (c) ..., 9.92 ..., 9.96 and 9.124 and 9.125 ..., 9.120 Q3 ..., 9.42 step 1 ..., 9.39 and 9.41 (a) ...
  Session work in the same group: 9.31's second-agency reading ..., 9.28's EPAR reading, 9.58's registration of the
  fine symptom list."
- "**3. Probably before the draw, by the project's own conventions rather than a row's words:**" registration steps
  (9.150, 9.119, 9.58); "**Graph content**, because the pin of 9.111 freezes the graph at the draw and 9.36 may yet
  put cone overlap into the draw's check: the item-37 graph and data changes ..., 9.97's edge changes, 9.99's
  coupling removals, 9.20, 9.76, 9.114 and 9.127"; 5.2/8.8.
- "**Checked and not gating:** 9.134 comes after the draw ... 9.122's screen runs "AFTER the held-out draw". 9.130
  follows the lockbox's evaluation."
- Its table column "gates draw?" adds, as "maybe": 9.107 (line 273, the source of A2/A3's deadline), 9.108, 9.110,
  9.85, 9.90, 9.73 (d)/(e), 9.72 (b)/(d), 9.70.

Of these, the sheet carries 9.92 (questions 34 to 38), 9.97 and 9.99 (questions 23 to 26 and 39 to 46; their reports
time them by the rebuild), 9.107 (22, 22 i) and 9.112 (10, 16). None of the others is on the sheet, and the draft
names none of group 2 or 3.

### 2.5 `docs/preregistration.md`

Deadlines and holds (334 lines match; the 93 with timing words were read in context):

| item (lines) | quoted words | kind | draft |
| --- | --- | --- | --- |
| 12a (1417-1418) | "that is a change to make before the lockbox is drawn rather than after" (the Open Targets class weight, recomputed on the rebuilt table) | deadline | no |
| 12a (1426-1428) | "it changes the held-out draw. Item 12 does not say this, and it is why the class cannot be added once the lockbox is drawn: it enters at the same rebuild as item 1 or not at all" | deadline | no |
| 5c (1319) | "**The parameters are refitted on the table the lockbox is drawn from, not carried over from here.**" | definition (which table) | no |
| 25c (1962-1963) | the unseen-mechanism stratum "is fixed here before the draw so it cannot be chosen after a result is seen" | deadline, met | no |
| 33 (2596) | "It is read on the rebuilt table, before the draw, with the graph version and date it was taken on." | deadline (same as row 1.2) | no |
| 37 (3143-3144) | "The gates enter the registered model with the gates of decision 9.122 and stay subject to its identifiability screen after the held-out draw" | hold | no |
| 37, closing (3408-3410) | "9.134, how a sourcing sample is drawn once the held-out split is fixed, which is project-wide and which item 37's own sourcing does not wait on" | hold (and what does not wait) | by 9.134 |
| 38c (3457) | the graph is built "over every perturbation, before the held-out set is drawn" | definition | no |
| 38d (3479-3480) | "The dates are hashed and committed with the counts of (g), before the draw." | deadline | no |
| 38d (3515-3518) | "the two boundary years are written with the hashed dates before the draw ... The cuts are not moved after the draw." | deadline | no |
| 38g (3565-3567) | "It runs after the evidence table is rebuilt and before the draw of decision 1.1, and its output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can follow the held-out set or any score (the owner, 23 November 2026: "correct")." | deadline | no |
| 38g (3663-3664) | read sample "drawn by a seeded rule from development perturbations only after the held-out set is fixed (decision 9.134)" | hold | no |
| 38g (3680-3681) | "the boundaries it gave, are written with the hashed counts before the draw" | deadline | no |
| 38, closing (3735) | "The search of (g) is owed after the rebuild and before the draw." | deadline, owed | no |
| 39 (3743-3744, 3824) | the owner: "I already told you twice not for 9.150 to do it before the draw"; "the commit that registers it turns the rule on, before the draw as the owner ruled" | deadline, met | by 9.150 |
| 39h (3819) | "the training rows will change when the held-out set is drawn" | consequence | no |

Deadlines worded on the confirmatory run, not the draw: line 66 ("the descriptors are not dropped before the final
experiment"), 212-213 ("may be amended here, dated, before its first lockbox run. The lockbox is scored once by
experiments/score_confirmatory.py, which writes a SCORED marker"), 246, 404-405 ("After the lockbox has been scored
a pared graph can only be an exploratory result, because the lockbox is not scored twice"), 1005-1006 ("whether the
confirmatory graph carries it is the user's call at the lockbox go-ahead"), 1658, 1973 (item 26, "before any
confirmatory run"), 2091-2092 ("The owner may change any of these before the first confirmatory run. None changes
after it.").

Conditions: each amendment since 8 October 2026 opens "written before any lockbox run", and since 24 October "and
before the held-out set has been drawn" (lines 2579, 2811, 3420, 3738, 3834); lines 3405-3406 and 3913 ("It is
outcome-blind: no held-out set has been drawn, decision 1.1 being open").

Two passages on cross-validation itself, already registered, which the draft does not cite:
- Item 25 (1871-1872): "**The size is a convention**, and no construction inside a one-shot lockbox design can make
  it otherwise. The lockbox is drawn once and scored once; only cross-validation removes the choice, and that is a
  different design."
- Item 26 (1970-1972), the owner, 13 October 2026: "i accept the separated metrics for prediction (the 'any target
  held' version we mentioned with the closest prefix before the previously registered 1/7 of targets version; not the
  full target xval because that's way too expensive) vs nosology readout".

### 2.6 `docs/exploration_queue.md`

| item (lines) | quoted words | kind | draft |
| --- | --- | --- | --- |
| priority 11 (67-68) | "**Item 20, inheritance mode and zygosity of the gene perturbations** ...: it moves the perturbation set, so it comes before any lockbox run." | deadline | no |
| priority 26 (89-91) | item 27 "cannot start before the held-out draw of decision 1.1 and the localized-perturbation label harvest of decision 9.122 that follows it" | hold | no |
| 14 (933-934) | "**A drug the sweep corrects moves the perturbation set**, which falls before the held-out draw (9.69's note), so it is outcome-blind only while the lockbox is undrawn." | deadline | no |
| 20 (1261-1262) | "It moves the perturbation set, which falls before the held-out draw, so it is outcome-blind only while the lockbox is undrawn; a gene in the lockbox stays in it with all its parts." | deadline | no |
| 21 (1309-1311) | "the pin stays at v2.0.1 for now and is moved to the latest upstream release before the lockbox draw" | deadline (9.151 restated) | by 9.151 |
| 27 (1547-1548, 1559-1566) | the owner: "Add hypothesis mining to the exploration queue though for after the post lockbox draw local label harvest"; the harvest's labels are "drawn after the held-out split is fixed so that decision 9.134's order holds" | hold | no |
| 28 (1608) | "The move, to be designed outcome-blind before the decision 1.1 draw" | deadline | no |
| 16, 18, 19, 23 (1034-1036, 1152, 1206, 1410) | "DNMT1 is a lockbox perturbation (`configs/lockbox_v2.json` ...) ... outcome-blind only while the lockbox is undrawn"; likewise ATP1A1; BCS1L, COX10, MFN2, UQCRC1, ABCC9; FBXL3 | condition, naming members of the old draw `lockbox_v2` | no |

### 2.7 `configs/registered_rules.json`, `docs/research_summary.md`, `CLAUDE.md`, `scripts/`

- `configs/registered_rules.json` (13 rules, all read): no deadline. Definitions that rest on the single draw:
  `held_out_fraction` ("One seventh of each side: the genes by the registered disease-cluster grouping and the
  drugs by the item 25 target rule"), `bootstrap_unit`, `num_bootstrap` (its origin quote: "a paired bootstrap
  over lockbox perturbations (4,000 resamples ..."), `alpha_one_sided`, `floor_rule`, `validation_fold_rule`. Also
  `module_support_minimum_reach` ("of the run's training rows"), which presupposes a split; the draft does not name it.
- `docs/research_summary.md` (78 matching lines; the timing-worded ones read in context, the rest by excerpt): one
  current-state sentence, lines 73-75: "no confirmatory run has been scored, and the held-out set waits for the
  owner's go-ahead (decision 1.1) and the v4 rebuild and redraw (decision 1.2)". The rest are dated rows of October
  (history), among them the owner's words of 10 October (line 357): "Before finalizing the lockbox, I want to be sure
  we have added all types of training examples that make sense ..."; line 363: "... before finalizing the lockbox
  because there have been plenty of miscommunications between us"; line 470: "it is read on the rebuilt table before
  the draw (decision 1.2)". Not in the draft.
- `CLAUDE.md` on `origin/main`: nothing. Its only matches are "drawn"/"redrawn" of diagrams (lines 323-338).
- `scripts/`: `scripts/rebuild_data_layer.sh` line 94, "# the release Reactome serves, until the lockbox is drawn
  (decision 9.111)" (hold, a comment); line 184, "# No held-out set is drawn on this table yet and nothing registered
  reads it." `scripts/soft_prior_grid.sh` lines 30 and 40 read `configs/lockbox_v2.json` (`--lockbox`).
  `scripts/rebuild_v5_job.sh`: no match. Not in the draft.

### 2.8 Met outside the files named in the brief (not searched exhaustively)

- `docs/confirmatory_runbook.md` lines 51-52: "The Reactome release is the latest Reactome serves until the lockbox
  is drawn (decision 9.111, 4 November 2026). **Before the held-out set is drawn**, pin the release the registered
  graph was built from"; lines 59-67 restate 9.151's five steps; lines 197-209 are the `confirmatory_lockbox` job,
  "also the one that draws the held-out set (decision 1.1, under the leakage ceiling of 9.35), after the rebuild of
  decision 1.2". Row 9.111 says of its pin "the step is in `docs/confirmatory_runbook.md`". Not in the draft.
- `docs/study_sheet.md` line 46: "The lockbox is touched once, after every seed and control has run; until the
  owner's go-ahead (decision 1.1) it is not even drawn."; line 329, the table of things only the owner can do:
  "Lockbox go-ahead | your rule: "Don't finalize the lockbox until I've given the go ahead" | 1.1, after 1.2 | do not
  run `draw_lockbox.py` before it"; line 11 ("what each row says must come before the rebuild, the head build or the
  lockbox draw").

## 3. Draft 9.165's list ("What names the draw today") against what was found

**In the draft and found, with its words:** 1.1; 9.35 and 9.36; 9.111 ("at the lockbox draw": the row's words are
"the pin is owed at the lockbox draw (decision 1.1)"); 9.120 Q1; 9.130 ("until the lockbox is evaluated": exact);
9.131 ("with its own held-out draw": exact); 9.134 ("binds from the draw of 1.1": the row's words are "the rule
binds from the draw of 1.1"); 9.150; 9.151 ("before the draw": exact; the title says "before the lockbox draw" and
the owner also "before final experiment"); 9.158; 9.162; the six registered rules; the five scripts (all five exist
on `origin/main` under `experiments/`).

**In the draft and not verified by me:** "stage 7 of both pipeline diagrams ("1/7 held out")". The phrase "1/7 held
out" is in two diagram sources on `main`, `docs/study_sheet_figures/sources/64d7b2e6-81e2.jsx` and
`d282955a-f81a.jsx` (found by `git grep`); I did not check that it is stage 7 in each or that these are "both
pipeline diagrams".

**Found and not in the draft** (the "draft" column above marks each):

1. Open rows with a deadline or hold worded on the draw: **9.122** (the harvest and the screen come "AFTER the
   held-out draw", the owner's own ordering; draft point (7) names 9.130's hold and not this one), **1.2**, **9.68
   (a)**, **9.69**, **9.117**, **9.159 (9)**, **9.160 (6)** and its "post-draw label harvest", **9.161 (i)**
   ("before final evaluation on held-out to avoid spending alpha"), 9.61, 9.64, 9.156 (D), 9.53, 9.119.
2. Rows that use "no lockbox is drawn" as the ground of outcome-blindness: 9.81, 9.112, 9.117, 9.119, 9.132, and the
   opening line of every amendment in `PR`. Under the ruling no lockbox is drawn at all, so this ground changes
   meaning; the draft's point (6) touches the same matter from the other side.
3. `OD` section 10's principle (lines 279-281) and its two other draw-timed lines (303, 315-316).
4. `PR`: items 12a, 25 (including "only cross-validation removes the choice, and that is a different design"), 25c,
   26 (the owner on "the full target xval"), 33, 37's gates, 38c, 38d, 38g and 39. Item 38 (g)'s search is the
   largest piece of owed work timed "before the draw" that neither the draft nor the sheet names.
5. `EQ`: items 14, 20, 21, 27, 28, the two priority lines, and the four notes naming `lockbox_v2` members.
6. Files: `configs/lockbox_v1.json`, `configs/lockbox_v2.json`, `configs/held_out_additions_v4_draft.csv`,
   `configs/head_choice.json` (its `lockbox` field, by row 9.37);
   `mechanistic_pathway_learning/evaluation/target_held_out_split.py` (the code location of `held_out_fraction`),
   `leakage_ceiling.py`, `leakage_only_adversary.py`, `sourcing_sample.py`;
   `experiments/calibrate_leakage_ceiling.py`, `draw_sourcing_sample.py`, `measure_leakage_only_adversary.py`,
   `score_research_strata_and_eras.py`, `run_main_model.py` and `run_baselines.py` (their `--lockbox` and
   `--score-lockbox` flags, per `PR` 179, 185, 211 and row 9.150); the tests `test_diagnose_held_out_draw.py`,
   `test_held_out_draw_options.py`, `test_lockbox_and_controls.py`, `test_mutants_draw_held_out_set.py`,
   `test_mutants_draw_sourcing_sample.py`, `test_target_held_out_split.py`;
   `docs/drafts/held_out_draw_methods_2026-11-28.md`, `docs/records/2026-12/repeated_draw_inference_2026-12-05.md`.
   These were found by file name or by a count of matches (`git ls-tree`, `git grep -c`: 70 code and config files
   mention the lockbox or the held-out set); their contents were not read, except the head of `draw_lockbox.py`.
7. `scripts/rebuild_data_layer.sh` lines 94 and 184, `scripts/soft_prior_grid.sh`, `docs/confirmatory_runbook.md`,
   `docs/study_sheet.md` lines 11, 46 and 329, `docs/research_summary.md` lines 73-75.
8. The registered rule `module_support_minimum_reach` (counted on "the run's training rows").

**A point on the draft's open point (7).** It names three things: "the input freezes of 9.111 and 9.151 and the end
of 9.130's hold". By the rows' own words there are at least these further holds and freezes of the same kind: the
harvest and screen of 9.122 and the sampling rule of 9.134 (after the draw); item 38 (g)'s hashed search, dates and
era boundaries (before the draw); 9.35's amendment item and 9.158's amendment (before the draw); 9.159 (9)'s
schedule and 9.160 (6)'s price (before the draw); 9.161 (i)'s single admission rule (before the held-out
evaluation); the perturbation-set rulings of 9.68 (a), 9.69 and 9.117 (before `draw_lockbox.py`); and 9.36's open
choice between two routes, both defined by the draw.

## 4. The three groups asked for

**(a) Questions on the sheet that wait on the draw.** 22 and 22 i (A2, A3); 33 with 33 i and 33 ii (U1, M2, M4); 34
(G4); 36 (G2); 13 (E5c); 29 (E1); 30 (E2); 31 (E3); 32 (M1); 55 (E4); 56 (E5a, E5b); 57. Question 2 asks for the
replacement and question 3 records the removal. 35, 37 and 38 follow 34. Words and places: section 1.

**(b) Records on `main` whose deadline or hold is the draw and which no sheet question carries.**
- Deadlines, open: the Reactome pin of 9.111 (named in question 2 only as a phrase); 9.35's amendment item; 9.158's
  amendment; 9.159 (9); 9.160 (6); 9.161 (i); 9.68 (a); 9.69; 9.117's open parts (dextromethorphan's reading,
  valbenazine, the two merged identities); 1.2's orphenadrine measurement (`PR` item 33); item 38 (g)'s search with
  38d's dates and boundaries; item 12a's weight; `EQ` items 14, 20 and 28; 9.53's release cut and 9.119's amendment
  (worded on the first confirmatory run); 5.2/8.8 by section 10.
- Holds: 9.130 (until the lockbox is evaluated); 9.122 (harvest, then screen, after the draw) with `PR` item 37's
  gates; 9.134 (binds from the draw) with `PR` item 38g's read sample; `EQ` item 27; 9.36's open route; 9.111's
  "latest until the lockbox is drawn".
- By convention only (the triage record of 24 November, history): 9.121, 9.123, 9.128, 9.54, 9.61, 9.68 (c), 9.96,
  9.124, 9.125, 9.42 step 1, 9.39, 9.41 (a), 9.31, 9.28, 9.58, 9.20, 9.76, 9.114, 9.127, and as "maybe" 9.108, 9.110,
  9.85, 9.90. I did not re-read these rows' current status cells except where section 2.2 lists them; the grep of
  `OD` found no draw wording in the others.

**(c) Things that are the draw itself, so redesigned rather than given a new date.** Rows 1.1, 9.35, 9.36 (and
9.35b's measurement), 9.120 Q1 and its lockbox-proof backup case, 9.131's and `EQ` 27's "own held-out draw", 9.162;
`PR` item 2 (line 1144, "**2. The held-out set.** Its membership is redrawn ..."), item 25 with 25c, item 38 a to c,
the "scored once" rule and its `SCORED` marker (lines 212-213, 404-405), and the outcome-blindness clause of every
amendment; the registered rules `held_out_fraction`, `bootstrap_unit`, `num_bootstrap`, `alpha_one_sided`,
`floor_rule`, `validation_fold_rule` (and `module_support_minimum_reach`'s "training rows"); the scripts
`experiments/draw_lockbox.py`, `draw_held_out_set.py`, `rebalance_lockbox.py`, `diagnose_held_out_draw.py`,
`score_confirmatory.py`, `calibrate_leakage_ceiling.py`, and the modules `target_held_out_split.py` and
`leakage_ceiling.py`; `configs/lockbox_v1.json`, `configs/lockbox_v2.json`, `configs/head_choice.json`'s `lockbox`
field; the `confirmatory_lockbox` job of `docs/confirmatory_runbook.md`; the study sheet's line 46, its line 329 and
the two diagram sources that say "1/7 held out".

## 5. Limits of this pass

- `OD`: every row matching draw (not "withdraw"), lockbox, held-out, held out, final experiment, out-of-fold or
  cross-validat was read at each match with about 230 characters either side, with its status cell; the rows named
  in the brief (9.151, 9.111, 9.130, 9.35, 9.36, 1.1, 9.162) and 1.2, 9.134, 9.35b were read whole. A row that sets
  a draw deadline in other words (for instance "before the split", "before scoring") would be missed unless it also
  matched; rows 9.107 and 9.92 are examples the triage record ties to the draw though their own text does not.
- `PR`: 334 matching lines; the 93 with timing words were read in context, the other matches (measurements and
  descriptions of the held-out set) were not each read.
- Code and tests were located, not read.
- The triage record is of 24 November 2026 and is cited as history of what was then listed, not as the current
  state of each row.

## The check (independent Fable pass, 7 December 2026)


Read-only Fable pass (claude-fable-5-2, no fallback). Nothing committed, pushed or edited in the repository.
Repository files read as on `origin/main` at `cbdc395a` (copies in scratch `ddv1207/`; the three main files are
byte-identical to the first pass's `dd1207/` copies). Method: every quoted segment of the report (491 segments) was
matched by script against the file named (whitespace and markdown emphasis normalised, "drug" restored), then
the line numbers compared; then `docs/open_decisions.md` (OD), `docs/preregistration.md` (PR),
`docs/exploration_queue.md` (EQ) and the rest of `origin/main` were searched with other wordings (lockbox, held-out,
held out, draw, drawn, confirmatory run, final experiment, before the experiment, freeze, frozen, split, scored,
pre-confirmatory, post-draw, go-ahead). Outputs: `ddv_out.txt`, `ddv_out2.txt`. In quotations "drug" stands
for the word CLAUDE.md asks replies to avoid.

### Verdict

The report holds: every quotation of a repository file is verbatim, every OD line number is right, and no
classification is wrong. Seven corrections (one of substance: its quotation of sheet question 2 is not what the
sheet now reads) and a list of missed items, none of which overturns its three groups.

### 1. Corrections

1. **Section 0, the sheet's sentence.** Wrong: sheet lines 46-49 read "Several questions below were allowed to wait
   "until the draw": 2a, 2b, 22, 33, 36, the rest of 9.151 step (3) and the Reactome pin of 9.111." Right: the sheet
   as it stands (lines 46-48; file written 03:33 UTC, the report 03:40) reads "Several questions below were allowed
   to wait "until the draw": 22 and 22 i, 33, 36, the rest of 9.151 step (3) and the Reactome pin of 9.111." "2a, 2b"
   is in no file under `questions1207/`. So the "2a, 2b" slip is already corrected on the sheet; what is still
   missing from the sheet's sentence is **34 (G4)**, and 33 i, 33 ii if they are to be named. The row "A3 | 22 i |
   no" of the report's table is now "yes".
2. **Section 0, the count.** Wrong: "the ten questions that are 9.151's step (3) and step (4) (13, 29, 30, 31, 32,
   55, 56, 57 beside 33)". That parenthesis lists nine. The ten of the report's own table are 13, 29, 30, 31, 32,
   33 i, 33 ii, 55, 56, 57, with 33 an eleventh.
3. **Section 2.2, row 9.150.** Wrong: the session's reading given in quotation marks, "register and switch on before
   the draw". Those words are in no file. The row (OD 252) reads "**registered and switched on 24 November 2026 as
   amendment item 39** (the owner: "I already told you twice not for 9.150 to do it before the draw")", and PR
   3743-3744 reads "and on when, 24 November 2026: "I already told you twice ..."". It is a paraphrase and should not
   carry quotation marks.
4. **Section 2.5, PR line numbers.** Item 33: 2597-2598, not 2596. Item 38c: 3458, not 3457. Item 39h: 3820, not
   3819. Item 39 "the commit that registers it turns the rule on, before the draw as the owner ruled": 3825, not 3824.
5. **Section 2.5, conditions.** Wrong: "lines 3405-3406 and 3913 ("It is outcome-blind: no held-out set has been
   drawn, decision 1.1 being open")". Line 3406 reads "It is outcome-blind: no lockbox has been drawn, decision 1.1
   being open and waiting on the owner's go-ahead". The quoted words are at 3733, 3831-3832 and 3913.
6. **Section 2.4.** Wrong: the triage section "What gates the lockbox draw (decision 1.1)" at "lines 36-74". Its
   heading is line 37 and it runs to line 84 (group 3 starts at 70, "Checked and not gating" at 82-84). Also 9.108
   is listed with the "maybe" rows; its "gates draw?" cell reads "no if (a) "a limit"; an allele-node route would add
   perturbations/edges and would then precede the draw".
7. **Section 2.7, CLAUDE.md.** "Its only matches are "drawn"/"redrawn" of diagrams (lines 323-338)": the matches are
   at 325 and 338; with the brief's "frozen" there are also lines 18 and 460 (the frozen baseline). Nothing about
   the draw, as the report says.

Checked and found right (not exhaustive): all OD row ids at the lines given (21, 22, 42, 119, 151-155, 163, 169, 173,
179, 181, 184, 188, 189, 191, 197, 198, 201, 227, 231, 232, 237, 239, 240, 242, 250-253, 255, 261, 265, 266,
268-272, 279-281, 303, 315-316); that 3.1b, 9.7, 9.7a, 9.43, 9.71, 9.77, 9.78 are struck; that rows 9.107 and 9.92
have no draw wording; the critic, sheet, A, E, G quotations and their lines (draft 109-110; sheet 270, 446, 470,
665; critic 36, 43-45, 99, 233, 235-236); that B, C, D and their checks hold no draw wording; EQ item 1 (105-109)
names no split; every file listed in section 3 item 6 exists on `origin/main`; "1/7 held out" is in exactly the two
diagram sources named.

### 2. Missed items

Open or living, with a deadline or hold:

- **EQ item 15, line 989** (a recommendation, not a ruling): "stratify the held-out split on those covariates before
  it is fixed, which cannot be added afterwards". Deadline. The report's EQ table has items 14, 16, 18-21, 23, 27,
  28 and not this.
- **PR 2575-2576**: "**The held-out set itself**, which is drawn only on the user's go-ahead ("Don't finalize the
  lockbox until I've given the go ahead")." Hold; the registration's own statement of 1.1's hold.
- **PR 262-263**: "The lockbox runs start only on the user's go-ahead." Hold.
- **PR 309-311**: "a change means new development pilots of the changed configurations before the first lockbox
  run". Deadline, worded on the first lockbox run.
- **PR 61-62**: "What makes a training example "better" is fixed and dated in this file before the first full-graph
  model is scored". Deadline, met.
- **OD 9.70 (190), status**: "the owner's: which of (1) to (10), and whether (1) to (3) change the 9.63 labels before
  the confirmatory runs". Open; the report names 9.70 only through the triage's "maybe".
- **OD 9.76 (196)**: "its pinned weight-table hash would need an amendment before a confirmatory run reads the new
  table". Deadline worded on the confirmatory run; named only through the triage.
- **OD 9.110 (230)**: "**Proposed**: none of the three in the tested model before the confirmatory run".
- **OD 9.119 (239), point (5)**: "its space and selection criterion are written down before the confirmatory run".
  The row is listed; this second deadline in it is not.
- **OD 9.117 (237)**, the owner's own words: "a thorough pass for similar cases before the experiments". The row is
  listed with the session's wording only.
- **OD 9.130 (250)**: "how (a) is met before the exam, either by scoring the lockbox first or by testing a model
  fitted on the training split"; "after the lockbox is scored, the experiment is repeated with the whole-data
  training of (a)". The row is listed; these are the parts of its hold that name the scoring.
- **OD section 10, line 308**: "**Mine, after the rebuild and before any confirmatory run.**" (history, as the
  section is). Section 2.3 lists 279-281, 303 and 315-316 and not this.

Living documents and code outside the three files (the report says it did not search these exhaustively):

- `docs/data_sources.md` line 8: "The pin is kept at that tag until it is updated before the lockbox draw (decision
  9.151, ruled 24 November 2026, not built)"; line 69: "**Since 4 November 2026 the release is the latest Reactome
  serves, until the lockbox is drawn**".
- `docs/generated/rebuild_leakage_cost.md` line 67: "Whichever is chosen has to be written down before the held-out
  set is drawn".
- `docs/item37_rulings_draft_2026-11-13.md` line 1249: "pass its identifiability screen after the held-out draw".
- `docs/confirmatory_runbook.md` lines 28-34 ("The held-out set is not drawn. ... redraws the held-out set on it by
  the target partition of item 25, only on the owner's go-ahead"), 92-96 (item 38 (g)) and 204-206 ("an amendment
  needs a dated entry in the specification before the first lockbox run").
- `docs/study_sheet.md` line 11, its end: "Suggested order: 9.158, whose amendment is owed before the lockbox draw."
  And the diagram source `docs/study_sheet_figures/sources/e14e5c78-5ab9.jsx`: "min-to-members (pre-confirmatory
  only, (i))".
- Code comments and docstrings that state the hold (CLAUDE.md's rule on comments applies when 9.165 is recorded):
  `experiments/fetch_reactome_pathways.py` 9-10 ("it is used until the lockbox is drawn (decision 9.111"),
  `experiments/build_neuronal_graph_variant.py` 7 ("the latest release until the lockbox is drawn, decision 9.111"),
  `mechanistic_pathway_learning/models/support_reach.py` 30 ("would let lockbox membership shape the model before
  the lockbox is scored"), `experiments/draw_sourcing_sample.py` 24 ("only once the held-out set is drawn"),
  `tests/test_reactome_release_link.py` 3, `tests/test_combined_perturbations.py` 4 ("safe to add after a held-out
  set is drawn").
- `configs/registered_rules.json`: `minimum_positives_to_score`, `tested_models` and `robustness_models` have
  `experiments/score_confirmatory.py` as code location; the report's list of rules resting on the single draw has
  six and `module_support_minimum_reach`. Whether these three belong is a judgement; none sets a deadline.

History only (struck or dated): OD 9.38 (158, struck), "the **baseline set is named and closed before the experiment
runs**"; PR 157 and 736-747 (how `lockbox_v1`/`v2` were drawn to 20 percent); PR 1106-1112 ("TTR is a lockbox
perturbation whose graph neighbourhood this amendment changes after the lockbox was drawn").

### 3. Classifications

None found wrong. Notes: 9.130 is rightly a hold to the scoring, not the draw. 9.134 is a hold on sampling and also
an ordering ("fix the held-out split first and permanently"), which the report quotes. Questions 31 and 55 are put
among those that wait on the draw although their reports say "It can be answered at any time." and "It can be
answered later."; the report says openly (section 1.2) that the deadline is row 9.151's and not the reports', which
is correct by the row's "**Before the draw, in order:**". 9.53 and 9.119 are listed among deadlines "open" in section
4 (b) with the note that they are worded on the first confirmatory run, which is how the rows read.

### 4. Limits

PR's 334 matching lines were not each read; the search for missed PR lines used timing patterns and skipped lines
within two of a line the report cites. Records under `docs/records/` and `docs/drafts/` were not searched. Code was
searched by pattern only. No text addressed to an AI assistant was met.
