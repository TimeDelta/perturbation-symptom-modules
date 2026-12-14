# Second-agency plasma-protein-binding sentences, pass B (14 December 2026)

Draft report of a research pass on Fable (claude-fable-5-2; no fallback occurred). It collects, for eleven compounds
with no US label on openFDA, the plasma-protein-binding sentences of labels from English-language agencies other than
the FDA. It assigns no carrier: the sentences are for `binders_named` of
`experiments/scope_label_plasma_binder_coverage.py` to read, so that every compound's carrier is read by one method.

- Rows: `docs/records/2026-12/second_agency_carriers_2026-12-14_b.csv` (50 rows; one per sentence, or one per document read
  without a sentence, or one per source refused or not found).
- Log: `docs/records/2026-12/second_agency_carriers_2026-12-14_b.progress.md`.
- Saved pages: `data/raw/public_pages/second_agency_carriers_2026-12-14/pass_b/` (each with its `.json` record of
  address, time and SHA-256; each PDF with its `pdftotext -layout` text beside it as `<hash>.layout.txt`).

Nothing was committed and no repository file other than the three above was edited. Licences were not verified (that
step runs on Opus); see section 5.

## 1. Method

**Routes, per agency.**

- **Health Canada.** The Drug Product Database API (`health-products.canada.ca/api/drug/activeingredient/`) was asked
  for every compound, under each of its names (flupentixol and flupenthixol; pizotifen and pizotyline). Products with
  a monograph exist for zuclopenthixol, pizotifen and flupentixol; promazine has one cancelled product with no
  monograph; the other seven are not in the database. The monograph read was the innovator brand's current one, and
  an earlier version or a generic's where one was linked or surfaced (to try the archived template, as decision 9.34
  suggests). The archived versions said no more about binding than the current ones.
- **EMA.** Valdoxan's product information and CHMP assessment report (agomelatine, centrally authorised); the Article
  36 referral opinion for sertindole, whose Annex III is a full SmPC. No EMA document exists for the other nine.
- **HPRA (Ireland).** SmPC PDFs on `assets.hpra.ie`, each address from a web search or from an HPRA product page that
  a web search returned.
- **MHRA (United Kingdom).** SmPCs and public assessment reports on `mhraproducts4853.blob.core.windows.net`, where a
  web search supplied the address (searches restricted to that host found the promazine documents). The products site
  is rendered by script and gave the reader no document list. The programmatic service `medicines.api.mhra.gov.uk`
  answered HTTP 503 on its robots file five times across the pass (transient, not a refusal; still to be retried).
- **TGA (Australia).** The AusPAR for Valdoxan on `tga.gov.au`, which carries the approved Product Information as an
  attachment. `www.ebs.tga.gov.au` was not read (robots).
- **Medsafe (New Zealand)**, added in this pass. It is not in the brief's list of routes; it is an English-language
  national agency whose data sheets (`medsafe.govt.nz/profs/Datasheet/`) the reader may read, and it was used under
  "any of the reputable English-released agency sources are fine". It supplied a second agency for lormetazepam,
  zuclopenthixol, pizotifen and reboxetine. **For the owner or the session to confirm** that Medsafe counts.
- **One English SmPC on the Swedish agency's host** (`docetp.mpa.se`, Edronax). The agency is not English-language;
  the document is the English common text of the European procedure. It is marked in its row, and reboxetine has two
  other agencies (HPRA, Medsafe) without it.

**What was copied.** In each document every line holding "protein", "bound to", "binds to", "binding", "albumin" or
"glycoprotein" was found by pattern and read in context; the sentences in the pharmacokinetic sections were copied with
PDF line breaks collapsed and nothing else changed. Hits that are adverse-reaction terms ("albuminuria", "altered
cerebrospinal fluid proteins") or transporter names ("P-glycoprotein") are not rows.

**One typographic matter.** Three PDFs set the alpha of "α1-acid glycoprotein" in a Symbol font, which text
extraction drops or turns into a private-use character (sertindole, HPRA; reboxetine, Swedish host) and one prints a
Latin "a1" (reboxetine, HPRA). The CSV writes α in the first two cases and says so in the note; the third is copied
as printed. The repository reader's pattern matches "acid glycoprotein" in every case.

**Label text and assessment text are kept apart.** For agomelatine and promazine, sentences from an agency's
assessment report (EPAR, AusPAR body, MHRA public assessment report) are in the CSV with "ASSESSMENT-REPORT TEXT, NOT
LABEL TEXT" at the head of the note. Whether such a sentence may be read where the label itself names no protein is
not decided here (section 6).

**Check run.** Every sentence in the CSV was compared with the saved text of its document (all match, apart from the
alpha glyph above), and `binders_named` was run over the rows as a dry run only to see that nothing is unreadable: it
returned for every row the same proteins as the `protein_named` column. That is a mechanical check, not an
assignment of carriers.

## 2. Per compound

### zuclopenthixol (CID100012453)
- Health Canada, Clopixol / Clopixol Acuphase / Clopixol Depot (hydrochloride, acetate, decanoate), Lundbeck, 30 June
  2026: "Protein binding is approximately 98%." The 2014 version says the same.
- Medsafe, Clopixol data sheet, 9 June 2026: "The apparent volume of distribution is 20 L/kg and protein binding is
  approximately 98% at concentrations above the therapeutic range."
- HPRA, Clopixol 10 mg tablets and 200 mg/ml injection, January 2026: "The plasma protein binding is about 98-99 %."
- No document names a protein. The figure differs slightly (98% against 98-99%); recorded, not settled. All three are
  Lundbeck's texts.

### lormetazepam (CID100013314)
- HPRA, Noctamid 1 mg, Bayer, August 2019: "Lormetazepam is extensively bound to plasma albumin."
- Medsafe, Noctamid data sheet, Bayer, 10 February 2019: the same sentence.
- **Albumin is named**, by two agencies carrying one company's wording. Both also hold "Independent of the
  concentration, 8.6% of total plasma levels are present as free portions."
- Not in Health Canada's database.

### pizotifen (CID100027400)
- Health Canada, Sandomigran DS (pizotifen malate), Knight, 28 November 2025 (and the 2012 Paladin version): "Plasma
  protein binding of pizotifen is over 90%."
- Medsafe, Sandomigran, 21 June 2019, and HPRA, Sanomigran 500 microgram, September 2015: "Approximately, 91 % of the
  drug is bound to plasma proteins."
- No document names a protein. The agencies agree in substance.

### sertindole (CID100060149)
- EMA, Article 36 referral opinion EMEA/CPMP/2852/02, Annex III SmPC, 13 September 2002: "Sertindole is about 99.5%
  bound to plasma proteins, primarily to albumin and α1-acid glycoprotein."
- HPRA, Serdolect 20 mg, Lundbeck, October 2015: the same sentence.
- **Both albumin and alpha-1-acid glycoprotein are named.** The two agencies carry one harmonised text, so this is two
  agencies and one wording.
- Not in Health Canada's database.

### reboxetine (CID100065856)
- HPRA, Edronax 4 mg, Pfizer, October 2025: "Reboxetine is 97% bound to human plasma proteins in young and 92% in
  elderly(with affinity markedly higher for a1 acid glycoprotein than albumin), with no significant dependence of the
  concentration of drug."
- Medsafe, Edronax data sheet, Pfizer, 23 January 2026: "Reboxetine is 97% bound to human plasma proteins (with
  affinity markedly higher for alpha 1 acid glycoprotein than albumin), with no significant dependence on the
  concentration of the drug."
- English SmPC on the Swedish agency's host, 25 April 2025: the HPRA wording with α.
- **Both are named, with the affinity stated as markedly higher for alpha-1-acid glycoprotein.** One company's text
  in all three.
- Not in Health Canada's database.

### agomelatine (CID100082148)
- EMA, Valdoxan SmPC: "Steady state volume of distribution is about 35 l and plasma protein binding is 95%
  irrespective of the concentration and is not modified with age and in patients with renal impairment but the free
  fraction is doubled in patients with hepatic impairment."
- TGA, Product Information attached to the AusPAR of 21 October 2010: the same statement.
- **The labels name no protein.** The assessment reports do: EMA's CHMP report (20 November 2008), "Agomelatine was
  mainly bound to two major plasma proteins, albumin and α1-acid glycoprotein, showing a non-saturable and saturable,
  respectively, binding of approximately 35 % each."; the AusPAR body, "The drug is ~ 95% bound to human plasma
  proteins, mainly to albumin and α1-acid glycoprotein and is not concentration dependent." The CHMP report also
  gives "90-94 %" where the label gives 95%; recorded, not settled.
- Not in Health Canada's database.

### sulpiride (RXCUI:10239)
- HPRA, Dolmatil 400 mg (Sanofi, January 2020), Sulpiride Grindeks 200 mg (September 2022) and a 2012 parallel-import
  Dolmatil 200 mg: "Approximately 40% sulpiride is bound to plasma proteins."
- MHRA, public assessment report for Sulpiride 200/400 mg tablets (Activase): read; it does not reproduce the SmPC
  and holds no binding sentence.
- No document names a protein. **One agency only.** Still missing: a UK SmPC (found only on eMC, which is not read);
  not in Health Canada's database, no Medsafe, TGA or EMA document surfaced. Levosulpiride and amisulpride were not
  read in its place.

### benperidol (RXCUI:1373)
- **No document read.** The compound appears to be authorised in the United Kingdom only among the agencies in scope
  (Anquil 0.25 mg tablets, per the search results). Routes tried: Health Canada (no product); the MHRA service
  (HTTP 503, transient); the MHRA products site (script-rendered); six web searches, two of them restricted to the
  agencies' document hosts (only eMC and mirrors of it, none read; no MHRA-hosted document). This is not a finding of
  absence. Address for the owner to open by hand: `https://products.mhra.gov.uk/substance/?substance=BENPERIDOL`.

### budipine (RXCUI:19832)
- **No English-language agency document found.** Health Canada has no product; it is not an EMA product; searches
  aimed at HPRA, MHRA, Medsafe and TGA returned nothing. The searches place it (Parkinsan) in Germany only, where the
  label is in German and outside this pass's scope.

### flupenthixol (RXCUI:4495; the documents say flupentixol)
- Health Canada, Fluanxol tablets (dihydrochloride) and Fluanxol Depot (decanoate), Lundbeck, 12 December 2017: "The
  plasma protein binding is about 99 %." (twice, once per form).
- HPRA, Depixol 20 mg/ml injection (decanoate), Lundbeck, November 2021: the same sentence.
- Read with no binding sentence: Health Canada, Sandoz flupentixol decanoate (2011); Medsafe, Fluanxol depot (2020).
- No document names a protein.

### promazine (RXCUI:8742)
- MHRA, Promazine 25 mg film-coated tablets, Teva UK, SmPC of 15 March 2022: **read in full, no binding sentence**
  (section 5.2 is two short lines on absorption and metabolism).
- MHRA, public assessment report for Promazine Hydrochloride oral syrup (Aristo, October 2025): three assessor
  sentences that mention "plasma protein binding", the "unbound fraction" and the "fraction bound" in accounts of
  hepatic studies; none gives an extent or names a protein, and none is label text.
- Still unread: the UK oral syrup SmPCs (Rosemont, Aristo), found only on eMC and its mirrors. A search snippet from
  a mirror showed the words "very extensively bound to plasma proteins" for the syrup; that is a snippet, not a
  reading, and is not in the CSV as a sentence. Health Canada lists one cancelled product without a monograph.
- So far no sentence read names a protein. One agency only.

## 3. Summary table

| compound | agencies with a label read | protein named in a label sentence | open |
|---|---|---|---|
| zuclopenthixol | Health Canada, Medsafe, HPRA | none | 98% against 98-99% |
| lormetazepam | HPRA, Medsafe | albumin | none |
| pizotifen | Health Canada, Medsafe, HPRA | none | none |
| sertindole | EMA (referral SmPC), HPRA | albumin and alpha-1-acid glycoprotein | one harmonised text |
| reboxetine | HPRA, Medsafe (and an English SmPC on the Swedish host) | albumin and alpha-1-acid glycoprotein | none |
| agomelatine | EMA, TGA (label in the AusPAR) | none in the labels; both in the two assessment reports | whether assessment text counts |
| sulpiride | HPRA | none | second agency (UK SmPC unread) |
| benperidol | none | none read | no document; MHRA routes to retry or open by hand |
| budipine | none | none read | German label only |
| flupenthixol | Health Canada, HPRA (Medsafe read, silent) | none | none |
| promazine | MHRA (tablet SmPC silent) | none | syrup SmPC unread |

## 4. Refusals and failed requests

- `medicines.org.uk` (eMC): not requested at all. Its human check of October 2026 stands, and the mirrors of its text
  that searches returned (rxreasoner.com, trial.medpath.com) were not read either.
- `products.tevauk.com/mediafile/id/52087.pdf` (promazine tablets SmPC on the holder's host): answered with an
  Incapsula script challenge in place of the PDF. Treated as a check that the visitor is human; respected. The same
  SmPC was then read on the MHRA's own document host.
- `medicines.api.mhra.gov.uk`: HTTP 503 on its robots file five times between about 09:25 and 10:10 UTC on 14 December
  2026. Transient under the standing ruling; the same address is to be requested again. (The November pass met the
  same answer three times, so the service may be down for good.)
- `mhraproducts4853.blob.core.windows.net/docs/45606faeabb3be2c5029a04f3be33475b2c208cc`: HTTP 404 (an address a
  search returned for benperidol).
- `www.ebs.tga.gov.au`: not requested (robots, as the November record states).
- No permission request was made or left unanswered: every address came from a web search or was read with
  `experiments/read_public_page.py`. No page carried text addressed to an AI assistant.

Documents opened and set aside because they are about another compound (no substitution): two promethazine public
assessment reports and one chlorpromazine SmPC, all returned by promazine searches on the MHRA host.

## 5. Licences

Not verified in this pass. No licence or reuse statement was read on any page. The November record
(`docs/records/2026-11/item931_second_agency_2026-11-24.md`, section 2) says HPRA, MHRA and TGA terms are unverified;
Medsafe's and the Swedish agency's are new to the project and equally unverified. An Opus pass would need to verify
them before quotations from these documents are relied on.

## 6. For the owner or the session

1. **Does Medsafe (New Zealand) count** among "the reputable English-released agency sources"? Four compounds' second
   agency rests on it.
2. **Does the English SmPC on the Swedish agency's host count?** Nothing rests on it alone.
3. **Agomelatine: may an assessment report's sentence be read where the label names no protein?** Both agencies'
   labels give only "plasma protein binding is 95%"; both agencies' assessment reports name albumin and alpha-1-acid
   glycoprotein. Under the uniform-method rule the label reading is "no protein named"; the assessment sentences are
   recorded beside it.
4. **Benperidol and the promazine syrup** need the MHRA products site opened by hand, or the MHRA service to answer,
   or a ruling on another route. The addresses are in sections 2 and 4.
5. **Budipine** has no English-language label; a German Fachinformation would need the owner's ruling on scope.
6. **Sulpiride** has one agency; its UK SmPC is on eMC only as far as the searches showed.
7. Several "two-agency" confirmations are one company's wording carried by two agencies (lormetazepam, sertindole,
   reboxetine, flupentixol). They are two agencies' approved labels but not two independent measurements.

*Addition, 14 December 2026, on filing:* question 5 (budipine) had already been ruled. Decision 9.31 holds a source in
another language out of scope (the owner, 14 October 2026), and the owner said so again on 14 December 2026: "I've
already ruled before that other languages are out of scope due to additional sources of error that it brings".
