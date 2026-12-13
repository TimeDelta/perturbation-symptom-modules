# Recheck of the fix to `item37a_same_pore_populations_2026-12-12.md` (12 December 2026)

A verification of the fix pass (`item37a_same_pore_populations_2026-12-12.fix.progress.md`) against the six findings
of the two checks (`.check.md` B1 and B2; `.mech.md` 1 to 4), on claude-fable-5-2 throughout. It edited nothing but
this file and its log (`item37a_same_pore_populations_2026-12-12.recheck.progress.md`). It rules nothing. As in the
record, every statement about reactions and catalysts is about the scratch build of 6 December 2026 (commit
`4fc91c9c`), not a committed graph; no v5 graph exists.

**Verdict.** Findings 1 to 4 and 6 are met. Finding 5 is met in its three required parts (tie-breaks written out, the
count given as a range with rules, the K2P exception stated), with **one defect left in the range the fix added**: a
channel-forming statement the pass itself read in full (Storch et al. 2012, TRPC1 with TRPC3, TRPC6 and TRPC7) is
missing from the crossing table, so the row labelled "every channel-forming statement read joins" is 84 by its own
rule and not 85. That is the one item still blocking; it is a small text correction (section "Still blocking").

What was confirmed about the fix's scope: `git diff` shows the CSV and its build script unchanged against HEAD, and
the fix pass's saved `record.before.md` is byte-identical to HEAD's record, so the diff of the record is the fix.

## Finding by finding

| # | Finding | State | Basis (re-read in this recheck) |
|---|---|---|---|
| 1 | Cui 2001's DOI "correction" | **Met in the record.** The CSV half: **the log's answer holds.** | According to PubMed (connector, PMID 11136227, read again): doi 10.1073/pnas.98.2.729 ([DOI](https://doi.org/10.1073/pnas.98.2.729)), pii 011370498. NCBI's converter: 10.1073/pnas.011370498. Crossref requested again (21:26:58 UTC, `experiments/read_public_page.py`): `works/10.1073/pnas.011370498` answers 301 to `works/10.1073/pnas.98.2.729`, then 200 with the Cui record (SHA-256 `08a8aaf3...`, the same bytes the mechanical check saved). Section 5 item 11 keeps the PMCID half (the converter gives PMC5599800 for PMID 28790178) and now gives the three renderings and names the canonical DOI; section 10's row carries the canonical DOI; section 12 item 6 files only the PMCID. The CSV's three label lines still carry the second form: the mechanical check allowed either provided the record says which is canonical, and it does. |
| 2 | Line 47, a rewording given as 37a's words | **Met.** | `docs/preregistration.md` line 2871: "TRP reaction `RCT_3295579` is split into one node per co-assembled population". The record now quotes 37a (v) with those words. |
| 3 | "Homotetramer" attributed to seven entries | **Met.** | Saved UniProt rows (`work/uniprot_all.json`): KCNA3 and KCNA10 "Homotetramer"; KCNC4 "Homotetramer (Probable). Heterotetramer of potassium channel proteins (By similarity)"; KCNH3, KCNH4, KCNH8 "homo- or heterotetrameric complex of pore-forming alpha subunits"; KCNJ14 empty. The record's sentence is split that way. |
| 4 | 19 G beta and gamma genes | **Met.** | Section 5 item 7 reads 17 (GNB1-5, ten GNG genes, GNGT1-2), as the CSV and section 4 row 32 hold. |
| 5 | B1: the strict grain is not one rule | **Met, except one crossing and one number (below).** | Tie-breaks 1 to 5 are at the end of section 2 and match what the column does (recount from the CSV: 98 populations without CHRNA9's, 56 at the reaction grain, 14 and 13 on more than one reaction, 117 and 74 nodes). The range of section 3 carries a rule beside each number; the arithmetic from 98 holds (K2P 95, TRPV1/TRPV3 94, Kv2/Kv3/Kv10/Kv11 91, Kir4.1/5.1 with Kir2 90, GABA_A-rho 89; K_ATP 88, ANO1/ANO2 87, alpha-7 86, TRPC1/4 with TRPC1/5 85; the joined Kv set is 20 genes). My own rescan of the subunit comments of all 197 pore genes for the symbol of a gene in another population returns the fix log's list and nothing more; the function comments and the saved Concise Guide add none. Section 4 no longer says "No source read supports any other pair of reactions as one pore": it lists the crossings, states the K2P exception and gives its reason as the pass's own. Section 8 moves 56 and 98 out of "Measured". "One method across families" and "one pore that sources name" are gone; 92 is marked as resemblance. The CSV's same-pore rows were not completed: **the log's answer holds**, since the finding allowed the exception to be stated instead. **Not met:** the Storch 2012 crossing and the 85 that depends on it. |
| 6 | B2: "closest to physiology" for option A (b) | **Met.** | Option A separates what a node is from what it weighs for (a), (b) and (c); no option carries the label; (b) is called the physiological option for a node's identity only, and only with G; its weight is stated as not shown closer, with the paralogue counts (Kv 13, Nav 9, Cav1 4, the TRP reaction 12, `RCT_1299304` 3; recounted from the CSV) and the GTEx values (SCN4A 0.27, SCN5A 0.80, SCN10A 0.01, SCN11A 0.41, CACNA1S 0.50, KCNA10 0.00; re-read from `work/gtex_brain_max.json`). The KCNK6 and KCNK7 sentences are in the saved UniProt function comments as quoted. Option G says from its side that A (b) weighs such pores without it. "2 to 4 of 47 populations" is at preregistration line 2983. |

## Still blocking

**B1, residual: the Storch 2012 crossing is missing, and 85 is 84 under the rule written beside it.**

- Storch et al. 2012 was read in full by the pass (section 6; saved `work/PMC3271006.plain.txt`). Its abstract:
  "TRPC1 was shown to form functional heteromeric, receptor-operated channel complexes with TRPC3, -4, -5, -6, and -7
  indicating that TRPC1 proteins can co-assemble with all members of the TRPC subfamily." The CSV's TRPC1/4 note
  already says "Storch 2012 ... has TRPC1 also with TRPC3, -6 and -7; Hofmann 2002 and Broeker-Lai 2017 do not."
- That is a channel-forming statement in a source read, across two of the column's populations (TRPC1/4 and TRPC1/5
  on one side, TRPC3/6/7 on the other, apart by 37a (v)). Disputed statements are in the crossing table already
  (Kv2 with Kv10 and Kv11 "against the Guide"), so being disputed by Hofmann 2002 does not take it out.
- What it makes wrong in the record as fixed:
  1. Section 4's table of "Pores that a source names across two of the column's populations, and that the table does
     not join" lacks the row, while tie-break 3 says "Section 4 lists them all". It belongs with the rows "apart by
     ruling (37a (v))", which become five, the table thirteen.
  2. Section 3's row "Every channel-forming statement read joins, across families and reactions, the ruled splits
     too" is **84**, not 85 (TRPC3/6/7 joins the TRPC1 set), and the bare-interaction figure is 81, not 82. The row
     "the same, the ruled splits kept" stays 89, because the TRP populations are a ruled split.
  3. The places that carry 85: section 1 item 2 ("from 85 or 89"), the section 3 heading ("85 to 98 and above"), the
     paragraph "From 98: ..." (its last step), the No. 48 paragraph ("between 85 and 98"), section 8 ("53, 85, 89 and
     92") and option A (b) ("89 or 85").
  4. Section 3's sentence on where the crossings come from ("a search of the saved UniProt subunit comments ..., and
     from Cui 2001 and Tien 2013") should add Storch 2012.
- The other way to meet it, if the fix prefers not to move the number: word the 85 row's rule as what was actually
  applied (UniProt's subunit comments, Cui 2001 and Tien 2013) and say beside it that Storch 2012's statement would
  make it 84. Either way the row and the crossing must agree with section 6.

## Not blocking (new, seen while verifying)

1. **A fourth bare interaction.** UniProt's ANO1 and TRPV4 entries each read "Interacts with" the other "(By
   similarity)". The fix log has it (step 6, "not a shared pore"); the record's sentence on bare "Interacts with"
   statements names only the Kv and P2X ones. A chloride channel and a cation channel are not one pore on any rule,
   so no count moves; one clause would make the list complete.
2. **"More than 98" under ruling 1's standard is a direction, not a count**, and the record says "not counted". One
   thing pulls the other way and could be said beside it: UniProt's function comments give native wording for the
   K2P crossings (KCNK1 with KCNK2 in hippocampal astrocytes; "heteromeric KCNK1:KCNK9 enables currents in
   hippocampal dentate gyrus granule neurons (By similarity)"; KCNK18 with KCNK2 or KCNK10 "In trigeminal ganglia
   sensory neurons"), so on a native standard some crossings would join while many within-family joins would come
   apart.
3. **The header sentence** "According to PubMed, the records, PMCIDs and DOIs of the papers are as cited here" is now
   true of the record's text; the CSV's Cui labels carry the PMC form, which item 11 says.
4. The non-blocking points of the two checks that the fix did not take up (Tweety and ANO6 wording, the Pountney
   request, "mural cells first" in quotation marks, the capital P, and the rest) stand as those checks left them.

## What was re-read or recomputed here

| Item | Source | Result |
|---|---|---|
| Scope of the fix | `git diff` against HEAD; `FIX-SAMEPORE_tools/record.before.md` | only the record changed; CSV and script untouched |
| 37a (v), 37a (vii), rulings 1 and 2 | `docs/preregistration.md` lines 2871, 2983; `docs/item37_rulings_draft_2026-11-13.md` lines 346-347 | as the record now quotes them |
| Cui 2001 identifiers | PubMed connector (metadata and converter); Crossref through the reader, saved in `.../scratchpad/fable_queue_1212/RECHECK-SAMEPORE_pages/` | canonical DOI 10.1073/pnas.98.2.729; the second form redirects (301) to it |
| Population counts, units per reaction | the CSV, recounted | 98, 56, 14, 13, 117, 74; Kv 13, Nav 9, Cav1 4, TRP 12 |
| Crossings | saved UniProt subunit and function comments (276 entries), the saved Concise Guide, Storch 2012, Hofmann 2002, Bröker-Lai 2017 saved texts | the fix's list, plus Storch 2012's TRPC1 with TRPC3/6/7 |
| Quotations the fix added | saved UniProt rows; Cui's saved PMC text | those checked (the UniProt strings of the tie-breaks and the crossing table, and Cui) are present word for word |
| GTEx values in option A | `work/gtex_brain_max.json` (the pass's extraction of the pinned file) | as stated |

Limits: the crossing rescan matched gene symbols, as the fix's did; the pinned GTEx file itself was not re-read
(the substance check recomputed it); the 143 UniProt entries were searched by script, not read one by one; the works
carried from 27 and 28 November other than the Guide, Hofmann, Storch and Bröker-Lai were not searched for crossings.
No refusal was met and no request was left on a permission prompt. The PubMed connector's results carry a notice
addressed to the tool's user (name PubMed and link each DOI); reported here as the record does, and PubMed is named
and the DOI linked above because citing the source is this check's task. No reply was stopped; the model did not
change.
