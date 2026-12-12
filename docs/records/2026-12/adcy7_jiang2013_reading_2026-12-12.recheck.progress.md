# Recheck log: adcy7_jiang2013_reading_2026-12-12.md after the fix of B1

A recheck pass on Fable 5.2 (claude-fable-5-2), 12 December 2026. It writes the recheck report and this log only.

## Step 1. Read the record as fixed and the fix log

- Record section 7, lines 192-197, holds the new wording the fix log gives. Next: read B1 in the substance check,
  the mechanical check, row 9.97, the cyclase record's AC4 lines, and Yoshimura et al. 1996 at PubMed.

## Step 2. B1 in the substance check; the mechanical check

- `adcy7_jiang2013_reading_2026-12-12.check.md`, section 2: B1 has three points (a dimer is named for AC7, in
  transfected cells only; "exists" says more than a title-and-abstract search can; "a member of the class left with no
  edge" against row 9.97's class). It is the only blocking finding. `...mech.md` line 13: "Blocking: none".

## Step 3. Sources re-read

- **Yoshimura et al. 1996, PMID 8700117 (no DOI in the PubMed record), abstract, PubMed connector, today.** According
  to PubMed: HEK 293 cells "transiently transfected with adenylyl cyclase cDNA"; "We also expressed the adenylyl
  cyclases in cells that were transfected with D1A receptor and G beta 1 and G gamma 2 cDNAs. Dopamine was more
  efficacious in stimulating type VII adenylyl cyclase activity in cells concomitantly transfected with the beta gamma
  subunit cDNAs". The fix log's quotation is word for word; the dimer is named in transfected cells only. Not saved:
  the cyclase record (line 267) already holds the same abstract.
- **Row 9.97, `docs/open_decisions.md` line 217 on this worktree.** Holds, word for word: "AC4 is the one member of
  the class "AC2, AC4, AC5 and AC6" left with no edge"; "AC2, AC4, AC5 and AC6 (AC7 in prose)" in Q2's design; "are
  added only where they can be sourced"; "an edge resting on transfected cells alone does not count as sourced for
  them".
- **`cyclase_gnb5_and_ac3478_2026-12-08.md` lines 260-263 and 357.** AC4: cell-free tests from three groups (Gao and
  Gilman 1991; Zimmermann and Taussig 1996; Warner et al. 1995), each stating stimulation only with Gs alpha, none
  naming a subunit. "cell-free tests state the conditional stimulation and no gene is named" holds.
- **The record, sections 6 and 9.** Section 6's last paragraph ("The only source in hand that names G beta and G gamma
  genes with AC7 stays Yoshimura et al. 1996") agrees with the new sentence; section 9 states the search's reach.

## Step 4. The record as fixed

- Lines 192-197 hold the new wording. A search for "neither exists", "member of the class" and "stand beside" finds
  nothing left. The record is untracked in git, so what else the fix touched cannot be shown by a diff; the summary
  and sections 4 to 6 read as the checks describe them.
- Result: B1 met on all three points. Two non-blocking notes (report). Report written.

## State

Finished. Model Fable 5.2 throughout; no stop, no permission request, no refusal by a site.
