# Progress log: second-agency plasma-protein-binding sentences, pass A (14 December 2026)

Pass on Fable 5.2 (claude-fable-5-2). Saved pages: `data/raw/public_pages/second_agency_carriers_2026-12-14/pass_a/`.
Compounds: betahistine, bromazepam, dothiepin (dosulepin), flunitrazepam, levomepromazine (methotrimeprazine),
mianserin, moclobemide, nefopam, nitrazepam, propericiazine (periciazine), zopiclone.

## Log

1. Read CLAUDE.md sections and `docs/records/2026-11/item931_second_agency_2026-11-24.md` section 2 (method of the
   earlier pass: DPD API -> product page -> monograph PDF on pdf.hres.ca; HPRA/MHRA PDFs via search; TGA ebs closed).
   No predecessor log existed. Next: Health Canada DPD API for each compound.
2. Health Canada DPD API works through the reader (`/api/drug/activeingredient/?ingredientname=`; saved under pass_a).
   A product-listing run over all eleven names was started in the background.
3. Web searches (WebSearch tool) for HPRA/MHRA SmPCs. They mostly return eMC (medicines.org.uk) pages: eMC is a
   refusal (human check, October 2026) and was NOT opened; a search summary quoted an eMC betahistine line
   ("less than 5%"), which is not recorded as a sentence because the document was not read.
4. HPRA zopiclone SmPCs read (search results):
   - Zimoclone 7.5 mg (PA23266/009/001), https://assets.hpra.ie/products/Human/17124/Licence_PA23266-009-001_14082024120525.pdf
     saved 883ed2bc3cf870d7.pdf: "The plasma protein binding is at least 45% and is not saturable." (no protein named)
   - Zorclone 7.5 mg (PA1986/080/001), https://assets.hpra.ie/products/Human/22310/Licence_PA1986-080-001_04072022163721.pdf
     saved e4cbb05042367934.pdf: "Plasma protein binding is weak (approximately 45%) and non saturable. There is a very
     little risk of drug interactions due to protein binding." (no protein named)
   - https://assets.hpra.ie/products/Human/37513/Licence_PA0281-257-001_11072022122200.pdf answered 404.
5. HPRA product search page is rendered by script over a POST API (sfapi.hpra.ie) and gives the reader no list. HPRA's
   published XML lists were read instead: https://assets.hpra.ie/products/xml/latestHumanlist.xml (4d85ce51350ea6fc.txt,
   published 2026-12-13) and withdrawnHumanlist.xml (f1d4976d532b3bf3.txt). Authorised in Ireland: betahistine (Serc,
   Viatris; generics), bromazepam (Lexotan, Cheplapharm), dosulepin (Prothiaden, Teofarma; Azure), moclobemide (Manerix,
   Viatris), levomepromazine (Nozinan injection, Neuraxpharm), nefopam (Azuzote, Azure), zopiclone (Zimovane, Viatris;
   others). Withdrawn only: flunitrazepam (Rohypnol), mianserin (Tolvon), nitrazepam (Mogadon), periciazine (Neulactil).
   The XML carries no document addresses; the PDF address needs HPRA's numeric product id, so web search must supply it.
   Next: searches restricted to assets.hpra.ie per compound; DPD results.
6. HPRA SmPCs read through search-supplied addresses (all saved under pass_a, text beside each as .pdftotext.txt); rows
   written to the CSV:
   - betahistine: Serc 16 mg (299b676cc724e0e4.pdf, via product page details/30048) and Accord generic
     (ee77dab4a4d137f1.pdf): "The percentage of betahistine that is bound by blood plasma proteins is less than 5 %." No protein named.
   - bromazepam: Lexotan 1.5 mg (ae8a61021def7a1f.pdf): "On average, 70% of bromazepam is bound by hydrophobic interaction
     to plasma proteins; binding partners are albumin and a1-acid glycoprotein." BOTH named. ("a1" is literal in the PDF.)
   - moclobemide: Manerix (ddab95b843589753.pdf): "Binding of the drug to plasma proteins, mainly albumin is relatively low (50%)." ALBUMIN.
   - nefopam: Azuzote (6c59fee814a97f5a.pdf, via details/35014) "About 73% is bound to plasma proteins."; withdrawn
     Rivopharm generic (e6216f70b4b473dd.pdf) "Approximately 73% is bound to plasma proteins." No protein named.
   - zopiclone: Zimovane (d1172d7cec4e3e90.pdf) "Plasma protein binding is weak (approximately 45%) and non-saturable." No protein named.
   - dosulepin: Prothiaden 75 mg (7ef96bb701d48f0d.pdf), Azure 25 mg (157d08f67131c614.pdf), Dothep (bc007f1c5a1a0c9d.pdf):
     section 5.2 read, NO binding sentence in any.
   - levomepromazine: Nozinan injection (80c276608c25b8be.pdf): section 5.2 read, NO binding sentence.
   - 404: https://assets.hpra.ie/products/Human/30047/Licence_PA23355-014-001_17112023161226.pdf (Serc 8 mg, superseded).
   HPRA product pages (www.hpra.ie/find-a-medicine/for-human-use/authorised-medicines/details/<id>) carry the current SmPC link.
   Next: Health Canada (DPD listing still running), then MHRA, then withdrawn HPRA products (flunitrazepam, mianserin,
   nitrazepam, periciazine) and TGA.
7. Health Canada DPD listing finished (activeingredient API, then drugproduct per code; all saved). Products exist for
   betahistine, bromazepam, methotrimeprazine, moclobemide, nitrazepam, periciazine, zopiclone. The API returned
   NOTHING for dothiepin, dosulepin, flunitrazepam, levomepromazine (listed as methotrimeprazine), mianserin, nefopam,
   propericiazine (listed as periciazine). Product pages `dpd-bdpp/info?lang=eng&code=` read for monograph links.
8. Health Canada monographs read (pdf.hres.ca/dpd_pm/<n>.PDF; saved, text beside; rows in CSV):
   - SERC 00083994 (2026-03-25) and APO-BETAHISTINE 00045254 (2018): "The percentage of betahistine dihydrochloride
     that is bound by blood plasma proteins is less than 5%." No protein named. Agrees with HPRA.
   - LECTOPAM 00047246 (2018): "Distribution: On average, 70% of LECTOPAM is bound to plasma proteins."; Teva-Bromazepam
     00062288 (2021) same with "bromazepam". No protein named (HPRA Lexotan names albumin and a1-acid glycoprotein:
     Canada silent, not contradicting).
   - MANERIX 00061932 (2021): "MANERIX is 50% bound to plasma proteins, mainly to albumin."; TEVA-MOCLOBEMIDE 00035158
     (2016) same with "Moclobemide". ALBUMIN. Plus dog-plasma sentence (27% to 44%). Agrees with HPRA.
   - MOGADON 00062484 (2021), NITRAZADON 00025569 (2014), SANDOZ NITRAZEPAM 00013815 (2011): "Approximately 87% of
     unchanged nitrazepam is bound to plasma proteins." + cirrhosis and renal sentences. No protein named.
   - IMOVANE 00082951 (2025-12-24): "Plasma protein binding is low (approximately 45% in the 25-100 ng/mL concentration
     range) and non saturable. The risk of drug interaction arising from displacement of bound drug is low." No protein named.
   - NOZINAN 00003907 (2007, tablets+inj), NOZINAN inj 00073362 (2023), METHOPRAZINE 00075634 (2024): no PK ("Information
     is not available."), NO binding sentence.
   - NEULEPTIL 00081810 (2025): "The pharmacokinetics data on which the original indications were authorized are not
     available." NO binding sentence.
9. MHRA: web search restricted to the MHRA blob host returned few relevant documents; two addresses from search answered
   404 (docs/45606fae..., docs/fa3f9391...). products.mhra.gov.uk/search page saved (0d3935cc1d8cb492.html), to inspect.
   Saved but not yet read: docs/50f3cb24... (SmPC?), docs/86f91a66... (levomepromazine PAR), docs/323c5828... (nitrazepam PAR).
   Next: inspect those; find MHRA SmPCs for dosulepin, nitrazepam, levomepromazine tablets, nefopam, zopiclone, betahistine,
   pericyazine, mianserin; flunitrazepam and mianserin elsewhere (TGA AusPAR unlikely; HPRA withdrawn pages).
10. MHRA programmatic service: https://medicines.api.mhra.gov.uk/graphql?query=... -> robots file answered HTTP 503
    (transient, not a refusal; same as the pass of 24 November). To retry later. products.mhra.gov.uk search page is
    script-rendered and gives no list.
11. ADDED AGENCY: Medsafe (New Zealand), an English-language medicines agency that hosts its data sheets itself
    (www.medsafe.govt.nz/profs/datasheet/...). Not in the brief's list of four but inside the owner's "any of the
    reputable English-released agency sources" (9.31); flagged for the owner in the report. Index page
    https://www.medsafe.govt.nz/profs/datasheet/datasheet.htm saved 989591bfb8cd8abb.html. Data sheets exist for:
    dosulepin, levomepromazine, zopiclone, betahistine (Serc), moclobemide (Aurorix), nefopam (Acupan), periciazine
    (Neulactil). None for bromazepam, flunitrazepam, mianserin, nitrazepam. All eleven PDFs read; rows in CSV:
    - DOSULEPIN VIATRIS (96c791663112daac.pdf, 10 Dec 2021): "Unchanged drug is about 84% bound to serum protein." <- FIRST
      binding sentence for dosulepin. No protein named.
    - SERC (62253942b229a2c4.pdf): <5% sentence. Aurorix (07837132a2699b74.pdf): "Binding of the medicine to plasma
      proteins, mainly albumin, is low (50%)." ALBUMIN.
    - Imovane (e61e2320c8a21d17.pdf), Zopiclone Actavis (93d35c8aa356df87.pdf): "In fresh human plasma, zopiclone is
      approximately 45% protein bound in the 25-100 ng/mL concentration range." Also a dosing sentence naming "serum
      albumin less than 30 g/L" as a hepatic criterion (not binding; recorded with a note).
    - Acupan (758cedb0cf1961dd.pdf): no binding sentence. Nozinan x3 + levomepromazine inj (41824186d98efbaa,
      6c44824d764db976, e2d2518f64375649, a5712572110bbddc): no binding sentence. Neulactil (e618f69eb9d7e92b): none.
12. Search results also surfaced Australian PIs on medsinfo.com.au / rss.medsinfo.com.au (sponsor-side host of
    TGA-approved PI) and a Teva UK SmPC host. Decision pending below on whether to read them (TGA's own repository
    is closed by robots; medsinfo is a different host).
    Still without any binding sentence: flunitrazepam, mianserin, levomepromazine, periciazine.
13. Australian PIs. TGA's repository (www.ebs.tga.gov.au) NOT read (robots). Web search surfaced the same TGA-approved
    "AUSTRALIAN PRODUCT INFORMATION" documents on medsinfo.com.au (sponsor-side distribution host; its robots file
    allowed the reader). Read there and marked in the CSV's agency column as read off the sponsor-side host; flagged
    for the owner. Pattern https://medsinfo.com.au/api/documents/<Brand>_PI?format=pdf.
    - LUMIN (mianserin) 269f656812b3b346.pdf, rev 26/03/2024: "Binding of mianserin to plasma proteins is approximately 95%."
      FIRST sentence for mianserin. No protein named.
    - HYPNODORM (flunitrazepam) 95c928e5f9291791.pdf, rev 02/04/2024: "About 77 to 80% of absorbed flunitrazepam is bound
      to plasma proteins over a concentration range of 1 to 20 ng/mL." FIRST sentence for flunitrazepam. No protein named.
    - DOTHEP 7c3264f55be8ab4e.pdf, rev 15/02/2022: "Protein binding. Approximately 84% of unchanged drug is bound to serum protein."
    - ALODORM b0fb2603e78ba632.pdf (2024), MOGADON 8c25263594dc7a57.pdf (2019): "Nitrazepam is approximately 87% bound to plasma protein."
    - IMOVANE 9d46f9dee8b740b3.pdf (16 July 2026): 45% sentence. AURORIX b63d790c76de962f.pdf (2023): "mainly albumin".
    - SERC 310d4474a79118bd.pdf: no binding sentence. NEULACTIL 1c2efe8a30689f41.pdf: no binding sentence.
    - Lexotan_PI: 404 (guess). apps.medicines.org.au/files/afphypno.pdf: robots file unreachable (502 tunnel), not read.
14. Health Canada NEULEPTIL earlier monograph 00069332 (Jan 2023; aa597e2bb3a014db.pdf): no PK, no binding sentence.
    Remaining gaps: levomepromazine and periciazine have NO binding sentence in any document read; flunitrazepam and
    mianserin rest on one document each. Next: MHRA API retry; HPRA withdrawn-product SmPCs for Rohypnol, Tolvon,
    Mogadon, Neulactil; UK SmPCs for nefopam/mianserin/levomepromazine/pericyazine; EMA referral check.
15. MHRA API retried (three tries, 20 s apart): robots file still HTTP 503. Not a refusal; unresolved.
16. HPRA withdrawn-licence SmPCs still served on assets.hpra.ie (addresses from web search), read; rows in CSV:
    - Rohypnol 1 mg (Roche; d13eb5fcc9c15cfd.pdf; printed 11/04/2011): "Flunitrazepam is approximately 78% bound to
      plasma proteins." SECOND agency for flunitrazepam. No protein named.
    - Mianserin 30 mg (Generics UK; b3f6bb660fb72f51.pdf; 19/04/2011): "Mianserin is widely distributed throughout the
      body and is extensively bound to plasma proteins." SECOND agency for mianserin. No protein named.
    - Mogadon 5 mg (Mylan IRE; 7c1ef11448b4f02d.pdf; 24 Nov 2020): "The cerebrospinal fluid concentration thus corresponds
      to the non-protein-bound fraction of active ingredient in the plasma." No fraction, no protein.
    - Nitrazepam 5 mg Pinewood (2ab72e35a0eae4f2.pdf; 2007): no binding sentence.
17. MHRA Acupan 30 mg SmPC (Mylan Products, PL 46302/0091; blob docs/3699321a...; c561c77cb7392a40.pdf; 17/12/2018):
    "About 73% is bound to plasma proteins." No protein named.
    Next: UK SmPCs for levomepromazine and pericyazine (the two compounds with no sentence), by web search.
18. Web searches for UK SmPCs of levomepromazine and pericyazine on the MHRA blob host returned unrelated documents
    (saved, not used: promazine SmPC 0383729d8c93bdc7.pdf, mirtazapine ecf79de87e4c0cb0.pdf, hydroxyzine
    dccbfae512431810.pdf, ethambutol 4412f977ba078aac.pdf, Magnaspartate c3f0189d799d6b4c.pdf; PARs for levomepromazine
    maleate 3d0bfbbcf47d3dad.pdf and nitrazepam 052b7d3080bbfbab.pdf hold no binding sentence).
    HPRA search for Neulactil / Nozinan tablets: only withdrawn listings without documents (details/13836 saved, no PDF link).
19. Health Canada product pages for the other methotrimeprazine products (52423, 64804, 19668, 63105, 13178): no monograph
    attached. So Canada has no further methotrimeprazine monograph to read.
20. products.tevauk.com/mediafile/id/50511.pdf (dosulepin SmPC on Teva UK's host, from search): answered an Incapsula
    script challenge = human check = REFUSAL. Recorded in CSV; not pursued.
21. MHRA API tried again 09:35 UTC: robots file 503 again. Recorded per compound in the CSV as transient/not read.
22. No text addressed to an AI assistant found (grep over saved text/html). EMA: configs/ema_assessment_reports.csv holds
    no report for any of the eleven; none is centrally authorised; EMA not searched further.
23. Report written: docs/records/2026-12/second_agency_carriers_2026-12-14_a.md. CSV has 86 data rows. PASS COMPLETE except the
    MHRA service (transient) and the two compounds with no sentence anywhere (levomepromazine, periciazine).
