# The UK SmPCs read for a plasma carrier, 23 December 2026

Decision 9.176's open list has held "ten compounds' UK SmPCs are unread" since 14 December 2026, because
`medicines.api.mhra.gov.uk` answered its robots file with HTTP 503 at every try. The owner asked on
23 December 2026 for the retry and then for this record ("please put this in the repo"), and asked for a
second MHRA retry once this record had been written. The reads were made that day. **One of the 25 UK labels
names a plasma protein**: reboxetine's gives α1 acid glycoprotein and albumin, and names the first as the
stronger binder. The other 24 name none.

**The carrier table is unchanged all the same**, because reboxetine's carrier was already settled. Row 9.176
item (5) quotes that same sentence from the Irish, New Zealand and Swedish labels and records the owner's
ruling of 14 December 2026, "Both", so `configs/drug_plasma_carriers_v5.csv` already carries reboxetine as
both. The UK label is a fourth source saying what three already said. This record said twice before that the
item does not close and that a carrier ruling waits on the owner; both were wrong, and the paragraphs below
replace them.

## Models

The reading was made on Opus, which this repository's rules reserve for engineering: turning what a source
says into a claim is research and runs on Fable. It was **rechecked by a Fable pass on 23 December 2026**
before this record was written, against the same saved copies, searching the whole document text rather than
section 5.2 alone. That recheck confirmed the first pass's finding and corrected two counts in it. A **second
Fable pass the same day** rechecked the reboxetine and benperidol labels the second MHRA retry turned up,
against both the saved copies and the live pages, and it is the one that overturned the headline. All three
corrections are recorded below rather than quietly fixed. The first recheck's working log is
`docs/records/2026-12/second_agency_carriers_uk_smpc_2026-12-23.progress.md`.

## Hosts, and what each answered

The owner added three hosts to the session's network settings during the day; none was reachable before.

- `products.mhra.gov.uk` (added 15:36Z) answers, and its robots file returned 200, so the 503 of
  14 December is gone on that host. It serves no label text: a substance page returns about 121 KB of
  stylesheet with no product content and no document link, the site being rendered by script, as section 5
  of `docs/records/2026-12/second_agency_carriers_2026-12-14.filing.md` already said.
- `medicines.api.mhra.gov.uk` (added 15:43Z), which serves the documents and which the 14 December pass
  used, answered **HTTP 503 on its robots file on twelve tries across the day**, with two user agents. Under
  this repository's rule a 503 is retried and is not a refusal, so the host is not closed to the project;
  the service is simply still busy. No endpoint behind it was requested, because a robots file that cannot
  be read leaves the paths unknown and the 14 December pass stopped at the same point.
- `*.medicines.org.uk` (added 15:58Z) reaches `www.medicines.org.uk`, the UK eMC, which `CLAUDE.md` already
  names as a second source where a compound is not approved by the agency behind the first. Its robots file
  allows the product pages, disallowing only `/cdn-cgi/` and the sign-in and registration paths, and its
  search is served by the server, so products resolve by name.

## eMC's terms

Datapharm's legal page, read 23 December 2026 at `https://www.medicines.org.uk/emc/privacy-notice-and-legal`:
"The material featured on this site is subject to copyright protection unless otherwise indicated"; "The
copyright protected material may be reproduced for private study or personal use", "provided that in either
case the relevant content is reproduced and supplied in their entirety and not in part"; "The material on the
site must not be used, reproduced, linked to and/or sold for commercial benefit", with "Datapharm's decision,
on whether it is of commercial benefit" stated to be final; and non-subscribers "request permission" before
reproducing content.

The owner's ruling of 14 December 2026 that a label's sentences are quoted verbatim was given over HPRA's
notice and the TGA's reservation of rights, neither of which speaks to partial reproduction, while eMC's
clause does. **The question does not arise here**: no UK label carries a sentence naming a protein, so nothing
from eMC is quoted or committed, and no saved eMC page is in git. Should a later pass want to quote a UK
label read on eMC, the terms above are the ones to put to the owner first, and they belong in
`docs/data_sources.md` at that point.
## Method

Each product page was fetched once from `https://www.medicines.org.uk/emc/product/<id>/smpc`, HTML stripped,
and the **whole document text** searched case-insensitively for albumin, glycoprotein, orosomucoid,
lipoprotein and globulin, and for "protein binding", "bound to", "binds to", "binding to", "distribution",
"free fraction", "unbound", "displac", "erythrocyte", "red blood cell", "alpha-1", AAG, AGP and HSA. Section
5.2 was read in full wherever those found nothing. All 25 are complete SmPC pages, sections 1 to 10 present
and none truncated. The saved copies stay out of git, as every third-party page does.

Products were found through eMC's search. **eMC answers a search with exactly one match by redirecting
(HTTP 302) to that product's SmPC rather than serving a result list**, and the first pass did not follow the
redirect, so it recorded a compound with a single UK product as having none. That is how reboxetine and
benperidol were missed; the second retry followed redirects and found both. Coverage of the other six
substances was checked again the same day and is complete: each search returned a result list with no
redirect, eMC reported 3, 6, 6, 2, 2 and 4 results, and those 23 ids are exactly the ones in the table below,
so no result page went unread and no list was truncated.

## What the 25 documents say

One of the 25 names a plasma protein. Eleven state a binding figure or phrase with no protein named, and
thirteen state nothing on plasma binding.

| id | product | binding statement | sha256 (first 16) |
| --- | --- | --- | --- |
| 6564 | Valdoxan 25 mg film-coated tablets | plasma protein binding 95%, concentration-independent; free fraction doubled in hepatic impairment | 06cc6d832f8f914a |
| 9875 | Agomelatine Zentiva 25 mg film-coated tablets | the same sentence | 82493d0cd6cb4e45 |
| 10819 | Agomelatine neuraxpharm 25 mg film-coated tablets | the same sentence, and in 4.5 that agomelatine does not modify free concentrations of medicinal products highly bound to plasma proteins | 33cb89187cd1cd47 |
| 996 | Depixol Low Volume Injection | "protein binding >95%" | ab14865525366ae2 |
| 995 | Depixol 20 mg/ml solution for injection | none | 75ea42c9cc6ae2d0 |
| 8520 | Depixol Conc. 100 mg/ml solution for injection | none | af58f409e5d5045d |
| 997 | Depixol Tablets 3mg | none | 2bba75ad69a88141 |
| 998 | Fluanxol 0.5 mg film-coated tablets | none on plasma binding | 93a16b85baf02b4f |
| 11768 | Fluanxol 1 mg film-coated tablets | none on plasma binding | d28f672286a76797 |
| 993 | Clopixol Acuphase Injection | "protein binding about 98%" | 264acc2dd4b9e266 |
| 994 | Clopixol 2 mg film-coated tablets | none | b9b5c9cc3889710a |
| 11789 | Clopixol 10 mg film-coated tablets | none | 93cb112cd52b7d51 |
| 11790 | Clopixol 25 mg film-coated tablets | none | 8b239614e0f3f9fe |
| 6414 | Clopixol 200 mg/ml solution for injection | none | 39ec0d3a75871fcf |
| 8519 | Clopixol Conc. 500 mg/ml solution for injection | none | a5399013d9b0c7a0 |
| 5269 | Lormetazepam 0.5mg Tablets | none; 5.2 states no binding at all | 7d8772d854503cfd |
| 5270 | Lormetazepam 1mg Tablets | none | e79998e43076fe57 |
| 13264 | Pizotifen 0.5mg Tablets | protein binding in human plasma in vitro 91% | 11c57bc88e44976a |
| 13265 | Pizotifen 1.5mg Tablets | the same | 4517f56c25d17492 |
| 6697 | Promazine Hydrochloride 25mg/5ml Oral Syrup | "very extensively bound to plasma proteins" | 7d7b94e617b1c920 |
| 101928 | Promazine Hydrochloride 25 mg/5 ml Oral Syrup | the same | d872d1705aca5fd9 |
| 101929 | Promazine Hydrochloride 50 mg/5 ml Oral Syrup | the same | c9a5436658bb4330 |
| 6698 | Promazine Hydrochloride 50mg/5ml Oral Syrup | about 90% protein or membrane bound | c4e9bc339573a1d5 |
| 1578 | Edronax 4mg Tablets | **names the proteins**: 97% in young, 92% in elderly, affinity markedly higher for α1 acid glycoprotein than albumin | 033ec1dfd7c5dd6e |
| 6580 | Anquil Tablets | none; 5.2 gives Cmax, Tmax, AUC and plasma levels only | af5a9af152b45ffa |

Reboxetine's sentence, quoted word for word from section 5.2 under the subheading Distribution of Edronax
4mg Tablets (Pfizer Limited, PL 00057/0972, revision 04/2025):

> "The drug appears to be distributed into total body water. Reboxetine is 97% bound to human plasma proteins
> in young and 92% in elderly (with affinity markedly higher for α1 acid glycoprotein than albumin), with no
> significant dependence of the concentration of drug."

Benperidol's section 5.2 in full, from Anquil Tablets (Neon Healthcare Limited, PL 45043/0031, revision
19/03/2025), which names no protein and gives no bound fraction:

> "After administration of benperidol (2 mg tablets PO) to volunteers, the following values have been
> reported: Cmax 4.1 ± 1.7 µg/l , Tmax 2.9 ± 1.8 h, AUC(0-24) 39.8 ± 9.4 µg.h/l. After repeated
> administration of 3 and 12 mg benperidol to patients, plasma levels of 10 and 30 μg/l respectively have
> been reported."

## Compounds with no UK product on eMC

Sertindole alone. Its absence is confirmed from two UK sources: eMC serves no SmPC for either `sertindole` or
its brand `serdolect`, answering both with a result page reading "No search results", and neither name appears
in any address of `products.mhra.gov.uk/sitemap.xml`, read 23 December 2026, which does list Edronax and
Anquil. eMC's active-ingredient index for the letter S lists sertraline hydrochloride and no sertindole.

Reboxetine and benperidol were listed here before the second retry and are now read; see the table above.

## What it means for decision 9.176

The row treats a binding figure with no protein as supplying no carrier: bromazepam "rests on one agency:
Health Canada's monographs give the percentage bound and no protein, no Australian document was found, and the
MHRA's service did not answer". Flupentixol's >95%, zuclopenthixol's 98%, agomelatine's 95%, pizotifen's 91%
and promazine's qualitative phrase are that same shape, and benperidol's label gives not even a figure. For
those compounds the reads pending since 14 December would not have changed the carrier table.

**Reboxetine is the exception among the labels, and it changes nothing.** Its UK label names both carriers
and ranks them, which is more than a percentage: α1 acid glycoprotein is orosomucoid, the protein
`docs/orosomucoid_label_stake.md` already gives this project a stake in. But item (5) of this row already
quotes that sentence from the HPRA, Medsafe and Swedish-agency labels, and the owner was asked there what
reboxetine should take and answered "Both" on 14 December 2026. The v5 carrier table carries reboxetine with
carrier "both" and source "second-agency label (HPRA (Ireland); Medsafe (New Zealand); Swedish Medical
Products Agency) and database". So no carrier ruling is open here and no row moves.

**What the reads do settle** is the other half of the row's open list. Benperidol was carried as "benperidol,
with no document read"; its Anquil Tablets label is now read and names no protein and gives no bound fraction,
so it keeps no carrier row. Sertindole's UK absence is confirmed from both UK sources. And the UK source is
now read for the seven compounds in `configs/second_agency_binding_sentences.csv` that carried no MHRA row
(agomelatine, flupenthixol, lormetazepam, pizotifen, reboxetine, sertindole, zuclopenthixol). What stays open
on the row is unchanged by these reads: levomepromazine and periciazine, whose labels name no protein, and
sulpiride, resting on one agency.

The MHRA service itself remains unread. `medicines.api.mhra.gov.uk` answered HTTP 503 at every try including
two more on 23 December after the owner's second network change, and `products.mhra.gov.uk` serves its pages
by script, so a fetch of a product page returns no label text; a search page for a compound known to be listed
contains zero occurrences of that compound's name. Its `sitemap.xml` is readable and is what this record uses
it for.

## Corrections made to the Opus reading

1. The Opus reading said three products state a binding figure without naming a protein. **Eleven of the 25
   do**: 993, 996, 6564, 9875, 10819, 13264, 13265 and 6698 with a figure, and 6697, 101928 and 101929
   qualitatively. Found by the Fable recheck of the first pass.
2. The Opus reading reported agomelatine and pizotifen as stating nothing. **Both state a percentage**,
   agomelatine 95% and pizotifen 91% in vitro, with no protein named. It also attributed "very extensively
   bound to plasma proteins" to all four promazine syrups; 6698 instead says about 90% protein or membrane
   bound. Found by the same recheck.
3. **The first pass's headline was wrong.** It read "no UK label names a plasma protein for any of these
   compounds" and concluded the item closed. Reboxetine's label names two. Found by the second MHRA retry the
   owner asked for, and confirmed by a Fable pass against both the saved copy and the live page. The first
   pass had already declined to call reboxetine and benperidol absent, recording them as unread rather than as
   negative readings, which is what kept the error from reaching the carrier table.

4. **The consequence drawn from correction 3 was wrong too.** This record concluded that the item does not
   close and that a carrier ruling waits on the owner. Neither holds: he ruled reboxetine's carrier on
   14 December 2026 and the v5 table already carries it, so the UK reads change no row. Found on 23 December
   2026 when the owner asked what the carrier-table question was, by reading row 9.176 and
   `configs/drug_plasma_carriers_v5.csv` rather than this record's own account of them. The first pass's
   conclusion that the carrier table is unchanged was therefore right, on a premise that was wrong.

Corrections 1 and 2 left the finding standing. Correction 3 overturned the finding and correction 4 the
consequence, and the record was rewritten rather than amended at the foot, with the superseded claims quoted
above so the change is legible.

## Limits

eMC holds only the labels its licence holders submit, so another UK-licensed product for one of these
compounds may exist unread, and an archived SmPC for a discontinued product was not sought; Anquil and Edronax
show that a compound absent from one search is worth a second look under its brand name. The nine compounds
here are those decision 9.176 lists, and no other compound's UK label was checked against the redirect fault,
so an earlier pass that recorded a compound as having no UK product may have made the same mistake. Nothing
here was taken from a session's memory.


## Added 28 December 2026: the clause about which compounds these are was wrong

The paragraph above says "The nine compounds here are those decision 9.176 lists". They are not. This record read
the compounds that carried no MHRA row at all - agomelatine, flupenthixol, lormetazepam, pizotifen, reboxetine,
sertindole, zuclopenthixol, benperidol and promazine - of which only benperidol is on 9.176's open list. So the
ten compounds 9.176 listed as unread stayed unread after this record, and the clause made them look answered.

They were read on 28 December 2026, separately and live:
`docs/records/2026-12/uk_emc_reads_verified_2026-12-28.md`.
