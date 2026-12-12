# Progress log: check of substance of `adcy3_type_iii_gbg_reading_2026-12-12.md` (pass N59), 12 December 2026

Model check: the system prompt names Fable 5.2 (claude-fable-5-2). Check proceeds.

- Step 0. Read the record's sections 0 to 3 and both progress logs (the pass's and the Opus mechanical round's, which
  stops at its step 2). Pass folder found in the session scratchpad, `fable_queue_1212/N59_pages/`. Next: read
  sections 4 to 9; then re-read the Sunahara page images (pp. 468 to 475) against findings 1 to 5.
- Step 1. Read sections 4 to 9. Re-read from the pass's page images (scratchpad `fable_queue_1212/N59_pages/`):
  p. 468 (`sunahara1996_pdfp8-08.png`), p. 469 (`...pdfp9-09.png`), p. 471 (`...pdfp11-11.png`), p. 474
  (`...pdfp14-14.png`, plus my own enlarged crop of the first panel), p. 475 (`...pdfp15-15.png`). Showed: Table 2 is
  transcribed correctly; G beta gamma rows are "ACI; not ACV, VI" and "ACII, IV; not ACV, VI / Dependent on Gs alpha";
  type III is under Gs alpha and Ca2+-CaM only. Quotations on pp. 469, 471, 475 are as the record gives them. Figure 3,
  panel 1: two minus arrows from the alpha-i/o-coupled receptor's G protein, the upper starting beside the beta gamma
  shape, the lower from the alpha i/o circle; reading one as beta gamma is fair but is a reading of a drawing.
  Observation for the report: Table 2 also has no type III entry under Gi alpha, Gz alpha or Go alpha, and its
  negatives are confined to types II, V, VI (the Sf9 panel of Taussig et al.); so type III's absence under beta gamma
  is the table's general silence on type III outside calmodulin, not a selective dropping of a negative. Bears on the
  record's section 1 Reading, section 4 point 3 and the table row "Carried by the 1991 laboratory's own 1996 review".
  The abstract file `tang_gilman_1991_pubmed_abstract.txt` matches the record's quotation.
  Next: sources the record did not try or did not re-read: Diel et al. 2006 (J Biol Chem; the record rests on it
  without re-reading); Taussig and Gilman 1995 (J Biol Chem 270:1-4, called "closed" by the record, not tried);
  retry Europe PMC fullTextXML for PMC1993906 and PMC3003456.
- Step 2 (15:55 UTC). Taussig and Gilman 1995 (J Biol Chem 270:1-4, PMID 7814360, doi 10.1074/jbc.270.1.1), which the
  record's section 2 lists as "Not tried at all, as closed journals of 1992 to 1995". Read with
  `experiments/read_public_page.py` into scratchpad `fable_queue_1212/N59_check_pages/`: OpenAlex
  (`8c85bf84f80fb840.txt`): `is_oa` true, `oa_status` hybrid, publisher location licence `cc-by`. Crossref record
  `https://api.crossref.org/works/10.1074/jbc.270.1.1` (`04244c314d903c1c.txt`): licence entries (a) tdm, Elsevier
  user licence, start 1995-01-01; (b) content-version `vor`, `http://creativecommons.org/licenses/by/4.0/`, start
  2020-11-10 (passed). Europe PMC (`fc8b323ed3a07ab3.txt`): licence "cc by", not in EPMC full text. So the work is
  not closed: the record's statement is wrong for this one (licence verification itself is Opus work; I record what I
  read). Publisher `www.jbc.org` (pdf and fulltext addresses): robots file disallows (refusal, respected).
  Next: Consensus full-text tool by DOI (permitted: publisher refused, licence open by the Crossref vor entry); same
  check for Diel et al. 2006.
- Step 3 (about 15:58 UTC). Consensus full-text tool, DOIs 10.1074/jbc.270.1.1 and 10.1074/jbc.M511045200, both
  served; saved whole as `N59_check_pages/consensus_full_text_taussig1995_diel2006.txt` (SHA-256 f3b783cd...8dab5b),
  split into `taussig1995_consensus.txt` and `diel2006_consensus_part1.txt` (Diel: chars 0 to 39,931 of 41,766; the
  rest is references, not fetched). Crossref for Diel (`18437f41c4a54d5d.txt`): vor entry CC BY 4.0, start
  2020-10-02. Consensus texts are OCR renderings, not the version of record; no second rendering at hand for
  Taussig and Gilman 1995 (Europe PMC holds no full text), so its quotations are from one rendering.
  **Taussig and Gilman 1995 (same laboratory, one year before Sunahara 1996) showed:** "Inhibition of adenylyl
  cyclases by βγ is confined for now to the type I enzyme" (section "Regulation by G Protein Subunits"; the OCR
  writes βγ as "(31'"); and "Three distinct patterns of regulation of mammalian adenylyl cyclases are evident for the
  type I, II, V, and VI isoforms (Fig. 2). Types III, IV, and VIII have been omitted from Fig. 2 because they have
  been studied less extensively." No sentence gives a βγ result for type III, and nothing on the 1991 test's
  conditions. Bears on the record: (a) "Not tried ... closed" is wrong for this work; (b) it is direct evidence that
  the laboratory's silence on type III in 1995-96 is "less extensively studied", not a retreat from "unaffected"
  toward inhibition; in 1995 the laboratory said βγ inhibition was confined to type I, so Figure 3's group arrow of
  1996 is not a sign that it had seen inhibition of type III.
  **Diel et al. 2006 re-read (Consensus rendering):** the record's account holds. Fig. 5B legend: "incubated with
  increasing concentrations of Gβγ in the presence of 100 μM forskolin, 2 μM calmodulin, and 30 μM Ca2+"; text:
  "Gβγ was inhibitory when prestimulation was performed by calmodulin (Fig. 5B) as well as by forskolin (not
  shown)"; Fig. 5A shows ACIII is stimulated by 100 nM Gsα (0.03 nmol/min/mg, against 0.3 with forskolin plus
  calmodulin) but no βγ curve on Gsα-stimulated ACIII is reported. "Data are representative of three similar assays".
  Next: retry Europe PMC fullTextXML for PMC1993906 and PMC3003456; Crossref licence entries for both; check the
  record's "cshperspectives 403" against its own log (step 8 says the redirect to http was not followed).
- Step 4 (15:57 to 15:59 UTC). Retries of the record's two unread candidates: Europe PMC fullTextXML for PMC1993906
  (Birnbaumer 2007): HTTP 500 twice more; for PMC3003456 (Halls and Cooper 2011): HTTP 500; BioC for PMC3003456: the
  "No result" page (same bytes, `478f38e0765ee9c4`). Crossref licence entries: Birnbaumer 2007
  (`c871d0703b60dc7c.txt`) vor = Elsevier open-access user licence (not a licence that lets any host serve it);
  Halls and Cooper 2011 (`b9794b0c60a2c21c.txt`) no licence entry. So the record was right not to use the Consensus
  tool for them. `https://cshperspectives.cshlp.org/content/3/1/a004143.full` answered 403 (16:02), so the record's
  "403" for that host holds. Both remain unread.
- Step 5 (16:00 to 16:02 UTC). Other papers of the 1991 laboratory. Crossref searches (`863e33cdeb41324b.txt`,
  `433ba311c3ec2f6c.txt`, `36dcaeeac8f7f65c.txt`; one 429, not needed again): Taussig, Quarmby and Gilman 1993
  (doi 10.1016/s0021-9258(18)54106-5), Taussig et al. 1994 (doi 10.1016/s0021-9258(17)37574-9) and Iniguez-Lluhi et
  al. 1992 (doi 10.1016/s0021-9258(18)50106-x) each carry a vor entry CC BY 4.0; Tang and Gilman 1992 (Cell,
  doi 10.1016/0092-8674(92)90236-6) has a tdm entry only (not open; not read). doi.org for the three J Biol Chem DOIs
  lands on `linkinghub.elsevier.com` (a forwarding page, no article text); `www.jbc.org/article/...` is disallowed by
  its robots file (step 2). Consensus full-text tool: 1993 and 1992 papers "open access, but Consensus holds no text
  for it" (unread); **Taussig et al. 1994 served in full** (48,461 characters, two calls; first part saved in
  `consensus_full_text_taussig1994_and_taussig1995.txt`, SHA-256 7b9d29fb...; the second part, references, read in the
  session only). It showed, in the introduction: "The G protein βγ subunit complex inhibits type I adenylyl cyclase,
  but it greatly potentiates Gsα-mediated activation of the type II and IV enzymes; the other forms of adenylyl
  cyclase are relatively insensitive to βγ (9, 19, 21)" and "we have expressed each isoform of adenylyl cyclase in Sf9
  cells using the recombinant baculovirus system. We have used membranes derived from these cells to assess the
  regulatory properties of individual adenylyl cyclases with respect to interactions with forskolin, calmodulin, Gsα,
  and G protein βγ subunits (9, 19, 21)"; its reference list gives 9 = Gao and Gilman 1991, 19 = Tang, Krupinski and
  Gilman 1991 (J Biol Chem 266), 21 = Tang and Gilman 1991 (Science 254:1500-1503). Discussion: "(Type III is similar
  to type I in that it is activated by Ca2+/calmodulin, but other information is incomplete.)" The OCR writes βγ as
  "Py"/"P y" and Gsα as "G,,"/"GB,"; the Greek letters above are my reading of it, to be checked against the PDF.
  So: a later text of the laboratory does describe the 1991-era tests in general form (Sf9 membranes; forskolin,
  calmodulin, Gsα, βγ), does carry the negative in general form in 1994 ("relatively insensitive"), and does not name
  type III in either sentence.
- Step 6 (16:03 UTC). Second subunit-level source: the record searched the citers of Tang and Gilman 1991, not of Diel
  et al. 2006. Europe PMC `CITES:16275644_MED`: 40 records (`7bccd7782bc73663.txt`); 21 with an AC3 term
  (`fed13dd9cfbe9306.txt`). By title none is a test of AC3 with βγ. Index query on six primary papers
  (`f8f6f92efe7ea087.txt`): three mention AC3 in full text. PubMed connector full text: Yen et al. 2024 (PMC11329361,
  doi 10.1038/s41594-024-01263-0) served, saved `pubmed_connector_full_text_PMC11329361_PMC6399577.json`: AC3 appears
  only as the knocked-out background of a cell line ("HEK-ACΔ3/6"); Baldwin et al. 2019 (PMC6399577) not served
  (empty text). Chen et al. 2023 (PMC9910442) not opened. No second source found; the record's conclusion 4 stands,
  with this route now run at title level and two papers unopened.
  Next: write the check report.
- Step 7. Check report written: `adcy3_type_iii_gbg_reading_2026-12-12.check.md`. Blocking: B1 (the conclusion that
  the 1991 negative "was not maintained by its own laboratory" is contradicted by Taussig et al. 1994 and Taussig and
  Gilman 1995), B2 (the J Biol Chem papers were called closed and not tried; two were read and bear on the question).
  Non-blocking: N1 to N6. Status: done. Nothing committed; nothing edited but the check report and this log.
