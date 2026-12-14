# Second-agency plasma-protein-binding sentences, pass A (14 December 2026)

Draft report of a research pass on Fable 5.2 (no model fallback occurred). Companion files:
`second_agency_carriers_2026-12-14_a.csv` (one row per sentence, 86 rows) and
`second_agency_carriers_2026-12-14_a.progress.md` (step log). Saved pages and PDFs, each with its address, time and
SHA-256, are in `data/raw/public_pages/second_agency_carriers_2026-12-14/pass_a/`; the text extracted from each PDF is
beside it as `<hash>.pdftotext.txt`.

The pass collects sentences. It assigns no carrier; `protein_named` records only what a sentence literally names.

## 1. Method

**Reader.** Every page was read with `experiments/read_public_page.py` (robots file first, human checks refused, page
saved with hash). Addresses came from web searches, from agency index pages read with the reader, or from the agencies'
own listings. Nothing of the owner's went into a request. No text addressed to an AI assistant was met.

**Routes per agency.**

- **Health Canada.** Drug Product Database API (`health-products.canada.ca/api/drug/activeingredient/` then
  `/drugproduct/`), product page `dpd-bdpp/info?lang=eng&code=<code>` for the monograph link, monograph on
  `pdf.hres.ca/dpd_pm/`. Rule fixed before reading (the rule of the pass of 24 November): the innovator brand's
  monograph, plus the earliest-dated single-ingredient generic monograph. The API holds products for seven of the
  eleven (betahistine, bromazepam, methotrimeprazine, moclobemide, nitrazepam, periciazine, zopiclone) and nothing for
  dothiepin/dosulepin, flunitrazepam, mianserin and nefopam.
- **HPRA (Ireland).** The product search is rendered by script over a POST service and gives the reader no list. HPRA's
  published XML lists (`assets.hpra.ie/products/xml/latestHumanlist.xml`, `withdrawnHumanlist.xml`) were read to learn
  which products exist; the SmPC addresses (which need HPRA's numeric product id) came from web searches restricted to
  `assets.hpra.ie`, or from the product page `www.hpra.ie/find-a-medicine/for-human-use/authorised-medicines/details/<id>`,
  which carries the current SmPC link. Withdrawn licences' SmPCs are still served and were read where a search gave
  the address.
- **MHRA (United Kingdom).** `products.mhra.gov.uk` is rendered by script. Its programmatic service
  `medicines.api.mhra.gov.uk` answered HTTP 503 on its robots file at every try (09:27, 09:33 three times, 09:35 UTC),
  as it did on 24 November: transient, not a refusal, and unresolved. One SmPC was reached through a search result on
  the MHRA blob host (Acupan). eMC was not opened.
- **TGA (Australia).** `www.ebs.tga.gov.au` was not read (robots). No AusPAR exists for these old substances. Web
  searches surfaced the TGA-approved "AUSTRALIAN PRODUCT INFORMATION" documents on `medsinfo.com.au`, the host through
  which sponsors distribute their PI; its robots file allowed the reader. **These were read there and are marked as
  such in the CSV's `agency` column. Whether that counts as the TGA source is a question for the owner (section 5).**
- **Medsafe (New Zealand).** Not in the brief's list, but an English-language medicines agency that hosts its own data
  sheets (`www.medsafe.govt.nz/profs/datasheet/`), inside the owner's "any of the reputable English-released agency
  sources are fine" (decision 9.31). Its index page lists data sheets for seven of the eleven. **Also put to the owner
  (section 5).**
- **EMA.** None of the eleven is centrally authorised and `configs/ema_assessment_reports.csv` holds no report for any
  of them; not searched further.

**What was copied.** Every sentence in the pharmacokinetic sections that mentions protein binding, "bound", albumin or
glycoprotein, with PDF line breaks collapsed and nothing else changed. A document with no such sentence has one row
with an empty `sentence`.

## 2. Result in one table

"Named" is what any sentence literally names. Agencies in brackets were read and hold no binding sentence.

| Compound | Agencies with a binding sentence | Protein named | Agencies read, silent |
|---|---|---|---|
| betahistine | HPRA (Serc, Accord), Health Canada (Serc, Apo), Medsafe (Serc) | none | TGA-on-medsinfo (Serc) |
| bromazepam | HPRA (Lexotan), Health Canada (Lectopam, Teva) | **albumin and alpha-1-acid glycoprotein** (HPRA only) | - |
| dothiepin (dosulepin) | Medsafe (Dosulepin Viatris), TGA-on-medsinfo (Dothep) | none ("serum protein") | HPRA (Prothiaden, Azure, Dothep) |
| flunitrazepam | HPRA (Rohypnol, withdrawn), TGA-on-medsinfo (Hypnodorm) | none | - |
| levomepromazine | **none** | - | HPRA (Nozinan inj.), Health Canada (3 monographs), Medsafe (4 data sheets) |
| mianserin | HPRA (Generics UK, withdrawn), TGA-on-medsinfo (Lumin) | none | - |
| moclobemide | HPRA, Health Canada (Manerix, Teva), Medsafe, TGA-on-medsinfo (Aurorix) | **albumin** (all four) | - |
| nefopam | HPRA (Azuzote; Rivopharm withdrawn), MHRA (Acupan) | none | Medsafe (Acupan) |
| nitrazepam | Health Canada (Mogadon, Nitrazadon, Sandoz), TGA-on-medsinfo (Alodorm, Mogadon), HPRA (Mogadon: free fraction only) | none | HPRA (Pinewood) |
| propericiazine (periciazine) | **none** | - | Health Canada (Neuleptil 2023 and 2025), Medsafe, TGA-on-medsinfo (Neulactil) |
| zopiclone | HPRA (Zimovane, Zimoclone, Zorclone), Health Canada (Imovane), Medsafe (Imovane, Zopiclone Actavis), TGA-on-medsinfo (Imovane) | none in a binding sentence | - |

Only two compounds have a sentence that names a carrier: **bromazepam** (both proteins, one agency) and
**moclobemide** (albumin, four agencies).

## 3. Per compound

### betahistine (CID100002366)
- HPRA Serc 16 mg (Viatris, 20 March 2026) and Accord generic (26 June 2025); Health Canada SERC (BGP, 2026-03-25) and
  APO-BETAHISTINE (2018); Medsafe SERC (9 July 2025): "The percentage of betahistine [dihydrochloride] that is bound by
  blood plasma proteins is less than 5%." The Canadian text says "betahistine dihydrochloride", the others "betahistine".
- TGA-on-medsinfo SERC (rev 05/10/2022): section 5.2 has no binding sentence.
- Agencies agree; no protein is named. All are one company lineage (Abbott/Viatris/BGP) or generics copying it.

### bromazepam (CID100002441)
- HPRA Lexotan 1.5 mg (Cheplapharm, 3 July 2025): "On average, 70% of bromazepam is bound by hydrophobic interaction to
  plasma proteins; binding partners are albumin and a1-acid glycoprotein." The PDF's text layer has a Latin "a1"
  (checked with pdftotext and pypdf), copied as it stands.
- Health Canada LECTOPAM (Roche, 2018): "Distribution: On average, 70% of LECTOPAM is bound to plasma proteins." The
  subject is the brand name. Teva-Bromazepam (2021): the same with "bromazepam".
- The agencies agree on 70%; only HPRA names the proteins. Not a disagreement: Canada is silent on which protein.
- Not found: an Australian PI (`Lexotan_PI` on medsinfo answered 404); no Medsafe data sheet; MHRA service down.

### dothiepin / dosulepin (CID100003155)
- Medsafe DOSULEPIN VIATRIS 75 mg (10 December 2021): "Unchanged drug is about 84% bound to serum protein."
- TGA-on-medsinfo DOTHEP (Alphapharm/Viatris, rev 15/02/2022): "Protein binding. Approximately 84% of unchanged drug is
  bound to serum protein."
- HPRA Prothiaden 75 mg (Teofarma, 2024), Dosulepin Azure 25 mg (2022), Dothep (2011, withdrawn): section 5.2 read, no
  binding sentence in any.
- The two sentences come from one company group (Viatris) in two countries, so they are two agencies but possibly one
  underlying text. The subject is "Unchanged drug", not the compound's name. No protein named.
- Refused: a Teva UK SmPC on `products.tevauk.com` answered an Incapsula script challenge. Not in Canada's database.

### flunitrazepam (CID100003380)
- HPRA Rohypnol 1 mg (Roche, printed 11/04/2011, text of July 2009; licence since withdrawn): "Flunitrazepam is
  approximately 78% bound to plasma proteins."
- TGA-on-medsinfo HYPNODORM (Alphapharm/Viatris, rev 02/04/2024): "About 77 to 80% of absorbed flunitrazepam is bound to
  plasma proteins over a concentration range of 1 to 20 ng/mL."
- Agree; no protein named. Not in Canada's database, no Medsafe data sheet.

### levomepromazine / methotrimeprazine (CID100003916)
- **No binding sentence in any document read.** HPRA Nozinan injection (2023): 5.2 is four sentences, none on binding.
  Health Canada NOZINAN (2007, tablets and injection), NOZINAN injection (2023) and METHOPRAZINE (2024): "Information is
  not available." under Pharmacokinetics, or no pharmacokinetics at all; the other Canadian products have no monograph
  attached. Medsafe Nozinan tablets (two), Nozinan injection and a generic injection: 5.2 has no binding sentence.
- Still to try: the UK SmPCs (Nozinan / levomepromazine tablets and injection) once the MHRA service answers.

### mianserin (CID100004184)
- TGA-on-medsinfo LUMIN (Alphapharm/Viatris, rev 26/03/2024): "Binding of mianserin to plasma proteins is approximately 95%."
- HPRA Mianserin 30 mg (Generics (UK), printed 19/04/2011, withdrawn licence): "Mianserin is widely distributed
  throughout the body and is extensively bound to plasma proteins."
- Consistent (one gives a figure, one does not); no protein named. Not in Canada's database, no Medsafe data sheet.

### moclobemide (CID100004235)
- HPRA Manerix (Viatris, 30 January 2026): "Binding of the drug to plasma proteins, mainly albumin is relatively low (50%)."
- Health Canada MANERIX (Bausch, 2021): "MANERIX is 50% bound to plasma proteins, mainly to albumin." (subject is the
  brand name); TEVA-MOCLOBEMIDE (2016): "Moclobemide is 50% bound to plasma proteins, mainly to albumin." Both also
  carry an animal sentence: "The protein binding of moclobemide in plasma from dogs ranged from 27% to 44%."
- Medsafe Aurorix (19 August 2025): "Binding of the medicine to plasma proteins, mainly albumin, is low (50%)."
- TGA-on-medsinfo AURORIX (rev 10/07/2023): "Binding of the drug to plasma proteins, mainly albumin, is relatively low (50%)."
- Four agencies agree: albumin.

### nefopam (CID100004450)
- HPRA Azuzote (Azure, 3 June 2026): "About 73% is bound to plasma proteins."; Rivopharm generic (2018, withdrawn):
  "Approximately 73% is bound to plasma proteins."
- MHRA Acupan 30 mg (Mylan Products, PL 46302/0091, 17/12/2018): "About 73% is bound to plasma proteins."
- Medsafe ACUPAN (2018): 5.2 has no binding sentence.
- Agree; no protein named. The sentence has no named subject (the paragraph's subject is nefopam), which matters for a
  reader that looks for the compound's name. Not in Canada's database.

### nitrazepam (CID100004506)
- Health Canada MOGADON (AA Pharma, 2021), NITRAZADON (2014), SANDOZ NITRAZEPAM (2011): "Approximately 87% of unchanged
  nitrazepam is bound to plasma proteins.", with the cirrhosis sentence (19% vs 14% unbound) and the renal sentence
  (16.8% vs 15.0% unbound), and "similar to the protein free fraction of plasma" for cerebrospinal fluid.
- TGA-on-medsinfo ALODORM (2024) and MOGADON (iNova, 2019): "Nitrazepam is approximately 87% bound to plasma protein."
- HPRA Mogadon 5 mg (Mylan IRE, 2020, since withdrawn): only "The cerebrospinal fluid concentration thus corresponds to
  the non-protein-bound fraction of active ingredient in the plasma."; Pinewood generic (2007): nothing.
- Agree on 87%; no protein named.

### propericiazine / periciazine (CID100004747)
- **No binding sentence in any document read.** Health Canada NEULEPTIL 2025: "The pharmacokinetics data on which the
  original indications were authorized are not available."; the January 2023 version has no pharmacokinetics. Medsafe
  Neulactil (2023) and TGA-on-medsinfo NEULACTIL (2023): 5.2 gives peak level, half-life and conjugation only.
- HPRA holds only withdrawn Neulactil listings with no document. Still to try: the UK pericyazine SmPC via the MHRA service.

### zopiclone (CID100005735)
- HPRA Zimovane (Viatris, 2023) and Zorclone (Teva, 2022): "Plasma protein binding is weak (approximately 45%) and
  non-saturable. There is very little risk of drug interactions due to protein binding."; Zimoclone (2024): "The plasma
  protein binding is at least 45% and is not saturable."
- Health Canada IMOVANE (sanofi, 2025-12-24): "Plasma protein binding is low (approximately 45% in the 25-100 ng/mL
  concentration range) and non saturable. The risk of drug interaction arising from displacement of bound drug is low."
- Medsafe Imovane (3 November 2025) and Zopiclone Actavis (15 December 2025), TGA-on-medsinfo IMOVANE (16 July 2026):
  "In fresh human plasma, zopiclone is approximately 45% protein bound in the 25-100 ng/mL concentration range."
- Agree; no protein named in a binding sentence. **Caution for the reader:** the Medsafe and Australian documents also
  say "severe hepatic insufficiency (serum albumin less than 30 g/L or presence of gross oedema)" in a dosing section.
  That names albumin as a laboratory criterion, not as a carrier; it has no binding verb, so `binders_named` should
  return nothing for it, and it is recorded (one row, marked) so that this can be checked.

## 4. Refusals, failures and unread sources

- **eMC (medicines.org.uk):** not opened (human check, October 2026). Search summaries quoting it were not used.
- **TGA `www.ebs.tga.gov.au`:** not read (robots).
- **`products.tevauk.com/mediafile/id/50511.pdf`** (dosulepin, from a search): Incapsula script challenge, a human
  check; refusal recorded, not pursued.
- **`medicines.api.mhra.gov.uk`:** robots file HTTP 503 at five tries; transient, to be repeated. Ten compounds have a
  CSV row saying so.
- **`apps.medicines.org.au/files/afphypno.pdf`:** robots file unreachable (502 from the tunnel); the same PI was read
  on medsinfo.
- **404:** four addresses from search results (two MHRA blob documents, two superseded HPRA SmPC addresses) and the
  guessed `Lexotan_PI`.
- Saved but unrelated (returned by searches, opened to identify them): SmPCs for promazine, mirtazapine, hydroxyzine,
  ethambutol and Magnaspartate on the MHRA blob host. Nothing is taken from them.
- No permission request was left unanswered (the shell reader was used throughout).

## 5. For the owner

1. **Australian PIs read on medsinfo.com.au.** The TGA's own repository is closed by robots and was not read. The same
   TGA-approved documents are distributed by their sponsors through medsinfo.com.au, whose robots file admits the
   reader. I read them there and marked every such row. If the owner holds that this is a route around the TGA's
   refusal, the rows whose `agency` begins "TGA (Australia)" should be dropped; then **mianserin and flunitrazepam fall
   to one agency each (HPRA), dothiepin to one (Medsafe), and nitrazepam keeps Health Canada and HPRA.**
2. **Medsafe (New Zealand)** was added as an agency under the wording of decision 9.31. Confirm it is wanted.
3. **Levomepromazine and periciazine have no binding sentence in any label read** (three agencies each). The remaining
   label route is the UK SmPC through the MHRA service, which was down. If that is silent too, the labels give these
   two no carrier, and a non-label source would be a new decision.
4. **Sentences whose subject is not the compound's name** ("LECTOPAM is ...", "MANERIX is ...", "the drug", "the
   medicine", "Unchanged drug", and nefopam's subjectless "About 73% is bound"): flagged in the notes, since the
   repository's reader checks subjects against the compound's names.
5. **Licences were not verified** (that runs on Opus). Statements met while reading: none was read for content; the
   HPRA, MHRA, Medsafe, medsinfo and Health Canada reuse terms would need verifying before a quotation is relied on.
6. **Single-lineage caution.** Several "two agencies" share one company text (Viatris for dothiepin in New Zealand and
   Australia; Serc everywhere). They are separate agency approvals, not independent measurements.
