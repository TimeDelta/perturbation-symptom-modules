# Recheck after the fix: `adcy3_type_iii_gbg_reading_2026-12-12.md` (pass N59, sheet No. 59, row 9.97)

Fable 5.2 (claude-fable-5-2), 12 December 2026, about 16:15 to 16:25 UTC. Verifies the fix of the two blocking
findings of the check of substance (`adcy3_type_iii_gbg_reading_2026-12-12.check.md`, B1 and B2) against the
corrected record and the sources. It rules nothing and edits nothing but this file and its log,
`adcy3_type_iii_gbg_reading_2026-12-12.recheck.progress.md`. The mechanical check had no blocking finding
(`adcy3_type_iii_gbg_reading_2026-12-12.mech.md`).

**Verdict. Both blocking findings are met by the record as corrected. No finding is still blocking.** Section 5
(options and suggestion) is unchanged, as B1 said it should be. Nine non-blocking points are listed in section 3.

## 1. What was re-read for this recheck

| Source | Copy | Result |
|---|---|---|
| Taussig et al. 1994, J Biol Chem 269:6093-6100 (doi 10.1016/s0021-9258(17)37574-9) | the check's saved Consensus rendering (`fable_queue_1212/N59_check_pages/consensus_full_text_taussig1994_and_taussig1995.txt`, SHA-256 `7b9d29fb...53d96430`), and the tool asked again at about 16:17 UTC, both parts (characters 0 to 39,225 and 39,225 to 48,461) | all five sentences the record quotes are in the rendering, with the OCR marks the record names; the tool's text is the same as the saved file; reference numbers below |
| Taussig and Gilman 1995, J Biol Chem 270:1-4 (doi 10.1074/jbc.270.1.1) | the check's saved rendering (`N59_check_pages/taussig1995_consensus.txt`, SHA-256 `100f0d5e...8b486a78`) | all four quoted sentences are in the rendering; "(25)" is named in the text as Tang and Gilman |
| Type III in the two renderings | regular-expression search for the OCR spellings, each hit read | 1994: two sentences (calmodulin; "other information is incomplete"). 1995: four sentences (calmodulin and relatedness; olfactory neuroepithelium; "type III to a lesser extent" with Ca2+/calmodulin; the omission from Fig. 2). None is about βγ. As the record says |
| Sunahara et al. 1996, Table 2 (p. 468) and Figure 3 (p. 474) | page images `N59_pages/sunahara1996_pdfp8-08.png` and `...pdfp14-14.png` | type III only in the Gsα comment and the Ca2+-CaM row; subtype-column negatives are "not ACII", "not ACII, V, VI", "not ACV, VI" (twice); "not ACI" in two comment cells; Figure 3's first panel draws two minus arrows from the αi/o side into "ACI, ACIII, ACVIII". Findings 1 and 5 as corrected match the page |
| Crossref licence entries | the check's and the fix's saved records (`04244c314d903c1c.txt`, `433ba311c3ec2f6c.txt`, `863e33cdeb41324b.txt`, `36dcaeeac8f7f65c.txt`, `N59_fix_pages/5b3fd312fa73eda1.txt`) | version-of-record entries `http://creativecommons.org/licenses/by/4.0/`, start 2020-11-10 (1995 paper), 2020-10-24 (1994 paper), 2020-10-14 (Taussig, Quarmby and Gilman 1993), 2020-11-04 (Iñiguez-Lluhi et al. 1992); Tang and Gilman 1992 (Cell) a text-mining entry only. As the record states. Read, not verified: the cells are Opus work |
| DOI route to the publisher's copy of the 1995 paper | `experiments/read_public_page.py https://doi.org/10.1074/jbc.270.1.1`, 16:17:32 UTC; saved `fable_queue_1212/N59_recheck_pages/e29d7faf3435544e.html` | 302 to `linkinghub.elsevier.com`, which serves a 2,584-byte redirect page pointing to `jbc.org`; no article text. The publisher's PDF stays unread by a session |

**Reference numbers (9, 19, 21) of Taussig et al. 1994.** The fix round's excerpt file is typed, so the reference
list was asked for again. "21. Tang, W.-J., and Gilman, A. G . (1991) Science 254, 1500-1503" carries its printed
number. Gao and Gilman 1991 is the ninth line. Between the tenth and twentieth the rendering's list is garbled
(merged and split lines), so a count by position is approximate there, but the paper's own text fixes 19: "The
inhibitory effect of the G protein βγ subunit complex on type I adenylyl cyclase, described previously (19)" and
"activation of type I by Ca2+/calmodulin (19)" fit Tang, Krupinski and Gilman 1991, and its uses of (22) and (23)
fit the two Taussig 1993 papers that follow 21 in the list. The record's reading of the three numbers holds.

## 2. The two blocking findings

**B1 (the 1991 negative "was not maintained by its own laboratory"): met.**

- The withdrawn conclusion is gone from every place the check named. A search of the record for its wording ("not
  maintained", "drops", "points the same way", "only new evidence") finds it only in section 4 point 3's dated
  sentence saying what was first written and that it is withdrawn, which is the form CLAUDE.md asks for history.
- Section 1, Finding 1 now says what Table 2 shows: no type III entry under Giα, Gzα, Goα or either βγ row, the
  negatives being for types II, V and VI, so the absence is general silence. Checked on the page image. The fix's
  narrower wording, "every negative in the subtype column", is right: the comments column also holds "not ACI".
- Finding 5's last clause is replaced. It now says the panel cannot be read as the laboratory having seen type III
  inhibited, gives the reason from the same panel (the αi/o arrow, which Table 2 gives for type I only within the
  group), and carries the two 1995 sentences.
- Section 1's Reading, the section 4 table row ("What the 1991 laboratory wrote afterwards") and point 3 now state
  what the three texts say: 1994 "the other forms of adenylyl cyclase are relatively insensitive to βγ (9, 19, 21)"
  and of type III "other information is incomplete"; 1995 "confined for now to the type I enzyme" and "studied less
  extensively"; 1996 "type I (and perhaps VIII)". Each quotation was found in its source for this recheck. The
  conclusion drawn ("carried in general form in 1994, never for type III by name, and not withdrawn") does not go
  beyond them, and the "thinly studied observation, reported under Gsα" reading is labelled an inference.
- Section 5 is byte-for-byte the options and suggestion of the first writing as far as this recheck can tell from
  the fix log and the text; nothing in it leans on the withdrawn point (Option 3 mentions "Sunahara et al. 1996's
  silence", which is neutral).

**B2 ("Not tried at all, as closed journals" and the two missed sources): met.**

- The wrong statement is replaced and kept only as a dated sentence of history. Tang and Gilman 1992 and Iyengar
  1993 are now the only works listed as not tried, with the reason for each.
- Taussig et al. 1994 and Taussig and Gilman 1995 are read in, with the route stated in the order the rules ask:
  Crossref's version-of-record entry (address and start date given), the publisher's robots refusal, then the
  Consensus tool; the rendering is said to be OCR and not the version of record, and the 1994 one to begin partway
  through the introduction (confirmed: it opens mid-sentence).
- The result line of section 2 is changed as B2 asked, and the Sf9 description is carried as an inference, not a
  reading. The fix added one sentence the check had not quoted, "Baculoviruses encoding types I, II, and V adenylyl
  cyclase have been described previously (19,21,23)"; it is in the rendering as quoted, and it does limit the
  inference as the record says.
- Section 4 point 1 and the Preparation cell say "not read for type III" with the general description beside it.
- The two still-unread papers (Taussig, Quarmby and Gilman 1993; Iñiguez-Lluhi et al. 1992) are named for the
  owner in sections 2, 6, 8 and question 3 of section 9, with DOIs and the Crossref entry dates, which match the
  saved records.
- The record says in sections 2, 6 and 8 that each new quotation is from one OCR rendering and is owed a check
  against the publisher's PDF, and that the licence cells and the `docs/references.bib` entry for Taussig and Gilman
  1995 are Opus work. The DOI route tried in this recheck did not reach the PDF either, so that stays owed.

## 3. Non-blocking points

1. **"The other forms" can be said more exactly, as an inference.** The 1994 introduction says "cDNAs encoding six
   distinct isoforms of adenylyl cyclase have been cloned and expressed (6-13)", and the eighth reference line is
   Bakalyar and Reed 1990, Science 250, 1403-1406, the type III clone. With types I, II and IV named in the βγ
   sentence, "the other forms ... relatively insensitive to βγ" covers types III, V and VI by elimination. The record
   says "with no type named", which is true; it could add this, marked as an inference from one OCR rendering. It
   strengthens "carried in general form" and changes no conclusion. The same count bears on "each isoform" in the
   Sf9 sentence, against which the discussion's "other information is incomplete" for type III still stands, so
   the record's caution there is right.
2. **"nineteenth by position" is approximate.** The rendering's reference list is garbled between 10 and 20. The
   record could rest reference 19 on the text's own use of "(19)" (section 1 above) and not on position. The fix
   round's excerpt file labels five lines "seventeenth to twenty-first by position" and leaves out a stray fragment
   (Tabakoff 1993) that sits between two of them; a scratch file, not the record.
3. **Finding 1 points to section 2 for "Taussig et al. 1994 tests types I, II, V and VI", and section 2 does not quote
   the sentence that says so.** It is in the rendering: "we have now examined the effects of myristoylated Giα1,
   Giα2, Giα3, and Goα on adenylyl cyclases types I, II, V, and VI" (Greek and subscripts restored from the OCR). Note
   that this is the panel for the Giα tests; βγ in that paper is tested on types I and II.
4. **The second 1994 quotation stops at a comma with no mark.** The sentence goes on: "and we have purified types
   I and II adenylyl cyclase from these membranes to demonstrate their direct interactions with βγ (22)". For the
   mechanical round.
5. **The licence cells of the two read papers are not yet written.** Until Opus writes them, the use of the
   Consensus route rests on the Crossref entries as read by Fable passes (the check, the fix, and this recheck in the
   saved records). The record says this; it is repeated here because the route's permission depends on it.
6. **Point 3 of section 4 ends "Nothing found in this pass counts against the 1991 statement."** It means the
   laboratory's later texts; a reader could take it to cover Diel et al. 2006, which point 2 treats. A few words
   would settle it.
7. **The new quotations and citations have had no mechanical round** (Opus): nine quoted sentences from the two
   renderings and fragments of them in sections 1 and 4, the PMIDs, DOIs, volumes and pages added in the fix, and
   the Crossref addresses and dates. This recheck found each quoted sentence in its rendering and each Crossref date
   in the saved records, but it is not that round.
8. **The tail of the 1994 rendering is still not saved whole.** The fix saved typed excerpts; this recheck read
   the tool's reply for characters 39,225 to 48,461 again and did not save it. A session that wants the reference
   list on disk can ask the tool again within the day at no charge.
9. **Not addressed by the fix, as it says:** N1 and N3 to N6 of the check of substance (N1: "the non-physiological
   activator" in section 5 overstates) and the nine non-blocking findings of the mechanical check.

## 4. Refusals, failures, and what was not verified

- `www.jbc.org` was not asked again in this recheck (refused by robots twice today, by the check and by the fix).
  The DOI of the 1995 paper was followed with the reader and ended at Elsevier's link page, which holds no article
  text. No check that the visitor is human was met. No text addressed to an AI assistant was met.
- Not re-read: Diel et al. 2006, Gao and Gilman 1991, and the pages of Sunahara et al. 1996 other than pp. 468 and
  474; the check of substance covered them and the fix did not change what the record says of them.
- Not verified: any licence (Opus work); any quotation against a version of record (the two Journal of Biological
  Chemistry papers are known to this recheck only through the Consensus tool's OCR renderings).
- Model: Fable 5.2 throughout; no fallback.
