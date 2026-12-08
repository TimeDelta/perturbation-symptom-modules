# Recheck of `nax_scn7a_pore_class_2026-12-08.md` after the check's corrections were applied

## Round 1, 8 December 2026

Run on Fable (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`). Progress log:
`nax_scn7a_pore_class_2026-12-08.recheck.progress.md` beside this file. This recheck edited nothing but this report
and its log; its scratch scripts are in the session's scratch folder under `fable_queue_1208/P3_recheck_work/`.

**Verdict: sound.** Nothing blocking remains. All nine findings of the check (3.1 to 3.9) are resolved in the record,
and resolved in line with their sources. The text added by the fix was checked in full; eight minor points follow in
section 3. Two of them (3.1 and 3.2) touch what is put to the owner in the question of section 7.3 and in the reading
of the Correction, and are worth applying before the record is filed. The conductance choice (section 7.2, no
conductance edge, sheet option (c)) is unchanged by anything found here.

According to PubMed (read through the PubMed connector), the papers re-read in this round are the Correction to
Matsumoto et al. 2015, [10.1371/journal.pone.0130107](https://doi.org/10.1371/journal.pone.0130107); Grob et al. 2004,
[10.1523/JNEUROSCI.3720-03.2004](https://doi.org/10.1523/JNEUROSCI.3720-03.2004); and Hiyama et al. 2002,
[10.1038/nn0602-856](https://doi.org/10.1038/nn0602-856).

### 1. Each finding of the check, against the record and its source

| Finding | Resolved? | How it was confirmed |
|---|---|---|
| 3.1 "no difference in holding current" | yes | Section 3.1 now reads "no comparison of holding current or resting potential". My own `pdftotext` of the saved PDF (`44df0f63523f6263.pdf`): "holding current" 0 times, "holding" twice (both "holding voltage"), the word "resting" once (of Nav1.9) |
| 3.2 the flag "found closed" | yes | Section 7.2's flag is "sourced, with no current at resting sodium shown in any source read"; 7.1 item 3 gives the three reasons; 7.3 carries the driving-force passage, which is in the PDF as quoted; Hiyama et al. 2013's "opened fully at a physiological [Na+]o (135-145 mM) with 1 nM ET-3" is in the saved core record `54e000722651e6c6.txt`. See 3.1 and 3.4 below for two points on the new wording |
| 3.3 "no current at 130 to 140 mM" | yes | Heading and new bullet of 2.1, the section 6 table, 7.1 item 3, section 10 and short answer 2 all say what was measured. Saved XML `51afbe5f26349de8.txt`: the three quoted sentences are there; "holding current" and "outward" 0 times; "Cells were voltage clamped at—60 mV" once |
| 3.4 "functions as an Na channel"; Noland's sentence | yes | The words occur once in the Hiyama 2024 XML and in neither other XML. Noland et al.'s Discussion (`b0789f1605c116e4.txt`) has "This finding challenges prior suggestions that NaX is Na+-selective" followed by reference 18, and `CR18` in the reference list is Matsumoto et al. 2015 (doi 10.1371/journal.pone.0126109) |
| 3.5 the Correction's legend | yes, with one addition owed (3.2 below) | The connector returns the legend exactly as the record quotes it (PMC4456422, PMID 26042603). The reading as a slip is stated as the pass's reading |
| 3.6 Crossref | yes | Saved page `c5a8fe3673543275.txt`: hash matches; one licence entry, `content-version` "vor", start 2024-06-06, `delay-in-days` 248, `https://creativecommons.org/licenses/by-nc-sa/4.0/`. "Not verified on a licence sentence" stays, correctly |
| 3.7 what rests on the PDF alone | yes, list not quite complete (3.3 below) | The abstract in `69aa8fa3f595fe29.txt` carries "a cell-autonomous increase in Na+ conductance" (with markup), the knockdown and "in the low millimolar range", and none of the listed items |
| 3.8 HPA path | yes, one inexact bracket (3.5 below) | SHA-256 of the zip in the main checkout recomputed: `b24e46d4...0edf`, dated 23 November 2026 |
| 3.9 routes | yes, one route unnamed (3.6 below) | Core record `39b67b94f3a47097.txt` for PMID 11992118: no abstract, no PMCID, `inEPMC` N, `inPMC` N, `isOpenAccess` N, one link "Subscription required". PubMed metadata agrees (5(6):511-2, no abstract). The saved core records of Hiyama 2013, Tremblay 2011 and Gautron 2001 each give no PMCID and `isOpenAccess` N |
| 3.9 Hiyama 2024 | yes | "Noland" and "Payandeh" each 0 times in the saved XML |
| 3.9 section 8 row | yes | Line 273 of `docs/records/2026-11/item37a_pass_check_2026-11-28.md` reads exactly as quoted |
| 3.9 calcium | yes | Marked as the pass's own; the two solutions it points to hold 2.5 mM (Matsumoto) and 2 mM (Salgado-Mozo, slices) CaCl2 as quoted |
| 3.9 superscripts | yes | The note after section 4 declares them |

No finding was disputed by the fixer, and no line was added under the check report.

### 2. What else was checked

| Check | Result |
|---|---|
| All 14 saved pages against their sidecars and the record | every SHA-256 matches. The sidecar of `c5a8fe3673543275.txt` names the check's scratch path in `saved_as`, as the fixer said |
| 24 quotations in the added or changed passages (`P3_recheck_work/q.py`) | all found in the saved copies (exact, or letters-only where the PDF substitutes signs or the XML carries reference numbers or markup) |
| Identifiers in the new text | PMID 26042603 / PMC4456422 / doi 10.1371/journal.pone.0130107; PMID 11992118 / doi 10.1038/nn0602-856, pages 511-512; PMID 15102913 / PMC6729411 / doi 10.1523/JNEUROSCI.3720-03.2004: all agree with PubMed and the saved Europe PMC records |
| The owner's rulings, on `origin/main` at `5a6cd996` | `docs/preregistration.md`, item 37a (v), second amendment of 7 December 2026: "option d. physiology first not continuity" and "built" are there as the record quotes them, with "is built directly, without coming back to the owner first". The record adds no ruling |
| Repository quotations of sections 7.3, 8 and 9 | re-read at `b78a239d` and on `origin/main`: as quoted, at the lines given |
| The brief's list of what to return | still all present (both named sources with licence and place read; permeability, gating at rest, subunits; localisation; the single conductance choice with its quotations; the texts the build corrects; the bib entries) |
| Peer review | unchanged: eight journal articles, no preprint, none of undetermined review. The Correction is a published erratum |
| The banned word | does not occur in the record |
| Grob et al. 2004, Europe PMC full-text XML (the open retry) | requested again with `experiments/read_public_page.py` at 2026-12-08T07:30:43Z: HTTP 500, transient, the third such answer today. Still open |

### 3. Findings (all minor)

#### 3.1 Sections 7.1 (iii) and 7.3: the driving-force reading is carried to "the 147 mM baseline", but the I-V curves it cites were recorded from a 60 mM baseline in isolated cells

The passage quoted is the paper's ("I-V curves recorded in the presence and absence of high Na+ were parallel to each
other at negative voltages (Fig. 4E)"). Fig. 4E is the isolated-cell experiment: the saved PDF's Methods give its
baseline external solution as "60 NaCl, 8.9 CsCl, 2 KCl, ..." stepped by +72 mM to 132 mM (the record's own section
3.1 and 3.2 say so), with caesium, TEA, 4-AP and cadmium present. The 147 mM baseline is the slice experiment, and
the knockdown was tested in slices, not in the I-V experiment. So "On that reading the Scn7a-dependent conductance
would be open already at the 147 mM baseline, that is, a standing sodium conductance" (7.3) and "would mean the
conductance was already open at baseline" after "a 147 mM baseline" (7.1 (iii)) join two experiments, and the step
from one to the other is the pass's, not the paper's. The authors' sentence is general, so the inference is fair, but
7.3 is the text put to the owner as "the strongest thing the sources say for option (b)" and should say: the parallel
curves were seen in isolated cells from a 60 mM baseline; the knockdown was shown in slices from 147 mM; that the
conductance is therefore open at 147 mM, and is the Scn7a-dependent one, is this pass's inference.

#### 3.2 Section 2 and the bib note: the legend sentence is also in the original article, in a saved copy

The record presents "Neither rat nor mouse MnPO was negative for Na_x_ (A)" as "the Correction's legend, as the
connector returns it" and the bib note calls it "the corrected legend's". The same sentence stands in the S4 Fig
legend of the original article, in the saved XML `51afbe5f26349de8.txt` ("Neither rat nor mouse MnPO was negative for
Nax (A). On the other hand, the median eminence was clearly stained with both antibodies (B)."). So the wording was
not introduced by the Correction, which replaced the image and left the legend as it was, and the quotation has a
saved copy with a hash rather than resting on the connector alone. The record should say so; it bears on how a later
reader weighs the "slip" reading (the sentence was written once by the authors and reprinted, not rewritten by the
publisher when correcting).

#### 3.3 Section 3: "Everything in this record that rests on the PDF alone" leaves out four places

Not in the list, and resting on the PDF alone: the clause of section 10's amendment wording "that reverses at the
sodium equilibrium potential" (this is the text offered for the preregistration, so it matters most); item 3 (iii) of
section 7.1 (the graded response with no threshold, and the driving-force reading); the bullets of disagreements 1 to
3 in section 6 (no threshold from 147 mM; the reversal at E_Na; tetrodotoxin at 0.5 µM), which the list covers only
as "this paper's column in the table"; and the quotation "Because there are no selective blockers of NaX channels" in
3.1. Either add them or change "everything" to say the list is by kind of content.

#### 3.4 Section 7.2: "By the test the brief sets ..., finding 3 gives" no longer matches what finding 3 says

The brief's test for option (c) is "If the sources show Nax does not carry a standing conductance at resting sodium
(it is a sensor that opens above a threshold)". Finding 3 now says, rightly, "an absence of a measured current, not a
measurement that the channel is closed at rest". The choice still stands on two grounds the record already holds, and
7.2 should name them in that order: Matsumoto et al.'s own stated position that the channel is a sensor with "a
threshold of ~150 mM" (a source statement that meets the brief's bracket, for the mouse channel), and the brief's stop
rule ("Where the sources are too weak to support any conductance ... leave the node without a conductance edge as the
conservative reading, saying what would settle it"), which 7.2's next paragraph cites and 7.4 answers. As written,
the opening sentence claims the test is met by a finding that says it is not a measurement. The outcome is the same.

#### 3.5 Section 5: `data/raw/` is present in the worktree; `data/raw/hpa/` is what is absent

The bracket "(`data/raw/` is not present in the worktree `fable-queue-1208` the pass ran from)" is inexact: the
worktree holds `data/raw/public_pages/`. It is `data/raw/hpa/` that exists only in the main checkout.

#### 3.6 Section 12: a named route for Tremblay et al. 2011 is in its own saved record

"no full-text route was tried by any pass" is true, but the saved Europe PMC core record `97acd1be6472e7e9.txt`
lists a full-text link marked "Free after 12 months" (`http://intl-jn.physiology.org/cgi/content/full/105/2/650`).
This recheck tried it: the reader does not request http addresses ("only https addresses are read",
2026-12-08T07:31:42Z), and the publisher's https page `https://journals.physiology.org/doi/full/10.1152/jn.00417.2010`
was refused by the site's robots file (2026-12-08T07:31:47Z; respected, not read another way). So the full text stays
unread; the record can name the route and the refusal, and give `https://doi.org/10.1152/jn.00417.2010` for the owner
to open. This paper is the fuller of the two behind the one line that reports a standing leak, which bears on 7.3.
For Grob et al. 2004 the saved core record also lists Europe PMC's own page and PDF as "Free"; the record's reason for
not requesting them (the same hosts refused the reader for the 2023 paper) is stated and stands.

#### 3.7 Section 2.1, new bullet: "The current at the basal 140 mM is the zero from which the evoked currents are measured" is the pass's reading of the method

The saved XML says the solutions were switched from the basal solution by fast application with cells clamped at -60
mV, and reports "current response" and "relative current amplitude"; it has no sentence on baseline subtraction, and
the traces of Fig 3A are images that were not examined. The reading is reasonable and the bullet's conclusion (no
standing current isolated at 140 mM) follows from the absence of any such measurement in the text, but the sentence
should be marked as the pass's reading, as the calcium statement in 1.2 now is.

#### 3.8 Small points

- Three lines changed by the fix are left unwrapped (lines 258, 387 and 556); layout only.
- The sidecar `c5a8fe3673543275.txt.json` names the check's scratch path in `saved_as` (the fixer reported it); the
  session may regenerate or note it when filing.
- Section 10's wording states option (c) flatly and ends "Built directly". The check's caution stands: answer 7
  ("built") does not close the question of section 7.3, whose answer changes what is built ((c) or (b)). The record
  says so in 7.3 and short answer 5; the session should put 7.3 to the owner before the wording goes into the
  preregistration.

### 4. Does the record rule anything the owner has not ruled?

No. It states the one choice the brief's test and stop rule give, quotes the owner's two answers as they stand on
`origin/main`, and brings 7.3 and the author-site reading to the owner as questions.

### 5. Refusals, transient answers, unanswered requests, text addressed to an AI assistant

- Refusal respected: `https://journals.physiology.org/doi/full/10.1152/jn.00417.2010` (robots file, 07:31:47Z).
  `http://intl-jn.physiology.org/cgi/content/full/105/2/650` was not requested (the reader reads https only).
- Transient: Europe PMC full-text XML for PMC6729411, HTTP 500 at 07:30:43Z; a later retry on the same host is open.
- No permission request went unanswered; the fetch tool was not used.
- No text addressed to an AI assistant was met beyond the PubMed connector's standing notice (name PubMed, give each
  DOI as a link), which this report follows at its head and which was otherwise not acted on.
