# The owner's uploaded paper of 4 December 2026: van Harten 1993, read for ruling C9 of item 37

A research pass on Fable 5.2 (`claude-fable-5-2`; no fallback occurred), 4 December 2026, in a worktree from `main`
at 850da4c. Working log: `owner_upload_paper_2026-12-04.progress.md`. Nothing here was measured on a graph. This
record proposes text and edits no decision row, config or `docs/references.bib`.

## 1. What the paper is

The owner uploaded an 18-page scan with no message (`1ea60478-239061317.pdf`, Adobe Acrobat 9.0 Paper Capture,
created 1 November 2012, 1,678,994 bytes, SHA-256
`77f1568946ac18cf9a01bb1b57660a4152541ef2973a4b9be5e3ac4a4e56ae8c`). It is not copied into the repository.

Read on the image of its first page (journal p. 203):

- **Author:** Jaap van Harten, Department of Clinical Pharmacology, Solvay Duphar BV, Weesp, The Netherlands (the
  maker of fluvoxamine; a sole-author sponsor's review, section head "Drug Disposition").
- **Title:** Clinical Pharmacokinetics of Selective Serotonin Reuptake Inhibitors.
- **Journal:** Clinical Pharmacokinetics 24 (3): 203-220, 1993 (March). Adis International.
- **DOI** 10.2165/00003088-199324030-00003, **PMID** 8384945 (the PubMed record, read through the PubMed connector,
  and the Europe PMC record, read with `experiments/read_public_page.py`, agree on every field; section 5).
- The scan is complete: 18 pages for pp. 203-220, the last page ending at the correspondence line.

**How it was read.** The whole text layer (`pdftotext -layout`), and the page images of pp. 203, 205, 206, 207, 208,
215, 219 and 220 at 170 to 200 dpi; every quotation below was checked on the page image. The text layer has the usual
scan errors (it reads "ai-acid glycoprotein" where the page prints "α1-acid glycoprotein", and "9S" for "95"), so a
number taken from the text layer alone is not relied on here.

## 2. Where the repository wants it

Searched for the author, the title, the PMID and the subject in `docs/open_decisions.md`,
`docs/exploration_queue.md`, `docs/references.bib`, `docs/records/`, `configs/` and `experiments/`.

- **One place names it: ruling C9 of item 37**, `docs/item37_rulings_draft_2026-11-13.md` line 1428 ("Preskorn's
  sentence does not name a carrier for sertraline or paroxetine"). C9 names "van Harten 1993 (PMID 8384945)" as
  where Preskorn's protein-binding paragraph "probably comes from, by wording and not by a resolved number", on the
  strength of its abstract, with "Every full text is closed". The paper was never on a "to request" list by name;
  the owner has supplied the full text of the work C9 traced the paragraph to. **Ruling 23** of the same document
  ("Sertraline keeps albumin alone; its AAG claim stays unsourced until Murdoch and McTavish 1992 or DeVane et al.
  2002 is read, every route to it so far being a secondary statement") is the ruling C9's finding feeds.
- **Ruling A1** (active metabolites, same document, line 1542) is touched in passing: the paper states the
  norfluoxetine half-life A1 takes from Preskorn, and has sentences on the other SSRIs' metabolites (section 4).
- **Row 9.123 does not want it.** Its "still wanted" paper is Maurer et al. 2005 (brain and plasma unbound
  fractions); this review has no brain-exposure data.
- **Decision 1.2's rebuild** ("held by the owner until the requested papers' data arrives") is not unblocked by it:
  the paper supplies no value that a config or build takes (section 3, "What it does not move").
- It is not in `docs/references.bib`, `docs/open_decisions.md` or `docs/exploration_queue.md`.

## 3. What it gives ruling C9 and ruling 23

### 3.1 It names carriers for sertraline, and gives the source

Section 2.2, "Protein Binding", p. 207, in full:

> "Plasma protein binding of fluvoxamine and citalopram is relatively low, making protein binding displacement
> interactions with these drugs unlikely. The protein binding of fluoxetine, paroxetine and sertraline is 95% or
> higher, which implies that protein binding displacement interactions can occur; however, the available data
> indicate that this is not an important problem, although some displacement of fluoxetine was observed when the
> drug was coadministered with ibuprofen (Bergstrom et al. 1988a). Sertraline (Ronfeld et al. 1988) binds avidly to
> albumin and α1-acid glycoprotein; levels of the latter protein are increased in depression (Kremer et al. 1988)."

The two references, p. 219:

- "Ronfeld RA, Shaw GL, Tremaine LM. Distribution and pharmacokinetics of the selective 5-HT uptake blocker
  sertraline in man, rat and dog. Psychopharmacology 96 (Suppl.): 269, 1988"
- "Kremer JMH, Wilting J, Janssen LHM. Drug binding to human alpha-1-acid glycoprotein in health and disease.
  Pharmacological Reviews 40: 1-47, 1988"

**What this is.** It is the first document read for C9 that names a binding protein for sertraline: Warrington
1991, Ronfeld et al. 1997 and Murdoch and McTavish 1992 name none. It is still a secondary statement: a review by
another company's pharmacologist, giving no method, concentration, temperature or share between the two proteins.
But unlike Preskorn's sentence it carries a reference, and the reference is the sponsor's own primary report: the
one-page conference abstract Ronfeld, Shaw and Tremaine 1988, which C9's addition of 30 November 2026 already lists
as "next to request" and says is "in neither PubMed nor Europe PMC". Murdoch and McTavish 1992 cite the same
abstract for 99% bound and say nothing of a protein, so whether the abstract itself names albumin and AAG, or van
Harten had it from elsewhere (his reference list also holds three sponsor or regulator documents on sertraline: "Editorial. Sertraline: a
clinical monograph, Pfizer International", the FDA advisory committee hearing of 1990 and "FDA. Summary basis of
approval of sertraline, 1991"), is not settled by this paper.
Kremer et al. 1988 is cited for AAG being raised in depression, not for sertraline; it is a review of drug binding
to AAG and a possible second route to a primary measurement, not read.

**Bearing on Preskorn.** C9's reading that Preskorn's paragraph derives from this paper is strengthened on the
figures and weakened on the carrier. The figures and grouping match (below). The carrier sentence does not:
Preskorn has "SSRIs are weakly bound primarily to a1-acid glycoprotein", of the class; van Harten has sertraline
alone binding "avidly" to albumin and α1-acid glycoprotein, albumin named first. So Preskorn's sentence is not a
restatement of this one, and this paper does not source it. This is the pass's reading of two texts, not a finding
of either.

### 3.2 The binding figures, Table III, p. 207

"Table III. Basic pharmacokinetic parameters of selective serotonin reuptake inhibitors", row "PB (%)", with the
table's own footnotes (human; no method, matrix or concentration stated for any value):

| Drug | PB (%) | Table's source |
| --- | --- | --- |
| Fluvoxamine | 77 | Benfield & Ward (1986) |
| Fluoxetine | 95 | Aronoff et al. (1984) |
| Paroxetine | 95 | Kaye et al. (1989) |
| Sertraline | 99 | Ronfeld et al. (1988) |
| Citalopram | 50 | Milne & Goa (1991) |

Every value is secondary and each traces to a work C9 or the label table already holds or names: paroxetine's 95 is
Kaye et al. 1989 (read 25 November 2026, "estimated by ultrafiltration to be about 95%"); fluoxetine's is Aronoff
et al. 1984 (equilibrium dialysis, abstract read); sertraline's 99 is the Ronfeld 1988 abstract, as in Murdoch and
McTavish. None is a second independent source for a row of `configs/drug_label_protein_binding.csv` (fluoxetine
0.055, fluvoxamine 0.2, paroxetine 0.06, sertraline 0.02 unbound from the labels; sertraline 0.015 ruled on 20
November 2026 from Ronfeld et al. 1997).

### 3.3 Paroxetine: no carrier

The paper names no binding protein for paroxetine, fluoxetine, fluvoxamine or citalopram; "albumin" and
"glycoprotein" occur only in the sentence on sertraline and in the Kremer reference (text layer searched, p. 207
read on the image). So C9 stands for paroxetine unchanged, and its "to request" list (Kariv et al. 2001, Israili
and Dayton 2001, FDA's review of NDA 020031) is unchanged.

### 3.4 Displacement and warfarin

C9 records, against Preskorn, that Apseloff et al. 1997 found unbound warfarin raised under sertraline. This paper
predates that study and reports only the earlier account, p. 215: "On multiple-dose administration of sertraline
the AUC of warfarin was increased (Editorial 1990), and this led to a significant (p = 0.02) increase in prothrombin
time of 8.9% (FDA Hearing 1990; Wilner et al. 1991)." It says nothing on unbound warfarin. Note that Murdoch and
McTavish 1992 describe the same Wilner abstract as "small increases (not statistically significant)"; the two
reviews disagree on the significance, and Wilner et al. 1991 is unread. For fluoxetine, p. 207 reports "some
displacement of fluoxetine ... when the drug was coadministered with ibuprofen (Bergstrom et al. 1988a)", with no
figure.

### 3.5 What it settles and what stays open

**Settles**

- C9's sentence "Every full text is closed, so the finding rests on abstracts" no longer holds for this work: the
  paper C9 traced Preskorn's paragraph to has been read in full.
- The AAG claim for sertraline is no longer without a route: a cited statement exists (van Harten 1993, p. 207),
  and its reference is identified (Ronfeld, Shaw and Tremaine 1988).
- Paroxetine's carrier is not in this paper.

**Stays open**

- Whether sertraline takes an AAG edge. Ruling 23's own test is "every route to it so far being a secondary
  statement", and this is one more secondary statement, though now a cited one. Under the multiple-sources rule it
  is one source; the label names no protein. **This is the owner's to rule**: keep "albumin alone" until the Ronfeld
  1988 abstract or DeVane et al. 2002 is read, or admit AAG at a lower weight on this statement (as apomorphine and
  fluphenazine took edges at the lower weight in rulings 21 and 22). The pass does not recommend moving the row on
  this paper alone: no share, no method, and the primary is one page that can be requested.
- The shares between albumin and AAG for sertraline: the paper gives none.
- **To request next:** Ronfeld RA, Shaw GL, Tremaine LM 1988, Psychopharmacology 96 (Suppl.): 269 (now the named
  primary for both the 99% and the two proteins; needs a library request); DeVane et al. 2002 (ruling 23). Kremer,
  Wilting and Janssen 1988, Pharmacol Rev 40: 1-47, is worth a look for whether it tabulates SSRIs.

**What it does not move.** No row of `configs/drug_label_protein_binding.csv` or `configs/drug_plasma_carriers.csv`,
and nothing of decision 1.2's rebuild or row 9.123.

## 4. For ruling A1 (active metabolites), in passing

A1 takes norfluoxetine's "half-life of 7 to 15 days and potency equal to the parent's" from Preskorn section 6. This
paper is a second review stating both, with references, and is not independent of the same primary literature:

- p. 208: "After multiple doses of fluoxetine, the active metabolite norfluoxetine has been reported to have an
  exceptionally long t½ of 7 to 15 days (Boyer & Feighner 1991)." Table III gives "7 days" (Benfield et al. 1986)
  for a single dose.
- p. 206: "Demethyl-fluoxetine (norfluoxetine), a compound with a selectivity for serotonin reuptake inhibition
  comparable with that of fluoxetine, is likely to contribute substantially to the efficacy and side effect profile
  of fluoxetine." (Selectivity, not potency, is what is said to be comparable.)
- pp. 205-206: "Fluvoxamine has no active metabolites (Overmars et al. 1983); paroxetine, sertraline and citalopram
  do have pharmacologically active metabolites, but these are not believed to contribute to the overall clinical
  effect profile of the drugs."
- p. 208: "The metabolites of paroxetine are unlikely to exert relevant pharmacological activity (Haddock et al.
  1989a)", the paper C9 names as the one to request for A1; and sertraline's "primary metabolite,
  demethyl-sertraline, a clinically inactive compound".
- **An inconsistency inside the paper, recorded:** Table III lists for sertraline an "active metabolite" half-life
  of "62-104h" (FDA Hearing 1990), while p. 208 calls demethyl-sertraline "clinically inactive". Read together with
  pp. 205-206 the paper's position is active in vitro, not clinically contributing, which agrees in direction with
  the 6 to 15% estimate the ruling of 19 November 2026 weights desmethylsertraline by. The paper gives no potency
  figure for any metabolite.
- Table I (p. 205; rat hypothalamic synaptosomes, after Johnson 1991 and Thomas et al. 1987) and Table II (p. 206;
  rat brain synaptosomes) give uptake-inhibition Ki and IC50 values for the five parents. They are rat, secondary,
  and the two IC50 sources in Table II differ by up to 180-fold for the same drug (fluoxetine 5-HT 6.9 against 1260
  nmol/L), so they are noted and not proposed for any use.

Nothing here changes A1.

## 5. Proposed `docs/references.bib` entry

By the convention of commit `8ad304c`. Fields read from the PubMed record (PMID 8384945, PubMed connector, 4
December 2026) and confirmed against Europe PMC (`EXT_ID:8384945 AND SRC:MED`, read 4 December 2026 with
`experiments/read_public_page.py`, saved page SHA-256
`81ba84c95fa84f38cc59af9dd93cf5ed2d963e01ee36bf9efb18433d98efb0ee`): author "van Harten J", title, journal, 1993
March, volume 24, issue 3, DOI and PMID agree in both; PubMed prints the pages "203-20" and Europe PMC "203-220", as
the paper does. Both type it Review, Journal Article. Europe PMC: not open access, not in Europe PMC, no PDF. The
page prints "© Adis International Limited. All rights reserved."

```bibtex
@article{vanharten1993clinical,
  author  = {van Harten, J.},
  title   = {Clinical pharmacokinetics of selective serotonin reuptake inhibitors},
  journal = {Clinical Pharmacokinetics},
  year    = {1993}, month = mar, volume = {24}, number = {3}, pages = {203--220},
  doi     = {10.2165/00003088-199324030-00003}, pmid = {8384945},
  note    = {Narrative review by a pharmacologist of Solvay Duphar (fluvoxamine's maker). Fields from the PubMed record, confirmed against Europe PMC on 4 December 2026. Full text held: the owner's scan, supplied 4 December 2026 (18 pages, sha256 77f1568946ac18cf9a01bb1b57660a4152541ef2973a4b9be5e3ac4a4e56ae8c); the whole text layer read, and pp. 203, 205, 206, 207, 208, 215, 219 and 220 read on the page image. Not open access (Europe PMC); the page prints "Adis International Limited. All rights reserved". Named in ruling C9 of item 37 as the probable origin of Preskorn's protein-binding paragraph. "Sertraline (Ronfeld et al. 1988) binds avidly to albumin and alpha-1-acid glycoprotein" (p. 207), a secondary statement with no method or shares, citing the conference abstract Psychopharmacology 96 (Suppl.): 269, 1988 (not read); names no binding protein for paroxetine, fluoxetine, fluvoxamine or citalopram. Table III (p. 207) protein binding, all secondary and with no method: fluvoxamine 77\%, fluoxetine 95\%, paroxetine 95\%, sertraline 99\%, citalopram 50\%. Norfluoxetine half-life 7 to 15 days after multiple doses (p. 208, citing Boyer and Feighner 1991). Table III's "active metabolite" half-life for sertraline (62 to 104 h) sits beside the text's "clinically inactive" for demethyl-sertraline (p. 208).}
}
```

## 6. Proposed addition to ruling C9 (not made)

To follow the addition of 30 November 2026 in `docs/item37_rulings_draft_2026-11-13.md`, by uniquely-anchored
insertion, once the owner has confirmed the reading:

> **Added 4 December 2026: van Harten 1993 read in full.** The owner supplied it (PMID 8384945, Clin Pharmacokinet
> 24(3):203-220, a scan; a Fable pass read it, quotations checked on the page images). It is the first work read
> here that names a binding protein for sertraline: "Sertraline (Ronfeld et al. 1988) binds avidly to albumin and
> α1-acid glycoprotein; levels of the latter protein are increased in depression (Kremer et al. 1988)" (p. 207). It
> is a secondary statement in another sponsor's review, with no method, concentration or shares, and its reference
> is the one-page abstract Ronfeld, Shaw and Tremaine 1988 (Psychopharmacology 96 (Suppl.): 269), which Murdoch and
> McTavish cite for 99% bound without a protein; so whether the abstract names the two proteins is not settled, and
> it stays the next to request. Table III (p. 207) gives 99% for sertraline from the same abstract and 95% for
> paroxetine from Kaye et al. 1989, neither a second independent source. It names no protein for paroxetine, so C9
> stands for paroxetine. Preskorn's sentence ("weakly bound primarily to a1-acid glycoprotein", of the class) is not
> this one (sertraline alone, "avidly", albumin first), so the paper matches Preskorn's figures and does not source
> his carrier claim. "Every full text is closed" above no longer holds for this work. On warfarin it reports only
> an increased AUC and "a significant (p = 0.02) increase in prothrombin time of 8.9% (FDA Hearing 1990; Wilner et
> al. 1991)" (p. 215), where Murdoch and McTavish call the same abstract's changes not statistically significant;
> nothing on unbound warfarin.

And to ruling 23, if the owner keeps it as it is: "**Added 4 December 2026:** van Harten 1993 (C9, addition of 4
December 2026) states albumin and AAG for sertraline, citing the abstract of Ronfeld et al. 1988; it is a secondary
statement, so the AAG claim is now cited and still not measured in anything read."

## 7. Summary for the owner

- The upload is **van Harten 1993**, "Clinical Pharmacokinetics of Selective Serotonin Reuptake Inhibitors", Clin
  Pharmacokinet 24(3):203-220, PMID 8384945, DOI 10.2165/00003088-199324030-00003. It is the review ruling C9 of
  item 37 traced Preskorn's protein-binding paragraph to. It is not Maurer et al. 2005 (row 9.123) and it does not
  release decision 1.2's rebuild.
- **New:** it says sertraline "binds avidly to albumin and α1-acid glycoprotein" (p. 207), citing the 1988 abstract
  of Ronfeld, Shaw and Tremaine. That is the first cited statement of AAG for sertraline, and still a secondary
  one: no method, no shares.
- **Unchanged:** no carrier for paroxetine; no binding value that is independent of what is already held; no config
  row moves.
- **Yours to rule:** whether sertraline stays "albumin alone" (ruling 23) until the Ronfeld 1988 abstract or DeVane
  et al. 2002 is read, or takes an AAG edge at the lower weight on this statement.
- **To request:** Ronfeld, Shaw and Tremaine 1988, Psychopharmacology 96 (Suppl.): 269 (one page, library request).
- Proposed and not made: the `references.bib` entry (section 5) and the additions to C9 and ruling 23 (section 6).
