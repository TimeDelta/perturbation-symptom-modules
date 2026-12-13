# Recheck log: `adcy3_type_iii_gbg_reading_2026-12-12.md` after the fix of B1 and B2

Fable 5.2 (claude-fable-5-2), 12 December 2026. Writes only this log and `adcy3_type_iii_gbg_reading_2026-12-12.recheck.md`.
Appended to after every step.

- Step 0. Read the corrected record (45,390 bytes), the fix log, and the substance check's B1 and B2. Next: re-read
  the saved Consensus renderings (`fable_queue_1212/N59_check_pages/`), the Table 2 and Figure 3 images, the Crossref
  records, and grep the record for leftovers of the withdrawn wording.
- Step 1. Re-read the check's saved Consensus renderings (`N59_check_pages/consensus_full_text_taussig1994_and_taussig1995.txt`,
  SHA-256 7b9d29fb...53d96430; `taussig1995_consensus.txt`, 100f0d5e...8b486a78; both hashes as the record gives).
  All five 1994 sentences and all four 1995 sentences quoted in section 2 are in the renderings, with the OCR marks
  the record names. Type III occurs in two sentences of the 1994 rendering and four of the 1995 one, none about beta
  gamma, as the record says. The 1994 rendering also says "cDNAs encoding six distinct isoforms of adenylyl cyclase
  have been cloned and expressed (6-13)", which the record does not use.
- Step 2. Crossref records (check's and fix's saved copies): vor entries CC BY 4.0 with start 2020-11-10
  (10.1074/jbc.270.1.1), 2020-10-24 (1994 paper), 2020-10-14 (Taussig 1993), 2020-11-04 (Iniguez-Lluhi 1992); Tang and
  Gilman 1992 (Cell) tdm only. As the record states.
- Step 3. Sunahara Table 2 (image pdfp8-08) and Figure 3 (pdfp14-14) viewed again: type III only in the Gs alpha
  comment and the Ca2+-CaM row; negatives in the subtype column are "not ACII", "not ACII, V, VI", "not ACV, VI"
  twice; "not ACI" in two comment cells. Figure 3 first panel "ACI, ACIII, ACVIII" with two minus arrows from the
  alpha-i/o side. Record's Findings 1 and 5 as corrected match the page.
- Step 4. grep of the record for the withdrawn wording ("not maintained", "drops", "points the same way", "only new
  evidence", "Not tried at all", "none found in any"): present only inside dated history sentences (lines 125, 160,
  260-261). Next: ask the Consensus tool for the tail of the 1994 paper (reference numbers 9, 19, 21 rest on a typed
  excerpt) and try the DOI route once more with the reader.
- Step 5. Asked the Consensus full-text tool again for doi 10.1016/s0021-9258(17)37574-9 (about 16:17 UTC), both
  parts (characters 0 to 39,225 and 39,225 to 48,461). The first part is the same text as the check's saved file.
  The second part (acknowledgments, reference list) was read in the session and not saved as a file. Reference
  list: "21. Tang, W.-J., and Gilman, A. G . (1991) Science 254, 1500-1503" carries its number; Gao and Gilman 1991
  is the ninth line; the list is garbled between 10 and 20 (merged and split lines, a stray Tabakoff 1993 fragment
  between Tang and Gilman 1992 and Iyengar 1993), so "nineteenth by position" is approximate, but the text's own use
  fixes it: "The inhibitory effect of the G protein beta gamma subunit complex on type I adenylyl cyclase, described
  previously (19)" and "activation of type I by Ca2+/calmodulin (19)" fit Tang, Krupinski and Gilman 1991, and (22),
  (23) fit the two Taussig 1993 papers that follow 21. So (9, 19, 21) are as the record gives them.
  New observation: the introduction says "cDNAs encoding six distinct isoforms of adenylyl cyclase have been cloned
  and expressed (6-13)", and the eighth reference line is Bakalyar and Reed 1990, Science 250, 1403-1406 (the type III
  clone). So "the other forms ... relatively insensitive" covers, by elimination from six, types III, V and VI. An
  inference from one OCR rendering; not in the record; non-blocking.
- Step 6. DOI route for the 1995 paper, `experiments/read_public_page.py https://doi.org/10.1074/jbc.270.1.1`,
  16:17:32 UTC: 302 to `linkinghub.elsevier.com/retrieve/pii/S0021925817355217`, 200, a 2,584-byte redirect page
  whose target is `jbc.org/retrieve/pii/S0021925817355217`; no article text. Saved as
  `fable_queue_1212/N59_recheck_pages/e29d7faf3435544e.html` with its `.json`. The publisher's PDF stays unread by a
  session; the record's "owed a check against the publisher's PDF" stands.
- Step 7. Read sections 1, 2, 4, 6, 8, 9 of the corrected record against B1 and B2 point by point. Both met. No
  blocking finding remains. Report written: `adcy3_type_iii_gbg_reading_2026-12-12.recheck.md`.
