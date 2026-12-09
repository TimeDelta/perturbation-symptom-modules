# Redirect audit of pages saved by experiments/read_public_page.py before the fix of commit cdd1a49 (27 November 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `reader_redirect_audit/audit_summary_final.md`. An
> engineering audit, not research (CLAUDE.md, "Models": running a measurement script is engineering): which pages
> `experiments/read_public_page.py` saved before the fix of commit `cdd1a49` were reached through a redirect, and
> whether the fixed reader would refuse them. The folder does not record which model ran it. Finished: part 3 settled
> every address, and the summary ends "No further page needs action". No independent check exists.
>
> Filed in the folder `reader_redirect_audit_2026-11-27/`: the three audit scripts and their three JSONL result sets,
> and the part 3 tally. Not copied: two empty summary files; the pages the audit walked through the fixed reader
> (`walked_pages/`) and the one-page live check of the fixed reader's redirect handling (scratch
> `reader_redirect_live_check/`), listed in `reader_redirect_audit_2026-11-27_pages_manifest.tsv`. The JSONL lines
> name saved records by their scratch paths (`/tmp/claude-0/...`), which name the session's working copy of those
> pages; the four page bodies the summary names were deleted on 27 November 2026.

Three passes over every saved record (scratchpad and data/) that has no `redirects` field, i.e. was read by the reader
before it followed redirects itself:

- part 1 (`audit_results.jsonl`): 1,175 addresses, HEAD without following redirects; stopped at the 30-minute background
  limit.
- part 2 (`audit_results_part2.jsonl`): 480 of 556 remaining addresses; stopped at the two-hour background limit.
- part 3 (`audit_results_part3.jsonl`, script `audit_saved_pages_for_redirects_part3.py`): the 76 part 2 never reached and
  the 61 with no settled answer (www.ebi.ac.uk answers HEAD with 500, so a GET without following redirects; 429/503 retried
  with backoff), plus one record saved since: 138 addresses, every one answered 200.

Result over all 1,692 addresses: 1,656 answered 200; 33 redirected at the first hop (26 doi.org, 2 docs.openalex.org,
2 support.unpaywall.org, 1 each cowles.yale.edu, tga.gov.au, www.medsafe.govt.nz); 3 answer 403 now (api.github.com, rate
limit, not a redirect). Of the 33 redirects, the fixed reader would refuse 4, each because the target's robots file
disallows it:

- https://cowles.yale.edu/sites/default/files/files/pub/d00/d0003-r.pdf -> a cowles.yale.edu search page
  (item15_pages/classics/afa4d1ab2ea37592.html)
- https://doi.org/10.1038/nature01478, https://doi.org/10.1038/22321, https://doi.org/10.1038/sj.onc.1207838 ->
  www.nature.com/articles/... (g_alpha_9_99/batch5_pages/not_read_fetched_past_robots_by_redirect/)

All four bodies were deleted earlier on 27 November 2026; their records and deletion notes are kept (checked again after
part 3). The other 29 redirects lead to pages the fixed reader reads. No further page needs action.
