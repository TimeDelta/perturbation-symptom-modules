# Adversarial check of the Crossref licence verdicts (8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The adversarial check of the verdicts of
> `licence_recheck_crossref_2026-12-08.md`, on Opus 5.5 (`claude-opus-5-5`) at the owner's word, 8 December 2026;
> finished. It found no mismatch with the rule in the 626 saved Crossref records, in `crossref_licences.json` or in
> the draft's sections 1 to 7, and six points of handling (section 5). Nothing in it is applied. Its scripts and
> outputs are filed under `licence_recheck_crossref_2026-12-08/check_tools/`; the Crossref records it read are listed
> in `licence_recheck_crossref_2026-12-08_pages_manifest.tsv` and not filed. The filing note of
> `licence_recheck_crossref_2026-12-08.md` says what is applied (nothing), which questions to the owner are open, and
> where each scratch path named here is filed.

**Status: scratch record of a read-only Opus pass, 8 December 2026.** Run on Opus by the owner's instruction of 8
December 2026. Nothing in the repository was edited. The check scripts are in `check_tools/` beside this file and were
written without reading the fetch stage's or the draft stage's scripts.

**Rule applied** (CLAUDE.md, "A licence is verified", as ruled 8 December 2026): a `message.license` entry of
content-version "vor" or "unspecified" whose start date has passed on 8 December 2026 verifies the work's licence
alone; "tdm" does not; "am" does not verify the version of record; any other kind does not. Where a "vor" entry is in
force it is the one used. A partial start date would count as in force only once the last day it could name has passed
(none occurs).

## 1. The saved Crossref records against the rule (all 626)

Script: `check_tools/check_crossref_verdicts.py`, output `check_tools/my_verdicts.json`.

- Files: 626 pages, each with its sidecar; every page's SHA-256 matches its sidecar and its file name; every sidecar
  says HTTP 200 and names its own page. No stray or orphan file.
- Identity: for all 626, the DOI decoded from the address requested equals the record's `message.DOI` exactly. No
  redirect to another DOI, no alias relation (`is-alias-of`, `has-alias`, `is-identical-to`), no case difference.
- Start dates: every licence entry has a full year-month-day start, and its `date-time` and `timestamp` agree with
  its `date-parts`. No verifying entry ("vor" or "unspecified") starts after 8 December 2026, so "not yet in force"
  is 0.
- My verdicts: verified 360 (336 on "vor", 24 on "unspecified"); "tdm" only 131; no licence entry 128; other kinds
  only 7 (6 "stm-asf"; 1 "stm-asf" + "tdm"); "am" only 0. The 3 records holding "am" also hold an in-force "vor"
  entry, and "vor" is the one used. No record holds both an in-force "vor" and an in-force "unspecified" entry, so
  the case "vor ignored in favour of unspecified" cannot arise in this set.
- One record holds two in-force "vor" entries naming different licences: 10.1085/jgp.201812297 (Lynagh et al. 2020,
  J Gen Physiol): http://www.rupress.org/terms/ from 2020-01-17 and https://creativecommons.org/licenses/by-nc-sa/4.0/
  from 2020-08-03. The rule as ruled does not say which of two in-force "vor" entries is used; the fetch stage used
  the later, and the draft discloses both (its row 1119 and section 3.1.9) and leaves it unsettled. Not a mismatch;
  noted because the choice of the later entry is the fetch stage's convention, not the owner's ruling.

## 2. My verdicts against `crossref_licences.json`

Script: `check_tools/compare_with_fetch_json.py`. Checked per DOI: the address (`api.crossref.org/works/` + the DOI
quoted with `safe="/"`), the saved file and that no two DOIs share one, the SHA-256, the record's DOI, its type, the
list of licence entries (address and content-version), each entry's start date, the kinds present, the verdict, and the
entry used; and the four totals.

**Mismatches: 0.** All 626 verdicts, all 360 entries used (address, content-version, start date) and the totals
(360 / 131 / 128 / 7) agree. The one record with two in-force "vor" entries (above) is flagged in the JSON too
(`other_entries_in_force`, `in_force_entries_name_different_licences`).

## 3. My verdicts against the draft record `licence_recheck_crossref_2026-12-08.md`

Scripts: `check_tools/check_draft.py` (output `check_tools/draft_check.json`), plus the short checks named below.

- **Section 7 (626 rows):** DOI, record address, saved file, SHA-256 and verdict agree for every row; no saved record
  is missing from it. **0 mismatches.**
- **Section 2 (1525 rows):** for every row with one DOI, the "Crossref" cell (licence address, content-version, start
  date; or "tdm only" with the exact set of addresses; or "no licence entry"; or the "stm-asf" kinds) and the "New
  state" cell agree with my verdict. Every VERIFIED row (580 "vor", 40 "unspecified") sits on a record my script
  verifies, with the same kind; every "tdm entry only", "no licence entry" and "stm-asf" row sits on a record of that
  verdict; no row marked "DOI not fetched" has a saved record (checked case-insensitively). **0 mismatches.** Rows on a
  verifying record that stay unchanged: 19 already verified, 9 code or data licences, 9 supplements, 10 about the
  accepted manuscript, 1 disputed paper (3.1.2); see section 5 below for three of them.
- **Section 2.1 (8 collective passages):** every work's cell agrees with my verdict, and each passage's count
  ("6 of 10", "14 of 27", "3 of 59" with 50 not fetched, "8 of 18", "7 of 22" with 8 not fetched) is what my verdicts
  give; 37 distinct works verified, 58 DOIs not fetched, as sections 1 and 6 say. **0 mismatches.**
- **Section 1 (summary):** 360 / 131 / 128 / 7; 336 "vor" and 24 "unspecified"; 242 Creative Commons and 118 publisher
  pages (Wiley 62, Elsevier 22, Springer or Springer Nature 18, OUP 7, ACS 3, PNAS 2, one each Cambridge, ACM, Karger,
  Company of Biologists); 18 entries naming a text-and-data-mining page; 33 starts earlier than the Creative Commons
  version named (21 J Neurosci, 9 PLOS, 3 others); places 640 / 255 / 213 / 13 of 1121; 620 VERIFIED plus 8 partly.
  All recomputed and **all agree.**
- **Section 3:** every DOI, saved file, licence address and start date in 3.1.1 to 3.2.6 matches the records,
  including 3.2.4's six dates in order. **0 mismatches.**
- **Section 5 (proposed text):** 579 units carry a Crossref address. In every one the address names a saved,
  verifying record, and the stated entry (address, "version-of-record" or "unspecified-version", start date) and saved
  file agree with it; the hand-checked forms of 5.5 (9.91; 9.97's three JBC entries; 9.123's ten verified keys with
  kind and date, four tdm-only and two with no entry) agree too. All 628 changed rows have text; the 15 unchanged rows
  named inside 5.4 and 5.5 blocks are named as staying unverified. Each of the 285 bullets of 5.1 is a VERIFIED row or
  2.1 work of its own file block, at the line the row gives. **0 mismatches.**
- **Fetch log:** `fetch_records.jsonl` holds 638 requests: 626 HTTP 200 and 12 HTTP 429 retried once, which matches
  `requests_made` and the draft's account.

## 4. The five checks the brief names

| Check | Result |
|---|---|
| A "tdm"-only or "am"-only record counted as verified | None. 131 "tdm"-only records, all "tdm only" in the JSON, in section 7 and on every row; no "am"-only record exists; the 3 records with "am" also hold an in-force "vor" entry, which is the one used. The 7 "stm-asf" records are not counted as verified. |
| A start date after 8 December 2026 counted as in force | None exists. The latest verifying start is 2026-12-07 (10.1038/s41598-026-62819-2, Sci Rep, CC BY 4.0, "vor", delay 139 days, deposited 7 December 2026), in force one day, correctly counted (row 1364). All starts are full dates whose `date-time` and `timestamp` agree. |
| A saved record belonging to another DOI (redirect, typo, capitalisation) | None. For all 626 records `message.DOI` equals the DOI requested, exactly; no alias relation. 108 rows' DOIs are written with capitals in the repository and in lowercase in the draft (Crossref's form); DOIs are case-insensitive and the record is the same. |
| A "vor" entry ignored in favour of "unspecified" | Cannot occur in this set: no record holds both kinds in force. The 24 "unspecified" verdicts are on records with no "vor" entry. |
| A table row whose DOI does not match its work | None found. Every row's Work cell names an author family name and a year (within one) of the record, apart from typographic variants (U+2010 hyphen in Lasky-Su, curly apostrophe in D'Arrigo, Crossref's "Kjäixquist" for Kjällquist, a group author for the CTT Lancet paper, Karger's 2008 online year for Borgå 1978), each read by eye and matching by title; 66 bib keys whose word is not in the title are abbreviations (iuphar, gof, ret, kgdh, lof...), read by eye. Against the repository at `666599cc`: 719 rows have the DOI within three lines of the cited line (or in the bib entry), 247 elsewhere in the file, 262 not in the file (the place names the work without it); of those, 93 have no author name within three lines either; the 6 read by eye (exploration_queue.md:273 "PNAS 1981"; label_source_review.md:1069 and :4769 "the article"; preregistration.md:2938 "The article itself"; item_level_trial_effects progress:177 by PMID 23569381; research_summary.md:381 "two source tables", which label_source_review.md L954-955 names as Lombardo and Benet) all name the work the row assigns. The other 87 were not read by hand. Separately, 29 rows whose cited line names other DOIs but not the row's were read by author name on the line; each line names the work its row assigns (3 are SICI DOIs my regex cut at "<"). |

## 5. Points to report (verdicts right; handling or labelling to look at)

These are not mismatches with the rule; each is where the draft's handling of a correct verdict could mislead or is
uneven, and none is settled here.

1. **An earlier reading of Crossref is labelled a second source that agrees (20 VERIFIED rows).** Rows 101, 102, 103,
   546, 732, 733, 734, 739, 740, 752, 761, 768, 774, 780, 787, 793, 798, 866, 876, 887 say "second source: agrees" where
   the recorded "second source" is a previous reading of the same Crossref record (for example row 101:
   "`diel2006gbetagamma` note: 'Crossref's record gives creativecommons.org/licenses/by/4.0/ ...'"; rows 732-740: "Crossref
   record (saved c5a8fe3673543275.txt)"; rows 752-887: "Crossref vor entry, URL http://onlinelibrary.wiley.com/
   termsAndConditions#vor" for 10.1002/prot.22786). That is the same source read twice, not an independent one, so
   "agrees" overstates the support. Suggest "earlier Crossref reading: same entry; second source: none recorded" or the
   like.
2. **Row 37 covers two works with one DOI.** `docs/development_sessions.md:495` names Zou et al. 2025
   (doi:10.1208/s12248-025-01035-8) "with its correction doi:10.1208/s12248-026-01256-5"; the row carries only the
   article's DOI, and the 5.1 addition for that file names only the article. The correction's own record verifies it as
   well ("vor", https://www.springernature.com/gp/researchers/text-and-data-mining, from 2026-05-28, saved
   `775efd928f056202.txt`, used at rows 67 and 1003), but it is not named for this place.
3. **Uneven treatment of a place about another version or a supplement.** Nine supplement places and ten
   accepted-manuscript places (Gado 2025) are left unchanged because the article's entry does not reach them, but:
   - row 6 (`docs/data_sources.md:47`, Work "Cholesterol Treatment Trialists' Collaboration, Lancet 2026 (statin-placebo
     trials; web appendix)") is VERIFIED; the 5.4 text does say "the web appendix's own terms are not reached by it";
   - row 1371 (`docs/references.bib:17880`, Polyanskiy and Wu 2024): the place is about the prepublication copy read,
     whose front page says "personal use only. Not for redistribution", yet it is VERIFIED on the published monograph's
     "unspecified" entry https://www.cambridge.org/core/terms (from 2025-01-09);
   - row 538 (Yen et al. 2024, read as the PMC author manuscript) is VERIFIED on a "vor" entry naming Springer Nature's
     text-and-data-mining page, the same kind of entry on which the Gado accepted-manuscript places stay unchanged.
   Each verdict on the article is right; whether these places are about the article or about the copy read is the
   question to settle.
4. **Two in-force "vor" entries (10.1085/jgp.201812297, row 1119).** The rule does not say which is used; the fetch
   stage used the later (CC BY-NC-SA 4.0 from 2020-08-03) over http://www.rupress.org/terms/ (from 2020-01-17).
   Disclosed in 3.1.9; noted because the choice is a convention of the pass, not of the ruling.
5. **Form only.** 5.4 and 5.5 name no saved file where 5.1 to 5.3 do (section 7 maps each DOI to its file). The draft
   and its proposed text spell 108 DOIs in lowercase where the repository writes capitals.
6. **Preprints.** Two bioRxiv records (10.64898/2026.06.02.729708, 10.64898/2026.03.11.711222; type posted-content)
   verify on "vor" entries at rows 901, 902, 938, 939, 1441, 1442; each agrees with the bioRxiv licence field already
   recorded. The rule speaks of "a published work"; whether a posted preprint's entry counts is for the owner, if it is
   in doubt.

## 6. Files

- `check_tools/check_crossref_verdicts.py` -> `check_tools/my_verdicts.json` (my verdict per saved record)
- `check_tools/compare_with_fetch_json.py` (against `crossref_licences.json`)
- `check_tools/check_draft.py` -> `check_tools/draft_check.json` (sections 7, 2, 2.1, 5)
- `check_tools/check_places.py` -> `check_tools/places_check.json`; `check_tools/check_place_names.py`;
  `check_tools/check_doi_transcription.py` (rows against the repository at `666599cc`, read by `git show` only)
- `check_tools/check_second_source.py` (second-source labels)
- Progress log: `check_verdicts.progress.md`
