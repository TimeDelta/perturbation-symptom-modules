# Fix log: adcy7_jiang2013_reading_2026-12-12.md, blocking findings of the checks

A fix pass on Fable 5.2 (claude-fable-5-2), 12 December 2026. It edits the record only; no commit. One blocking
finding was handed over: B1 of the substance check. The mechanical check holds no blocking finding.

## Step 1. Read the record, the substance check (B1) and the mechanical check

- Record section 7, last sentence of the proposal paragraph (lines 192-193 before the fix): "ADCY7 would then stand
  beside ADCY4 as a member of the class left with no edge, for a different reason: for AC4 a cell-free test exists and
  no gene is named; for AC7 neither exists."
- Searched the record for the same wording elsewhere ("neither", "member of the class", "exists"): only this sentence.
  The summary and section 6 do not repeat it.

## Step 2. Sources re-read for B1

- **Yoshimura et al. 1996 (PMID 8700117, Mol Pharmacol 50:43-51; the PubMed record holds no DOI), abstract, PubMed
  connector, today.** According to PubMed, the abstract reads: HEK 293 cells "transiently transfected with adenylyl
  cyclase cDNA"; "We also expressed the adenylyl cyclases in cells that were transfected with D1A receptor and G beta 1
  and G gamma 2 cDNAs. Dopamine was more efficacious in stimulating type VII adenylyl cyclase activity in cells
  concomitantly transfected with the beta gamma subunit cDNAs". So a dimer is named for AC7 (Gβ1, Gγ2), in transfected
  cells only. B1's first point holds. Not saved to disk: the abstract is as the cyclase record of 8 December 2026
  already quotes it (its line 267).
- **Row 9.97 of `docs/open_decisions.md` on this worktree.** It reads, for No. 61: "AC4 is the one member of the class
  "AC2, AC4, AC5 and AC6" left with no edge", and Q2's design names "AC2, AC4, AC5 and AC6 (AC7 in prose)". So the
  class as the row names it does not hold AC7. B1's third point holds.
- **Cyclase record `cyclase_gnb5_and_ac3478_2026-12-08.md`, lines 260-262 and 357,** for the AC4 half of the sentence:
  cell-free tests from three groups (Gao and Gilman 1991; Zimmermann and Taussig 1996; Warner et al. 1995), no subunit
  named. The AC4 half is right; "a cell-free test" is reworded to "cell-free tests", as that record has it.
- **The record's own section 9:** the second-source search was of PubMed titles and abstracts, so "exists" for AC7
  says more than the search can. B1's second point holds.

## Step 3. Change made (B1: fixed in the record)

Section 7, proposal paragraph, last sentence replaced by:

> ADCY7 would then take no G beta gamma edge, as ADCY4 takes none, for a different reason: for AC4 cell-free tests
> state the conditional stimulation and no gene is named; for AC7 no cell-free test was found (by searches of titles
> and abstracts, section 9), and the only dimer a source names (Gβ1 and Gγ2, Yoshimura et al. 1996) is in transfected
> cells, which the standard does not count. This does not place ADCY7 in the class row 9.97 names, "AC2, AC4, AC5 and
> AC6", of which AC4 is the member left with no edge: whether AC7 belongs to that class is the thing not sourced under
> the standard.

Made by a uniquely-anchored replacement (the old text occurred once). Nothing else in the record was touched; the main
conclusion (no G beta gamma edge into ADCY7) is unchanged, as the check found it stands.

Citations and quotations: no new work is cited (Yoshimura et al. 1996 and row 9.97 were already cited in sections 1, 6
and 8). One quotation is new to the record: the phrase "AC2, AC4, AC5 and AC6" from row 9.97 of
`docs/open_decisions.md`, checked today to be in that row word for word. No existing quotation was altered.

## Answered instead of fixed

Nothing. The one blocking finding was fixed. The non-blocking findings (N1 to N11 of the substance check, the six
notes of the mechanical check) were not in this pass's brief and are untouched.

## State

Finished. No stop: the model stayed Fable 5.2 throughout and no reply was stopped.
