# Check of `ph_optimum_identifiability_controls_2026-12-07.md` (decision 9.135)

Independent Fable check (Fable 5.2, `claude-fable-5-2`), 8 December 2026. It checked the assembled record as it stands
in `docs/records/2026-12/` of the worktree `fable-queue-1208` (byte-identical to the staging copy in the session's
scratch directory, `records_1207/`), its bibliography draft and its working log. It did not write, and has no part in,
the pass, the earlier check of the pass's report, the step that drafted sections 0 to 8 or the step that assembled the
record. **The record was not edited**, nor was any other file of the repository; this file and its progress log
(`ph_optimum_identifiability_controls_2026-12-07.check.progress.md`) are the only files written. The repository was
read at `f79c98c4`, `6c70cdfa` and `origin/main` `5a6cd996` (8 December 2026). No number here is measured on a graph
build; the one measurement is the count on `Human-GEM.yml` of Human-GEM 2.0.1, rerun today.

Literature was read through the PubMed connector, through Consensus (one full text), and with
`experiments/read_public_page.py`. According to PubMed, the 15 works of the record that carry a PMID, and the two
reused entries, carry the DOIs the record's section 9 gives, each written there as a link; the same links are used
below. The word for a therapeutic agent is "compound" throughout. No source refused this check. No page text addressed
to an AI assistant was met. No permission request was made, so none went unanswered.

## Verdict

**Sound: nothing is blocking.** Every quotation was found where the record says it is, every identifier agrees with
two indexes, the count reproduces, the algebra and arithmetic recompute, every correction and missed item of the
earlier check is applied where tables 0.2 and 0.3 say, the owner's words are carried as row 9.135 holds them, the
record rules nothing, and every part its brief asks for is there (assembly from the three parts, section 9, the dated
paragraph on the controls with no result of the run, the three provenance statements on Wieland, Rothenberg and
Pacini, and the statement that the new text is unchecked). Eight minor corrections follow, each with proposed text;
two of them (E1, E2) replace "unverified" or "no copy exists" by what this check has now read.

## What was done and found right

1. **Quotations.** Own search script (`S5E_check_work/tools/quotes.py` in the session's scratch directory under
   `fable_queue_1208/`), not the earlier steps'. The record holds 200 double quotation marks, paired, and 84
   quotations of twelve characters or more. Each was placed:
   - *Full texts in saved copies*, then again in copies fetched by this check from Europe PMC (`fullTextXML` of
     PMC2000971, PMC2447884 and PMC6879303, saved under `S5E_check_work/pages/`): Moreno-Sánchez et al. 2008
     ([doi](https://doi.org/10.1155/2008/597913)), four passages, with double marks around "limiting" and the
     response-coefficient expression set as equation (11) on its own line, as the record's section 9 says; Wilson and
     Collins 2019 ([doi](https://doi.org/10.7554/eLife.49547)), both passages; Gutenkunst et al. 2007
     ([doi](https://doi.org/10.1371/journal.pcbi.0030189)), the sentence and "collection of 17 systems biology
     models"; Heuett, Beard and Qian 2008 ([doi](https://doi.org/10.1186/1752-0509-2-44)), both sentences, adjacent in
     the saved Europe PMC XML.
   - *Wieland et al. 2021* ([doi](https://doi.org/10.1016/j.coisb.2021.03.005)): the abstract's sentence and the three
     sentences of section 5 are in the saved arXiv PDF (2102.05100v2, 12 March 2021; my own text extraction), with the
     line break in "re-/optimisation" the record reports.
   - *Pacini 2022* ([doi](https://doi.org/10.3390/econometrics10010010)): both fragments on the saved MDPI page.
   - *Rothenberg 1971* ([doi](https://doi.org/10.2307/1913267)): the whole sentence in OpenAlex's abstract (saved
     `work_E/pages_openalex/54bc7a9a983033e6.txt`, rebuilt from its inverted index).
   - *Abstracts* (Acerenza and Kacser 1990 [doi](https://doi.org/10.1042/bj2690697); Small and Kacser 1993
     [doi](https://doi.org/10.1111/j.1432-1033.1993.tb17802.x); Kholodenko 1988
     [doi](https://doi.org/10.1016/0014-5793(88)80775-0); Zakhartsev and Ruoff 2019
     [doi](https://doi.org/10.1016/j.jtherbio.2019.05.017); Luzia et al. 2022
     [doi](https://doi.org/10.1111/febs.16459); Brocklehurst and Dixon 1976
     [doi](https://doi.org/10.1042/bj1550061); Raue et al. 2009
     [doi](https://doi.org/10.1093/bioinformatics/btp358); Kreutz 2018
     [doi](https://doi.org/10.1093/bioinformatics/bty035); Vinnakota, Kemp and Kushmerick 2006
     [doi](https://doi.org/10.1529/biophysj.105.073296); Wu et al. 2026
     [doi](https://doi.org/10.1016/j.ymben.2025.12.003)): every quoted string is in the saved Europe PMC record and,
     according to PubMed, in the PubMed abstract read through the connector today.
   - *Li and Janson 2024* ([doi](https://doi.org/10.52202/079017-3468)) and the full-text sentence of Brocklehurst and
     Dixon: these rested on Consensus text with no copy. Both are now confirmed (E2).
   - *Repository*: every quotation is in the file named at `f79c98c4`, and every line number of section 1, 3.2 and 4
     is right there (encoder 289-292, 325-326, 745, 1226-1231, 1233, 1250, 1258, 1573-1574; study sheet 192, 194,
     196, 345; `open_decisions.md` 256; `run_main_model.py` 1505 and 2140; `run_main_model_batch.py` 58-59 and
     330-338; `noisy_or_pathway_module_model.py` 81-83; the resting-pH table). The quotations marked as read at
     `6c70cdfa` are in row 9.135 there, and those of the 8 December paragraph are in the row at `5a6cd996`.
   - *The earlier check and the pass*: every sentence quoted from `E_identifiability_control.verify.md` and from the
     report is in it.
2. **The count.** `count_ph_identifiability.py` rerun on the main checkout's `Human-GEM.yml` (SHA-256 `3b944902...`,
   version 2.0.1), 19 s: output identical to the record's block, line for line. Line 289345 reads "i: Inner
   mitochondria". 1,688/2,290 = 73.7%; 602 = 452 + 150.
3. **Arithmetic and algebra.** The discount table of section 2, the two-solution result for two resting values and
   which side the outer solution lies on, the normalised form, its slope, -0.386 and the peak 1.56: recomputed and
   rederived, all right.
4. **Identifiers and bibliography.** PMID, PMC id, DOI, journal, volume, issue and pages of section 9 agree with
   PubMed (connector, today) and with the saved Europe PMC records for all 15 PubMed works, and with the saved
   Crossref and OpenAlex records for the five others. Kacser and Burns 1973 (PMID 4148886), its 1995 reprint (PMID
   7672373, [doi](https://doi.org/10.1042/bst0230341)), Heinrich and Rapoport 1974 (PMID 4830198,
   [doi](https://doi.org/10.1111/j.1432-1033.1974.tb03318.x)) and Fell 1992 (PMID 1530563,
   [doi](https://doi.org/10.1042/bj2860313)) have no abstract in PubMed, as the record says. The draft holds 20
   entries; every key the record cites has an entry or is one of the two reused keys, which are in
   `docs/references.bib` at `5a6cd996`; every entry is cited; no key collides with `docs/references.bib` at
   `5a6cd996`.
5. **Peer review.** No preprint is relied on. Wieland et al. is a published review quoted from the authors' version,
   which the record says beside each quotation; the workshop paper is kept, cited alone nowhere and relied on by
   nothing. See E6 for one line the record should add.
6. **The earlier check's corrections.** K1 to K7 and M1 to M6 are each applied in the places tables 0.2 and 0.3 name
   (one row reference is off, E4), and nothing the check rejected survives in the text.
7. **The owner's rulings.** Row 9.135 at `5a6cd996` was read whole. The record's account of the 7 December ruling,
   "even i'm skeptical of it", "sourced localization is fine", the two approved controls and the row's open points are
   as the row has them. The record rules nothing: section 6's "freeze or drop when" lines are proposals, section 7 is
   questions, and the 8 December paragraph says the run's criteria "have not been ruled by the owner".
8. **The 8 December paragraph.** `ph-controls-1207` is a local branch; `experiments/ph_optimum_planted_controls.py`
   is on it and not on `origin/main`; `eb838355` is dated 2026-12-07 15:25:18 UTC and its subject says the criteria
   are stated before the run; the earliest run log in `ph_controls_1207/` is from 16:24 UTC; `results.md` calls the
   controls 2 and 3, maps them to the report's C1 and C2 and says the criteria are not ruled. The record states no
   result of the run.
9. **Assembly.** The record differs from `work_E/part1.md` + `part2.md` + `part3.md` in three places only: the
   sentence on the refusal, the 8 December paragraph, and the last gap lines with section 9. `f79c98c4` is two
   commits past `ebd7f8a2` (nine files, none the encoder, row 9.135 untouched) and `6c70cdfa` is one commit past
   `f79c98c4`, lengthening the encoder comment above line 325 by four lines, as the record says.
10. **Searches of the repository the record reports**, rerun at `f79c98c4`: `calibrate_ph_sensitivity` occurs outside
    the tests only at encoder line 291 (a comment) and 1258 (its definition); `experiments/*.py` matching
    `ph_proton|compartment_ph|ph_activity` are the four files named; no `run_planted_*.py` matches.

## Corrections (all minor)

**E1. Section 9, "Licences": the four works named unverified are now read as sentences.** Read today with
`experiments/read_public_page.py` (Europe PMC's `fullTextXML`, licence element; arXiv's abstract page). Proposed
replacement for the third and fourth bullets:

> - `gutenkunst2007universally`: "This is an open-access article distributed under the terms of the Creative Commons
>   Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the
>   original author and source are properly credited." (the licence element of Europe PMC's XML of PMC2000971, read 8
>   December 2026 by the check of this record). The sentence names no version; "CC BY 4.0" was the PubMed
>   connector's reading and is not the article's.
> - `morenosanchez2008metabolic`: "This is an open access article distributed under the Creative Commons Attribution
>   License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work
>   is properly cited." (the same, PMC2447884; no version named).
> - `wilson2019ten`: "This article is distributed under the terms of the Creative Commons Attribution License, which
>   permits unrestricted use and redistribution provided that the original author and source are credited." (the
>   same, PMC6879303; the words "Creative Commons Attribution License" link to
>   `http://creativecommons.org/licenses/by/4.0/`).
> - `wieland2021structural`: the arXiv abstract page of version 2, the version read, links
>   `http://creativecommons.org/licenses/by/4.0/` under "Rights to this article" (`arxiv.org/abs/2102.05100v2`, read
>   8 December 2026). Crossref's record links CC BY 4.0 for the version of record, which was not read.

The two sentences the record already quotes (Heuett et al.; Pacini) are on their pages word for word. The sentence in
section 8 "names four works as unverified" then becomes "and the check of this record read four more (section 9)".

**E2. Section 9, "Renderings", item (iii), and section 3.1, fourth bullet: two of the Consensus-only quotations now
have a second reading, and the pass's Brocklehurst string is in the paper.**
- Li and Janson: both sentences of section 5 are word for word in the authors' version, arXiv:2409.09951v1 of 16
  September 2024, introduction (PDF saved `S5E_check_work/pages/0ee61fb02369dc97.pdf`; a typographic apostrophe in
  "component's"). The proceedings text was not read.
- Brocklehurst and Dixon: the PubMed connector returned no full text for PMC1172802. Consensus's full text of the
  article (its scan, read today) has "Such profiles need not be symmetrical bell-shaped curves, and will in general
  provide apparent pKa values composed of ..." in the introduction. It also has, in section (3)(a), the sentence the
  pass quoted from: "eqn. (16) suggests that the pH-dependence of kcat./Km need not conform to a symmetrical
  bell-shaped curve (see below)" (the scan prints "pHdependence of kC,1./K,"). So correction K3 is right that the
  string was in neither copy the earlier check read, and the pass's wording is nonetheless the article's.

Proposed addition after "The sense is as the pass gave it." in section 3.1: "(Added by the check of this record, 8
December 2026: the pass's string is in the article's full text as Consensus holds it, section (3)(a): the
pH-dependence of kcat./Km 'need not conform to a symmetrical bell-shaped curve'. K3 stands as a statement about the
two copies the earlier check read.)" And in section 9 (iii), replace "of which no copy exists" by "of which the
earlier steps kept no copy; the check of this record found both `li2024optimal` sentences in the authors' arXiv
version 1 (saved) and both `brocklehurst1976ph` strings in Consensus's full text of the article". The excerpts of
`kholodenko1988how` and `luzia2022ph` beyond their abstracts stay without a copy; the record quotes nothing from them
that is not in the abstracts.

**E3. The 8 December paragraph corrects two statements that the controls do not exist; four more say the same.**
Section 0.1 point 4 ("None exists in the repository; no planted harness carries a pH weight"), section 6's first
paragraph ("The repository has no planted world with a pH weight"), section 6's "Order" paragraph ("need a small
planted world with a pH weight to be written first") and section 8 ("no planted pH harness exists to time"). All four
are true of `f79c98c4` and still true of `origin/main` at `5a6cd996`, and untrue of the local branch. Proposed: in the
8 December paragraph, after "the same statement at the head of section 6", add ", and the statements of sections 0.1
(point 4), 6 and 8 that no planted harness carries a pH weight,".

**E4. Table 0.2, row K5.** "section 5, second, third, fourth and sixth rows": the third row (sloppiness) holds only
the abstract's sentence, which the check confirmed and K5 does not concern. Proposed: "section 5, second, fourth and
sixth rows".

**E5. Section 7 is marked against `6c70cdfa` for questions 1 and 2 only.** At `5a6cd996` the row's status cell lists
as open "the learned width's start and bounds (after the curation pass), whether the weight is rescaled to 1 at rest,
whether the deviation term is made live". Proposed sentence at the end of section 7: "At `5a6cd996` (read 8 December
2026) questions 1 and 2 are still among the row's open points; questions 3 and 4 are in no row and have not been put
to the owner." This states what the row holds and rules nothing.

**E6. Peer review, section 9.** The bibliography draft says of `rothenberg1971identification`,
`pacini2022identification` and `wieland2021structural` "the journal's review policy was not read"; the record's
"Peer review" paragraph and its gap list do not carry that. Proposed addition to the paragraph: "For *Econometrica*,
*Econometrics* and *Current Opinion in Systems Biology* the journal's review policy was not read; Pacini's article
itself records a referee (its note 3 on the saved page: 'As a referee has pointed out, necessary and sufficient
conditions for (local) identification require different assumptions')." Whether an unread policy of an established
journal makes a work one of undetermined review under the rule of 2 December 2026 is the owner's reading of their own
rule, not this check's; Rothenberg's criterion is cited with Pacini's restatement and the two are not independent of
each other, so if the owner reads it that way the sentence needs a third source or a derivation.

**E7. Section 1, last bullet, "the encoder has no per-edge scale".** True of learned scales in the registered
configuration: at `f79c98c4` the encoder holds no learned per-edge parameter. It does read a fixed per-edge
magnitude (`edge_weight`, decision 4.11, encoder line 1012: "a per-edge magnitude, item 13's conductances among
them"), and row 9.135 quotes the owner on "per-edge parameters for certain relationships per the physiology".
Proposed: "the encoder has no learned per-edge scale (it reads fixed per-edge magnitudes, decision 4.11)". The
conclusion for world B of C2 is unchanged.

**E8. The saved pages are only in the session's scratch directory.** The other records of 8 December keep theirs in a
`_pages` folder beside the record. Scratch can be cleared, and these pages are the provenance of the quotations and of
the licence sentences. Proposed for the session, not a change to the record's findings: keep the pages beside the
record (`label_audit_ph_control_1207/saved/`, `saved_verify/`, `records_1207/work_E/pages_*`,
`fable_queue_1208/S5_work/pages_E/` and this check's `fable_queue_1208/S5E_check_work/pages/`), and change the
paragraph "Saved pages" to name where they then are.

## What stays unconfirmed

- The wording of the version of record for Wieland et al.'s two sentences of section 5 (`www.sciencedirect.com`
  refused the earlier step, HTTP 403; not tried again by this check) and of the proceedings text for Li and Janson's
  two; both are confirmed in the authors' arXiv versions only.
- Item M1's trade between a node's static discount and the head's gates is, as the record says, not traced through
  the pooling path; this check did not trace it either.
- The full-text excerpts of Kholodenko 1988 and Luzia et al. 2022 that the pass read through Consensus; the record
  quotes only what their abstracts hold.
- Whether the criteria of `eb838355` were committed before the first run rests on the commit's time against the
  earliest run log in scratch; no other record of the first run's time was looked for.
- Consensus's full text of Brocklehurst and Dixon is a scan read in the tool; no file of it is saved. The two strings
  are in this file and in the progress log.
- The record's working log (`.progress.md`, parts A to D) was read for its headings and the steps this check relied
  on, not line by line.
