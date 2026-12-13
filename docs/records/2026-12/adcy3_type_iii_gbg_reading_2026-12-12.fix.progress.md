# Fix log: `adcy3_type_iii_gbg_reading_2026-12-12.md`, blocking findings B1 and B2 of the substance check

Fable 5.2 (claude-fable-5-2), 12 December 2026. Edits the record only; no commits. Appended to after every step.

- Step 0. Read the record (29,629 bytes), the substance check (B1, B2) and the mechanical check (no blocking finding).
  Next: find and re-read the saved Consensus texts of Taussig et al. 1994 and Taussig and Gilman 1995
  (`fable_queue_1212/N59_check_pages/`), Sunahara Table 2 and Figure 3 images, and the Crossref records.
- Step 1. Re-read, from the check's saved Consensus renderings in the scratchpad `fable_queue_1212/N59_check_pages/`:
  `consensus_full_text_taussig1994_and_taussig1995.txt` (Taussig et al. 1994, characters 0 to 39,225) and
  `taussig1995_consensus.txt` (Taussig and Gilman 1995, whole text, 25,999 characters; no reference list in it).
  Every sentence the check quotes for B1 and B2 is in the rendering, with the OCR's marks for Greek letters and
  roman numerals ("P y"/"Py" and "(31'" for beta gamma, "G,," and "GB," for Gs alpha, "I11"/"I1" for III/II).
  Also read there: 1994 methods "Baculoviruses encoding types I, 11, and V adenylyl cyclase have been described
  previously (19,21,23)"; 1995 "Regulation of types V and VI adenylyl cyclase by {3yhas not been detected".
- Step 2. Asked the Consensus full-text tool again for both DOIs (same renderings) and for the continuation of the
  1994 paper (characters 39,225 to 48,461: acknowledgments and reference list, which the check read but did not
  save). Reference list: Gao and Gilman 1991 (PNAS 88, 10178-10182) is ninth by position; Tang, Krupinski and Gilman
  1991 (J Biol Chem 266) nineteenth by position; "21. Tang, W.-J., and Gilman, A. G . (1991) Science 254, 1500-1503"
  carries its number. So the check's reading of (9, 19, 21) holds. Next: save the reference lines as an excerpt.
- Step 3. Re-read Sunahara et al. 1996 Table 2 (image `N59_pages/sunahara1996_pdfp8-08.png`) and Figure 3
  (`...pdfp14-14.png`). Table 2: type III appears under Gs alpha (comment, synergism with Ca2+-CaM) and Ca2+-CaM
  only (and "All"); no entry under Gi alpha, Gz alpha, Go alpha or either G beta gamma row; the negatives in the
  subtype column are "not ACII", "not ACII, V, VI", "not ACV, VI" (twice); the comments add "not ACI" for synergism.
  B1's first point holds. Figure 3 top panel: two minus arrows from the alpha-i/o-coupled G protein into the box
  "ACI, ACIII, ACVIII", as the check describes.
- Step 4. Crossref licence entries re-read in the check's saved records (`04244c314d903c1c.txt`, `433ba311c3ec2f6c.txt`,
  `863e33cdeb41324b.txt`, `36dcaeeac8f7f65c.txt`): vor, http://creativecommons.org/licenses/by/4.0/, start
  2020-11-10 (10.1074/jbc.270.1.1), 2020-10-24 (10.1016/s0021-9258(17)37574-9), 2020-10-14
  (10.1016/s0021-9258(18)54106-5), 2020-11-04 (10.1016/s0021-9258(18)50106-x); Tang and Gilman 1992 (Cell,
  10.1016/0092-8674(92)90236-6) holds a tdm entry only. Recorded as read; the licence cells stay Opus work.
- Step 5. Saved the reference lines relied on as `fable_queue_1212/N59_fix_pages/taussig1994_consensus_tail_reference_excerpts.txt`
  (an excerpt typed from the tool's reply, not the whole reply). Asked `www.jbc.org` for the 1994 paper's PDF with
  `experiments/read_public_page.py` (16:11 UTC): robots file disallows it, refusal respected; so the quotations
  from the two Consensus renderings stay unchecked against the version of record. Crossref record for the 1994 DOI
  read by its own address and saved (`N59_fix_pages/5b3fd312fa73eda1.txt`): vor entry CC BY 4.0, start 2020-10-24;
  volume 269, pages 6093-6100.
- Step 6. `docs/references.bib` (this worktree) already holds `taussig1994bidirectional` (read in full from the
  owner's PDF on 26 October 2026; that PDF is not on this disk, searched), `taussig1993regulation` and
  `iniguezlluhi1992g` (both "ABSTRACT ONLY", 8 December 2026). It holds no entry for Taussig and Gilman 1995.
  Next: edit the record, one uniquely anchored replacement at a time.
- Step 7. Asked the Consensus tool for the two unread J Biol Chem papers (doi 10.1016/s0021-9258(18)54106-5 and
  10.1016/s0021-9258(18)50106-x): both "no full text: open access, but Consensus holds no text for it", as the check
  reported. Counted occurrences of type III in the two renderings (1994: two sentences; 1995: four); none is in a
  sentence about beta gamma.
- Step 8. Record edited (script `n59fix/apply1.py`, each replacement asserted to match exactly once). B1 fixed:
  header note of correction; Finding 1 (general silence of Table 2 on type III; negatives are for II, V, VI);
  Finding 5 (last clause replaced: the panel also draws alpha-i/o inhibition onto the group, and the 1995 sentences);
  section 1 Reading (replaced); section 4 table row "Carried by the 1991 laboratory's own 1996 review" replaced by
  "What the 1991 laboratory wrote afterwards"; section 4 point 3 replaced, with the withdrawn wording kept only as
  dated history. B2 fixed: section 2 result line replaced; the "Not tried at all" paragraph replaced; new
  subsection with the two J Biol Chem texts (route, licence entries as read, eight quoted sentences, what they do
  not say); the two still-unread papers named; section 2 Reading; section 4 Preparation cell and point 1.
- Step 9. Record edited (script `n59fix/apply2.py`): section 6 rows for the two read papers and the two unread ones,
  bibliography line (Taussig and Gilman 1995 has no entry); section 7 files; section 8 refusal by `www.jbc.org` and
  the unchecked OCR quotations; section 9 question 3. Then small corrections: the 1994 rendering begins partway
  through the introduction (so "in full" became "all it serves"), the list of OCR marks widened, two long lines
  rewrapped. Section 5 (options, suggestion) not touched.
- Step 10. Read the edited sections through. Corrected one slip of my own: the baculovirus sentence of Taussig et
  al. 1994 cites (19,21,23), not the (9, 19, 21) of the general sentence; section 2's table cell and section 4 point
  1 now say so. Bold markers pair within every paragraph and backticks on every line.
- Result. B1 and B2 both fixed in the record; neither was answered as not holding. Citations and quotations were
  added (below), none of the record's earlier quotations was altered.
  - New quotations, all from the Consensus OCR renderings with Greek letters and numerals restored, unchecked against
    a version of record: Taussig et al. 1994, five sentences (introduction x2, methods x2, discussion x1) and
    fragments of them in sections 1 and 4; Taussig and Gilman 1995, four sentences (one cell holds two consecutive
    sentences; one more is quoted inside a comment cell) and fragments in sections 1 and 4; the Consensus tool's
    answer "no full text: open access, but Consensus holds no text for it".
  - New citations: Taussig and Gilman 1995 (PMID 7814360, doi 10.1074/jbc.270.1.1) and Taussig et al. 1994 (PMID
    8119955, doi 10.1016/s0021-9258(17)37574-9) as read works; Taussig, Quarmby and Gilman 1993 (PMID 8416978) and
    Iniguez-Lluhi et al. 1992 (PMID 1429682) with DOIs as unread; DOI added for Tang and Gilman 1992; volume and
    pages added for Iyengar 1993 (FASEB J 7:768-775, from the 1994 paper's reference list); Crossref record
    addresses and licence-entry start dates.
  - Owed to others: the mechanical check of the new quotations and references (Opus); the licence cells of the two
    read papers and a `docs/references.bib` entry for Taussig and Gilman 1995 (Opus); the check of the new
    quotations against the publisher's PDFs (needs the owner's copies, `www.jbc.org` being closed by robots).
  - Not touched: section 5 (options and suggestion); the non-blocking findings N1 to N6 of the substance check and
    the nine non-blocking findings of the mechanical check, except that N2 is met in passing by section 4 point 1.

- 12 December 2026, the session (Opus 5.5, mechanical): the one blocking finding of the second mechanical check (record line 135, the pass's own second Consensus query quoted with words left out) fixed by quoting the query in full as saved in N59_pages/consensus_search_2_no_effect_type_III.txt (decoded from its link): "βγ subunits had no effect on type III adenylyl cyclase (Tang and Gilman 1991)".
