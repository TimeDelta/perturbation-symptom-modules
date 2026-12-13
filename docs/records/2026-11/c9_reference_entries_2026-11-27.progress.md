# progress log, reference entries pass, started 2026-11-27
1. Read git show 8ad304c (stat, sample entries) and kaye1989review in docs/references.bib. Grep of references.bib for both PMIDs and surnames: no hit. Next: PubMed records.
2. PubMed connector get_article_metadata 17846135, 11288102: fields as in report section 2. Next: Europe PMC.
3. Europe PMC REST core records via read_public_page.py: pages/1e61e09da39a326b.txt (17846135), pages/adfb76962bd5a793.txt (11288102). Agree with PubMed; DOI case and abbreviated last page only. Kariv: no PMCID, inEPMC N.
4. Saved PMC full text of van der Lee 2007 (paroxetine_carrier_pass/pages/21b4a80830e6e67d.html.txt, sha256 of html matches): both quotations found verbatim (Discussion; Results and abstract); 18 to 42% is an interquartile range; equilibrium dialysis method quoted from Materials and Methods.
5. Wrote reference_entries_proposed.bib and reference_entries.md. Pass complete.
