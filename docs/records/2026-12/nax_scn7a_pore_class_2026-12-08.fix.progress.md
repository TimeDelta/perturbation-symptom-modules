# Progress log: applying the check's minor findings to `nax_scn7a_pore_class_2026-12-08.md`

Model stated by the system prompt: Fable 5.2 (`claude-fable-5-2`), a Fable model. 8 December 2026.

- Step 0. Read the check report (`nax_scn7a_pore_class_2026-12-08.check.md`): nine minor findings, 3.1 to 3.9, nothing
  blocking. No earlier fix log existed. Copied the record and its saved-pages folder as they stood (record 57,366
  bytes) to the scratch folder `fable_queue_1208/P3_round2_prefix/`. No rows CSV or bib-draft file exists beside the
  record (the bib drafts are inside the record). Next: read the record whole.
- Step 1. Read the record whole (645 lines). Next: re-check each finding against the saved pages.
- Step 2. Finding 3.1 re-checked in the saved PDF `nax_scn7a_pore_class_2026-12-08_pages/44df0f63523f6263.pdf` (my own
  `pdftotext`, kept in scratch `fable_queue_1208/P3_fix_work/salgado_raw.txt`): "holding current" occurs 0 times;
  "holding" occurs only as "holding voltage"; "resting" occurs once as a word, of Nav1.9 ("near the resting potential
  of MNCs"). No comparison of holding current or resting potential between shRNA and scramble cells. Finding is real.
- Step 3. Finding 3.2: the "driving force" passage is in the PDF as the record quotes it (Discussion); Hiyama 2013's
  "opened fully at a physiological [Na+]o" is already quoted in the record's 2.4. Finding is real (wording of the flag).
- Step 4. Finding 3.3 re-checked in the saved XML `51afbe5f26349de8.txt` (tags stripped): the 140 to 130 mM sentence
  follows "disappeared rapidly when [Na+]o was returned to the basal level ([Na+]o = 140 mM)"; "outward" occurs 0
  times; no "holding current", "baseline" or "steady-state" in the text. So the paper reports no response to the step
  down and does not isolate a standing current at 140 mM. Finding is real.
- Step 5. Finding 3.4: "functions as an Na channel" occurs 0 times in the Matsumoto XML and the Noland XML and once in
  the Hiyama 2024 XML `26829bb4aaaca831.txt` ("These results further support our notion that Nax itself functions as
  an Na channel that is sensitive to increases in [Na+]o."). Noland XML `b0789f1605c116e4.txt`, Discussion: "This
  finding challenges prior suggestions that NaX is Na+-selective18 and confirms a key role for the DIII-lysine in NaV
  channels32." (18 and 32 are reference superscripts). Finding is real.
- Step 6. Finding 3.9 (part): "Noland", "Payandeh" and "2022" each occur 0 times in the Hiyama 2024 XML. Dropped
  superscripts confirmed: "above 150 mM5,17,18, where"; "leak channel in vivo13, future". Next: the Correction's legend
  (3.5) through the PubMed connector; the Crossref page (3.6); the HPA path (3.8); Grob and Hiyama 2002 routes, the
  item37a row (3.9).
- Step 7. Finding 3.5: the Correction (PMC4456422, PMID 26042603, doi 10.1371/journal.pone.0130107) re-read through
  the PubMed connector's full-text tool, 8 December 2026. Text returned: "S4 Fig is incorrect. Please view the correct
  S4 Fig below. The publisher apologizes for the error." and the legend "... containing the median preoptic nucleus
  (MnPO) (A) and median eminence (B) ... Neither rat nor mouse MnPO was negative for Na_x_ (A). On the other hand, the
  median eminence was clearly stained with both antibodies (B)." As the check quotes it. Finding is real. (No saved
  copy: the connector returns text to the session only.)
- Step 8. Finding 3.6: the check's saved Crossref page (scratch `P3_check_work/pages/c5a8fe3673543275.txt`) re-read;
  SHA-256 recomputed, c5a8fe36...4ee9, matches. Its `license` list has one entry: content-version "vor", start
  2024-06-06, delay-in-days 248, URL https://creativecommons.org/licenses/by-nc-sa/4.0/. Copied with its sidecar into
  the record's pages folder (the sidecar's `saved_as` still names the scratch path it was first saved to). Finding real.
- Step 9. Finding 3.8: `data/raw/hpa/rna_single_nuclei_cluster_type/` does not exist in the worktree; the zip is in
  the main checkout `/home/user/perturbation-symptom-modules/data/raw/hpa/rna_single_nuclei_cluster_type/`, dated 23
  November 2026, SHA-256 recomputed b24e46d4...0edf, as the record gives. Finding is real.
- Step 10. Finding 3.9, the row: line 273 of `docs/records/2026-11/item37a_pass_check_2026-11-28.md` in the worktree
  reads "| Nax's own subunit composition | UniProt Q01118 | none (Guide has no entry; Noland 2022 not read) | **one
  source** |". Real.
- Step 11. Finding 3.9, routes. Grob et al. 2004: PubMed connector full-text tool for PMC6729411 returned no text
  ("PMC sent no full text for PMC6729411 ... Some publishers do not let PMC give out their full text as XML"), abstract
  returned and agrees with the record's two quotations. Second route, Europe PMC full-text XML
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6729411/fullTextXML` with `experiments/read_public_page.py`:
  HTTP 500 at 2026-12-08T06:45:46Z and again at 06:47:05Z (transient, not a refusal; same answer as for the 2023 paper
  of the same journal; core record gives isOpenAccess N). Full text stays unread; a later retry is open.
  Hiyama et al. 2002: PubMed metadata through the connector (PMID 11992118): doi 10.1038/nn0602-856, Nat Neurosci
  5(6):511-2, "[Abstract not available]", no PMCID. Europe PMC core record read with the reader at
  2026-12-08T06:45:25Z, saved `nax_scn7a_pore_class_2026-12-08_pages/39b67b94f3a47097.txt` (SHA-256
  39b67b94f3a470972913a4d9069c16fdf2a27731fa6d3479f4f8fc29d83a28c7): pages 511-512, no abstract, no PMCID, inEPMC N,
  inPMC N, isOpenAccess N, the one full-text link "Subscription required" at the DOI. So no open full text exists by
  either index; the publisher's page was not requested (subscription). Next: apply the edits to the record.
- Step 12. Applied 27 uniquely-anchored replacements to the record (script in scratch
  `fable_queue_1208/P3_fix_work/apply.py`; each anchor asserted to occur once) answering 3.1 to 3.9, then one wording
  fix to my own new bullet in 2.1 after checking the Matsumoto XML ("holding current" and "outward" occur nowhere;
  "Cells were voltage clamped at -60 mV"). Checked for my inserted statements: the saved core records of Hiyama 2013,
  Tremblay 2011 and Gautron 2001 each give pmcid none, isOpenAccess N, inEPMC N; the abstract of Salgado-Mozo 2023 in
  `69aa8fa3f595fe29.txt` carries "a cell-autonomous increase in Na+ conductance", the knockdown and "in the low
  millimolar range" and not the reversal potential, solutions, steps, tetrodotoxin concentration or the astrocyte
  sentence. Noland's reference 18 is Matsumoto et al. 2015 (saved XML reference list).
- Step 13. Appended the section "Corrections after the check (8 December 2026)" to the record: one row per finding
  with what was re-read. No finding disputed, so no line was added to the check report. The banned word does not
  occur in the record; bold markers pair. Two pages added to the pages folder: `c5a8fe3673543275.txt` (+ sidecar,
  copied from the check's scratch) and `39b67b94f3a47097.txt` (+ sidecar).
- Done. Still open, for the session and the owner (not faults of the record): the question of section 7.3 ((c) or
  (b)); whether the author-site PDF is within the refusal rule; the licence of Salgado-Mozo 2023 stays unverified on a
  licence sentence; Europe PMC full-text XML for PMC6729411 (Grob 2004) answered HTTP 500 twice, a later retry is
  open; the corrected S4 Fig image was not examined. No permission request went unanswered. No text addressed to an AI
  assistant beyond the PubMed connector's standing attribution notice.
