# Check of the record `ph_optimum_isozymes_and_brenda_2026-12-07.md` (8 December 2026)

Independent check on Fable 5.2 (`claude-fable-5-2`), pass S5, 8 December 2026. This pass did not write the record
and did not edit it; nothing in the repository was changed. Log:
`S5_records_1207_checks_and_identifiability_record.progress.md` in the session's scratch directory
(`fable_queue_1208/`); scripts (`qsearch.py`, `bibcheck.py`) and fetched pages in `fable_queue_1208/S5_work/`
(pages under `pages_B/`, each with address, time and SHA-256). Article records are according to PubMed (the PubMed
connector) and Europe PMC; DOIs are in the record's section 5.

## Verdict

**Holds with corrections.** The eight corrections (C1 to C8) and nine missed items (M1 to M9) of the check of 7
December are applied where the record's two tables say, nothing that check rejected survives (the ASAH2 line, "6 to 7
for the neutral forms", "evidence against" and "near neutral" for the endoplasmic reticulum are gone or are quoted
only as what the pass had said), every item marked "(added by the check of 7 December 2026)" is in that check's
report, and every quotation that can be opened is in its source. Ten corrections follow. B1 (the rulings since) and
B2 (four counts whose wording does not match what was counted) are the two that change what a reader takes away;
neither changes a finding.

## What was re-read and how

- **The record whole (758 lines), the check report whole, the three logs for the listed gaps.**
- **Quotations**, by `qsearch.py` (124 passages of 20 characters or more between double quotation marks) against the
  saved pages (`ph_optimum_1207/pages/`, `pages_verify_B/`, `work/`, `records_1207/bib_pages_B*`) and the connector
  full text of Jenkins et al. 2009 that the check of record A saved
  (`ph_optimum_1207/pages_verify_A/PMC3488588_connector_fulltext.txt`). Every abstract and full-text quotation is
  found word for word. The 34 passages the search did not find were read one by one:
  - BRENDA's field documentation and the three literature pages: the sentences and the rows are in the saved HTML
    once its tags are removed (the record's table writes the cells with "|" between them and adds emphasis; the
    words and values are the page's);
  - ENPP7's location: the UniProt flat file has it across wrapped lines, as quoted with the ellipsis;
  - the three licence sentences of `docs/data_sources.md` are at lines 18 and 127 at `f79c98c4` and at `origin/main`
    (`5a6cd996`); "71 BRENDA rows over 25 EC numbers" is at line 1866 of the rulings draft and in row 9.135 at
    `f79c98c4`, and still in the row at `5a6cd996`;
  - the passes' own phrases are in the report and the check as quoted;
  - four are Consensus-only and stay so (below).
- **The measured counts**, recomputed on `data/brenda/brenda_2026_1_human_regulation_subset.json.gz` (last changed
  in `e2c503c2`, identical at `f79c98c4` and `5a6cd996`), 8 December 2026: see B2.
- **Human-GEM rules**, spot-checked on `data/raw/Human-GEM/model/Human-GEM.yml` in the owner's checkout (version
  2.0.1, date 2026-03-26): MAR00795 and MAR00797 carry the identical five-gene rule, MAR08589 one gene, MAR12066 one
  gene, as the record's table says. The other seven rows, the count of 82 reactions and the 26 "and" rules were not
  recomputed by this check.
- **`RESTING_PH_BY_COMPARTMENT`** at `f79c98c4`: endoplasmic reticulum 7.2, cytosol 7.2, lysosome 4.7, Golgi 6.4,
  mitochondrion 8.0, as the record uses them.
- **The bibliography draft** (42 entries), by `bibcheck.py` against Europe PMC records fetched for this pass: title,
  journal, year, volume, issue, pages, DOI and authors' family names agree for all 40 PubMed works, apart from form
  (B7). Every key cited has an entry and every entry is cited; no key collides with `docs/references.bib` at
  `origin/main`. `gado2025machine` agrees with Crossref and OpenAlex (checked under record A).
  `brown1970asparaginase`: OpenAlex (read 8 December 2026) gives *Int J Biochem* 1(3):357-360, 1970, as the entry
  does, and holds no abstract.
- **The excluded preprint** (Martiniuk et al., doi 10.1101/2023.12.27.573457), through the bioRxiv connector, 8
  December 2026: version 1, posted 28 December 2023, published DOI "NA". More than 18 months old and unpublished;
  the exclusion is right, and nothing in the record is asserted from it.

## Corrections (proposed text; the record is not edited by this check)

**B1. The record must say what row 9.135 has ruled since `f79c98c4`.** The record reads the row as ruled on 6
December 2026 only. On `main` (`5a6cd996`, read 8 December 2026) the row carries the owner's rulings of 7 December
2026, several of which answer this record's questions.

(a) Status paragraph, after "(every count reproduced in the check).", add:

> Added 8 December 2026: this record is dated. After it was written the owner ruled on row 9.135 (7 December 2026;
> on `main` at `5a6cd996`): "curate per protein", which replaces curation per EC number; the fallback for an enzyme
> with no measured human optimum is no longer its compartment's resting pH but, first, the same protein measured in
> another species, and failing that an optimum and a width learned per protein and shared across its compartments
> ("i prefer different species option as first fallback with jointly learned optimum and width across all
> compartments where that isn't available", "i meant per protein"); the learned optimum starts at the mean resting pH
> of the compartments of the protein's sourced localisation, with Human-GEM's placements only where no source
> localises it ("sourced localization is fine", "3 yes"); the width's start and bounds wait for the curation pass.
> Sections 0.1, 4.3 and 4.5 describe the row as it stood at `f79c98c4`.

(b) Section 4.3, the first option, "(what decision 9.135 ruled on 6 December 2026 for an enzyme with no sourced
optimum; ...)": add "replaced by the ruling of 7 December 2026, under which the resting pH is only the starting
value of a learned optimum".

(c) Section 4.5, after "none is answered here", add "Marked on 8 December 2026 against row 9.135 at `5a6cd996`; the
marks repeat the row and rule nothing:" and after each question:

> 1. *Ruled 7 December 2026: per protein* ("curate per protein"). The row does not say whether there is one row per
>    protein or one per (protein, reaction or substrate, direction); that part is open.
> 2. *Ruled 7 December 2026*: the second option (the same protein in another species), then a jointly learned
>    optimum and width per protein. The compartment's resting pH is no longer a row's value, so the flag asked about
>    has nothing to mark; the starting value is the mean over the protein's compartments.
> 3. *Ruled 7 December 2026 in principle* ("different species option as first fallback"). Which species, and whether
>    the species is recorded on the row, are not in the row.
> 4. *Open; not in the row.*
> 5. *Open.* The row names the curation pass as owed before the build and does not name the BRENDA release or the
>    tracing of the 71 rows.

Section 4.4, item 1's "localisation recorded per protein from two sources" is now in the row ("Each localisation is
checked against a second independent source"); a note there would help the reader.

**B2. Section 2.1: four counts are of every protein entry in the subset, not of entries whose organism is "Homo
sapiens".** Recomputed 8 December 2026. The subset holds 5,041 protein entries under six organism strings: 4,998
"Homo sapiens", 37 "no activity in Homo sapiens", 2 "Homo sapiens neanderthalensis", 2 "Homo sapiens subsp.
'Denisova'", 1 "Saccharomyces cerevisiae /Homo sapiens", 1 "no ClpB activity in Homo sapiens". The record's 3,408 /
1,633 / 1,615 / 619 reproduce only over all 5,041. Over the 4,998 entries whose organism is exactly "Homo sapiens":
3,407 carry an accession and 1,591 do not; 1,586 of the 1,806 EC entries hold an accession-less one; 618 hold more
than one distinct accession. So the sentence "1,615 of the 1,806 EC entries hold an accession-less "Homo sapiens"
entry" is not what was counted. Proposed replacement for that sentence:

> Of the 5,041 protein entries in the subset (4,998 with the organism "Homo sapiens" exactly; the other 43 are
> strings such as "no activity in Homo sapiens"), 3,408 carry an accession and 1,633 do not; among the 4,998, 3,407
> and 1,591. 1,586 of the 1,806 EC entries hold an accession-less "Homo sapiens" entry (1,615 if the other strings
> are counted); 618 EC entries hold more than one distinct human accession (619 likewise).

**The two counts the check of 7 December did not name reproduce**: of the regulation records, 84,060 name only
accession-less "Homo sapiens" entries and 65,066 name at least one entry with an accession (1,364 of these name both
kinds). Proposed: replace "(these two counts are the pass's; the check lists the four counts before them as
reproduced and does not name these two)" with "(recomputed on 8 December 2026 by the check of this record: both
reproduce, 1,364 of the 65,066 naming both kinds of entry)".

**B3. Jenkins, Canals and Hannun 2009 is no longer Consensus-only.** Both sentences of section 1.1 are in the full
text the check of record A read through the PubMed connector (PMC3488588, saved
`ph_optimum_1207/pages_verify_A/PMC3488588_connector_fulltext.txt`), word for word, with the connector's subscript
markup "(K_m_)" and "(V_max_)" where the record has "(Km)" and "(Vmax)". Proposed: in section 1.1 replace "(excerpt
(Consensus), not the whole paper; the pass had only its abstract)" with "(full text through the PubMed connector,
PMC3488588, where the check of 8 December 2026 found both sentences; the subscripts are written "K_m_" and "V_max_"
there)", drop "The Jenkins sentences and" from the last sentence of that bullet, change the "Read as" cell of its row
in section 5, and remove it from section 6, items 3 and 9.

**B4. Section 6, item 3, "presumably the works behind PMC40179 and PMC2838321".** Confirmed on Europe PMC (read 8
December 2026, saved under `pages_B/`): PMC40179 is Van Hove, Yang, Wu, Brady and Chen 1996, *Proc Natl Acad Sci U S
A*, PMID 8552676, on recombinant human lysosomal acid alpha-glucosidase; PMC2838321 is Sun et al. 2010, *J Biol
Chem*, PMID 20089856, on human alkaline ceramidase 2, which is the paper UniProt cites for ACER2's optimum (section
1.2). Proposed: replace "presumably ... cited here" with "which are PMC40179 (PMID 8552676) and PMC2838321 (PMID
20089856, UniProt's reference for ACER2) of section 5, confirmed on Europe PMC by the check of 8 December 2026;
neither is cited here".

**B5. Section 6, item 9: what was tried again on 8 December 2026 and stays unconfirmed.**
- `kornhuber2015secretory`, the two excerpt sentences: there is no PMC copy; the publisher's page
  (`doi.org/10.1515/hsz-2015-0109`, redirecting to `www.degruyterbrill.com`) answered HTTP 202 with no article
  twice, which this check treats as a page it was not served and did not pursue by another route. Unconfirmed.
- `loell2018marginal`, the table of compartment pH: Europe PMC's `fullTextXML` for PMC6243250 answered HTTP 500
  twice (transient). Unconfirmed; the values the record uses are the repository's own table, so nothing rests on it.
- `brown1970asparaginase`: OpenAlex holds no abstract and Crossref none; the publisher's host refused the reader on
  7 December (HTTP 403). Unconfirmed; one row of the table in section 3.2 rests on it.
- `gado2025machine`: see the check of `ph_optimum_predictors_2026-12-07.md`.
Proposed: add these four lines under item 9.

**B6. Section 6, item 10 (review status).** The journal's guide for authors was requested on 8 December 2026 at
`www.sciencedirect.com` and `www.elsevier.com`; both answered HTTP 403, a refusal, respected. The status of
`coant2017ceramidases` and `monti2010sialidases` stays undetermined. Each use of either also rests on UniProt or on
`he2003purification` or `parveen2019role`, as the record says; this check found no sentence citing either alone.
Proposed: add the two refused addresses to item 10.

**B7. The bibliography draft is in a different form from those of records A and C, for the same works.** Ten keys
are in this draft and in A's or C's with different field text (`talley2010ph`, `chan2009evidence`,
`loell2018marginal`, `butor1995colocalization`, `yoon2022cathepsin`, `yoon2021selective`, `schissel1998secretory`,
`jenkins2009roles`, `zaretckii2024approaching`, `gado2025machine`), and `sinharoy2026predicting` differs from C's.
This draft capitalises journal titles, braces "pH" in titles, puts full stops after initials, splits "108 ( Pt 6)"
and "282 ( Pt 3)" into volume and number, and omits the PMCID for the 22 works that have one. None is an error of
fact. Proposed: one entry per key at merging, in the form of A and C (PubMed's own rendering, with the PMCID), notes
merged; and the Status sentence "none of the 42 works cited was held there ... the 42 new entries" then needs
"(eleven of them shared with the drafts of the other two pH-optimum records)". The page of `parveen2019role` is
"E1573" on Europe PMC and 1573 in the entry, a rendering.

**B8. Licences of the works quoted at length** (the record's section 2.3 covers BRENDA, and its repository
quotations are right at both commits). Read 8 December 2026; proposed as a new item in section 6:

> 12. Licences of the full texts quoted. `zhou2016human` and `gorelik2016crystal`: "This work is licensed under a
>     Creative Commons Attribution 4.0 International License." (the licence element of the Europe PMC XML saved as
>     `pages/5f3b0a577f65c89a.txt` and `pages/67c3df90a4530612.txt`). `roigzamboni2017structure`: "Open Access This
>     article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing,
>     adaptation, distribution and reproduction in any medium or format" (XML saved as `pages/1b2d257a4afa73e5.txt`).
>     `zaretckii2024approaching`: CC BY 4.0 according to PMC's record through the PubMed connector ("© 2024 The
>     Authors. Published by American Chemical Society"); not read as a sentence. `escoffier2026wildkcat`: "© The
>     Author(s) 2026. Published by Oxford University Press." (PubMed); Europe PMC's licence field says CC BY; the
>     licence sentence itself was not read, so **unverified as prose**. `coant2017ceramidases`: "Copyright © 2016
>     Elsevier Ltd. All rights reserved." (PubMed); the PMC copy is an author manuscript. `jenkins2009roles` and
>     `kornhuber2015secretory`: no statement through PubMed or PMC; **unverified**. UniProtKB: the repository's rows
>     (`docs/data_sources.md`, lines 59 to 62) record CC BY 4.0. Human-GEM: the repository's row (line 8). No file of
>     any article is kept in the repository; the saved connector texts of Coant et al. and Jenkins et al. are not to
>     be committed with this record.

**B9. Section 1.5 and section 5 say the Human-GEM file was read "in the owner's checkout ... at `e7dfc488`".** On 8
December 2026 that checkout is at `2961b5a5` and the file is unchanged in size and date (7,882,196 bytes, 23 November
2026). No correction to the record; noted so that the commit is read as of 7 December.

**B10. Section 0.5, "PubMed id, year, volume, pages, title, first author and number of authors agree for all 40".**
This check's comparison against Europe PMC agrees, for every author and not the first only. No correction.

## What stays unconfirmed

1. The Consensus-only sentences of `kornhuber2015secretory`, `gado2025machine`, `loell2018marginal` and
   `brown1970asparaginase` (B5).
2. The full texts of `hofmann2000cloning`, `tomiuk1998cloned` and `hirschhorn2002computer`, Van Hove et al. 1996 and
   Sun et al. 2010 were not requested again by this check (Europe PMC's full-text service was answering HTTP 500
   for other articles in the same minutes).
3. The optima resting on UniProt's reading alone (the record's section 6, item 2).
4. The species of the two enzymes of `butor1995colocalization`: the abstract (Europe PMC, read 8 December 2026) does
   not name a species; the record's subject headings are "Animals", "Liver", "Macrophages", "Rats", as the record
   says. The paper's text was not read.
5. The review status of `coant2017ceramidases` and `monti2010sialidases` (B6).
6. Seven of the eleven Human-GEM rules, the 82 reactions and the 26 "and" rules (recomputed by the check of 7
   December, not by this one); the 17 UniProt flat files were searched for the quotations and not re-parsed.
7. The licences marked unverified in B8.

## Questions for the owner that this check raises

1. Do the marks proposed for section 4.5 (B1 (c)) read row 9.135 as you mean it? Above all question 1: the row says
   "curate per protein"; the record proposes one row per (protein, reaction or substrate, direction). Is that finer
   key wanted?
2. The "different species" fallback: from which species, and is an EC-class or paralogue value ever admitted? The
   record's six comparisons split three to two with one rough, and the two lysosomal cases disagree with each other.

## Lines added by the step that applied the corrections (8 December 2026)

- **B7, the form only.** The finding stands (eleven keys, no error of fact; confirmed against PubMed, Europe PMC,
  Crossref and OpenAlex on 8 December 2026). Its proposal that the one entry per key be "in the form of A and C
  (PubMed's own rendering ...)" was not followed. Evidence: the entries of commit `8ad304c`, the convention the
  standing rule on bibliography entries names, write journal names with capitalised words, titles in sentence case
  with braces, a full stop after each initial and LaTeX accents, which is draft B's form; and in `docs/references.bib`
  at `5a6cd996`, among 1,155 entries with a PubMed id, 847 journal names have capitals against 46 in PubMed's lower
  case, all 38 titles with "pH" write "{pH}", and "Pt" is in `number` in 32 entries against 5 in `volume`. The
  settled entries keep that form, take the PMCID and the merged notes from the proposal, and say in each note how
  PubMed and Europe PMC print the fields. Record, section 7.2.
- **B1 (c), question 2.** The proposed mark's clause that the flag "has nothing to mark" is an inference the row does
  not state; the mark written in the record says only that the row says nothing of a flag.
- **B8.** Two licences the report leaves unread as prose were read by the step on 8 December 2026 in Europe PMC's
  full-text XML: `escoffier2026wildkcat` (PMC13450424) and `zaretckii2024approaching` (PMC11421216). Record, section
  6, item 12.
- **B7, the counts in the first line above (added 8 December 2026 after the recheck, its finding R2).** Three of
  those counts do not reproduce and their script was not saved. Counted again on `docs/references.bib` at `5a6cd996`
  with a saved script (scratch `fable_queue_1208/S5-B_fix2_work/count_bib.py`): 1,121 entries carry a `pmid` field,
  not 1,155; among them 867 journal names of two or more words have every word capitalised against 63 in PubMed's
  lower case (the recheck's script: 859 against 47; the split depends on the small words skipped and on one-word
  and mixed names); all 38 titles with "pH" write "{pH}", as said; "Pt" is in `number` in 32 entries and in `volume`
  in 6, not 5. The reason for keeping draft B's form is unchanged. Record, sections 7.2 and 7.5.
