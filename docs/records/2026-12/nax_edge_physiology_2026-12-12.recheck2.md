# Second recheck of the two fixes to `sources.md` (12 December 2026)

Run on Fable 5.2. Read: `sources.md` (sections 2.1, 3.1, 3.2, 3.3, 5, 7, 8), the saved full text of Grob et al. 2004
(`check_pages/c44d69fd5fa68eae_plain.txt`; sidecar: `https://pmc.ncbi.nlm.nih.gov/articles/PMC6729411/`, read
2026-12-12T16:03:23Z, SHA-256 `c44d69fd...c621c`), the filed record
`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md` section 12, and the pass's progress logs. Nothing but this
report and its log was written.

**Verdict: both fixes hold. Nothing blocking.**

## 1. Section 3.2, the note on Grob et al. 2004 (lines 427-444) and the table row (line 395)

Each statement was checked against the saved text, read in context, not only matched.

| Statement in the note | In the paper | Holds |
|---|---|---|
| Control 150 mM | Fig. 3 legend: "a reduction of 8, 20, and 50 m m in the [Na + ] out compared with regular aCSF (150 m m )"; Results: "Decreasing [Na + ] out from 150 to 100 mM", "[Na + ] out at 150 mM, the standard concentration found in the extracellular environment of central neurons" | yes |
| Steps 142, 130, 100 mM NaCl; 3.2, 4.1, 6 mV; n = 5, 4, 20 | Results: "(300 mOsm/l; 142, 130, and 100 mM NaCl) hyperpolarized the vMnPO neurons by 3.2 ± 0.3 mV ( n = 5), 4.1 ± 0.3 mV ( n = 4), and 6 ± 0.4 mV ( n = 20)" | yes |
| Smallest step 8 mM, about 5% | Discussion: "a physiological reduction of ∼5% in aCSF [Na + ] (150-142 mM NaCl)"; 8/150 = 5.3% | yes |
| Methods give 145 | Methods: "145 NaCl, 3.1 KCl, 2.4 CaCl 2 , 1.3 MgCl 2 , and 10 HEPES; pH 7.4 with 10 NaOH" | yes |
| Table 1 note on pH adjustment | "After pH adjustment with NaOH (10 m m ) ..." and "Note that final aCSF [Na + ] took into account Na + ions added for pH adjustment (~5 m m )" | yes |
| 7 of 10 cells, outward current | "triggered an outward current in 7 of the 10 cells tested (70%)" (dorsal MnPO, in slices) | yes |
| Background permeability at rest | "a background Na + permeability active at the resting membrane potential" | yes |

Mechanical check: all 10 quoted strings of the note and the 3 of the table row are in the saved text after removing
white space. The reconciliation of 145 with 150 is marked as the pass's reading and not the paper's, and the
unexplained 10 against 5 is stated; that is accurate, since the paper says both. The earlier wrong wording is
recorded with its date. Table 1 has seven test columns and no control column, as the fix log says.

Not blocking:

- N1. Table 1's own columns bear on the reconciliation and the note does not use them. "Hypotonic isochloride"
  is NaCl 100 with choline chloride 50, "Hypertonic isochloride" is NaCl 150 with Na-gluconate 20, and "Isonatriuric
  hyperchloride" is NaCl 150 with choline chloride 20. They treat 150 as the baseline for chloride as well as for
  sodium, which fits a control of 150 mM NaCl more easily than 145 mM NaCl plus 5 from NaOH. It does not make the
  note wrong (the reading is hedged), but it is a second thing the reading leaves unexplained.
- N2. The table row reads "lowering sodium to 100 mM iso-osmotically" for the 7-of-10 result. The sentence in the
  paper says only "iso-osmotic-hyponatriuric aCSF"; 100 mM is Table 1, column 4. The row also does not say these ten
  neurons were in the dorsal part of the nucleus. Both predate the fix.

## 2. The routes pointers

- **Section 5 item 7.** Shimizu et al. 2007 to section 2.1: the routes are there (identifier converter, Europe PMC
  core record, `cell.com` refused by robots, the DOI stub). Hiyama et al. 2013 to sections 3.1 and 7: there (no
  PMCID; publisher's page refused 8 December, 19:21:49Z; `cell.com` in section 7). Hiyama et al. 2002 to the filed
  record's section 12: there, as described (PubMed's record through the connector; Europe PMC's core record saved as
  `39b67b94f3a47097.txt`; "the publisher's subscription page was not requested"). The statement that this pass tried
  no route of its own agrees with its logs, which hold identifier lookups only.
- **Section 8 question 5.** The pointers reach: 2.1 for Shimizu 2007; section 7 for Hiyama 2013 (`cell.com`),
  Watanabe 2000 (PMC6772860, human check), Gorter 2010 (`onlinelibrary.wiley.com`, 403) and Watanabe 2006
  (`journals.physiology.org`, robots); the filed record's section 12 for Hiyama 2002. For Tremblay et al. 2011 the
  text says no full-text route was tried by any pass. That agrees with the filed record's section 12 ("no full-text
  route was tried by any pass; each has no PMCID in its PubMed record and `isOpenAccess` N") and with the logs of
  this pass and its correction, which hold no request for that paper.

Not blocking:

- N3. Section 7 gives the `journals.physiology.org` refusal without naming Watanabe et al. 2006; the paper is named
  beside it only in the table of section 6 (line 740) and in `sources.progress.md` line 59. A reader following
  question 5 gets there, by the host.
- N4. Tremblay et al. 2011 is in J Neurophysiol, which is published on the same host, `journals.physiology.org`.
  The robots refusal of 8 December was for another address on it, so "no route was tried" is true, but the
  publisher's page is likely closed by the same rule. Question 5's "is not shown to need the owner; a route is still
  owed" could say so, so that whoever takes the route up starts with the other ones (the PubMed connector, an
  author or repository copy) and the owner is not surprised if it comes back to them.

## 3. Scope of the edits

`sources.md` differs from `sources.md.before_fix2_1212` in four regions only (line 395; 429-443; 681-687; 824-833).
No other place in the record still gives a 145 mM control for Grob et al. 2004 or says its steps reach close to the
baseline. Section 3.3 and the short answers do not depend on the corrected numbers, so the record's conclusions are
unchanged, as the fix summary says.
