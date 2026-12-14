# Progress log: second-agency plasma-protein-binding sentences, pass B (14 December 2026)

Pass on Fable (claude-fable-5-2). Saved pages: `data/raw/public_pages/second_agency_carriers_2026-12-14/pass_b/`.
Compounds: zuclopenthixol, lormetazepam, pizotifen, sertindole, reboxetine, agomelatine, sulpiride, benperidol, budipine,
flupenthixol, promazine.

- Step 0. Read CLAUDE.md sections, `docs/records/2026-11/item931_second_agency_2026-11-24.md` section 2, and
  `binders_named` in `experiments/scope_label_plasma_binder_coverage.py`. No predecessor log or saved pages existed.
  Next: Health Canada Drug Product Database API for each compound.
- Step 1 (Health Canada DPD API, `health-products.canada.ca/api/drug/activeingredient/?lang=en&type=json&ingredientname=<name>`).
  Products exist for zuclopenthixol (saved 9ab48e09d0cf0c42.txt), pizotifen (25f63acb2c6c55b0.txt), flupentixol
  (fa565de571723256.txt), and one cancelled promazine product (code 4238, in cad9db5a8d0cbe2b.txt). Empty answer `[]`
  (4f53cda18c2baa0c.txt) for lormetazepam, pizotyline, sertindole, reboxetine, agomelatine, sulpiride, benperidol,
  budipine, flupenthixol (that spelling).
- Step 2 (DPD product pages `dpd-bdpp/info?lang=eng&code=`). Monograph links: Clopixol (Lundbeck, codes 49241/49244/49245)
  -> pdf.hres.ca/dpd_pm/00085236.PDF dated 2026-06-30; Sandomigran DS (Knight, 4222) -> 00082624.PDF 2025-11-28;
  Sandomigran (Paladin, 48362, cancelled) -> 00018281.PDF 2012-10-30; Fluanxol (Lundbeck, 18739/18737) -> 00042575.PDF
  2017-12-12; Sandoz flupentixol decanoate (81741) -> 00013762.PDF 2011-07-20. The Hoechst Marion Roussel zuclopenthixol
  codes (18654/18657/18658), the Merrell Dow flupentixol codes (7310/5534) and promazine 4238 (Abbott, cancelled 2008)
  link no monograph.
- Step 3 (monographs read; text beside each PDF as `<hash>.layout.txt`).
  - Clopixol 00085236 (43642408b8f2936e.pdf): "Protein binding is approximately 98%." No protein named.
  - Sandomigran DS 00082624 (1f38f7c8850c1913.pdf) and Sandomigran 00018281 (d3fd58f228a8076b.pdf): "Plasma protein
    binding of pizotifen is over 90%." No protein named. Same lineage, one source.
  - Fluanxol 00042575 (d5501b7734bcf574.pdf): "The plasma protein binding is about 99 %." twice (tablet, depot). No protein.
  - Sandoz flupentixol decanoate 00013762 (c18df7f18453c4be.pdf): no binding sentence.
  Rows written to the CSV. Next: EMA (agomelatine Valdoxan product information; sertindole referral), then HPRA/MHRA by web search.
- Step 4 (EMA). Valdoxan product information (33ae8627c3852425.pdf): "plasma protein binding is 95% irrespective of the
  concentration ..." No protein named. Sertindole Article 36 referral page (b03900cb6605953e.html, from a web search) ->
  English opinion with Annex III SmPC, EMEA/CPMP/2852/02, 13 Sept 2002 (83433c4850677c20.pdf): "Sertindole is about
  99.5% bound to plasma proteins, primarily to albumin and α1-acid glycoprotein." BOTH named.
- Step 5 (web searches -> HPRA and one Swedish MPA English SmPC).
  - Serdolect 20 mg HPRA SmPC PA0805/001/005, Oct 2015 (0fd5fb8a79305983.pdf): same sentence as EMA Annex III (alpha is
    a Symbol-font glyph that pdftotext drops). BOTH named. One harmonised text across the two agencies.
  - Edronax 4 mg English SmPC on docetp.mpa.se (Swedish MPA), text revised 25 April 2025 (b0f525349e709566.pdf):
    "Reboxetine is 97% bound to human plasma proteins in young and 92% in elderly (with affinity markedly higher for
    α1 acid glycoprotein than albumin), with no significant dependence of the concentration of drug." BOTH named.
    Search also returned medicines.org.uk (eMC) addresses: NOT read (human-check refusal of October 2026 stands).
  - Sulpiride: HPRA Dolmatil 400 mg PA0540/147/002 Jan 2020 (542bec61011bd8e3.pdf), Sulpiride Grindeks 200 mg
    PA22992/009/003 Sept 2022 (ba95ed9179a5c1db.pdf), Dolmatil 200 mg PPA1328/167/001 2012 (3683a3dd9753a851.pdf):
    all "Approximately 40% sulpiride is bound to plasma proteins." No protein named.
  Rows written. Next: searches for lormetazepam, benperidol, promazine, zuclopenthixol, flupentixol, pizotifen SmPCs
  (HPRA/MHRA), reboxetine second agency (HPRA/MHRA/TGA), agomelatine TGA AusPAR, sulpiride MHRA, budipine.
- Step 6 (lormetazepam; addresses from a web search). HPRA Noctamid 1 mg SmPC PA1410/009/001, Aug 2019
  (7ef48952e989a2f3.pdf) and Medsafe NZ data sheet Noctamid, 10 Feb 2019 (5f47e9eb0518d5a7.pdf): both "Lormetazepam is
  extensively bound to plasma albumin." ALBUMIN named; plus free-fraction and interaction sentences. Rows written.
  Medsafe (medsafe.govt.nz) is readable by the reader and is an English-language agency: used as a further route.
- Step 7 (MHRA). `medicines.api.mhra.gov.uk` robots file answered HTTP 503 (transient; to retry). The products site
  page `products.mhra.gov.uk/substance/?substance=BENPERIDOL` (37e8fa9ebb62951a.html) is rendered by script and holds
  no document list. Searches for benperidol and promazine returned only medicines.org.uk (eMC: not read) and mirrors
  of eMC text (rxreasoner.com, medpath.com: not read, a mirror of a refused site is not a route).
  Next: web searches aimed at the MHRA blob host and Medsafe for benperidol, promazine, zuclopenthixol, flupentixol,
  pizotifen, reboxetine, sulpiride.
- Step 8 (Medsafe NZ data sheets; Clopixol and Fluanxol addresses from a web search, Sandomigran and Edronax by the
  site's naming pattern through the reader).
  - Clopixol (d99b7330cb0abc81.pdf, revised 9 June 2026): "The apparent volume of distribution is 20 L/kg and protein
    binding is approximately 98% at concentrations above the therapeutic range." No protein named.
  - Fluanxol depot (d40d5f7eb8190d24.pdf, 14 Oct 2020): read, NO binding sentence anywhere.
  - Sandomigran (cadc905af7277819.pdf, 21/06/2019): "Approximately, 91 % of the drug is bound to plasma proteins." None named.
  - Edronax (105665ce18b9b91e.pdf, 23 Jan 2026): "Reboxetine is 97% bound to human plasma proteins (with affinity
    markedly higher for alpha 1 acid glycoprotein than albumin), with no significant dependence on the concentration
    of the drug." BOTH named.
  Rows written. Next: HPRA/MHRA SmPCs for zuclopenthixol, flupentixol, pizotifen, reboxetine; MHRA for benperidol,
  promazine, sulpiride; TGA AusPAR for agomelatine; budipine.
- Step 9 (agomelatine second agency; addresses from a web search).
  - TGA AusPAR Valdoxan, 21 Oct 2010 (c5618ac7140dac71.pdf, 87 pages). Attached Product Information (label, p. 74):
    "Plasma protein binding is 95% irrespective of concentration ..." no protein named. AusPAR body (assessment, p. 64):
    "The drug is ~ 95% bound to human plasma proteins, mainly to albumin and α1-acid glycoprotein and is not
    concentration dependent." BOTH named, but assessment text, not label.
  - EMA CHMP assessment report EMEA/655251/2008 (8f09ec9f37a40fbc.pdf, p. 13): "Agomelatine was mainly bound to two
    major plasma proteins, albumin and α1-acid glycoprotein, showing a non-saturable and saturable, respectively,
    binding of approximately 35 % each." BOTH named; assessment text. Also "90-94 % bound" (label says 95%).
  Rows written, each marked ASSESSMENT-REPORT TEXT where it is not label text.
- Step 10. HPRA Depixol 20 mg/ml SmPC PA0776/003/001, 24 Nov 2021 (141dc9356df2fd1d.pdf; from a web search): "The plasma
  protein binding is about 99 %." No protein named (row to write). MHRA service: second 503 on its robots file.
  Next: HPRA Clopixol, HPRA/MHRA pizotifen, HPRA Edronax, MHRA public assessment reports for benperidol, promazine,
  sulpiride, lormetazepam.
- Step 11 (addresses from web searches).
  - HPRA Clopixol 10 mg tablets PA0776/002/003 (c2d344cc18602120.pdf) and Clopixol 200 mg/ml injection PA0776/002/001
    (4ef88227010752d1.pdf), both January 2026: "The plasma protein binding is about 98-99 %." No protein named.
  - Health Canada Clopixol monograph of 8 April 2014, 00024771 (1e1da99f62ff19ac.pdf): "Protein binding is
    approximately 98%." Same lineage as the 2026 one.
  - HPRA Depixol row written.
  - Two MHRA blob documents returned by a promazine search (7629d7de7f34375a.pdf, a0153d9e4271c666.pdf) are
    PROMETHAZINE public assessment reports: not promazine, not used.
  Still without any document: benperidol, promazine (UK-only; eMC closed, MHRA service 503), budipine. Sulpiride has
  one agency (HPRA). Next: more searches for MHRA-hosted documents for benperidol, promazine, sulpiride; HPRA Edronax;
  HPRA promazine/benperidol (older Irish licences); retry MHRA service.
- Step 12.
  - MHRA public assessment report, Sulpiride 200/400 mg tablets PL 28444/0266-0267 (6ff496c6ef28764d.pdf; address from
    a web search): read, no binding sentence; it does not reproduce the SmPC. Row written.
  - HPRA Edronax 4 mg SmPC PA0822/127/001, Oct 2025 (00d64bccc8ffe9a8.pdf; link taken from the HPRA product page
    cc3deb51a94d6421*.html): "Reboxetine is 97% bound to human plasma proteins in young and 92% in elderly(with
    affinity markedly higher for a1 acid glycoprotein than albumin), ..." BOTH named. Row written.
  - Promazine 25 mg tablets SmPC on the holder's host products.tevauk.com (from a web search): REFUSED, an Incapsula
    script challenge came back in place of the PDF (d02032286070b4dd.html). Respected.
  - MHRA service medicines.api.mhra.gov.uk: third HTTP 503 on its robots file (09:2x, 09:4x, 09:5x UTC). Transient.
  - Benperidol and promazine: rows written as NOT RETRIEVED YET with the routes tried.
  Next: budipine (agency search), a second agency for sulpiride (other English-language agencies), optional HPRA
  pizotifen; one more MHRA retry at the end; then the report.
- Step 13 (web searches restricted to the agencies' document hosts).
  - MHRA Promazine 25 mg film-coated tablets SmPC, Teva UK, PL 00289/0798, 15/03/2022 (0383729d8c93bdc7.pdf): read in
    full, NO binding sentence (5.2 is two short lines on absorption and metabolism).
  - MHRA public assessment report, Promazine Hydrochloride oral syrup, Aristo, PL 40546/0178-0179, Oct 2025
    (b30a075a0d1042c1.pdf): three assessor sentences mentioning "plasma protein binding", "unbound fraction",
    "fraction bound" (hepatic studies); no extent, no protein named; not label text. Rows written.
  - Set aside as other compounds: chlorpromazine SmPC (c151a585801c86db.pdf). One address answered 404
    (docs/45606fae...).
  - HPRA Sanomigran 500 microgram SmPC PA0013/039/001, Sept 2015 (823e4d23367503ee.pdf): "Approximately, 91% of the
    drug is bound to plasma proteins." Row written.
  - Benperidol: two more searches (agency hosts only) returned nothing for it. Sulpiride on the MHRA host: nothing.
  - Budipine: no English-language agency document; row written.
  - MHRA service: fourth HTTP 503 on robots.txt.
  The earlier "not retrieved" promazine row was replaced by the rows above. Next: write the report.
- Step 14. Fifth HTTP 503 from medicines.api.mhra.gov.uk/robots.txt. Checked every CSV sentence against the saved
  layout text (all verbatim; the only differences are the Symbol-font alpha written as α in two rows) and ran
  `binders_named` over the rows as a dry run (agrees with `protein_named` on every row). Report written:
  `docs/records/2026-12/second_agency_carriers_2026-12-14_b.md`. CSV has 50 rows. PASS COMPLETE. Left open: benperidol (no
  document), promazine syrup SmPC, sulpiride second agency, budipine (German only), MHRA service retry.
