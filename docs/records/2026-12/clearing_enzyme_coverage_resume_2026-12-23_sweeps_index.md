# Index of the eleven sweep passes of 23 and 24 December 2026, and what they leave for the owner

**Class: record. Written at filing on 24 December 2026 by the session, on Opus 5.** It indexes the eleven
passes that read the 36 unread medications of the wider literature search of
`clearing_enzyme_coverage_resume_2026-12-23.md` (section 12.2 item 6 (d) of
`clearing_enzyme_coverage_2026-12-08.md`, exploration item 24, amendment item 37k). It counts and points; it
judges no source, proposes no row and rules nothing. Every finding is the work of the pass named beside it,
and each pass's own record and log hold the reading, the quotations and the saved copies.

## Why there are eleven passes

A research pass stops when its model falls back from Fable (CLAUDE.md, "Models"). Eleven of the fourteen passes
run on this work on 23 and 24 December stopped that way (the three of 23 December and eight of the eleven
below), most after one or two medications, so the list was worked in small scopes, in parallel where the
medications were independent. Each pass wrote only its own
record, log, rows file and page index, so none overwrote another. **Nothing in these files is built, ruled or
written into a config.**

## The passes

| Pass | Medications in scope | Read | Rows | Ended by |
|---|---|---|---|---|
| `_sweep_a` | oxcarbazepine's rows, then twelve from phenelzine | 2 of 12 | 6 (oxcarbazepine) | fallback to Opus 5 |
| `_sweep_b` | twelve from flurazepam | 12 of 12 | 6 (hydroxyzine 3, neostigmine 1, procaine 2) | finished, then fallback |
| `_sweep_c` | twelve from prochlorperazine | 12 of 12 | none written (two determined) | fallback to Opus 4.8 |
| `_sweep_d` | remifentanil, rivastigmine, scopolamine, benztropine, butorphanol | 1 of 5 | none | fallback to Opus 4.8 |
| `_sweep_e` | three rows left determined, then five from chlordiazepoxide | the three rows | 3 (pyridostigmine 1, dothiepin 2) | fallback to Opus 4.8 |
| `_sweep_f` | rivastigmine, scopolamine, benztropine, butorphanol | 1 of 4 | none | fallback to Opus 5 |
| `_sweep_g` | chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine | 2 of 5 | none | fallback to Opus 5 |
| `_sweep_h` | scopolamine, benztropine | 2 of 2 | none | finished |
| `_sweep_j` | butorphanol, droperidol | 1 of 2 | none | fallback to Opus 5 |
| `_sweep_k` | dyclonine, fluphenazine | 2 of 2 | 1 (fluphenazine) | finished |
| `_sweep_l` | droperidol | 1 of 1 | 3 (droperidol) | finished |

All 36 medications were read. Each pass's rows are in `clearing_enzyme_coverage_resume_2026-12-23_rows_<letter>.csv`,
in the column order of the shared `clearing_enzyme_coverage_resume_2026-12-23_rows.csv`; the five rows of the
restarted pass stay in that shared file. **They are not merged into one file here**: which rows the build takes
is not the session's to decide, and `configs/drug_clearing_enzymes.csv` is untouched.

## The rows the passes propose: 19, over eight medications

Beside the five of 23 December (moclobemide twice, bromazepam, sulpiride's `none` row, hydroxybutyrate):

| Medication | Enzymes | Role | Pass |
|---|---|---|---|
| oxcarbazepine | AKR1C1, AKR1C2, AKR1C3, AKR1C4, CBR1, CBR3 | contributing, none `main` | `_sweep_a` |
| hydroxyzine | CYP3A4, ADH1B, ADH1C | contributing | `_sweep_b` |
| neostigmine | BCHE | contributing, single source | `_sweep_b` |
| procaine | BCHE, CES2 | contributing | `_sweep_b` |
| pyridostigmine | PON2 | contributing | `_sweep_e` |
| dothiepin | UGT2B10, CYP2C19 | contributing | `_sweep_e` |
| fluphenazine | CYP2D6 | contributing | `_sweep_k` |
| droperidol | CYP1A2, CYP3A4, CYP2C19 | contributing; CYP2C19 minor | `_sweep_l` |

No row states a fractional contribution, because no source read states one.

## A source question the session must put to the owner before any droperidol row is used

`_sweep_l` read the UK eMC SmPC for droperidol. The pass of 8 December recorded that the eMC's terms forbid
using the site "to create or populate a database or knowledge bank" (section 9.2,
`www.medicines.org.uk/emc/privacy-notice-and-legal`, read 8 December 2026), and section 12.2 item 6 of that
record therefore calls the eMC closed for this purpose; its question O4 is open. The brief of `_sweep_l` did
not carry that limit, and the pass took it as a route. So **droperidol's CYP2C19 row rests on the eMC alone and
its CYP1A2 and CYP3A4 rows count the eMC as their second document**. Nothing else in these files rests on the
eMC. The UK labels read elsewhere on 23 December 2026
(`second_agency_carriers_uk_smpc_2026-12-23.md`) came from `medicines.api.mhra.gov.uk`, the MHRA's service, not
from the eMC, so they do not bear on this. Until the owner answers, the three droperidol rows are to be treated
as unavailable, and the Medsafe data sheet the same pass read is the part of them that stands.

## What the passes leave as questions for the owner

Each is stated in full in the pass's own record, with its sources.

- **QB1** (`_sweep_b`): does catalysis by a recombinant human enzyme, with no measured tissue contribution,
  give an edge (hydroxyzine-ADH4 and -ADH5, pentazocine-SULT1A3)?
- **QB2** (`_sweep_b`): isocarboxazid, where a human-liver study identifies the isozyme by an antibody and
  names no gene.
- **QB3** (`_sweep_b`): methsuximide-CYP2C19, where two human-liver studies call it a substrate while using it
  as a competing substrate and neither measures its own turnover. The same sentence names ethotoin.
- **QC1** (`_sweep_c`): prochlorperazine-CYP2D6, one case-report class statement against one genotype study
  that found no effect.
- **QC2** (`_sweep_c`): ethotoin-CYP2C19, where the source names the activity and not the gene.
- **QG1** (`_sweep_g`): disulfiram, where the parent's own first step is non-enzymatic and every enzyme named
  acts on a metabolite. If such an enzyme gives an edge, the sourced genes are CYP3A4, CYP3A5, CYP1A2, CYP2B6,
  CYP2E1, FMO3, FMO1 and TPMT.
- **QH1** (`_sweep_h`): scopolamine, where one review names the CYP3A subfamily and the US label says "The
  enzymes responsible for metabolizing scopolamine are unknown."
- **QJ1 and QJ2** (`_sweep_j`): butorphanol-SULT2A1, named in vitro with no stated share in vivo and no agency
  naming sulfation at all; and, if it gives an edge, whether the role is sole or contributing.
- **The rivastigmine candidate** (`_sweep_f`): UGT2B7, named for this medication by a review and a
  genotype-association study, with no measurement of the reaction, against two agencies that give
  cholinesterase hydrolysis.
- Questions Q1 to Q3 of `clearing_enzyme_coverage_resume_2026-12-23.md` and O1 to O12 of the 8 December record
  stay open. Q3 (whether one holder's two brand names are one source) now also decides droperidol's two
  agencies, whose interaction sentence is word for word the same.

## What the passes found nothing for

No source read names a member enzyme clearing these, which is not a finding that none does: phenelzine,
flurazepam, mepivacaine, meprobamate, methohexital, molindone, primidone, tranylcypromine, thiothixene,
trihexyphenidyl, methysergide, pergolide, procyclidine, secobarbital, thiopental, remifentanil,
chlordiazepoxide, dyclonine, benztropine, articaine, etomidate, naratriptan, lasmiditan, oxymorphone.
**benperidol** stays wholly unsourced: it has no US label, no Health Canada product and nothing in the
literature at any level, and the routes left are the owner's.

Three readings bear on how a medication is grouped rather than on a row, and are stated in the passes'
records, not applied: remifentanil and rivastigmine are cleared by an esterase that every source names as an
activity and none as a gene; tranylcypromine's own clearance is attributed to the MAO family with no member;
and for oxymorphone, meprobamate and the fluphenazine depot esters the enzymes named form the medication
rather than clear it.

## What is still owed

- The Opus work: `docs/references.bib` entries and licence checks for every work these passes read, the eMC's
  terms in `docs/data_sources.md`, and the mechanical recheck of the quotations (each pass's own builder
  refused a quotation not literally in its saved copy, and `check_quotes.py` does not read saved HTML or PDF).
- A second source for the rows marked single-source: neostigmine-BCHE, hydroxyzine's two dehydrogenase genes,
  droperidol-CYP2C19 and oxcarbazepine-CBR3.
- Full texts: every paper was read as its abstract except where a record says otherwise. Named as unread and
  wanted: Milani 2020 (dothiepin), Attia 2012 (fluphenazine and dothiepin, J-STAGE's robots file disallows the
  PDF), Fang et al. 2015 (droperidol, subscription), the AGNP 2026 guideline and PharmGKB's disulfiram pathway
  summary. Europe PMC's `fullTextXML` answered HTTP 500 repeatedly for articles outside the open-access
  subset, which two passes met independently.
- Items 3 and 5 of section 12.2 of the 8 December record, which no pass has begun, and the 38 medications only
  the v5 table can answer.
- Batch F, the eight medications of section 9.1, which a safety classifier has stopped on every model that
  tried it. It stopped one reply in six of these eleven passes as well
  (`_sweep_a`, `_sweep_b`, `_sweep_c`, `_sweep_e`, `_sweep_f` and `_sweep_g`), each time one that was about to
  print several abstracts; no finding was lost, because each pass had logged it first.
