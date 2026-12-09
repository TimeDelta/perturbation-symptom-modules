# Critic: completeness of owner_questions_1208.md (8 December 2026)

Collation only; no outside source read. The sheet was not edited. Records read as filed in `fee608e3` (exported to
`critic_work/at_fee608e3/`); `docs/status.md` and `docs/open_decisions.md` read at `a7c4d4f8`. For each of the 19
records, the record, its check and its recheck (for G1 and G2, the `check/*.verify.md` in the record's folder) were
searched for "owner", "question", "Q-", "to decide" and "ruling" independently of the sheet. Every hit not quoted in
the sheet and not inside a range an entry cites (582 lines) was read by hand, and each record's own question section
was mapped entry by entry. Scripts: `critic_work/parse_sheet.py`, `verbatim.py`, `coverage.py`. Log:
`critic.progress.md`.

Line numbers: the worktree's HEAD (`df43906c`) has 9 more lines in the item 21 record than `fee608e3`: a bibliography
note added at line 796 by `523e7cd9`, holding no question. The sheet's line numbers for that record are right for
`fee608e3`. In the current file, everything after line 795 sits 9 lines lower. For example, No. 1's "section 12,
lines 891-892" is now at lines 900-901.

## 1. Questions in a record that the sheet lacks

**No question proper is missing.** Every numbered question and every unlabelled choice a record leaves to the owner
maps to an entry, in all 19 records. The checks and rechecks add no question that the records do not carry.

**Not carried: requests for the owner to open a page, from four records.** The sheet carries requests of this kind
for other records: Nos. 83, 171, 172, 178-180, 194, 195 and 196, and the addresses inside Nos. 77 and 143. Its
section 4 heading names "pages or copies for the owner to open, licences left unverified". The requests below are not
in the sheet; none of these addresses occurs in it:

- **Nax record**
  - rec l.258-259: the licence of Salgado-Mozo et al. 2023 is "not verified on a licence sentence"; "The address for
    the owner to open: `https://www.jneurosci.org/content/43/49/8306`."
  - rec l.703-705: Hiyama et al. 2002, "For the owner to open: `https://doi.org/10.1038/nn0602-856`."
  - rec l.711-712: Grob et al. 2004, "For the owner to open: `https://doi.org/10.1523/JNEUROSCI.3720-03.2004`."
  - recheck 3.6, l.111-114: Tremblay et al. 2011, "give `https://doi.org/10.1152/jn.00417.2010` for the owner to
    open". The recheck adds: "This paper is the fuller of the two behind the one line that reports a standing leak,
    which bears on 7.3." 7.3 is No. 69.
- **pH compartment record:** rec l.950-955 (repeated in the recheck at l.148, 268 and 388): `lu2008dual`'s licence is
  "unverified"; "For the owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and
  https://pmc.ncbi.nlm.nih.gov/articles/PMC2295207/". The g6 collator set this aside as "not a question".
- **pH isozymes record:** rec l.911-913 (recheck round 1, l.96-98): `kornhuber2015secretory` is "unverified"; "the
  address for the owner to open is https://doi.org/10.1515/hsz-2015-0109".
- **pH predictors record:** rec l.723-724 and l.891-892 (check l.124; recheck l.124-125 and l.223-224): the typeset
  wording of `gado2025machine`; "The address for the owner to open is https://doi.org/10.1038/s42256-025-01026-6".
  The g7 collator set this aside as "not a choice".

**A notice, not a question, also not carried.** pH curation record, check M1. The record (l.670-674) says: "**For the
session to tell the owner:** one page was read by a plain shell request and not through
`experiments/read_public_page.py`; the UniProt licence does not rest on it." The page is
`rest.uniprot.org/help/license`. The check repeats it at l.94-99 and l.180, and the recheck at minor 9, l.90. g5 set
it aside on purpose. It is listed here only so that the session passes it on.

## 2. Questions quoted inexactly

No wording difference was found. Every quoted passage occurs in its record, check or recheck. The only differences are
dropped emphasis marks. The sheet's opening admits dropped bold marks, but not dropped backticks (No. 21).

| No. | Sheet | Record |
|---|---|---|
| 1 | "One question the session must put, not this pass: whether ..." | "**One question the session must put, not this pass:** whether ..." (l.891) |
| 10 | "Question L1 for the owner (a revision of the transmitter list is the owner's): should ..." | "**Question L1 for the owner (a revision of the transmitter list is the owner's):** should ..." (l.84-85) |
| 12 | "Question U1 for the owner (new): for the reactions ..." | "**Question U1 for the owner (new):** for the reactions ..." (l.1763) |
| 13 | "Options, the same for each of MAR00058, ... and MAR01396 (each is its own question; ...)" | "**Options, the same for each of MAR00058, ... and MAR01396** (each is its own question; ...)" (l.173-174) |
| 17 | "A further option for R9 and R10 (section 12), put to the owner: (iv) ..." | "**A further option for R9 and R10 (section 12), put to the owner:** (iv) ..." (l.1089) |
| 21 | "No ruling of the owner on main covers MAR07629 by name" | "No ruling of the owner on `main` covers MAR07629 by name" (l.290) |
| 83 | "For the owner to open: `https://reactome.org/license`. Whether ..." | "**For the owner to open:** `https://reactome.org/license`. Whether ..." (l.1835) |
| 103 | "Whether the uncertainty of a predicted centre should be carried, for example ..." | "**Whether the uncertainty of a predicted centre should be carried**, for example ..." (predictors l.656) |
| 124 | "Whether the two items of undetermined review may carry the "six in 28" count in any later document ..." | "**Whether the two items of undetermined review may carry the "six in 28" count** in any later document ..." (predictors l.668) |
| 173 | "the twin's 1 ATP per 3 GABA or glycine rests on upstream alone; ..." | "the twin's 1 ATP per 3 GABA or glycine **rests on upstream alone**; ..." (l.150) |

The Nos. 1 to 173 quotations in the table are of the item 21 record unless the predictors record is named.

**Collator text inside the quotation block.** The quoted words are exact, but the block mixes in the collator's own
text, so a reader cannot tell the record's words from the sheet's:

- No. 69: "[Full sentence, lines 463-465: ... Short answer 5, lines 734-736: ...]"
- No. 70: "[Section 3, lines 236-238: ...]"
- No. 77: "[...]"
- No. 78: "[Still open, l.742-743:]"

## 3. Placed under "Blocks the v5 rebuild" without the record or docs/status.md saying so

**`docs/status.md` (at `a7c4d4f8`, generated at `fee608e3`) names no gate at all.** It lists 9.151 among the 58 rows
"Waiting on the owner" and 9.97 among the rows "Owed by a session first ...". It never mentions v5 or a rebuild. The
sheet's section 2 opening says status.md "lists 9.151 as waiting on the owner and names no other gate of the v5
rebuild". The word "other" implies that status.md names 9.151 as a gate. It does not.

**Section 2 entries the records support (23 of 65):**

- No. 3 (Q-A): the record says it blocks the rebuild.
- No. 9 (Q-B): blocks if Q-A is answered (ii) or (iv).
- No. 14 (R8): "a finding the session needs before the rebuild".
- Nos. 1 and 2: these questions ask what the rebuild waits for.
- Nos. 13, 15-23 and 28-35 (the group 1 removals and the changed reactions): No. 1's wording ("all 155 or on group 1
  and the changed reactions only") includes them under either answer.

**Section 2 entries the records do not support (42).** Their placement rests on row 9.151 of
`docs/open_decisions.md`, or on the sheet's own reasoning. Most of these entries say so in their own "What waits on
it" field or note:

- **MAR11311 record:** Nos. 4, 5, 6, 7 and 8.
  - No. 4 is the reading behind option (i). The sheet's "(by the decision it blocks)" is its own inference.
  - Nos. 5, 6 and 8 carry the note "The record states no block for this by itself".
  - No. 7 is asked only if Q-A is answered (iii).
- **Item 21 record, outside group 1 and the changed reactions:**
  - Nos. 10 (L1), 11 and 12 (U1): "No block on the rebuild is stated".
  - Nos. 24-27 (M1-M4): "The record states no block on the rebuild for M1 to M4".
  - No. 36 (C13, C14): these are added reactions, which No. 1's wording does not name.
- **Item 21 record, group 2 and group 3 removals, Nos. 37-57 (21 entries):** the record says only that whether the
  rebuild waits for them is for the session to put (No. 1). They are held only if No. 1 is answered "all 155".
- **Cyclase record, Nos. 58-65 (8 entries):** the record leaves the timing to the owner (No. 2). Each entry reads "(The
  v5 rebuild, as collected: not stated.)" Row 9.97 says only that the edge changes "wait for the batched rebuild".

The sheet is open about this: the subsection titles say "Held only if ...", and the notes say "states no block".
However, the section's title asserts a block that the records do not state for these 42 entries. Either the section
should be retitled to say the placement follows row 9.151 and the conditions, or the 42 entries should move to section
3 with a cross-reference.

## 4. Items placed as answered whose cited ruling does not answer them

- **No. 201 (pH compartment record, question 3) is answered only in part.**
  - The cited row 9.135 removes the compartment's resting pH as a centre.
  - The record's own note (l.771-774) says: "Whether that mean pools the near-neutral compartments is not in the row."
  - Section 5's heading promises that "where a part of the question was not answered, that part is put again as a later
    question of the same record, named in the entry". That is not done here. No. 100 (question 7) asks the owner only
    to confirm the reading that pooling "now bears on the starting value and not on a centre". It does not ask whether
    the starting mean pools the near-neutral compartments.
  - So the open part is neither answered nor put again. No. 201 belongs with Nos. 99 and 184 as "answered in part", or
    its open part needs stating as a question.
- **No. 200 (pH compartment record, question 1) is answered only on the pass's reading of row 9.135.** The record puts
  that reading to the owner: "As this pass reads the row (a reading, put to the owner in question 7) ...", l.755. The
  sheet's note says so and points to No. 100. This is acceptable, but No. 200 is answered only if No. 100 is
  confirmed.
- **Nos. 199, 202 and 203 are correctly placed.** Their cited rulings answer what the sheet says they answer: row 9.151
  for MAR03138; row 9.135's "curate per protein" for the key; "first, the same protein measured in another species".
  The parts left open are put again as Nos. 91 and 98.
- **Nos. 99 and 184 are correctly kept open.** They are marked "answered in part" and stay in sections 3 and 4.
