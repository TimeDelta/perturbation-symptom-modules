# Check log, record ph_optimum_compartment_tracking_2026-12-07 (7 December 2026)

Step 0. Started. Listing staging files, report, check and saved pages.

Step 1. Read the check report (A_compartment_tracking.verify.md) whole and the record whole (755 lines).
Step 2. Repository state. Worktree land-1204 is now at HEAD 3d0af15e on local branch owner-drafts-1207 (origin/main is
still f79c98c4, an ancestor). Three commits after f79c98c4: 6c70cdfa (15:48 UTC, "Record 9.135's fallback, curation per
protein and starting value (the owner, 7 December 2026)"), 12b44b32, 3d0af15e. Row 9.135 at HEAD now carries a ruling of
7 December 2026 and the owner's sentence "i don't like the idea of using the resting pH of the compartment as the
optimum. that implies multiple optimal pH if the enzyme is in multiple compartments". The record was written at 15:35,
before 6c70cdfa, so its statements "not in the repository at f79c98c4" and "row 9.135 as ruled on 6 December 2026 is
unchanged" are true as dated but stale against the worktree. FINDING F1: the record must say so, and section 7's
questions must be marked against the recorded ruling. Next: read the first-pass report, compare.

---

# Check continued on 8 December 2026 (Fable 5.2, `claude-fable-5-2`; pass S5)

The steps 0 to 2 above are the stopped check of 7 December 2026 and are kept as written. This pass re-read what they
rest on and continued. It did not write or edit the record, and it changed nothing in the repository. Its log is
`S5_records_1207_checks_and_identifiability_record.progress.md` in the session's scratch directory
(`fable_queue_1208/`); its scripts (`qsearch.py`, `bibcheck.py`) and the pages it fetched are in
`fable_queue_1208/S5_work/` (pages under `pages_A/`, each with its address, time and SHA-256). Article records are
according to PubMed (the PubMed connector) and Europe PMC; DOIs are in the record's section 8.

## Verdict

**Holds with corrections.** Every correction of the check of 7 December (C1 to C14) is applied where the record's
table says, nothing that check rejected survives, every item marked "(added by the check of 7 December 2026)" is in
that check's report or its log, and every quotation that can be opened is in its source word for word. Nine
corrections follow; the first (F1) is the one that matters for the reader, the others are small. Nothing found
changes a finding of the record.

## What was re-read and how

- **Steps 0 to 2 and F1 re-checked.** At `origin/main` (`5a6cd996`, read 8 December 2026) row 9.135 holds the owner's
  sentence "i don't like the idea of using the resting pH of the compartment as the optimum. that implies multiple
  optimal pH if the enzyme is in multiple compartments" and the rulings of 7 December 2026. At `f79c98c4` the sentence
  is absent (`git show f79c98c4:docs/open_decisions.md`, 0 matches), so the record's statement is true as dated. F1
  stands. `ebd7f8a2` is an ancestor of `f79c98c4`; the rulings draft and the encoder file do not differ between them,
  and row 9.135 is the same in both.
- **The record whole (755 lines), the check report whole, and the check's log** for the items the record takes from
  the log (M7).
- **Quotations, by a search written for this pass** (`qsearch.py`: every passage between double quotation marks of 20
  characters or more, 122 of them, normalised for typography and searched in the saved pages). Result:
  - against pages fetched from a source and not written by a pass (the connector full texts the check saved, Europe
    PMC's XML of PMC2770037, PMC9454093, PMC6068141 and PMC9418908, the first pass's whole text of Persi et al., and
    the Europe PMC records of all 29 PubMed works in `pages_record_A/7b4504d8643377db.txt`): every quotation marked
    **FT** or **AB** is found word for word, except those of Talley and Alexov, for which no whole text was saved;
  - Talley and Alexov 2010: the full text was read again through the PubMed connector on 8 December 2026
    (PMC2911520); all twelve quotations of sections 2.1, 5.3 and 5.6 are in it word for word;
  - Chan and Warwicker's "R^2 = 0.84" is "R<sup>2 </sup>= 0.84" in the XML, the same;
  - the quotations marked **CX only** (Ross, Ely and Archer 1951; Irie et al. 1970; Rogers, Shah and Goodwin 1966;
    the body sentence of Schissel et al. 1998; the three body sentences of Lu et al. 2008) are in the saved Consensus
    result lists word for word and nowhere else, as the record says;
  - the ten quotations of the first pass's report are in `A_compartment_tracking.md`; the two repository quotations
    are at `f79c98c4` where the record says (rulings draft line 1835; row 9.135; the encoder comment at line 317,
    inside the record's "lines 313 to 324").
- **Persi et al. Fig. 1b and 1c, read a second time by eye** from the saved file
  (`ph_optimum_1207/pages_verify_A/fig/persi_fig1_lower.png`). Panel b prints "y = 0.777x + 1.648" and
  "r = 0.759 (P = 1.48e-183)". Panel c, the darker "Including experiments" boxes, read off the axis: lysosome median
  5.1 (box 4.6 to 5.5, mark 4.7); Golgi 6.9 (6.5 to 7.05; marks 6.0 and 6.7); nucleus 7.5 to 7.55 (7.4 to 7.8; 7.2);
  endoplasmic reticulum 7.4 (7.2 to 7.5; 7.2); extracellular 7.4 (7.25 to 7.55; 7.0 and 7.4); cytosol 7.45 (7.2 to
  7.75, whiskers about 6.45 to 8.6; 7.2); peroxisome 7.9 (7.5 to 8.25; 7.0 and 8.2); mitochondrion 7.6 (7.3 to 8.0;
  8.0). Every value agrees with the record's table to within its stated 0.1. So the table has now been read twice,
  by two passes; it is still a reading of a figure and not numbers the paper prints.
- **Arithmetic** of section 4.3 recomputed (0.895, 0.641, 0.472, 0.050; a width of 0.72 to 0.96 from a half-width of
  0.6 to 0.8) and the differences stated from the table of section 2.3 (0.4 below, 0.25 to 0.3 above, interquartile
  widths 0.3 to 0.9): right.
- **The bibliography draft** (30 entries), by `bibcheck.py` against Europe PMC records fetched for this pass on 8
  December 2026 (one request, `www.ebi.ac.uk`, read with `experiments/read_public_page.py`): title, journal, year,
  volume, issue, pages, DOI, PMCID and every author's family name agree for all 29 PubMed works. Two renderings
  differ and are not errors: Europe PMC prints the pages of `rogers1966mevalonate` as "14CONTD-17C" where PubMed and
  the entry have 14C-17C, and of `bolivar2019microenvironment` as "E3460" where the entry has 3460. The PubMed side
  was not read again entry by entry (the connector was used for the Talley and Lu records only).
  `gado2025machine`: the saved Crossref and OpenAlex records agree with the entry (volume 7, issue 5, pages 716-729,
  published 29 April 2025, seven authors, type journal-article). Every key the record cites has an entry and every
  entry is cited. No key collides with `docs/references.bib` at `origin/main` (1,445 entries, read 8 December 2026),
  and none of the 30 works is there under another key (searched by PMID and DOI).
- **Peer review.** Europe PMC's publication types agree with the record: `garciamoreno2009adaptations` is
  "review-article; Review; Journal Article", `qiu2026response` is "letter; Journal Article". The three works of
  undetermined review (`garciamoreno2009adaptations`, `qiu2026response`, `rogers1966mevalonate`) are never cited
  alone: each sentence that cites one also cites `chan2009evidence` or `talley2010ph`, or is marked as a lead on
  which nothing rests. No preprint has an entry.

## Corrections (proposed text; the record is not edited by this check)

**F1 (from the stopped check; the main correction). The record must say what the row has ruled since.**

(a) Status paragraph, after "The repository was read at commit `f79c98c4` (worktree `land-1204`).", add:

> Added 8 December 2026: this record is dated. After it was written, row 9.135 of `docs/open_decisions.md` took the
> owner's rulings of 7 December 2026 (commits `6c70cdfa` and `65da9464`; on `main` at `5a6cd996`). The row now quotes
> the owner's objection in full ("i don't like the idea of using the resting pH of the compartment as the optimum.
> that implies multiple optimal pH if the enzyme is in multiple compartments") and rules that the fallback for an
> enzyme with no measured human optimum is no longer its compartment's resting pH: first the same protein measured in
> another species, and failing that an optimum and a width learned per protein and shared across every compartment
> the protein acts in ("i prefer different species option as first fallback with jointly learned optimum and width
> across all compartments where that isn't available", "i meant per protein"); curation is per protein ("curate per
> protein"); the learned optimum starts at the mean resting pH of the compartments the protein appears in ("starting
> value: mean pH across compartments in which it appears"), those compartments being its sourced localisation
> ("sourced localization is fine"); the width's start and bounds wait for the curation pass ("4 wait for the curation
> pass"). Sections 0.1, 6 and 7 below describe the row as it stood at `f79c98c4` and are to be read against this.

(b) Section 0.1, the sentence "that sentence is not in the repository at `f79c98c4` (`git grep`), and is given here
as the report quoted it": add "(Added 8 December 2026: it is in row 9.135 on `main` since `6c70cdfa`, in the owner's
words as quoted above; the report's quotation is the second sentence of it.)"

(c) Section 0.1, "an enzyme with none keeps its compartment's resting pH as the centre": add "(the ruling of 6
December 2026, replaced on 7 December 2026; see the Status paragraph)".

(d) Section 7, replace "Row 9.135 as ruled on 6 December 2026 is unchanged by this record." with:

> Row 9.135 as ruled on 6 December 2026 was unchanged by this record at `f79c98c4`. Since then the owner has ruled on
> the row (7 December 2026); each question below is marked against that ruling, as read at `5a6cd996` on 8 December
> 2026. The marks repeat the row; they rule nothing.

and add after each question:

> 1. *Ruled 7 December 2026.* None of options (a) to (d) is the row's fallback: such an enzyme takes the same
>    protein's optimum measured in another species, and failing that an optimum and a width learned per protein and
>    shared across its compartments, the optimum starting at the mean resting pH of the compartments of its sourced
>    localisation. Option (c)'s evidence (`lu2008dual`) bears on the starting value and on what a learned pair should
>    look like, not on a choice still open.
> 2. *Ruled in part, 7 December 2026.* The same protein in another species comes first. The row does not name an EC
>    class's or a paralogue's optimum, nor a sequence-based prediction; whether either is admitted is not ruled there
>    (the predictors are the subject of `ph_optimum_predictors_2026-12-07.md`).
> 3. *Overtaken, 7 December 2026.* A compartment's resting pH is no longer the centre; it enters only the starting
>    value (the mean over the protein's compartments). Whether that mean pools the near-neutral compartments is not
>    ruled.
> 4. *Open.* The row leaves "the learned width's start and bounds (after the curation pass)" open and says nothing
>    of a recorded uncertainty for the fallback.
> 5. *Open; not in the row.*
> 6. *Open; not in the row.* The row still carries "15 of 31 non-lysosomal enzyme classes" at `5a6cd996`.

Whether the marks for 2 to 6 read the row as the owner means it is the owner's to confirm (questions 1 and 2 below).

**F2. Section 0.2, point 3, "Several sourced human enzymes sit 1 pH unit or more from their compartment's pH in
vitro".** Section 4.1 holds two human enzymes with a measured optimum that far from 7.2 (PRMT7, glucokinase), and
correction C8 removed glucokinase's compartment because nothing read states it. Proposed: "Two sourced human enzymes
have an in vitro optimum 1.2 to 1.5 units above 7.2 (PRMT7; and glucokinase, whose compartment nothing read for this
record states), with caveats on each (section 4.1)."

**F3. Section 4.1's heading, "Human enzymes of near-neutral compartments", covers Ross, Ely and Archer 1951**, whose
species and tissue are not stated in the record and are not in the Consensus rendering it rests on. Proposed: add to
that bullet "The species and tissue of the enzyme are not stated in what was read; the paper is listed here for the
mismatch it states, not as a human case."

**F4. Section 9, item 5, "(`lu2008dual`), which is to be requested again".** Requested again on 8 December 2026:
the PubMed connector answers "PMC sent no full text for PMC2295207" (the abstract's two sentences are again word for
word), and Europe PMC's `fullTextXML` for PMC2295207 timed out twice and for PMC2911520 answered HTTP 500 twice
(05:05 to 05:12 UTC; transient, not refusals), while the same service served PMC6068141 and PMC9418908 in the same
minutes. Proposed: replace the clause with "requested again on 8 December 2026 by the check, with the same result:
the connector holds no full text for it and Europe PMC timed out; the body sentences stay as Consensus serves them."

**F5. Section 9, item 2.** Proposed addition: "Read a second time by eye on 8 December 2026 by the check of this
record, which agrees with every value of the table to within 0.1."

**F6. Section 9, item 10, "The licences of the works were not verified".** Verified on 8 December 2026 for the works
the record quotes at length or takes numbers from; proposed replacement:

> 10. Licences, read 8 December 2026 by the check of this record. No file of any work is kept in the repository; the
>     record quotes sentences and, from Persi et al., reads one figure.
>     - `chan2009evidence`: "This is an Open Access article distributed under the terms of the Creative Commons
>       Attribution License (http://creativecommons.org/licenses/by/2.0), which permits unrestricted use,
>       distribution, and reproduction in any medium, provided the original work is properly cited." (the article's
>       licence element, Europe PMC XML of PMC2770037).
>     - `persi2018systems`: "Open Access This article is licensed under a Creative Commons Attribution 4.0
>       International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or
>       format, as long as you give appropriate credit to the original author(s) and the source, provide a link to
>       the Creative Commons license, and indicate if changes were made." (Europe PMC XML of PMC6068141). The figure
>       read is part of the article.
>     - `yoon2022cathepsin`: "Permits the broadest form of re-use including for commercial purposes, provided that
>       author attribution and integrity are maintained (https://creativecommons.org/licenses/by/4.0/)." (Europe PMC
>       XML of PMC9454093).
>     - `lowe2022human`: "This is an open access article under the CC BY-NC-ND license
>       (http://creativecommons.org/licenses/by-nc-nd/4.0/)." (Europe PMC XML of PMC9418908). PubMed's copyright
>       record reads "Copyright © 2022 The Authors. Published by Elsevier Inc. All rights reserved."; the two
>       disagree and the article's own statement is the one used.
>     - `talley2010ph`: no open licence found. PubMed's record reads "Copyright 2010 Wiley-Liss, Inc."; the PMC copy
>       is an author manuscript; Europe PMC's XML, where a licence element would be, answered HTTP 500 on both days.
>       **Unverified beyond that**; the publisher's page was not opened.
>     - `garciamoreno2009adaptations`: "Copyright ©2009 BioMed Central Ltd" (PMC's record through the connector), no
>       licence stated. `jenkins2009roles` and `lu2008dual`: neither PubMed nor PMC gives a copyright or licence
>       statement through the connector (author manuscripts); **unverified**.
>     - The works held as abstracts were not checked as prose; Europe PMC's licence field for each is in the check's
>       log.
>     So the saved full texts of `talley2010ph`, `garciamoreno2009adaptations` and `jenkins2009roles`, and the
>     Consensus result lists, are not to be committed with this record; item 11's "durable place" for them is
>     outside the repository unless the owner says otherwise.

**F7. The bibliography drafts of records A, B and C give the same work different fields.** Eleven keys recur across
the three drafts with different field text (ten of them in this record's draft): `talley2010ph`, `chan2009evidence`, `loell2018marginal`,
`butor1995colocalization`, `yoon2022cathepsin`, `yoon2021selective`, `schissel1998secretory`, `jenkins2009roles`,
`zaretckii2024approaching`, `gado2025machine`, and `sinharoy2026predicting` (B against C only). Where a key is in A and C the two agree with
each other and B differs. The differences are of form, not of fact: B capitalises journal titles,
braces "pH", puts full stops after initials, omits the PMCID, and splits Butor's volume into `108` and `Pt 6` where A
and C have `108 ( Pt 6)`; each has its own `note`. `golyshina2006ph`, `qiu2026response` (A and C) and `luzia2022ph`
(A and E) are already identical. Proposed: one entry per key when the drafts are merged into `docs/references.bib`,
in the form of A and C (PubMed's own rendering, with the PMCID), with the notes merged so that each says which
records cite the work and what each read. The record's Status sentence "their entries are in
`ph_optimum_compartment_tracking_2026-12-07.bib`" then needs "(twelve of them also in the drafts of the other two
pH-optimum records of this date, and `luzia2022ph` also in the draft of the identifiability record)".

**F8. Line numbers are those of `f79c98c4`.** Section 4.3's "line 1835" and "lines 313 to 324" are right at
`f79c98c4`; at `5a6cd996` the sentence is at line 1839 of the rulings draft and the comment at line 413 of the
encoder file. Proposed: add "(line numbers at `f79c98c4`)".

**F9. Status paragraph, "Every quotation is word for word as the check confirmed it against the copy named".** For
Talley and Alexov the copy named is the connector's full text, of which no copy was saved (only the pass's own file
of quotations, `pages/talley_alexov_2010_PMC2911520_quotes.txt`). Proposed: say so in the "Saved pages" paragraph:
"For `talley2010ph` only the pass's file of quotations is saved; the connector's text was read by the pass, by the
check of 7 December and again by the check of 8 December 2026, and is not on disk."

## What stays unconfirmed

1. Every quotation resting on Consensus's rendering alone, as the record's section 9 item 4 lists them, including
   the three body sentences of `lu2008dual` (F4).
2. The PMC copies of the eleven works of section 9 item 6 were not read by this check either; their abstracts are
   confirmed.
3. Persi et al.'s Supplementary Figures 1 to 7; de Duve et al. 1955; PRDM9 (reference 32 of `lowe2022human`).
4. The licences marked unverified in F6.
5. The PubMed records of the 29 entries were compared with Europe PMC by this check, not read again one by one on
   PubMed.
6. The numbers of `gado2025machine` (its full text was not read here; see the check of
   `ph_optimum_predictors_2026-12-07.md`).

## Questions for the owner that this check raises

1. Do the marks proposed for section 7 (F1 (d)) read row 9.135 as you mean it, above all the marks on questions 2
   and 3: that the row's first fallback is the same protein in another species only (not an EC class or a
   paralogue), and that pooling the near-neutral compartments now matters only for the starting value?
2. Questions 5 and 6 of the record (measuring the error of "optimum = compartment pH" on the project's own graph;
   recounting "15 of 31") are not in the row. Are they still wanted, now that the compartment's pH is only a starting
   value?
