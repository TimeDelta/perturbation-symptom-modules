# The nine draft keys held twice with different text: settled entries (8 December 2026)

Model: Fable 5.2 (`claude-fable-5-2`), no fallback. Settled entries: `bib_settled_nine.bib` beside this file. Pages
saved by this pass: `bib_settled_nine_pages/`. Nothing in the repository was edited.

**Result in one line.** Every one of the nine keys is one work held twice (same PMID and DOI in both drafts). No key is
split, no new key is needed, and no record sentence needs re-keying.

According to PubMed (connector, `get_article_metadata`, 8 December 2026), confirmed against Europe PMC's REST search
(`experiments/read_public_page.py`, saved `57ef7b6bb073843e.txt`):

## The five whose bibliographic fields differed

| key | PMID, DOI | what differed | what the indexes print | decision |
|---|---|---|---|---|
| simcikova2019identification | 31388064, [10.1038/s41598-019-47883-1](https://doi.org/10.1038/s41598-019-47883-1), PMC6684659 | author: LaTeX escapes vs raw UTF-8 for the same name; note | PubMed and Europe PMC: Šimčíková D, Heneberg P; Sci Rep 9(1):11422 | one work. Author kept in LaTeX escapes (the form of commit 8ad304c and of the other accented names in references.bib). Note merged, with one correction (below). |
| bernardo1995purification | 7744740, [10.1074/jbc.270.19.11098](https://doi.org/10.1074/jbc.270.19.11098) | author initials with and without periods; journal capitalisation; note | PubMed: initials only (K, R, T, R J, K, E H, K), "The Journal of biological chemistry", pages 11098-102; Europe PMC the same, 11098-11102 | one work. Initials without periods, as PubMed prints them; journal "The Journal of Biological Chemistry", the form five existing entries of references.bib use. |
| he2003purification | 12815059, [10.1074/jbc.M301936200](https://doi.org/10.1074/jbc.M301936200) | DOI case (M vs m); title brace `{C}`; last author's initial with or without period; journal capitalisation; note | PubMed prints the DOI with capital M, Europe PMC in lower case; same title, eight authors | one work. DOI as PubMed prints it (every JBC DOI already in references.bib has the capital M; a DOI is not case-sensitive, so both drafts pointed at the same record). Title keeps the `{C}` brace. |
| monti2004molecular | 14962670, [10.1016/j.ygeno.2003.08.019](https://doi.org/10.1016/j.ygeno.2003.08.019) | author initials with and without periods; title brace `{NEU4}`; note | PubMed: thirteen authors by initials; Genomics 83(3):445-53 | one work. Initials without periods; `{NEU4}` braced. |
| tringali2004properties | 14613940, [10.1074/jbc.M308381200](https://doi.org/10.1074/jbc.M308381200) | DOI case; title braces (`{HsNEU2}`, `{T}`, `{GM1}`); journal capitalisation; note | as for He 2003: PubMed capital M, Europe PMC lower case; ten authors, identical in both drafts | one work. DOI capital M; braced title; journal as above. |

No author, year, volume, issue or page number disagreed between any pair of drafts or with either index; the
differences were of style only. The `author` difference the brief lists for he2003purification is one period after
the last author's middle initial.

## Notes (all nine)

Each settled note says which record holds what and keeps both drafts' statements. Points worth the session's eye:

- **simcikova2019identification: one statement corrected.** The curation draft's note says of the full text "no copy
  saved". The curation record itself (lines 536-538) says it was read again after the check and saved as
  `ph_optimum_curation_9135_2026-12-08_pages/connector_fulltext_PMC6684659.txt`; the file exists and holds the quoted
  phrase "setting the pH optimum of human GCK to pH 8.5-8.7". The settled note says so. Holdings: compartment-tracking
  record, abstract only; curation record, full text.
- **qiu2026response: the two notes looked inconsistent and are not.** One draft says "Published 1 September 2026",
  the other "Received 4 September 2026, accepted 12 September 2026". Read on 8 December 2026: PubMed (PMID 42806278,
  [10.1093/bib/bbag537](https://doi.org/10.1093/bib/bbag537)) dates it 2026 Sep 01; Europe PMC's core record gives
  print publication 2026-09-01 (saved `0c74e4f68b6d221c.txt`); the article XML of PMC13619335 (saved
  `d42c8218d013cb24.txt`) reads "Received 2026 Sep 4; Accepted 2026 Sep 12; Collection date 2026 Sep" with a
  publication date of 29 September 2026. So 1 September is the date of the September collection, and the note now
  says that. Holdings: compartment-tracking record, abstract only; predictors record, full text. Both drafts'
  peer-review flag (not determined, never cited alone) is kept, with the predictors draft's addition that
  zhou2026caution is not its second source.
- **bernardo1995purification and monti2004molecular.** The two records hold different things and the note keeps both:
  the isozymes record holds the abstract; the curation record did not read the paper and used UniProt's reading.
- **he2003purification, tringali2004properties.** Abstract only in both records. For Tringali the curation draft's
  paraphrase and the isozymes draft's quotation of the 4% to 64% figures are both kept.
- **golyshina2006ph, luzia2022ph.** Abstract only in both records; Luzia with the Consensus excerpts the
  identifiability record adds. The "DUPLICATE KEY" sentence of the Luzia draft is dropped as done.
- **bourin2014lithium.** The two notes say the same thing with different names for the records; the settled note uses
  "G1 record" (posted item results) and "G3 record" (precedent and sufficiency) throughout and keeps both question
  references (G3 section 11 question 13; G1 section 11 question 5). Not cited alone, as before.

## Choices of form the session may want to change

- Journal names: the three JBC entries are set to "The Journal of Biological Chemistry" (the form already in
  references.bib). The fields that did not differ between drafts were left as drafted, so `Scientific reports`,
  `Environmental microbiology`, `The FEBS journal`, `Briefings in bioinformatics` and `International journal of
  bipolar disorders` keep PubMed's capitalisation.
- In notes, underscores in file names and percent signs are escaped (`\_`, `\%`), as the Luzia draft did; the
  Tringali drafts had bare `%`.
- The curation drafts ended the note field with a trailing comma; the settled entries do not.

## Not done

- The saved Europe PMC copies the drafts name (`e632aeb2ce389f5d.txt`, `111ebccab7b22fb1.txt` and the others) were
  not reopened; the fields were read afresh instead.
- No record was edited; the curation draft's "no copy saved" stays in that draft file until the session replaces it.
