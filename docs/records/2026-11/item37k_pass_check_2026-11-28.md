# Check of the item 37k [P 15] sourcing pass, 28 November 2026 (Fable)

Status: a record of the independent Fable check of 28 November 2026 of the Fable pass of 27 November 2026 for
amendment item 37k ([P 15]). Nothing in it is ruled; its questions are the owner's. The pass's and the check's saved
pages, the checked values table (`values.checked.csv`) and the check's progress log and working files are in
`data/raw/public_pages/fable_passes_2026-11-27/item37k/`, the check's own files in its `check_2026-11-28/` folder,
which git does not track; the relative paths below are relative to that folder (`../` is the pass's). The text is the
check's `check.md` as it wrote it, apart from the model's version name and the corrections marked "(corrected on
commit)". An independent quote check of 28 November 2026
(`data/raw/public_pages/fable_2026-11-28/quote_check_item37k_check.md`, with its progress log beside it) compared the
check's 66 quotations and its 13 bibliography entries with the saved copies. Every quotation is in the saved copy and
the place it cites, apart from typography, every SHA-256 matches, and every bibliography entry agrees field by field
with the saved PubMed and Europe PMC records. It found four substantive mismatches, all corrected on commit: only
decision 9.133 has the phrase "beyond clearance and the elimination constant", which section 7 gives to 37k as well; a
page the check saved, Calvier et al. 2018 (Pharm Res), cites Roberts and Rowland 1986 (J Pharm Pharmacol) for the
0.17, a third cited origin that sections 3 and 4 and the note of `roberts1986correlation` leave out (weighing it for
the single-source question is for a Fable pass); PMC7042717 is Wang and Benet 2019, not "Sodhi 2019"; and section 2
paraphrased the Gaohua footnote loosely. Two nits in this text are corrected too (row 2's "DOI was blank"; "Three
papers" for four). The typography of quotations in `values.checked.csv` notes and a count of the progress log are left
in the ignored files; in the bibliography notes the typography is corrected. Not verifiable from the saved copies: the
PubMed connector's notice (no raw output saved), the refusals and failures of report section 2, "states no dispersion
number" for Naritomi 2001 and Chiba 2009, the full given names of Sodhi 2020, a robots refusal for the publisher's
page of BF01106706 and a 28 November attempt on PMC7289046 (neither logged), and the PubMed side of five titles.

Checked: `../report.md`, `../report.progress.md`, `../values.csv` and the ten saved pages under `../pages/` (every
SHA-256 matches its record). The pass's files are not edited. Corrections are applied in `values.checked.csv`
(columns `check_verdict`, `check_change`). New pages are in `pages/`, bibliography entries in `bib_entries.bib`.
Sources are cited by PMID and DOI; abstracts and records were read through PubMed.

**In one line:** all eleven quotations are in the sources where the pass says, and its one conversion is right, but
none of the eleven rows gives a dispersion number measured in human liver, the origin of 0.17 is still unread, and
the list of quantities 37k means by `[P 15]` is still not on record, so the pass sourced its own reading of the scope.

## 1. Verdict per row of values.csv

| row | quantity, value | verdict | evidence |
|---|---|---|---|
| 1 | the equation, Calvier 2017 (PMID 27510367, doi:10.1007/s40262-016-0436-x) | holds | The pass's saved copy was its own typed excerpt, so the full text was re-read (Europe PMC XML, `pages/1502c4905e329afa.txt`). Sentence, Eqs. 1-6 (against the LaTeX) and definitions are verbatim, in Methods, "Step 1". |
| 2 | the equation, Kim and Lee 2022 (PMID 36559055, doi:10.3390/pharmaceutics14122562) | holds | Eqs. 10-13 and the sentence are verbatim in `../pages/a26d52b0d7a34154.txt`. The DOI was not given (the pass wrote "PMID 36559055; doi via PMC9780873"; corrected on commit from "DOI was blank"), now filled. The source attributes the equations to its reference [24] (Koyanagi 2019). |
| 3 | D_N 0.17, Calvier 2017 | corrected | Quotation verbatim. The unresolved [39] is Naritomi et al. 2001 (PMID 11560875), not Roberts and Rowland. So "two citations of one origin" is not shown: the chain is Calvier, then Naritomi 2001, then unread. |
| 4 | D_N 0.17, Kim and Lee 2022 | holds | Verbatim; [27] is Roberts and Rowland 1986 part 1 (PMID 3783446, doi:10.1007/BF01106706), whose abstract states no number. Applied to rat. |
| 5 | D_N 0.12, Roberts 2010 (PMID 21107662, doi:10.1007/s10928-010-9174-0) | holds | Verbatim in `../pages/ea0e0dbc7ec3752a.txt`. Added from the Fig. 7 caption: it is a fit to "Output fraction versus time data of Goresky" (Goresky 1963); the species is not stated. |
| 6 | D_N 0.35 ± 0.24, Roberts 2010 | corrected | Verbatim (the source prints ±). The pass left preparation and species "not stated"; the Fig. 7 caption in the same saved copy says "colloidal chromic phosphate across the isolated perfused rat liver". Rat. |
| 7 | D_N 0.29 ± 0.23, Roberts 2010 | corrected | Verbatim. Same caption: "diazepam across the isolated perfused rat liver". Rat. The "independent of the compound studied [98, 99]" sentence is verbatim; both references are isolated perfused rat liver studies. |
| 8 | D_N 0.5 with df 0.87, Fagerholm 2009 (PMID 19219748, doi:10.1080/00498250802562652) | holds as a quotation; not a value of the registered form's D_N | Abstract sentence verbatim (re-read, saved in `pages/pubmed_abstracts_2026-11-28.txt`; the pass had no saved copy). It is the parameter of a modified model that adds a distribution factor, so it does not belong in a range of D_N for Eqs. 1-6. |
| 9 | Q_H 20.7 mL/min/kg, Wang 2025 (PMID 41357861, doi:10.3389/fphar.2025.1699304) | holds | Verbatim in `../pages/b70c4b7d3c1e6d97.txt`, last sentence of section 2.9, in a well-stirred calculation. Reference confirmed as Davies and Morris 1993 (PMID 8378254, doi:10.1023/a:1018943613122). |
| 10 | Q_H 20.7 mL/min/kg, Choi 2019 (PMID 30959827, doi:10.3390/pharmaceutics11040168) | holds | Verbatim in `../pages/af2fe7267e595e6a.txt`, section 2.1.3 under "Well-Stirred Model"; no citation on the number. |
| 11 | liver 25.5 per cent of 300 L/h, Gaohua 2023 (PMID 38003416, doi:10.3390/ijms242216224) | holds | Table A1 row and the "minor adjustments" sentence verbatim in `../pages/77e8801ef1e06003.txt`. |

No row fails and none is unverifiable against its source.

## 2. Derivations redone

- Gaohua: 0.255 x 300 L/h = 76.5 L/h = 1275 mL/min; / 70 kg = 18.2 mL/min/kg. Holds. Against 20.7: 12.0 per cent
  lower. Holds. The figure depends on the paper's own cardiac output of 300 L/h, which its Table A1 footnote names
  ("* Adjusted to balance the total body weight (70 kg) and cardiac output (300 L/h).") in marking the adjusted rows
  (adipose, bone, muscle), not as a choice of its own (corrected on commit: the check read the footnote as saying the
  300 L/h was a balancing choice); no source read states 18.2.
- 20.7 x 70 = 1449 mL/min, matching the code comment "1,450 mL/min in a 70 kg adult".
- Fagerholm against 0.17: 0.5 / 0.17 = 2.9, "three-fold" holds as arithmetic, but see row 8.
- Equation rows: Calvier's R_N = (f_u/B:P) x CLint/Q_H and Kim and Lee's f_u,blood x CLint,all/Q_h are the same
  form (Kim and Lee: "The f u,b was calculated from the f u,p , and the R b"). Choi 2019, a third statement the pass
  did not list, writes R_N as "f p ·CL int,H /Q H", with no blood-to-plasma ratio.

## 3. Corrections to the report

1. Section 3, D_N: "Two citations of one origin are one source" is unverified. Calvier cites Naritomi 2001; Kim and
   Lee cite Roberts and Rowland 1986 part 1. Neither cited paper was read, and neither abstract gives 0.17.
   (Corrected on commit, from the independent quote check: a page the check saved names a third cited origin. Calvier
   et al. 2018, Pharm Res (PMC6156772, `pages/62cf5096a8a49122.txt`), writes that the dispersion number "was taken to
   be 0.17 (23)", its reference 23 being Roberts and Rowland 1986, J Pharm Pharmacol 38(3):177-181, PMID 2871151;
   the other Calvier 2018 paper (`pages/2e2d89eb43807e5a.txt`) cites Naritomi 2001 as its 23 for the same 0.17. So
   the Calvier group cites two different works for one value. Weighing this for the single-source question is left
   to a Fable pass.)
2. Section 3, D_N: "Species and preparation behind 0.17 have no quotation" stays true. But for 0.35 and 0.29 the
   species and preparation are in the saved copy: isolated perfused rat liver. So every dispersion number read whose
   preparation is stated is from rat liver; 0.12 is from Goresky's 1963 outflow data, species not stated.
3. Section 4, "D_N (0.12 to 0.5)": the range for the standard model, among values read, is 0.12 to 0.35. The 0.5
   belongs to Fagerholm's modified model.
4. Section 2: the Q_H constant is at line 73 of `experiments/build_drug_exposure_table.py`, not 72; the exposure
   document is `docs/generated/drug_exposure_table.md`, not `docs/drug_exposure_table.md`.
5. Section 2 omits two rows of that document (v4 drug set, 222 drugs, file committed 27 November 2026): "half-life
   after an intravenous dose | Lombardo et al. 2018 | 135", and the computed hepatic extraction ratio for 101 drugs,
   48 of them with the blood-to-plasma ratio "missing and taken as 1". The half-life row matters to the scope
   question, since 9.133 names "the elimination constant". All counts are v4 history, as the pass says.
6. Calvier 2017's licence is CC BY-NC 4.0 and Roberts 2010's is CC BY-NC, read in each XML; the pass named licences
   only for the CC BY papers.
7. The other counts hold on recount: the clearing-enzyme table (44 rows, 23 edges, 22 drugs, CYP2D6 16, CYP2C19 4,
   CYP2C9 2, NAT2 1) and the exposure coverage (137, 163 = 125 + 38, 134, 64, 161).

## 4. Peer review and second sources

- Every source is a journal article; none is a preprint. Three are reviews (Roberts 2010, a personal retrospective;
  Choi 2019; Chiba 2009, not used for a value).
- **Davies and Morris 1993 is typed "Editorial; Review" by PubMed and Europe PMC.** It is the origin named for 20.7
  and it was not read. Whether it was peer reviewed is not established.
- Second sources. D_N 0.17: two statements, independence unverified, primary unread, so it is single-sourced at
  best (corrected on commit: the two Calvier 2018 papers the check saved adopt it as well, citing two different
  works; section 3, item 1). Q_H 20.7: two statements (Wang, Choi), Choi without a citation, so independence unknown; a third source
  (Gaohua) differs. The equation: three statements, all users; the derivation is unread.

## 5. Is each value what 37k asks for

37k names no list, species, preparation or unit, so this is judged against the registered form (dispersion model,
human drugs).

- Equation: fits. Human application in Calvier; the derivation paper is unread.
- D_N: **no row is a measurement in human liver.** 0.17 is applied to humans by Calvier with no stated origin; the
  values with a stated preparation are rat.
- Q_H: human, mL/min/kg, fits. The disagreeing 18.2 is this repository's conversion, not a source's number.
- Not found by the pass, and needed by the form on its face: f_u, B:P and plasma clearance per drug with second
  sources; CLint per drug; the share of clearance per enzyme; a non-hepatic share. The pass lists these as owed.

## 6. The pass's remaining items, and what one more source closed

| pass item | state after this check |
|---|---|
| 1. The owner's list ("the 18 November answer") | Still open. Not in the repository, its git history or this machine's session files. Only the owner can supply it. |
| 2. D_N: read Roberts and Rowland 1986; Fagerholm in full; a human estimate | Partly closed: Calvier's [39] resolved; preparation of 0.35 and 0.29 found. Still open: the primaries are not in PMC and Springer's pages are closed by robots. Four more full texts tried (Ridgway 2003, Li and Jusko 2023, Wang and Benet 2019, Chiba 2009; corrected on commit: the check named PMC7042717 "Sodhi 2019"): none served. No open paper found with a human dispersion number. |
| 3. Q_H: read Davies and Morris 1993 and ICRP 89 | Still open. Springer page closed by robots; searches found no open paper quoting either with its numbers. |
| 4. Per-drug second sources on v5 | Not attempted; it is a pass of its own and waits on item 1 and on exploration queue item 24. |
| 5. Coverage counts on v5 | Not attempted; engineering, needs the joined tables, which are not on this machine. |

## 7. For the owner

1. **What is `[P 15]`?** 9.133 says "beyond clearance and the elimination constant" and 37k "The quantities the split
   needs beyond those two are sourced first" (corrected on commit: the check gave the first phrase as 37k's too); the
   rulings draft says
   "beyond C and K that the 18 November answer lists". The answer itself is not on record. The pass guessed the
   scope; please name the quantities, or confirm the pass's list (Q_H, D_N, f_u, B:P, CLint, enzyme shares).
2. **D_N has no human measurement in anything read.** The usual 0.17 is adopted by citation and the fitted values
   with a stated preparation are from rat liver. Using 0.17 for humans would be a choice to record as such.
3. **Four papers need a library copy** (corrected on commit from "Three") (robots or paywall closed every route): Roberts and Rowland 1986, J
   Pharmacokinet Biopharm 14:261 (doi:10.1007/BF01106707) and J Pharm Pharmacol 38:177
   (doi:10.1111/j.2042-7158.1986.tb04540.x); Naritomi 2001, Drug Metab Dispos 29:1316; Davies and Morris 1993
   (doi:10.1023/a:1018943613122). ICRP Publication 89 likewise.
4. **Davies and Morris 1993 is indexed as an editorial.** Does it count as peer reviewed for the 20.7 the code
   already uses?
5. Sodhi, Wang and Benet 2020 (doi:10.1124/dmd.120.090530, abstract only) is the group 37k leans on for
   "unphysiologic". The same abstract says the well-stirred model "is the only model that can describe all
   trustworthy published available data". It does not contradict the registration, which rests on physiology, but it
   belongs beside it.

## Added 28 November 2026: the origin of 0.17, and what it means for the single-source question (Fable)

A Fable pass of 28 November 2026 (files in `data/raw/public_pages/fable_2026-11-28/item37k_origin_017/`, which git
does not track: `report.md`, `progress.md`, `bib_entries.bib`, saved pages under `pages/`) tried to read the two works
the Calvier group cites for the dispersion number 0.17. Nothing here is ruled. The paths below are written from the
repository root (corrected on commit: the pass wrote one by this record's rule, relative to the check's folder, and
five relative to its own folder, which by that rule point into the check's `pages/`, where none of them is).

**Neither work could be read in full, and neither abstract states 0.17.** Roberts and Rowland 1986, J Pharm Pharmacol
38(3):177-181 (PMID 2871151, doi:10.1111/j.2042-7158.1986.tb04540.x): abstract only (PubMed). Naritomi et al. 2001,
Drug Metab Dispos 29(10):1316-1324 (PMID 11560875): abstract only (PubMed). Routes tried for the full texts: Europe
PMC (neither is in it), OpenAlex (both "closed", no repository copy), the Consensus full-text tool ("blocked: not open
access" for the first; the second not marked as held), the publishers' pages by the shell reader (dmd.aspetjournals.org closed
by its robots file; academic.oup.com and onlinelibrary.wiley.com answered HTTP 403), and, for a second-hand quotation,
five papers in PMC that Europe PMC's search finds naming Roberts and Rowland with 0.17 (none is open access; Europe
PMC's full-text service answered HTTP 500 for the two requested, the PubMed connector "PMC sent no full text" for a
third, and the PMC page a check that the visitor is human). So whether either work states 0.17 is still not
established by a quotation from it.

**What the pass could establish about the origin:**

1. Naritomi 2001 is a user of the model, not a measurement of the number. Its abstract: "CL(int,in vivo) was
   calculated from in vivo pharmacokinetic data using three frequent mathematical models (the well stirred,
   parallel-tube, and dispersion models)"; it describes microsomal incubations and in vivo pharmacokinetics of eight
   compounds and no experiment that would yield a dispersion number.
2. Naritomi 2001 cites Roberts and Rowland 1986, J Pharm Pharmacol. OpenAlex's reference list for Naritomi 2001 (40
   works, `data/raw/public_pages/fable_2026-11-28/item37k_origin_017/pages/b4f29ed7d3c4cda9.txt` and
   `data/raw/public_pages/fable_2026-11-28/item37k_origin_017/pages/6b1fc08ba32fc02b.txt`) holds that paper and
   neither of the two J Pharmacokinet Biopharm papers. This is an index's list, not a reading of the paper, and it
   does not say what the citation is for.
3. Roberts and Rowland 1986, J Pharm Pharmacol, is a fit of the model to rat data from the literature. Its abstract:
   the model "is applied to the correlation between in-vitro microsomal data and corresponding rat isolated perfused
   liver data for a number of drugs reported in the literature, whose extraction ratio varies over the range of 0.01
   to 0.995". Roberts 2010 (full text, the item 37k pass's
   `data/raw/public_pages/fable_passes_2026-11-27/item37k/pages/ea0e0dbc7ec3752a.txt`), by its first author, describes
   it the same way, Fig. 7e: "Availabilities (F) observed after perfusion of drugs through rat isolated perfused
   livers versus the estimated efficiency number (RN) determined from in vitro microsomal data. (adapted from [85]",
   and says the correspondence is "consistent with intermediate dispersion numbers", adding "The importance of the
   latter is in scaling up human microsomal and hepatocyte data to predict hepatic extraction in vivo as exemplified
   by Sugiyama’s group [86, 87]" (Sugiyama is the last author of Naritomi 2001; the source's apostrophe in
   "Sugiyama’s" corrected on commit). Roberts 2010 gives no 0.17 anywhere.
4. Two more users cite the J Pharm Pharmacol paper for the number or the model: Yoshida et al. 2022 (PMID 34080287,
   full text, `data/raw/public_pages/fable_2026-11-28/item37k_origin_017/pages/b4f9740d5842c380.txt`): "In Equation 2,
   Dn = 0.17,16", reference 16 being that paper; and Calvier et al. 2019, AAPS J (PMID 30850923, full text,
   `data/raw/public_pages/fable_2026-11-28/item37k_origin_017/pages/a094d12a79096617.txt`), which cites the two works
   together: "based on the dispersion model for hepatic metabolic CLp (7,8)", 7 being Roberts and Rowland 1986, J
   Pharm Pharmacol, and 8 Naritomi 2001.

**Reading, as inference and not as a quotation of the origin:** the two works the Calvier group cites are one chain,
not two origins. Naritomi 2001 applies the dispersion model and cites Roberts and Rowland 1986, J Pharm Pharmacol;
the citations that name a primary work for 0.17 name that paper (Calvier 2018 Pharm Res, Yoshida 2022) or its
companion, part 1 (Kim and Lee 2022). The most likely origin is therefore Roberts and Rowland 1986, J Pharm Pharmacol.
If so, 0.17 is a value fitted to isolated perfused rat liver data collected from the literature, not a measurement in
human liver.

**For the single-source question:** it stays "single-sourced at best" (section 4), and the "third cited origin" of
section 3, item 1 does not add a source. Every statement of 0.17 read (Calvier 2017, the two Calvier 2018 papers, Kim
and Lee 2022, Yoshida 2022) adopts it by citation; none reports a measurement and none is independent of Roberts and
Rowland's 1986 work. Section 7, item 2 stands and is sharpened: the one candidate origin is a rat-liver fit.

**A contradiction found, not resolved:** van Rongen et al. 2025, Pharm Res (PMID 41087672, full text,
`data/raw/public_pages/fable_2026-11-28/item37k_origin_017/pages/94b55c2ed7fe1804.txt`; Calvier, Knibbe and Krekels
are authors) writes "D N is the axial dispersion number for which 0.71 was used [ 13 ]", its reference 13 being
Naritomi 2001, where the group's earlier papers give 0.17 for the same citation. Whether 0.71 is a misprint cannot be
told without Naritomi 2001.

**Still open:** the library copies of section 7, item 3 are still needed, and the first two to read are Roberts and
Rowland 1986, J Pharm Pharmacol 38:177 (does it state 0.17, from which data and with what uncertainty) and Naritomi
2001 (what value it uses and whom it cites for it). Bibliography entries for Yoshida 2022, Calvier 2019 and van Rongen
2025 are in the pass's `data/raw/public_pages/fable_2026-11-28/item37k_origin_017/bib_entries.bib`; the notes of
`roberts1986correlation` and `naritomi2001prediction` in `docs/references.bib` ("Whether this paper gives 0.17 is
unread"; "what it gives and whom it cites is unread") stay true except that OpenAlex lists the first among the
second's references.
