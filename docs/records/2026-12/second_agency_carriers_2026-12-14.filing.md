# Filing the second-agency binding sentences: checks, licences and the owner's rulings (14 December 2026)

This record files the two research passes of 14 December 2026, which read the plasma-protein-binding sentences of the
22 v5 compounds openFDA serves no label for:

- `second_agency_carriers_2026-12-14_a.md` (pass A: betahistine, bromazepam, dothiepin, flunitrazepam,
  levomepromazine, mianserin, moclobemide, nefopam, nitrazepam, propericiazine and zopiclone), its table
  `second_agency_carriers_2026-12-14_a.csv` (86 rows) and its log `second_agency_carriers_2026-12-14_a.progress.md`;
- `second_agency_carriers_2026-12-14_b.md` (pass B: agomelatine, benperidol, budipine, flupenthixol, lormetazepam,
  pizotifen, promazine, reboxetine, sertindole, sulpiride and zuclopenthixol), its table
  `second_agency_carriers_2026-12-14_b.csv` (50 rows) and its log `second_agency_carriers_2026-12-14_b.progress.md`.

Both passes ran on Fable and neither fell back to another model. Each wrote its report, table and log under
`docs/drafts/`; they were moved here unchanged except that pass B's report and both logs named their own files under
`docs/drafts/`, and those paths now read `docs/records/2026-12/`. The pages and PDFs they read are saved, with
address, time and SHA-256, under `data/raw/public_pages/second_agency_carriers_2026-12-14/` (gitignored). Neither pass
met text addressed to an AI assistant.

Everything below was done on Opus, as CLAUDE.md asks for the mechanical checks and for licence verification.

## 1. The merged table

`configs/second_agency_binding_sentences.csv` merges the two tables (136 rows, sorted by compound, agency and
document). Its columns are those of the pass tables with two changes:

- `document_kind` is "assessment report" for the ten rows whose note marks the text as an assessment report's
  (agomelatine's CHMP assessment report and AusPAR, and promazine's MHRA public assessment report) and "label" for
  every other row;
- `agency` holds the agency's name alone. In 24 rows the pass had written a hosting remark into it (for example
  "TGA (Australia): approved Australian Product Information, read on the sponsor-side host medsinfo.com.au");
  that text now opens the row's note as "Agency as the pass recorded it: ...", and a new `host` column holds the host
  of the row's address.

No sentence, address, saved copy, SHA-256, protein or date was changed.

## 2. The quotations

A script read each row's saved copy, checked its SHA-256 against the row, and looked for the row's sentence in the copy's
text: the `.pdftotext.txt` or `.layout.txt` file beside a PDF, or the page with its tags removed. White space was
collapsed and a hyphen at a line end was joined on both sides; nothing else was changed. Every saved copy hashed to
the digest its row records. Of the 95 rows with a sentence, 91 were found word for word. The other four were checked
by hand against the saved text, and each is the document's sentence:

| compound | document | why the script missed it |
| --- | --- | --- |
| moclobemide | TGA product information (Aurorix) on medsinfo.com.au | a page footer, "AURORIX® – PRODUCT INFORMATION 13", falls between "relatively low" and "(50%)"; the pass noted this |
| reboxetine | Edronax SmPC on the Swedish agency's host | the PDF prints alpha in a Symbol font (U+F061) that the extraction does not map; the pass wrote α |
| sertindole | HPRA SmPC | the extraction drops the alpha glyph ("albumin and 1-acid glycoprotein"); the pass wrote α1 |
| zopiclone | Medsafe data sheet (Imovane) | the range "25-100" breaks after its hyphen at a line end, which the script's hyphen joining removed |

## 3. Licences

Verified on 14 December 2026; the quotations and digests are in `docs/label_source_review.md` section 50 and the rows
of `docs/data_sources.md`.

- **Medsafe (New Zealand): verified.** Its site information allows reproduction of data sheets "for personal,
  clinical, or academic use ... provided the content is not changed in any way", with the Medsafe web site
  acknowledged as the source.
- **medsinfo.com.au: unverified.** A web search found no terms page; the home page is rendered by script; its
  `/about` page answered a check that the visitor is human; the nine PDFs read hold no copyright notice.
- **Swedish Medical Products Agency (docetp.mpa.se): unverified.** Two web searches found no page stating its reuse
  terms; its English home page is rendered by script; the one PDF read holds no copyright notice.
- Health Canada, the EMA, HPRA, the MHRA and the TGA were read on 28 November 2026 (`docs/label_source_review.md`
  48.2 and 48.3, and the EMA row of `docs/data_sources.md`): the EMA's legal notice allows reproduction with
  acknowledgement; HPRA forbids reproduction without its written permission; the MHRA's products site states no
  terms; the TGA reserves all rights beyond personal or internal non-commercial use; Health Canada's monographs are
  the sponsors' texts.

## 4. The owner's rulings

Asked on 14 December 2026, through the question tool, with the answers as given:

1. "What may be committed?", after the question named HPRA's terms, the TGA's reservation of rights and the open
   question of sections 48.2 and 48.3, with the session recommending the readings without the sentences: **"Quote
   the sentences"**. Asked then whether that holds for label and monograph sentences that later passes quote, or
   only for these passes: **"All label sentences"**.
2. Whether moclobemide (albumin, four agencies), lormetazepam (albumin, HPRA and Medsafe), reboxetine (both, three
   agencies), sertindole (both, EMA and HPRA) and bromazepam (both, HPRA only) should enter the v5 carrier table:
   **"All five"**. The question said this would add five carriage edges. That was wrong for two of them: sertindole
   (both) and reboxetine (orosomucoid) already had carriers from the fraction-unbound database. The session
   corrected it in a later question, below.
3. "May assessment-report text stand in for label text when the label names no protein?", for agomelatine:
   **"Reports may be read"**.
4. Which of Medsafe's data sheets, the Swedish-hosted SmPC and the Australian product information read on
   medsinfo.com.au may count: **all three**.
5. After the first rebuild, which read reboxetine's labels as "both" against the database's orosomucoid and dropped
   reboxetine as a disagreement, the session corrected question 2 and asked what reboxetine should take: **"Both"**,
   the option under which a label reading of "both" that includes the database's protein counts as agreement and the
   carrier is both, for any label.

## 5. Open

- Ten compounds' UK SmPCs are unread: `medicines.api.mhra.gov.uk` answered its robots file with HTTP 503 at every try
  on 14 December 2026 (a busy service, not a refusal, to be retried as CLAUDE.md asks), and `products.mhra.gov.uk` is
  rendered by script. Benperidol (no document read) and the promazine syrup wait on the same service.
- Budipine's only label is German; whether a German Fachinformation is in scope is the owner's.
- Levomepromazine and periciazine: no label read names a protein (three agencies each).
- Sulpiride: one agency (HPRA); its UK SmPC was found on eMC only.
- Several two-agency confirmations carry one company's text in two countries (lormetazepam, sertindole, reboxetine,
  dothiepin, flupentixol, betahistine). They are separate approvals, not independent measurements; the carrier table
  names the agencies and the passes' reports name the lineage.

## Addition, 14 December 2026: budipine is not open

Section 5 lists budipine's German label as a question for the owner. It was not one: decision 9.31 had already ruled
that a source in another language is out of scope (the owner, 14 October 2026: "i agree that it's too risky to include
the Spanish route due to language barrier"), and the owner said so again on 14 December 2026: "I've already ruled before
that other languages are out of scope due to additional sources of error that it brings". So budipine has no row in the
carrier table, and pass B's question 5 is answered by that ruling.
