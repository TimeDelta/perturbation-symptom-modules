# Fix pass 12 December 2026 (Fable 5.2) progress log

- Step 0 (12 Dec 2026): model checked, system prompt names Fable 5.2. Task: fix B1-B4 in the block "Added 12 December 2026 (rounds 14 and 15, on Fable 5.2)" only. Next: locate the block and the sentences each finding names.
- Step 1: read the block's headings and sections 9.1-9.3, 0, O10-O12, 12.1-12.3 (lines 571-1022 of the record). Checked each finding against its source by script:
  - B1 confirmed: saved openFDA response data/raw/public_pages/fable_2026-12-08_p5/f882392ec581fbf9.txt (pages_index.tsv line 277, generic name "sodium oxybate", requested 2026-12-08T02:43:01Z, brands Lumryz and Xyrem in the response) holds the sentence naming "GHB dehydrogenase", "succinic semialdehyde dehydrogenase" and "a transhydrogenase"; ENZ in fetch_sources.py (line 21) has no dehydrogenase word; CSV row 186 reads `none named`, `unknown`, "none read". The Xyrem EMA entry holds two sentences, neither naming a clearing enzyme.
  - B2 confirmed: ema_extract.jsonl has read=true for nine of the seventeen `none` medications; apomorphine (brand "kynmobi") is read=false, status 404; ziconotide (Prialt) read=true with an empty sentence list.
  - B3 confirmed: configs/drug_clearing_enzymes.csv has twelve False rows with reason "no direction stated" (the twelve pairs of O10 other than tramadol) and two tramadol rows with the reason "the enzyme forms the active compound, or the row is about more enzyme: the sign of a clearance edge would be wrong". So thirteen pairs over fourteen rows.
  - B4 confirmed in the pass's log: line 409 ("each batch-F row is re-verified against its saved abstract before it is built on"), line 416 ("not written, not re-verified"), line 446 (round 9 lists batch-F sentence views as MODEL-UNCERTAIN). I did not read the batch-F abstracts.
  - A side check of whether the pattern gap hid sentences in other labels was tried and dropped: the extract file does not carry the saved paths, and the check is outside the four findings. Stated in the block as owed, not done.
  Next: apply the edits by anchored replacement, lines 571 onward only.
- Step 2: applied 19 anchored replacements to the block (script in the session scratchpad, each anchor required to occur exactly once inside the block; text above line 571 written back unchanged). Each correction is marked "(Corrected 12 December 2026, fix pass on Fable 5.2 ...)" where it stands:
  - opening of the block: a dated note listing the four corrections and saying the block no longer matches the rounds' copy word for word in those passages.
  - B1: 9.2 (sweep sentence; family group nine -> ten with hydroxybutyrate; "name no enzyme" three -> two; a correction paragraph quoting the label sentence with its saved path; a route bullet; "Family-level attributions" nine -> ten), O11 (nine -> ten, list, option (b), a note), 12.2 item 6 (search and extraction rerun owed), new 12.2 item 12 (CSV line 186 wrong, not corrected here).
  - B2: 9.3 (ten -> nine, apomorphine's 404 stated as a failed route with the second source owed, ziconotide's empty extract), O12 (apomorphine bullet), 12.2 item 5.
  - B3: O10 (twelve rows "no direction stated", tramadol's two rows with the builder's own reason quoted; tramadol bullet says option (a) would reverse a committed exclusion).
  - B4: 9.1, 12.2 item 1, 12.3 (rounds 1-7 row): reading unverified and model-uncertain.
  Not done, and said so in the block: the CSV row, the hydroxybutyrate literature search, the extraction rerun, any second source for apomorphine, any re-verification of batch F. No commit.
  Next: final check of the edited lines, then return.
- Step 3: rewrapped the over-long lines the fix added (words unchanged); 14 correction markers present, none above line 571. Done; returning.
