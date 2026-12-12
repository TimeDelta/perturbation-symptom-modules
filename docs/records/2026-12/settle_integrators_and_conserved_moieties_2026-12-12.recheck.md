# Recheck of the fix: settle_integrators_and_conserved_moieties_2026-12-12.md

Recheck on Fable (`claude-fable-5-2`), 12 December 2026; no fallback and no stopped reply. It verifies the fix pass
(`settle_integrators_and_conserved_moieties_2026-12-12.fix.progress.md`) against the one blocking finding of the
mechanical check (`.mech.md`, B1) and the four of the substance check (`.check.md`, B1 to B4). It edits nothing but
this report and its log (`.recheck.progress.md`). No graph was measured and none is needed for this.

**Result: all five findings are met by the record as it now stands. Nothing is still blocking.** Six small
left-overs are listed in section 3; none changes a conclusion or an option.

## 1. How it was checked

- The record was read whole (818 lines), with both checks' blocking sections and the fix log.
- The saved sources were re-read, not the fix log's account of them: Czachura and Rasmussen 2000
  (`bbe969bf3369e57c.txt`), Le Poul et al. 1995 and Leinekugel et al. 1992 (`127a777ad2032940.txt`), Karin et al.
  2020 full text (`pubmed_connector_fulltext_PMC7364861.json`), Petroff et al. 1996, Petroff and Rothman 1998 and
  Mattson et al. 1994 (`defa3bf02710cf8f.txt`), all in `.../fable_queue_1212/SETTLE-INTEGRATORS_pages/`; Castro et
  al. 2003 (`44ca50cfa6da384e.txt`) and the three Rimvall/Sheikh/Martin abstracts (`652060b3f5ca7fab.txt`) in
  `.../fable_queue_1212/CHECK-SETTLE-INTEGRATORS/pages/`. No new page was fetched.
- A script (`.../fable_queue_1212/RECHECK-SETTLE-INTEGRATORS/q.py`) compared 33 quotations of the corrected places
  with the source each is cited to, after folding whitespace and hyphen forms: all 33 are word for word there.
- The record was swept for every withdrawn wording; each remaining occurrence is the corrected statement or the
  earlier wording named as earlier.

## 2. Finding by finding

| # | finding | verdict | what the record now holds, and what was re-read |
| --- | --- | --- | --- |
| 1 | mechanical B1: "a desensitization of the 5-HT1A receptor" cited to Le Poul | **met** | Section 2.2, raphe row: the quotation is followed by "(Czachura and Rasmussen 2000, read from a shifted dose-response to the agonist; no site named)"; "(Le Poul et al. 1995, slices and autoradiography)" follows only "as early as after a 3-day treatment" and "At no time". Re-read: the phrase is in Czachura's abstract ("indicating a desensitization of the 5-HT1A receptor during this period") and absent from Le Poul's. The spliced "at no time" now reads as in the source. |
| 2 | substance B1: stress axis, cortisol | **met** | Section 0 item 3, the 2.2 row (title, both cells), note 6, new note 7, option A2 and question 1 all say CRH and ACTH adapt while cortisol and the gland masses stay moved for as long as the drive is held; the earlier cortisol quotation is kept and placed as the second stage after the over-activation stops. Re-read: both new quotations are in the passage on the stress pulse; "returns to baseline levels but ACTH remains blunted" is in the passage on stages "after HPA over-activation stops", "2-6 weeks after resolution"; equations (9) and (10), dC/dt = w_C C (x1 - 1) and dA/dt = w_A A (x2 - 1), pin x1 and x2, and the text gives cortisol's baseline as "proportional to the input u". No place left reads the settled state as showing cortisol at rest. Grade unchanged (a model, one source), rightly. |
| 3 | substance B2: "coupling" | **met** | The row states the measured thing (reduced functional response, binding unchanged), then Le Poul's own inference and Castro et al. 2003's contrary measurement side by side, "The disagreement is recorded, not settled"; the `couples_primary` mapping "rests on Castro et al. 2003, which this pass did not read in full ... it is not proposed until both are read in full". "Coupling" as a finding is gone from section 0 item 3, 2.4, 2.5, 2.6 C5 and option A2. 2.6 now says whether the residual is zero is not settled, pointing to 2.2 note 4; the 40 and 60 to 80 per cent of neurons are in the row, in 2.6 and in option B1. Section 4 item 9 lists both full texts as owed. Re-read: Castro's abstract holds "The density of 5-HT(1A) receptors was unchanged", "+3.7 vs. +31.2% in vehicle" and "occurs at G protein level"; Le Poul's holds the contrary sentence as quoted. See left-over (a). |
| 4 | substance B3: the GABA cap's mechanism | **met** | The row gives reduced synthesis as "the authors' hedged inference and not a measurement", adds the two patients whose GABA fell over 1 to 2 years, says "Mechanism: not named in the human sources read", quotes the rat abstracts, and replaces the edge with "No edge is named for the cap"; 2.3's counter-case no longer opens "Measured ... inhibits" and its last sentence reads "the cap is whatever a source names for it"; 2.5 has a days-scale row for the amount of GAD67 and section 0 item 6 names it; section 4 items 8 and 10 follow. Re-read: every figure is in the abstracts (7 days, 2.3-fold, total activity down 30%, "a 75-80% decrease in GAD67 levels", mRNA unchanged, "after two to four daily injections"). The fix pass's added caution (the abstracts do not show GAD67 by itself accounts for the plateau) is fair. See left-over (b). |
| 5 | substance B4: every pool an integrator by type | **met** | Section 0 item 4, 1.1 row (ii) and the paragraph under it, 2.3 (new heading, dated opening paragraph, "Inferred, for the graph"), 2.4's pool bullet, 2.6 B3 (2), option A1, "the sources favour" and question 1 carry the three conditions (supply independent of the level, a single consumer, every sink in the graph), the size of the evidence (one derivation, one fibroblast abstract, one counter-case) and the statement that A1 applied by type where supply sees the level is the less physiological version and needs a recorded justification. 2.3's Leinekugel paragraph, 2.6 B7 and question 4 mark the absence of a settled state as inferred from a measured turnover threshold. Section 4 item 11 lists the census as owed. Re-read: Leinekugel's abstract measures uptake and turnover of fed substrate against residual activity; "substrate accumulation rates" is in its sentence about the model. See left-over (c). |

**The fix log's answers.** (1) Editing in place and not by a dated section: holds. `configs/documentation_registry.json`
registers the record `append_only: false` ("append_only is set when it is filed, since the pass may still revise
it"), every corrected place carries the date, and where a conclusion changed the earlier wording is named beside it.
The record's first-line comment ("corrected by a dated addition, not by an edit") will be true once it is filed.
(2) Non-blocking findings of the two checks left unapplied: holds as an answer; they were outside the brief and still
stand (substance N1 to N11, mechanical N1 to N9). (3) `derivation_checks.py` unchanged: holds; K2 is right for its
case and the record now states the case. (4) The four added works read as abstracts only, with nothing to rest on
them until read in full: holds, and the record says so in section 7 and section 4 items 9 and 10.

## 3. Left-overs, none blocking

a. **Raphe row, grade cell:** "site of the change: two sources that disagree, one an abstract only". Le Poul et al.
   1995 was also read as an abstract only (section 7; section 4 item 9 says "Both were read as abstracts"). The cell
   should say both are abstracts, so that Le Poul is not read as the fuller source.
b. **2.3, counter-case, last sentence** ("So a pool whose supply sees its level does reach a settled state ..."). The
   rat abstracts show a settled state and a supply that sees the level; they do not show the second causes the
   first, as the row itself says. Also not in the record: in Rimvall and Martin 1994 GABA rose with dose ("1.5- (30
   mg of GVG/kg) and fourfold (150 mg of GVG/kg)"), so the rat range read does not reproduce the human dose plateau.
c. **2.7 C2** ("fits pools only") and **option D with question 4** ("(D2) and (D3) are numerical choices") do not
   repeat that they concern pools meeting 2.3's three conditions. 2.3 already says a pool with a sourced cap takes
   what the source names, so there is no contradiction, only a missing pointer.
d. **2.2 note 3:** "because the 5-HT1A autoreceptor has one" states an integrator there, while exactness is marked
   not settled two notes on.
e. Lines 95 and 279 run past 120 characters after the edits (the fix log says new prose lines were rewrapped).
f. Section 7: the Sheikh and Martin 1998 DOI holds angle brackets, which a Markdown renderer may swallow; code
   formatting would keep it.

Still owed, as the fix log says: the mechanical (Opus) check of the new quotations and identifiers, licences for
the four added works (Opus), and the full texts of Le Poul et al. 1995, Castro et al. 2003, Rimvall, Sheikh and
Martin 1993 and Rimvall and Martin 1994.
