# Recheck of the fix to the dispersion-narrowing record (pass DISP, queue item 16)

**Class: record. Written 12 December 2026 by a recheck pass on Fable (the system prompt names Fable 5.2,
`claude-fable-5-2`). It verifies; it rules nothing and edited nothing but this file and its log**
(`clearance_narrowing_dispersion_2026-12-12.recheck.progress.md`). Record checked:
`clearance_narrowing_dispersion_2026-12-12.md` as it stood after the fix pass (43,727 bytes, 12 December 2026 21:23),
against the check (`.check.md`, findings B1 to B3), the mechanistic check (`.mech.md`, nothing blocking) and the fix
log (`.fix.progress.md`). No earlier fix or recheck log exists beside it.

## Verdict

**B1, B2 and B3 are met by the record. Nothing is still blocking.** Three small points are noted at the end as not
blocking; the first is new and is worth one sentence when the record is filed.

## How it was checked

- The saved abstracts were re-read from the session's scratchpad, `fable_queue_1212/DISP_pages/` (Europe PMC REST
  records, each with its address, time and SHA-256): PMIDs 6747843 (`58d82a6c62bc186d.txt`), 3379592
  (`3f07c4721480b6bb.txt`), 2328552 (`a0ed7c8009eb0613.txt`), 2722116 (`4d505b113e796c25.txt`), 1602383
  (`17fc29e00199f866.txt`), 36195337 (`8aeb9da65a6a1dea.txt`), 36732075 (`5b4f8cbaa02e49a5.txt`), 19827100
  (`9cdee12db3863221.txt`) and 6716274 (`15e138f8dfd16b36.txt`).
- 19 quotations in the changed passages were checked by script to be word for word both in the saved abstract named
  and in the record: all 19 are in both. (Whitespace normalised; the PMID 36195337 abstract has its subscripts set
  off by spaces, which the record says it writes on the line.)
- According to PubMed (read through the PubMed connector, 12 December 2026): the records of PMIDs 10702884
  ([doi:10.2165/00003088-199937002-00003](https://doi.org/10.2165/00003088-199937002-00003)), 10497145, 1602383 and
  6747843 (PubMed holds no DOI for the last three) were read, the first two because the record quotes them without
  a saved copy.
- Two of the fix pass's four PubMed queries were repeated through the connector: query 1 returned PMIDs 2328552 and
  1602383 (2 records) and query 4 returned PMIDs 10702884 and 10497145 (2 records), as section 6 reports. Queries 2
  and 3 (reported as none) were not repeated.
- The removed wordings were searched for in the record: "same verdict", "one source states it", "Stated by a source
  as well" and "No human measurement" no longer occur.

## Finding by finding

**B1 (the contrary flow experiment). Met.**
- Section 4 no longer says the flow experiment "gave the same verdict". Its new bullet gives Keiding and Steiness
  1984 as the abstract reads (recirculating perfused rat liver, constant infusion, flow raised "from an average 9 to
  14 ml/min", "In 13 of 14 experiments", "the data reject the venous equilibration model but are consistent with the
  sinusoidal perfusion model under the experimental conditions investigated") and Smallwood et al. 1988 as its
  abstract reads: it names the other group's result, repeats the design in eight livers at 16 and 32 mL/min and finds
  outflow concentration independent of flow. The record's sentence that the two flow experiments "are not reconciled
  in either abstract" is right: Smallwood's abstract asks whether the discrepancy comes from the two discriminants
  and concludes it does not, without explaining the other laboratory's result.
- Section 0 item 1, "Read together", option B (section 7) and question 2 (section 9) each now say that the two flow
  experiments on the Jones compound disagree between laboratories. Section 8 has the row, with the index
  disagreement on the DOI recorded and not settled.
- The Jones binding result and "the measured record is split" stand, as the finding asked. The record's remark that
  flow is not the oral row's quantity, so neither flow experiment touches the Jones result, is sound.

**B2 (two quotations cited for what they do not say). Met.**
- Section 0, row "IV dosed; low ER: No": the cell now reads algebra, with "no source read states the row in these
  terms".
- Section 3: the low-extraction sentence of PMID 36195337 is now introduced as "about another quantity", with the
  sentence before it quoted, and the record says it "says nothing about binding and unbound exposure". That is what
  the abstract supports. The added line that Berezhkovskiy's parenteral sentence puts no condition on extraction is
  also right on the abstract.
- Section 4: the PMID 36732075 quotation is given in full and introduced as a statement about a series-compartment
  model's fitted parameters as the number of sub-compartments changes, "and nothing here rests on it". The abstract's
  word is "estimated" where the record's paraphrase says "fitted"; the quotation itself is exact.

**B3 (absence of human evidence without a logged search). Met.**
- Section 6's first bullet now says the first pass logged no search, gives the fix pass's four PubMed queries with
  their counts, says what each returned record holds, names Belpaire et al. 1989 as confounded, and states the
  search's limits (PubMed only, four queries, not exhaustive). The absence it reports is narrowed accordingly: "no
  human experiment that perturbs binding alone by a large factor was found in these four queries".
- Lalonde et al. 1990 is beside the Jones experiment in section 4. Its description matches the abstract (10 young
  and 10 older healthy people, racemate by mouth for 6 days, more alpha-1-acid glycoprotein and a lower unbound
  fraction of one enantiomer in the older group, both quotations exact). The caution is marked as not in the source
  and its arithmetic holds: with section 3's oral elasticities at D_N 0.17 (-0.50 at E 0.7, -1.04 at E 0.9),
  1.2^-0.50 = 0.913 and 1.2^-1.04 = 0.827, so about 9% and about 17%. The direction is also right: under the
  dispersion form a lower unbound fraction lowers unbound oral clearance, so the older group and the more highly
  bound enantiomer would each show a lower value, and the abstract reports neither. The added caution about
  intrinsic clearance is apt for the comparison of enantiomers and is marked as the pass's own.
- Section 0 keeps "Nothing read was measured in human liver" and names the human observation after it, as the
  finding allowed.
- The two connector-only quotations of section 6 hold on PubMed's records: PMID 10702884 reads "Protein binding did
  not differ between the groups"; PMID 10497145 reports unbound fractions raised 2-fold together with inhibition of
  metabolism.

## Not blocking

1. **Gilmore et al. 1992 (PMID 1602383) is called "no test" on its age result alone.** The quotation is exact, but
   the abstract's last sentence before PubMed's truncation at 250 words reads: "However, there was a gender-related
   difference with the females having significantly greater binding of the S-enantiomer than the males." So that
   work holds a second binding difference in people given the Jones compound by mouth, and what unbound clearance
   did across it is cut off in the abstract. This does not change any conclusion: section 6 already says the search
   is not exhaustive, and a difference between sexes would carry the same caution as Lalonde's (small, and open to a
   difference of intrinsic clearance). But "so no test" is true by age only, and "one human observation exists" may
   be an undercount. Suggested sentence for section 6: the truncated abstract also reports greater binding of one
   enantiomer in women, and the full text (not read) would say whether unbound oral clearance followed it. The
   journal's full text was not sought by this recheck.
2. **Section 8, the Jones 1984 row** says "PubMed gives no DOI" and stops there, while the saved Europe PMC record
   for PMID 6716274 gives doi:10.1016/s0022-3565(25)21990-5, the same kind of index disagreement the fix pass
   recorded for PMIDs 6747843 and 1602383. For the session's bibliography entry (Opus work).
3. **Section 6, on PMID 10497145:** "the anticoagulant is of low extraction, where the models agree" is not in that
   abstract; it is the pass's own statement and is not marked as one. Nothing rests on it.

Left to the session as the fix log says: bibliography entries and licence checks for Keiding and Steiness 1984 and
Lalonde et al. 1990.
