# P9 progress log (pitavastatin blood-brain-barrier evidence)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). This is the working log of pass P9 of the Fable queue of 7 and 8 December
> 2026. The pass weighs the blood-brain-barrier evidence for pitavastatin, which the owner chose to keep (answer D6 of
> 8 December); it does not rule question 34. It was kept as scratch
> `fable_queue_1208/P9_pitavastatin_bbb_evidence.progress.md`, and is filed unchanged but for this note. The pass's
> two scripts (scratch `P9_scripts/`) are in `pitavastatin_bbb_evidence_2026-12-08/`. No record was written, so this
> log is the pass's only record.
>
> **Models, and what was done.** Steps 1 and 2a were done on Fable 5.2, in the third and fifth sessions. In step 1,
> Sato et al. 2021's Supplemental Table 2 was read and its pitavastatin row confirmed. In step 2a, the US label was
> read through openFDA; it names no transporter. The pass stopped eleven times on 8 December 2026, each time when its
> model was switched to Opus 4.8. Six sessions ran on Fable 5.2, then five on Opus 5.5 under the owner's "Waiver for
> the three"; the Opus 5.5 sessions stopped during orientation. So nothing in the log was made on a model other than
> Fable beyond orientation and stop notes.
>
> **Not finished.** The record the log names, `docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md`, was
> never created. The last stop note lists what is owed: step 2 (the transporters, from a second agency and the
> literature), step 3 (a measured logD at pH 7.4), step 4, and the finding.
>
> **Check.** None; there is no record to check.
>
> **Paths.** The log names files in the session's scratchpad and in the main checkout's `data/raw/`. These are that
> machine's working copies.
>
> The saved pages, and the supplement text extracted from them, stay out of git. They are in
> `data/raw/public_pages/fable_2026-12-08/p9_pitavastatin_bbb/` and in scratch `fable_queue_1208/P9_pages/`. Each is
> pinned by address, time and SHA-256 in `pitavastatin_bbb_evidence_2026-12-08_pages_manifest.tsv`. The manifest also
> lists the full text of Sato et al. 2021 that the log cites (`9593772a1449fcb0.txt`), which an earlier pass saved
> under `data/raw/public_pages/fable_2026-11-28/recheck_prereg_36_40/`.
>
> The brief (`P9_pitavastatin_bbb_evidence.md`) belongs to the Fable queue, which is kept as an artifact and not in
> the repository. The predecessor log it reads, `statin_kpuu_search_2026-12-04.progress.md`, is on main.

- 2026-12-08, step 0. Model per own system prompt: Fable 5.2 (claude-fable-5-2). A Fable model, so the pass proceeds.
  Read the brief, the queue README (both State sections) and owner_answers_1208.md. Next: read the stopped
  predecessor's progress log and record, and find its saved pages.

## STOPPED: model fell back from Fable (8 December 2026)

Partway through step 1 (reading the stopped predecessor's saved Sato 2021 full text for the licence sentence and the
pitavastatin value, and confirming the existing `sato2021translational` bibliography entry), the session's own system
prompt changed to state: "You are powered by the model named Opus 4.8. The exact model ID is claude-opus-4-8."
Under CLAUDE.md "Models" ("A research step whose model falls back from Fable is stopped and reported, not finished on
the fallback model") and this pass's brief stop rule, the pass stops here. No finding was interpreted or written on the
fallback model beyond this record.

### State at the stop (nothing new written to the record file; only this log)
- Model at start of this session: Fable 5.2 (claude-fable-5-2), logged at step 0. Fell back to Opus 4.8 during step 1.
- Predecessor read and understood: `docs/records/2026-12/statin_kpuu_search_2026-12-04.progress.md` (in the worktree
  and the main checkout, identical). It lists what is in hand for pitavastatin (the anchor):
  - Pitavastatin Kp,uu,brain 0.242, Sato et al. 2021 (`sato2021translational`, PMC8175309, PMID 34085128, doi
    10.1208/s12248-021-00609-6), cynomolgus-monkey, brain homogenate + plasma at the end of a 6-h IV infusion, unbound
    fractions by equilibrium dialysis of plasma and 20% brain homogenate (combinatory homogenate method). Value itself
    in Supplemental Table 2 (not on this machine; still to confirm).
  - Parvez et al. 2023 (PMC10610385) Table 3 compiled row "Pitavastatin 0.24 [ref 104]" (Monkey); ref 104 not yet
    resolved (expected Sato 2021).
  - Ose et al. 2010 (PMID 19833843): pitavastatin total brain-to-plasma ratio near capillary volume in wild-type mice
    (total, not unbound).
  - Kanamitsu et al. 2017 (PMC5955602): pitavastatin Kp,brain (total) in Mrp4 knockout and wild-type mice (total).
- `sato2021translational` already exists in `docs/references.bib` (worktree copy, line 2929), with licence recorded in
  its note: CC BY 4.0, "Open Access This article is licensed under a Creative Commons Attribution 4.0 International
  License" (read in the article's permissions block). The saved full text confirms PMC8175309 / PMID 34085128 /
  doi 10.1208/s12248-021-00609-6, authors Sato, Matsumiya, Tohyama, Kosugi, AAPS Journal 2021;23(4):81.
- The owner's answers of 8 December (D6) and the brief were read and understood: keep pitavastatin, "leave to fable";
  this pass is the blood-brain-barrier evidence check, does not rule question 34, and does not gate the rebuild.

### Owed next steps (for a Fable pass to resume, from the last logged step)
The next round starts at step 1's continuation on Fable: confirm the 0.242 value in Sato 2021 Supplemental Table 2 (or
record it as unconfirmed with the routes tried); then the transporter-substrate status of pitavastatin (P-glycoprotein
/ ABCB1, BCRP / ABCG2, the MRPs, and OATP uptake carriers, from the US label clinical-pharmacology section via DailyMed
or openFDA and from the transporter literature, two sources); the measured logD at pH 7.4 (primary or a curated
database citing one, licence verified); and the predecessor's owed leads that touch pitavastatin (Parvez ref 104;
Ose 2010 and Kanamitsu 2017 total ratios, as total not unbound). Then weigh the unbound 0.242 (below 1, net efflux)
against transporter status, total ratios and measured lipophilicity into a yes/no/unsettled finding, write the record
in `docs/records/2026-12/`, and draft any new `docs/references.bib` entries. Do not rule question 34; bring the finding
to the owner.

## STOPPED again: model fell back from Fable (8 December 2026, resumed session)

This resumed session began on Fable 5.2 (claude-fable-5-2); logged at step 0 above, the pass proceeded. While I was
reading the predecessor's record, the queue README/owner answers, and row 9.92 of origin/main (orientation reading,
not yet any new research step turned into a finding), the session's own system prompt changed to state: "You are
powered by the model named Opus 4.8. The exact model ID is claude-opus-4-8." Under CLAUDE.md "Models" ("A research
step whose model falls back from Fable is stopped and reported, not finished on the fallback model") and this pass's
stop rule, the pass stops here. No finding was interpreted or written on the fallback model beyond this stop note.

### State at this stop (nothing new written to the record file; only this log)
- Still no record file in docs/records/2026-12/ for this pass. The anchor statin record is
  docs/records/2026-12/statin_kpuu_search_2026-12-04.md (+ .progress.md), read above.
- Nothing has advanced past the orientation reading. The owed next steps are unchanged from the earlier stop note in
  this file and from the predecessor's owed list. The next round, on Fable, starts at:
  (1) confirm pitavastatin Kp,uu,brain 0.242 in Sato 2021 Supplemental Table 2 (saved full text at
      data/raw/public_pages/fable_2026-11-28/recheck_prereg_36_40/pages/9593772a1449fcb0.txt in the main checkout;
      the supplemental table itself was not on the machine at the 4 December stop, so confirm or record unconfirmed
      with routes tried);
  (2) transporter-substrate status (P-glycoprotein/ABCB1, BCRP/ABCG2, the MRPs, OATP uptake carriers) from the US
      label clinical-pharmacology section via DailyMed or openFDA and from the transporter literature (two sources);
  (3) a measured logD at pH 7.4 (primary measurement or a curated database citing one, licence verified);
  (4) the predecessor's leads touching pitavastatin (Parvez ref 104; Ose 2010 and Kanamitsu 2017 total ratios, kept
      as total, not converted to unbound);
  then weigh the unbound 0.242 (below 1, net efflux) against transporter status, total ratios and measured
  lipophilicity into a yes/no/unsettled finding, write the record in docs/records/2026-12/, draft any new
  docs/references.bib entries (sato2021translational already exists, line ~2929), and bring the finding to the owner.
  Do not rule question 34; the owner rules on the finding.

## Third resumed session (8 December 2026)

- Step 0c. Model per own system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Brief and this log read. Next:
  short orientation (README State sections, D6), then step (1) Sato 2021 Supplemental Table 2.
- Step 1 DONE (Fable 5.2). Sato 2021 Supplemental Table 2 CONFIRMED. Read: Europe PMC REST
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8175309/supplementaryFiles via experiments/read_public_page.py
  (200, application/zip, sha256 31ec3b8d...31d0a9). Saved: main checkout
  data/raw/public_pages/fable_2026-12-08/p9_pitavastatin_bbb/pages/31ec3b8d9d90df34.txt (+ .json); extracted text of
  12248_2021_609_MOESM1_ESM.docx at .../p9_pitavastatin_bbb/derived/sato2021_esm1_text.txt (script:
  scratchpad fable_queue_1208/P9_scripts/esm.py). Pitavastatin row of Supplemental Table 2: Mw 421.5; LogD 0.39;
  efflux ratio MDR1 26 (*1), BCRP 10.0 (*1); Kp,uu,CSF rat NA, monkey 0.129 (*1), human NA; Kp,uu,brain rat NA,
  monkey 0.242 (*1), human NA. Footnote "*1: Data internally obtained." "NA: Not available." LogD there is NOT
  measured: main text "logD (ACD Laboratories)" (a calculated value). Licence CC BY 4.0 (article permissions block,
  saved full text 9593772a1449fcb0.txt). New finding beyond the brief: the same table gives a monkey Kp,uu,CSF 0.129
  and in-vitro efflux ratios 26 (MDR1) and 10.0 (BCRP).
  Saved pages for this pass go to main checkout data/raw/public_pages/fable_2026-12-08/p9_pitavastatin_bbb/pages/.
  Next: step 2, transporter status: US label section 12.3 via DailyMed/openFDA; transporter literature.

## STOPPED (third time): model fell back from Fable to Opus 4.8 (8 December 2026)

This third resumed session began on Fable 5.2 and advanced real research (steps 1 and most of 2 are logged above and
saved to disk). Partway through step 2 (reading the US label transporter/interaction wording), a classifier stopped a
reply, and the session's own system prompt then changed to state: "You are powered by the model named Opus 4.8. The
exact model ID is claude-opus-4-8." Under CLAUDE.md "Models" ("A research step whose model falls back from Fable is
stopped and reported, not finished on the fallback model") and the brief's stop rule, the pass stops here. Nothing was
interpreted into a finding on the fallback model; no record file was written; this stop note is the only thing added.

### What this session DID finish on Fable before the fallback (all on disk, re-usable by the next Fable agent)
1. Step 1 CONFIRMED: Sato 2021 Supplemental Table 2, pitavastatin row. Source read on Fable via Europe PMC REST
   https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8175309/supplementaryFiles (experiments/read_public_page.py,
   200, zip, sha256 31ec3b8d...). Saved: data/raw/public_pages/fable_2026-12-08/p9_pitavastatin_bbb/pages/
   31ec3b8d9d90df34.txt (+.json); extracted supplement text at .../derived/sato2021_esm1_text.txt. Values (monkey,
   cynomolgus; combinatory brain-homogenate + plasma equilibrium dialysis, 6-h IV infusion):
     - Kp,uu,brain monkey = 0.242 (footnote *1 "Data internally obtained"); rat NA, human NA.
     - Kp,uu,CSF monkey = 0.129 (*1); rat NA, human NA.  [new, beyond the brief]
     - in-vitro efflux ratio MDR1 = 26 (*1), BCRP = 10.0 (*1).  [new: supports P-gp AND BCRP substrate status]
     - Mw 421.5; LogD 0.39 — but this LogD is CALCULATED ("logD (ACD Laboratories)" in the main text), NOT a measured
       value, so it does NOT satisfy the brief's step 3 (a measured logD at pH 7.4 is still owed).
   Licence CC BY 4.0, article permissions block (saved full text 9593772a1449fcb0.txt): "Open Access This article is
   licensed under a Creative Commons Attribution 4.0 International License". `sato2021translational` already in
   docs/references.bib (~line 2929); no new bib entry needed for it.
2. Step 2 PARTLY DONE: US label fetched on Fable via openFDA
   https://api.fda.gov/drug/label.json?search=openfda.brand_name:"LIVALO" (read_public_page.py, 200, sha256
   1e48220f...). Saved: .../pages/1e48220f87b6f5cd.txt. LIVALO, Kowa, NDA022363, set_id
   44dcbf97-99ec-427c-ba50-207e0069d6d2, effective 20260331, version 12. openFDA licence https://open.fda.gov/license/.
   Label Distribution: ">99% protein bound ... volume of distribution approximately 148 L"; Description: "sparingly
   soluble in octanol ... very slightly soluble in water". The label sentences read so far do NOT yet state OATP1B1/
   BCRP substrate status in the clinical_pharmacology/distribution text pulled; the transporter/interaction wording was
   still being checked when the fallback hit — this is the exact point to resume.

### Owed next steps (next round starts here, on Fable)
- Finish step 2: confirm pitavastatin's substrate status for OATP1B1/OATP1B3, BCRP (ABCG2) and P-glycoprotein
  (ABCB1)/MRPs from the US label (drug-interactions / specific-populations sections of the saved file
  1e48220f87b6f5cd.txt) AND a second source (transporter literature; the Sato efflux ratios MDR1 26 / BCRP 10.0 are a
  strong in-vitro second line already in hand). Keep output short (counts + the one or two needed sentences).
- Step 3: a MEASURED logD at pH 7.4 (the Sato 0.39 is calculated, so it does not count); primary measurement or a
  curated database citing one, licence verified; a failed source is not a finished search.
- Step 4: Parvez ref 104 (resolve; expected Sato 2021); Ose 2010 and Kanamitsu 2017 total ratios (kept as total).
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a
  yes/no/unsettled finding; write the record in docs/records/2026-12/; draft bib entries for any new papers; bring the
  finding to the owner. Do NOT rule question 34.

## Fourth resumed session (8 December 2026)

- Step 0d. Model per own system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Log read. Next: re-read brief, then re-verify step 1 against saved supplement, then finish step 2 from saved label file.

## STOPPED (fourth time): model fell back from Fable to Opus 4.8 (8 December 2026)

This fourth resumed session began on Fable 5.2 (claude-fable-5-2); logged at step 0d above, the pass proceeded. While
I was reading the brief, the record, the saved supplement/script listing and the README State headers (orientation
reading only, no new research step turned into a finding), the session's own system prompt changed to state: "You are
powered by the model named Opus 4.8. The exact model ID is claude-opus-4-8." Under CLAUDE.md "Models" ("A research
step whose model falls back from Fable is stopped and reported, not finished on the fallback model") and the brief's
stop rule, the pass stops here. Nothing was interpreted into a finding on the fallback model; no record file was
written; this stop note is the only thing added. Steps 1 and most of 2 remain as the previous (third) session left
them on disk, unchanged.

### Owed next steps are UNCHANGED from the third session's "Owed next steps" above. The next round, on Fable, starts at:
- Finish step 2: pitavastatin OATP1B1/OATP1B3, BCRP (ABCG2), P-glycoprotein (ABCB1)/MRP substrate status from the
  saved US label file (main checkout data/raw/public_pages/fable_2026-12-08/p9_pitavastatin_bbb/pages/
  1e48220f87b6f5cd.txt, drug-interactions / specific-populations sections) plus a second source (Sato efflux ratios
  MDR1 26 / BCRP 10.0 are one in-vitro line already in hand; transporter literature a second).
- Step 3: a MEASURED logD at pH 7.4 (the Sato 0.39 is calculated, not measured, so it does not count).
- Step 4: Parvez ref 104; Ose 2010 and Kanamitsu 2017 total ratios, kept as total.
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a
  yes/no/unsettled finding; write the record in docs/records/2026-12/; draft bib entries for new papers; bring to the
  owner. Do NOT rule question 34, 35, 37 or 38; edit no rule, config or decision row.

## Fifth resumed session (8 December 2026)

- Step 0e. Model per own system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Brief and log read. Next: record skeleton first, then re-verify step 1 against saved supplement, then step 2 from the saved label file.
- Step 1 RE-VERIFIED (fifth session, Fable 5.2) against saved supplement text derived/sato2021_esm1_text.txt line 2248: pitavastatin row = Mw 421.5, LogD 0.39, efflux ratio MDR1 26 (*1), BCRP 10.0 (*1), Kp,uu,CSF monkey 0.129 (*1), Kp,uu,brain monkey 0.242 (*1), rat and human NA; line 1197 "*1: Data internally obtained."; main text "logD (ACD Laboratories)" (calculated). Holds.
- Step 2a (US label, saved 1e48220f87b6f5cd.txt, LIVALO set_id 44dcbf97, version 12, effective 20260331): a search of every text field for OATP|BCRP|P-gp|glycoprotein|transporter|MRP finds only the protein-binding sentence (alpha 1-acid glycoprotein). The US label names NO transporter. Next: its uptake/brain wording, then second agency (eMC / EMA) and transporter literature.

## STOPPED (fifth time): model fell back from Fable to Opus 4.8 (8 December 2026)
This fifth resumed session began on Fable 5.2 (logged step 0e) and did finish, on Fable, before the fallback:
(a) step 1 RE-VERIFIED against the saved supplement (line 2248 pitavastatin row; "*1 Data internally obtained";
    LogD 0.39 calculated via ACD Laboratories) — holds; (b) step 2a: the US label (saved 1e48220f87b6f5cd.txt,
    LIVALO, Kowa, NDA022363, set_id 44dcbf97, v12, eff 20260331) names NO transporter (OATP/BCRP/P-gp/MRP absent
    in every field); only the ">99% protein bound ... alpha 1-acid glycoprotein", Vd ~148 L, and "sparingly soluble
    in octanol / very slightly soluble in water" sentences are present. Both logged above with sources and sha256s.
Partway through step 2 (reading the label's uptake/brain wording) a classifier stopped a reply; the session's own
system prompt then changed to "You are powered by the model named Opus 4.8. The exact model ID is claude-opus-4-8."
Per CLAUDE.md "Models" and the brief's stop rule, the pass stops here. No finding was interpreted or written on the
fallback model; no record file was written; this stop note is the only thing added. Steps 1 and 2a remain on disk.

### Owed next steps (next round starts here, on Fable) — UNCHANGED in substance from the third/fourth stops:
- Finish step 2: pitavastatin substrate status for OATP1B1/OATP1B3, BCRP (ABCG2), P-glycoprotein (ABCB1)/MRPs.
  The US label is silent (confirmed this session), so a failed source is not a finished search: take a SECOND AGENCY
  (UK eMC LIVAZO SmPC, or EMA) plus the transporter literature. The Sato efflux ratios MDR1 26 / BCRP 10.0 (in hand)
  are one in-vitro line for P-gp AND BCRP substrate status already.
- Step 3: a MEASURED logD at pH 7.4 (Sato 0.39 is calculated, does not count); primary or a curated DB citing one.
- Step 4: Parvez ref 104; Ose 2010 and Kanamitsu 2017 total ratios, kept as total.
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a
  yes/no/unsettled finding; write the record in docs/records/2026-12/; draft bib entries; bring to the owner.
  Do NOT rule question 34, 35, 37 or 38; edit no rule, config or decision row.

## Sixth resumed session (8 December 2026)

- Step 0f. Model per own system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Brief, log, README state lines, D6 read. Steps 1 and 2a were re-verified in the fifth session on Fable well before its stop; building on them. Next: record skeleton, then step 2 literature (PubMed connector) and second agency.

## STOPPED (sixth time): model fell back from Fable to Opus 4.8 (8 December 2026)
This sixth resumed session began on Fable 5.2 (logged step 0f). While finishing step 2 (a PubMed-connector search
for pitavastatin OATP1B1 / BCRP transporter literature, two queries run), the session's own system prompt changed to
state: "You are powered by the model named Opus 4.8. The exact model ID is claude-opus-4-8." Per CLAUDE.md "Models"
and the brief's stop rule, the pass stops here at once. Nothing was interpreted into a finding on the fallback model;
no record file was written this session. The two PubMed search ID lists returned before the fallback are NOT built
on: a fresh Fable agent re-runs them.

### Owed next steps are UNCHANGED in substance from the third/fourth/fifth stops. On disk and re-usable:
- Step 1 (Sato 2021 Supplemental Table 2): CONFIRMED and RE-VERIFIED on Fable. Pitavastatin, cynomolgus monkey,
  combinatory brain-homogenate + plasma equilibrium dialysis, 6-h IV: Kp,uu,brain 0.242 (*1 "Data internally
  obtained"); Kp,uu,CSF 0.129; in-vitro efflux ratio MDR1 26, BCRP 10.0; Mw 421.5; LogD 0.39 CALCULATED (ACD
  Laboratories), not measured. Saved data/raw/public_pages/fable_2026-12-08/p9_pitavastatin_bbb/pages/
  31ec3b8d9d90df34.txt (+ derived/sato2021_esm1_text.txt). Licence CC BY 4.0. sato2021translational already in
  docs/references.bib (~line 2929).
- Step 2a (US label LIVALO, saved 1e48220f87b6f5cd.txt): names NO transporter (OATP/BCRP/P-gp/MRP absent). CONFIRMED
  on Fable.
- Still owed, on Fable: finish step 2 = pitavastatin OATP1B1/OATP1B3, BCRP (ABCG2), P-gp (ABCB1)/MRP substrate
  status from a SECOND AGENCY (UK eMC LIVAZO SmPC or EMA) + transporter literature (Sato MDR1 26 / BCRP 10.0 is one
  in-vitro line in hand). PubMed leads returned this session (re-run, do not trust): OATP1B1 query PMIDs 17460607,
  15159445, 29666154, 37137718, 21884024, 23703578. Step 3 = a MEASURED logD at pH 7.4 (Sato 0.39 is calculated).
  Step 4 = Parvez ref 104; Ose 2010 and Kanamitsu 2017 total ratios, kept as total. Then weigh unbound 0.242 (<1,
  net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a yes/no/unsettled finding;
  write the record in docs/records/2026-12/; draft bib entries; bring to the owner. Do NOT rule question 34/35/37/38.

## Seventh resumed session (8 December 2026), WAIVED PASS on Opus 5.5

- Step 0g. Model per own system prompt: Opus 5.5 (claude-opus-5-5). This round runs under the owner's waiver of
  8 December 2026 for P5, P9 and P7 (option "Waiver for the three": "Finish P5, P9 and P7 on Opus 5.5 as waived
  passes, each flagged in its record as 9.68's waived pass is. Whether a later Fable recheck is owed stays your call,
  as CLAUDE.md leaves it."). Model is Opus 5.5, so the pass proceeds. Everything from here on is made on Opus 5.5 under
  the waiver; steps 1 and 2a above were made on Fable 5.2. Brief and log read. Next: README State sections and D6,
  then record skeleton, then step 2 (second agency + transporter literature, re-running the OATP1B1 search).

## STOPPED (seventh time): model switched to Opus 4.8 mid-work (8 December 2026), waived pass

The seventh resumed session began on Opus 5.5 (claude-opus-5-5), the model the waiver names; logged at step 0g, the
waived pass proceeded with orientation reading only (brief, this progress log, README State sections, owner_answers
D6, the saved-pages listing, how 9.68's waived pass is flagged in origin/main's docs/open_decisions.md). Before any
new research step was turned into a finding and before any record file was created, the session's own system prompt
changed to state: "You are powered by the model named Opus 4.8. The exact model ID is claude-opus-4-8."

The 8 December waiver names Opus 5.5 and nothing else ("Finish P5, P9 and P7 on Opus 5.5 as waived passes ..."), and
this pass's task says: "If during the work a system notice switches you to another model (Opus 4.8 among them), stop
the same way at once: the waiver names Opus 5.5 and nothing else." So the pass stops here at once on Opus 4.8. Nothing
was interpreted into a finding on Opus 4.8; no record file was written this session; this stop note is the only thing
added. Steps 1, 2a (Fable) remain on disk unchanged, as do the step 0g orientation notes.

### Owed next steps are UNCHANGED in substance from the earlier stops. The next round, on Opus 5.5 (the waiver's
model) or on Fable if the owner so directs, starts here:
- Finish step 2: pitavastatin OATP1B1/OATP1B3, BCRP (ABCG2), P-glycoprotein (ABCB1)/MRP substrate status. US label
  (saved 1e48220f87b6f5cd.txt) names NO transporter — a failed source is not a finished search, so take a SECOND
  AGENCY (UK eMC LIVAZO/LIVAZO SmPC or EMA) + transporter literature. Re-run (do not trust) the OATP1B1 PubMed leads
  PMIDs 17460607, 15159445, 29666154, 37137718, 21884024, 23703578. Sato efflux ratios MDR1 26 / BCRP 10.0 are one
  in-vitro line in hand.
- Step 3: a MEASURED logD at pH 7.4 (Sato 0.39 is calculated via ACD Laboratories, does not count); primary or a
  curated DB citing one, licence verified.
- Step 4: Parvez ref 104 (resolve; expected Sato 2021); Ose 2010 and Kanamitsu 2017 total ratios, kept as total.
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a
  yes/no/unsettled finding; write the record in docs/records/2026-12/ (flag it as a waived pass, quoting the owner's
  8 December choice word for word, as this task directs and as 9.68's waived pass is flagged); draft bib entries
  (sato2021translational already in docs/references.bib ~line 2929); bring the finding to the owner. Do NOT rule
  question 34/35/37/38; edit no rule, config, decision row or code.

---

## STOP — model switched (2026-12-08, continuation round 2)

I resumed on Opus 5.5 (claude-opus-5-5), the waiver's model, and read the record directory listing as my first step. Before reading any source, a system notice switched this session to Opus 4.8 (claude-opus-4-8). The task's waiver names Opus 5.5 and nothing else, and instructs: "If during the work a system notice switches you to another model (Opus 4.8 among them), stop the same way at once." So I stopped at once without reading any source or writing to the record.

Nothing was read, measured, or written to the record this round. The last confirmed-on-disk step remains as the previous agent left it: steps 1 and 2a confirmed from Fable; continuation begins at step 2 continuation (see the previous agent's next_step in the task). No new findings; nothing to re-verify from this round.

Next round starts exactly where the previous agent's next_step put it: resume on Opus 5.5 (the waiver's model), at the continuation of step 2.

---

## STOP — model switched (2026-12-08, continuation round 3)

I resumed on Opus 5.5 (claude-opus-5-5), the waiver's model per my initial system prompt, and my first steps were orientation reading only: the brief (P9_pitavastatin_bbb_evidence.md), this progress log, and the README with its State sections. Before reading any source or writing to the record file, a system notice switched this session to Opus 4.8 (claude-opus-4-8). The 8 December waiver names Opus 5.5 and nothing else ("Finish P5, P9 and P7 on Opus 5.5 as waived passes ..."), and this task directs: "If during the work a system notice switches you to another model (Opus 4.8 among them), stop the same way at once." So I stopped at once on Opus 4.8.

Nothing was read, measured, or interpreted into a finding on Opus 4.8 this round. No record file was created this round (the record docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md still does not exist). This stop note is the only change made this round; steps 1 and 2a (made on Fable 5.2) and all earlier notes remain on disk unchanged.

### Owed next steps are UNCHANGED. The next round, on Opus 5.5 (the waiver's model) or on Fable if the owner so directs, starts at the continuation of step 2:
- Finish step 2: pitavastatin OATP1B1/OATP1B3, BCRP (ABCG2), P-glycoprotein (ABCB1)/MRP substrate status from a SECOND AGENCY (US label 1e48220f87b6f5cd.txt names no transporter; a failed source is not a finished search — take UK eMC LIVAZO SmPC or EMA) plus transporter literature. Re-run (do not trust) the OATP1B1 PubMed leads PMIDs 17460607, 15159445, 29666154, 37137718, 21884024, 23703578. Sato efflux ratios MDR1 26 / BCRP 10.0 are one in-vitro line in hand.
- Step 3: a MEASURED logD at pH 7.4 (Sato 0.39 is ACD-calculated, excluded); primary or curated DB citing one, licence verified.
- Step 4: resolve Parvez ref 104 (expected Sato 2021); Ose 2010 and Kanamitsu 2017 total brain-to-plasma ratios kept as total.
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a yes/no/unsettled finding; create the record at docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md with a "Waived pass" paragraph at its head quoting the owner's 8 December choice word for word (as 9.68's waived pass is flagged) and marking which sections were made on Fable vs under the waiver; draft bib entries (sato2021translational already in docs/references.bib ~line 2929); bring the finding to the owner. Do NOT rule question 34/35/37/38; edit no rule, config, decision row or code.

---

## STOP — model switched (2026-12-08, continuation round 4)

I resumed on Opus 5.5 (claude-opus-5-5), the waiver's model per my initial system prompt, and my first steps were
orientation reading only: the brief (P9_pitavastatin_bbb_evidence.md), this progress log, the queue README with its
State sections, and owner_answers_1208.md (D6 and the waiver section). Before reading any source or writing to the
record file, a system notice switched this session to Opus 4.8 (claude-opus-4-8). The 8 December waiver names Opus 5.5
and nothing else ("Finish P5, P9 and P7 on Opus 5.5 as waived passes ..."), and this task directs: "If during the work
a system notice switches you to another model (Opus 4.8 among them), stop the same way at once." So I stopped at once
on Opus 4.8.

Nothing was read, measured, or interpreted into a finding on Opus 4.8 this round. No record file was created this round
(the record docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md still does not exist). This stop note is the
only change made this round; steps 1 and 2a (made on Fable 5.2) and all earlier notes remain on disk unchanged.

### Owed next steps are UNCHANGED. The next round, on Opus 5.5 (the waiver's model) or on Fable if the owner so directs, starts at the continuation of step 2:
- Finish step 2: pitavastatin OATP1B1/OATP1B3, BCRP (ABCG2), P-glycoprotein (ABCB1)/MRP substrate status from a SECOND AGENCY (US label 1e48220f87b6f5cd.txt names no transporter; a failed source is not a finished search — take UK eMC LIVAZO SmPC or EMA) plus transporter literature. Re-run (do not trust) the OATP1B1 PubMed leads PMIDs 17460607, 15159445, 29666154, 37137718, 21884024, 23703578. Sato efflux ratios MDR1 26 / BCRP 10.0 are one in-vitro line in hand.
- Step 3: a MEASURED logD at pH 7.4 (Sato 0.39 is ACD-calculated, excluded); primary or curated DB citing one, licence verified.
- Step 4: resolve Parvez ref 104 (expected Sato 2021); Ose 2010 and Kanamitsu 2017 total brain-to-plasma ratios kept as total.
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a yes/no/unsettled finding; create the record at docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md with a "Waived pass" paragraph at its head quoting the owner's 8 December choice word for word (as 9.68's waived pass is flagged) and marking which sections were made on Fable vs under the waiver; draft bib entries (sato2021translational already in docs/references.bib ~line 2929); bring the finding to the owner. Do NOT rule question 34/35/37/38; edit no rule, config, decision row or code.

---

## STOP — model switched (2026-12-08, continuation round 5)

I resumed on Opus 5.5 (claude-opus-5-5), the waiver's model per my initial system prompt, and my first steps were
orientation reading only: this progress log and the brief (P9_pitavastatin_bbb_evidence.md). Before reading any source
or writing to the record file, a system notice switched this session to Opus 4.8 (claude-opus-4-8). The 8 December
waiver names Opus 5.5 and nothing else ("Finish P5, P9 and P7 on Opus 5.5 as waived passes ..."), and this task
directs: "If during the work a system notice switches you to another model (Opus 4.8 among them), stop the same way at
once." So I stopped at once on Opus 4.8.

Nothing was read, measured, or interpreted into a finding on Opus 4.8 this round. No record file was created this round
(the record docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md still does not exist). This stop note is the
only change made this round; steps 1 and 2a (made on Fable 5.2) and all earlier notes remain on disk unchanged.

### Owed next steps are UNCHANGED. The next round, on Opus 5.5 (the waiver's model) or on Fable if the owner so directs, starts at the continuation of step 2:
- Finish step 2: pitavastatin OATP1B1/OATP1B3, BCRP (ABCG2), P-glycoprotein (ABCB1)/MRP substrate status from a SECOND AGENCY (US label 1e48220f87b6f5cd.txt names no transporter; a failed source is not a finished search — take UK eMC LIVAZO SmPC or EMA) plus transporter literature. Re-run (do not trust) the OATP1B1 PubMed leads PMIDs 17460607, 15159445, 29666154, 37137718, 21884024, 23703578. Sato efflux ratios MDR1 26 / BCRP 10.0 are one in-vitro line in hand.
- Step 3: a MEASURED logD at pH 7.4 (Sato 0.39 is ACD-calculated, excluded); primary or curated DB citing one, licence verified.
- Step 4: resolve Parvez ref 104 (expected Sato 2021); Ose 2010 and Kanamitsu 2017 total brain-to-plasma ratios kept as total.
- Then weigh unbound 0.242 (<1, net efflux) + CSF 0.129 + dual MDR1/BCRP efflux + total ratios + measured logD into a yes/no/unsettled finding; create the record at docs/records/2026-12/pitavastatin_bbb_evidence_2026-12-08.md with a "Waived pass" paragraph at its head quoting the owner's 8 December choice word for word (as 9.68's waived pass is flagged) and marking which sections were made on Fable vs under the waiver; draft bib entries (sato2021translational already in docs/references.bib ~line 2929); bring the finding to the owner. Do NOT rule question 34/35/37/38; edit no rule, config, decision row or code.
