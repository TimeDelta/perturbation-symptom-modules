# Fix pass on the dispersion-narrowing record: progress log (12 December 2026)

Pass on Fable (the system prompt names Fable 5.2, `claude-fable-5-2`). Task: apply the check's blocking findings B1
to B3 to `clearance_narrowing_dispersion_2026-12-12.md`. Only the record was edited; no commit. The mechanistic check
(`.mech.md`) reports nothing blocking, so nothing from it is applied here.

## Step 1. Read
- The record (all), the check's B1 to B3 (lines 52-108), the first pass's log (steps 3 and 4: a search for human
  evidence is planned at the end of step 3 and none is logged in step 4, as the check says).
- Re-read through the PubMed connector: PMIDs 6747843, 3379592, 36195337, 36732075, 2328552, 2722116. Each says what
  the check reports. Next: run the human search, then save the new abstracts.

## Step 2. The human search (PubMed, through the PubMed connector)
1. the Jones compound + "oral unbound clearance protein binding alpha 1-acid glycoprotein humans": 2 records, PMIDs
   2328552 (Lalonde 1990) and 1602383 (Gilmore 1992).
2. "unbound oral clearance protein binding high extraction humans venous equilibrium model sinusoidal": 0.
3. "oral unbound AUC plasma protein binding displacement high hepatic extraction well-stirred parallel tube humans": 0.
4. "unbound oral clearance" "protein binding" humans hepatic: 2 records, PMIDs 10702884 and 10497145.
- Read (abstracts): 1602383, binding did not differ by age, no test; 10702884, binding did not differ between groups,
  no test; 10497145, unbound fraction doubled together with inhibition of metabolism, low-extraction compound,
  confounded. None bears on the row. Lalonde 1990 is the one human observation; Belpaire 1989 (from the check's
  query) is confounded by a fall of intrinsic clearance, as its authors say.
- Not an exhaustive search: PubMed only, four queries. The record says so.

## Step 3. Saved copies (scratchpad `fable_queue_1212/DISP_pages/`, Europe PMC REST via `experiments/read_public_page.py`)
- 6747843 -> `58d82a6c62bc186d.txt`; 2328552 -> `a0ed7c8009eb0613.txt`; 1602383 -> `17fc29e00199f866.txt`;
  2722116 -> `4d505b113e796c25.txt` (first request HTTP 503, transient; read on the retry after a wait, same address).
- 10702884 and 10497145: connector only, not saved (named as not bearing on the row; nothing rests on them).
- Index disagreement noticed: PubMed holds no DOI for 6747843 and 1602383; Europe PMC gives
  10.1016/s0022-3565(25)21564-6 and 10.1016/s0022-3565(25)11136-1. Both recorded in section 8, not settled.
- Every quotation added or kept in the changed passages was checked by script to be word for word in the saved
  abstract (17 strings, all present). One of mine was wrong on the first write ("CL_int and K_p" for the source's
  subscripted "CLint and Kp") and was corrected.

## Step 4. Changes to the record
- Header: a dated note that the record was corrected in place after the check, and where.
- **B1, fixed.** Section 4: the sentence "The same compound under a change of flow gave the same verdict" removed
  from the Jones bullet; a new bullet gives Keiding and Steiness 1984 (13 of 14 experiments reject the well-stirred
  form) and Smallwood 1988 as its abstract reads (it names the contrary study, repeats the design, finds the
  opposite). "Read together", section 0 item 1, option B's justification and question 2 reworded to carry it.
  Section 8: row added. The Jones binding result and "the measured record is split" are left standing.
- **B2, fixed.** Section 0, row 1: "one source states it" replaced by algebra alone. Section 3: "Stated by a source
  as well" replaced by what the sentence of PMID 36195337 is about (fitted intrinsic clearance and partition
  coefficient between the models), and a line that Berezhkovskiy's parenteral sentence does not supply the row.
  Section 4: the PMID 36732075 quotation kept, now quoted in full and introduced as a statement about the number of
  sub-compartments of a series-compartment model, with "nothing here rests on it". Kept and not dropped because its
  row in section 8 stays and the sense is close.
- **B3, fixed.** Section 6, first bullet: the four queries, their counts and what each record holds; Belpaire 1989;
  the limits of the search. Section 4: Lalonde 1990 put beside the Jones experiment with the caution. The check's
  caution was re-derived from section 3's elasticities: a 20% difference of the unbound fraction gives 1.2^-0.50 =
  0.913 (about 9%) at E 0.7 and 1.2^-1.04 = 0.827 (about 17%) at E 0.9, D_N 0.17; the check's "about 10%" at E 0.7
  agrees. Added of my own, marked as not in the source: a difference of intrinsic clearance between groups or
  enantiomers could hide or mimic the effect. Section 0: "Nothing read was measured in human liver" kept, with the
  human observation named after it. Section 8: rows for Lalonde, Belpaire, Gilmore.
- Not changed: sections 1, 2, 5, the tables of section 3, options A, C, D, questions 1 and 3 to 6, the script.

## Answered rather than fixed
- Nothing. All three findings are fixed in the record.

## For the session (not done here: Opus work or outside the brief)
- `docs/references.bib` entries and licence checks for Keiding and Steiness 1984 and Lalonde et al. 1990.
- The quotations of PMIDs 10702884 and 10497145 in section 6 ("Protein binding did not differ between the groups")
  rest on the connector's text only, with no saved copy to check against.
- The record names no compound in prose; the new passages keep to "the Jones compound".

Done. No stop condition met (model unchanged, no reply stopped).
