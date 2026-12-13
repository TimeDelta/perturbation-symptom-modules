# Recheck of the fix to `adcy7_jiang2013_reading_2026-12-12.md` (decision 9.97, sheet No. 62)

A recheck pass on Fable 5.2 (claude-fable-5-2), 12 December 2026. It verifies the fix of the one blocking finding of
the checks (B1 of `adcy7_jiang2013_reading_2026-12-12.check.md`; the mechanical check, `...mech.md`, holds none). It
edits nothing but this report and its log, `adcy7_jiang2013_reading_2026-12-12.recheck.progress.md`. It proposes and
rules nothing.

## Result

**No finding is still blocking.** B1 is met by the record as it now stands. Two non-blocking notes are below.

## B1, point by point

The record's section 7, last two sentences of the proposal paragraph (lines 192-197), now read:

> ADCY7 would then take no G beta gamma edge, as ADCY4 takes none, for a different reason: for AC4 cell-free tests
> state the conditional stimulation and no gene is named; for AC7 no cell-free test was found (by searches of titles
> and abstracts, section 9), and the only dimer a source names (Gβ1 and Gγ2, Yoshimura et al. 1996) is in transfected
> cells, which the standard does not count. This does not place ADCY7 in the class row 9.97 names, "AC2, AC4, AC5 and
> AC6", of which AC4 is the member left with no edge: whether AC7 belongs to that class is the thing not sourced under
> the standard.

| point of B1 | the record now | checked against | result |
| --- | --- | --- | --- |
| A dimer is named for AC7, in transfected cells only | "the only dimer a source names (Gβ1 and Gγ2, Yoshimura et al. 1996) is in transfected cells, which the standard does not count" | Yoshimura et al. 1996 (PMID 8700117; the PubMed record holds no DOI), abstract, PubMed connector, today. According to PubMed: HEK 293 cells "transiently transfected with adenylyl cyclase cDNA", and "cells that were transfected with D1A receptor and G beta 1 and G gamma 2 cDNAs". Row 9.97: "an edge resting on transfected cells alone does not count as sourced for them" | **Met** |
| "exists" says more than a search of titles and abstracts can | "no cell-free test was found (by searches of titles and abstracts, section 9)" | the record's sections 6 and 9 | **Met** |
| "a member of the class left with no edge" against the class row 9.97 names | "This does not place ADCY7 in the class row 9.97 names, "AC2, AC4, AC5 and AC6", of which AC4 is the member left with no edge" | row 9.97, `docs/open_decisions.md` line 217 on this worktree: "AC4 is the one member of the class "AC2, AC4, AC5 and AC6" left with no edge" | **Met**; the quotation is word for word |
| The AC4 half, reworded by the fix from "a cell-free test exists" to "cell-free tests state the conditional stimulation" | as quoted above | `cyclase_gnb5_and_ac3478_2026-12-08.md`, lines 260-263 and 357: three cell-free tests (Gao and Gilman 1991; Zimmermann and Taussig 1996; Warner et al. 1995), each stating stimulation only with Gs alpha, none naming a subunit. Not re-read at source by this pass | **Holds** as that record has it |

The old wording ("neither exists", "member of the class left with no edge", "stand beside ADCY4") is nowhere left in
the record. The main conclusion, no G beta gamma edge into ADCY7, is unchanged, and the new sentences agree with
section 6's last paragraph and with the summary. The fix log's account of what it read and changed is accurate.

One limit: the record is not yet tracked in git, so this pass could not show by a diff that the fix touched nothing
else; the rest of the record reads as the two checks describe it.

## Non-blocking notes

**R1. Row 9.97 does mention AC7 beside the class.** Q2's design in the row reads "AC2, AC4, AC5 and AC6 (AC7 in
prose)". The record's new sentence quotes the class as the No. 61 ruling names it, which is right, and says AC7's
membership is not sourced under the standard, which is also right; a reader who opens the row will meet the
parenthesis, and the record could name it so that the two are read together. Nothing in the proposal turns on it.

**R2. "the only dimer a source names" is bounded by the sources in hand.** Section 6 says it exactly ("The only source
in hand that names G beta and G gamma genes with AC7"); section 7 drops "in hand". The wording is the one the check
itself gave as supported, and the search's reach is stated in the same sentence for the cell-free half, so this is
not blocking. The same abstract also reports a scavenger experiment for AC7 (according to PubMed, transducin alpha
"suppressed the stimulatory effect of morphine on type VII adenylyl cyclase"), likewise in transfected cells; the
cyclase record holds it and the conclusion is not touched by it.

The non-blocking findings of the two checks (N1 to N11; the mechanical check's six notes) were outside the fix and
this recheck, and stand as filed. N1 remains the one the substance check says the owner should see.

## Read by this pass

| source | how | used for |
| --- | --- | --- |
| Yoshimura, Ikeda and Tabakoff 1996, Mol Pharmacol 50:43-51, PMID 8700117 (no DOI in the PubMed record) | abstract, PubMed connector, 12 December 2026; not saved, the cyclase record's line 267 holds the same phrases; no licence verified | B1, first point; R2 |
| `docs/open_decisions.md`, row 9.97 (line 217), this worktree | on disk | the class and the standard |
| `cyclase_gnb5_and_ac3478_2026-12-08.md`, lines 255-270 and 352-360 | on disk | the AC4 half |
| the record, the two checks, the fix log | on disk | the fix itself |

No permission request was made, no site refused, and nothing read carried text addressed to an AI assistant.
