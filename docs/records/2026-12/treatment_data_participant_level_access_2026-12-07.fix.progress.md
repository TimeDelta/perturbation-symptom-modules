# Fix after verification round 1: progress log (8 December 2026)

Record: `treatment_data_participant_level_access_2026-12-07.md`. Report acted on: `treatment_data_participant_level_access_2026-12-07.recheck.md`.

- Step 0. Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.
- Step 1. Copied the record and its companion files as they stood to
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4-G2_round2_prefix/`
  before any edit. Next: read the record's sections 0, 3.1, 3.5, 10, 12, 14, the Files section and the report.
- Step 2. Read the report and the record's sections 0, 3.1, 10, 12, 14 and Files. Seven findings: B1 (blocking) and six minor.
- Step 3. Minor 1 checked: counted the robots answers in every reader record under `_pages` (70 json files before this step; I miscounted 71 at first). "none
  served, which the protocol treats as no restriction" on nda.nih.gov (27), www.reginfo.gov (5), s3.amazonaws.com (2);
  the other records carry no robots note (file served, page allowed). Finding is right. `check_pages/e/` is empty
  (minor 4 right).
- Step 4. B1 re-read at the source, 8 December 2026 07:57 UTC, `PYTHONPATH=. python experiments/read_public_page.py`:
  `https://grants.nih.gov/news-events/nih-extramural-nexus-news/2025/05/protecting-human-genomic-data-when-developing-generative-artificial-intelligence-tools-and-applications`
  HTTP 200, read, no visitor check. Saved `_pages/fix_pages/a877c781b965d81f.html` (SHA-256
  a877c781b965d81fa2fba8a890441d0ce30ba7a25a9cdf4ccdb5023f84b6b26a). Also copied the recheck's own copy of 07:25 UTC to
  `_pages/fix_pages/ced6286ae9050b4b.html` (+ record; SHA-256 ced6286a... matches). The two differ only in
  Cloudflare's per-request e-mail obfuscation and script parameters; the article text is identical. Dated "May 22,
  2025". Quotation as the report gives it is on the page word for word (the title is in curly quotation marks, and is
  a link to `https://grants.nih.gov/grants/guide/notice-files/NOT-OD-25-081.html`). "March 28" does not occur on the
  page (minor 3 right). No text addressed to an assistant. I also fetched grants.nih.gov/robots.txt once with curl to
  see its rules (a robots file, which the reader requests itself); it has a "User-agent: *" block.
  Next: try NIH's other publications linked from the item ("Other Resources") for the notice's own sentence.
- Step 5. Two further NIH publications, linked from the news item under "Other Resources", read with the shell reader
  at 07:57 UTC for the notice's own sentence: `https://sharing.nih.gov/accessing-data/accessing-genomic-data/using-genomic-data-responsibly`
  (no robots file served; 301 to `https://grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/accessing-data/using-genomic-data`,
  200; saved `_pages/fix_pages/3f663f8e9980f015.html`) and `https://osp.od.nih.gov/policies/artificial-intelligence/`
  (200; saved `_pages/fix_pages/2bdbcaa1e0e12b1d.html`). Neither mentions NOT-OD-25-081 nor "generative" in connection
  with controlled-access data (the second names only NOT-OD-23-149, on peer review). So the notice's own sentence and
  its release date remain unverified; the notice's own address was not requested (visitor check of 7 December stands).
- Step 6. Minor 6 checked: the owner's sentence is the whole of the owner's message of 2026-12-07T15:28:42Z in the
  session transcript (`/root/.claude/projects/-home-user-perturbation-symptom-modules/bb4ac276-....jsonl`), word for word.
  Next: edit the record by anchored replacement (12.1, 12.2, 14 q3 and q5, header, 3.1 mark, 10 mark, Files, new
  corrections section).
- Step 7. Record edited by uniquely-anchored replacement (script
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S4_G2_fix_apply.py`,
  every anchor asserted to occur once). Applied: B1 (12.1 gains the news item, quotation, both saved copies; block
  quotation kept and flagged; second point on models and parameters; question 5 narrowed; question 3 names "human
  genomic data"); minor 1 (three hosts without a robots file); minor 2 (reginfo.gov named as OMB's clearance site;
  question 3 names both steps); minor 3 (release date flagged); minor 4 (Files: a/ to d/, e/ empty, fix_pages/ added);
  minor 5 (header defines the unnumbered mark; section 10 marked G2-4); minor 6 (header says where the owner's
  sentence is from). New last section "Corrections after the check (8 December 2026)" lists each. No finding disputed,
  so no line added to the report.
- Step 8. Checks after the edit: the news item's quotation as written in the record is found word for word in both
  saved copies (script comparison after whitespace normalisation); the four `fix_pages` files searched for text
  addressed to an assistant: none ("NIH Websites Are Changing" notice to all readers on the three grants.nih.gov
  pages; not acted on); the barred word does not occur in the record; long lines are table rows only.
- Done. Still open for the owner or a browser: the notice's own sentence and release date; whether the notice reaches
  the archive's clinical ratings; the two route questions in question 3. No permission request was made; none unanswered.
