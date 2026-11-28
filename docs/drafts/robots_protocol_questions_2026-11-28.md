# Robots questions left by the page reader's fixes of 28 November 2026

Status: a draft for the owner. Read on Fable on 28 November 2026. An independent quote check of its 51 quotations
against the saved copies, the repository's records and the installed standard library found two faults, both
corrected on commit and marked "(corrected on commit)" below: words in the 404 row given as the owner's that are the
session's prose in row 9.19, and a claim that the reader's handling of 429 is the same as Google's, which the saved
Google page does not support. Nothing here is ruled, and the reader's code is unchanged: the commits that add this
draft do not touch `experiments/read_public_page.py`, which is the same at `f1f8d70` as at `7d0003c`, the commit the
pass read. Its saved pages and progress log are in
`data/raw/public_pages/fable_2026-11-28/robots_questions/` (`pages/`, `progress.md`), which git does not track; the
`pages/` paths below are relative to that folder. The check could not verify from disk: the robots file of
`www.guidetopharmacology.org` answering 404 (not saved, the reader saving a 200 only; it rests on the pass's progress
log), the p. D1455 quotation of `harding2026iuphar` (checked against its bib note only), the `webServices.jsp`
sentence (checked against `docs/label_source_review.md` section 42 only), "Unchanged in wording from 11 October"
(checked against the GtoPdb row of `docs/data_sources.md` only) and the 2 November answer of the download page (no
copy with its SHA-256 under `data/raw`).

Read on Fable, 28 November 2026. Code read at HEAD `7d0003c` (`experiments/read_public_page.py`). Every source below
was read in full text with `experiments/read_public_page.py`; saved copies are in `pages/` beside this report. No
paper is relied on, so no bib entry is written (`docs/references.bib` already holds `harding2026iuphar`, named in
part 2 as an existing route).

## Sources read

| Source | Read | Saved copy |
|---|---|---|
| RFC 9309, "Robots Exclusion Protocol", Koster, Illyes, Zeller, Sassman, September 2022, Standards Track. `https://www.rfc-editor.org/rfc/rfc9309.txt` | 2026-11-28T15:09:27Z, HTTP 200, 25,265 bytes, SHA-256 `f633915d...b207`, full text | `pages/f633915daaa15b94.txt` |
| Google, "How Google interprets the robots.txt specification". `https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt`, 301 to `https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec` | 2026-11-28T15:10:22Z, HTTP 200, 100,567 bytes, SHA-256 `5520dd51...8abd`, full text | `pages/5520dd512793526b.html` |
| GtoPdb `https://www.guidetopharmacology.org/download.jsp` (read once) | 2026-11-28T15:09:29Z, HTTP 200, no redirect, 62,103 bytes, SHA-256 `0ae10f29...8698` | `pages/0ae10f297aad36f3.html` |
| GtoPdb `https://www.guidetopharmacology.org/robots.txt` | 2026-11-28T15:09:47Z, HTTP 404, 762 bytes | not saved (the reader saves a 200 only) |
| GtoPdb `https://www.guidetopharmacology.org/about.jsp` | 2026-11-28T15:09:49Z, HTTP 200, 40,679 bytes, SHA-256 `ba49a56b...3074` | `pages/ba49a56bd6f5e998.html` |
| GtoPdb `https://www.guidetopharmacology.org/DATA/ligand_id_mapping.csv` | 2026-11-28T15:10:46Z, HTTP 200, text/csv, 2,620,944 bytes, SHA-256 `f3c4f271...17ce` | `pages/f3c4f271d05e8778.txt` |

Also read, local: the installed standard library's `urllib.robotparser.RobotFileParser.read` (Python 3.13.18).

## Part 1. RFC 9309 against the reader, case by case

### What the RFC says (all quotations from the saved text, full text read)

- Section 2.3.1.1: "If the crawler successfully downloads the robots.txt file, the crawler MUST follow the parseable
  rules."
- Section 2.3.1.2 (Redirects): "The crawlers SHOULD follow at least five consecutive redirects, even across
  authorities (for example, hosts in the case of HTTP)." "If a robots.txt file is reached within five consecutive
  redirects, the robots.txt file MUST be fetched, parsed, and its rules followed in the context of the initial
  authority." "If there are more than five consecutive redirects, crawlers MAY assume that the robots.txt file is
  unavailable."
- Section 2.3.1.3 ("Unavailable" Status): "For example, in the context of HTTP, such status codes are in the 400-499
  range." "If a server status code indicates that the robots.txt file is unavailable to the crawler, then the crawler
  MAY access any resources on the server."
- Section 2.3.1.4 ("Unreachable" Status): "If the robots.txt file is unreachable due to server or network errors,
  this means the robots.txt file is undefined and the crawler MUST assume complete disallow. For example, in the
  context of HTTP, server errors are identified by status codes in the 500-599 range." "If the robots.txt file is
  undefined for a reasonably long period of time (for example, 30 days), crawlers MAY assume that the robots.txt file
  is unavailable as defined in Section 2.3.1.3 or continue to use a cached copy."
- Section 2.3.1.5: "Crawlers MUST try to parse each line of the robots.txt file. Crawlers MUST use the parseable
  rules."
- Section 2.4: "Crawlers SHOULD NOT use the cached version for more than 24 hours, unless the robots.txt file is
  unreachable."
- Section 3: "The Robots Exclusion Protocol is not a substitute for valid content security measures."

**What the RFC does not say.** It names no individual 4xx code: 401, 403 and 429 do not appear anywhere in the text,
so all three fall under the "400-499 range" of 2.3.1.3. It says nothing on the scheme of a redirect target (https to
http), and it does not name a timeout; "network errors" in 2.3.1.4 is the nearest term.

### The cases

| Case | RFC 9309 | The reader at `7d0003c` | Stricter / looser | Decided by |
|---|---|---|---|---|
| Robots file redirects, 1 to 5 hops, across hosts | SHOULD follow at least five, across authorities; the file reached MUST be parsed and followed "in the context of the initial authority" (2.3.1.2) | `_request_robots_file` follows up to `MAXIMUM_ROBOTS_FILE_REDIRECTS = 5` hops (six requests), across hosts; the text reached is applied to the address first asked for | **Same** | the protocol; no ruling |
| More than five redirects | MAY assume unavailable, i.e. MAY access (2.3.1.2 with 2.3.1.3) | returns None, recorded "none served, which the protocol treats as no restriction"; the page is read | **Same** (takes the MAY) | the session's choice within the RFC's MAY; the 14 October ruling is about a missing file and does not name this case |
| Redirect off https (to http), or to any address `reason_address_is_not_requested` refuses | silent on scheme; the SHOULD-follow of 2.3.1.2 has no scheme exception | hop not requested, `RobotsFileRedirectNotRequested`, page left unread ("the robots file could not be requested") | **Stricter** in outcome (page unread). It also departs from the SHOULD by not following; a crawler that does not follow has no rules, and the RFC gives no outcome for that, so failing closed is the reading nearest 2.3.1.4 | an engineering choice of 28 November (commit for F1, wave 5); **no owner ruling**. On the three exempt hosts the page is read with the answer recorded (commit `afb90f9`), which rests on the owner's exempt-host rulings |
| 404 | "Unavailable": MAY access any resources (2.3.1.3) | cached as no rules; page read. No robots note is written in the record for a 404 (seen today on GtoPdb's download.jsp record) | **Same** | decision 9.19, closed 14 October 2026: the owner asked "can you please just try to route around that GtoPdb refusal and other refusals from now on? we've gotten part of GtoPdb before, right?", and the row records the session's finding that the earlier refusal "was this script's own policy and not the site's answer" (corrected on commit: the pass gave these last words as the owner's; in row 9.19 they are the session's prose); `--treat-missing-robots-as-refusal` keeps the stricter mode |
| 401 or 403 (and 400, 410, any 4xx but 404 and 429) | in the "400-499 range", so "Unavailable": MAY access (2.3.1.3). No special case for 401/403 | stored as None, recorded "none served, which the protocol treats as no restriction"; page read | **Same as the RFC. Looser than the installed standard library**, whose `RobotFileParser.read` sets `disallow_all` for 401/403 with the comment "If access to robot.txt has the status Unauthorized/Forbidden, then most likely this applies to the entire site" (a comment that cites no RFC section). Google agrees with the RFC: "Google's crawlers treat all 4xx errors, except 429, as if a valid robots.txt file didn't exist" (section "Handling of errors and HTTP status codes") | **not decided by the owner in terms.** Decision 9.19's words are about "a site that serves no robots file"; taking a 401/403 on the robots file as that case is the session's extension. In practice the page itself is the guard: a page that answers 401, 403 or 407 is a refusal (`CHALLENGE_STATUS_CODES`), and a redirect to a login form is a refusal |
| 429 | a 4xx, so "Unavailable": MAY access (2.3.1.3) | `RobotsFileNotKnown`; page not read now, reported `transient: true` (wait and retry the same address) | **Stricter than the RFC.** Google's page names 429 only as the exception in its 4xx row: 4xx "except 429"; "Don't use 401 and 403 status codes for limiting the crawl rate. The 4xx status codes, except 429, have no effect on crawl rate". It does not say what Google does on a 429, so it supports only that Google, like the reader, does not treat a 429 "as if a valid robots.txt file didn't exist", and not that Google waits and retries as the reader does (corrected on commit: the pass wrote "the same as Google's stated practice", which goes further than the saved page) | the not-reading is an engineering choice of 28 November (F4). The label "transient, not a refusal" follows the owner's ruling of 17 November 2026 ("429 and 503 status codes should not count as refusals"), which is about what to call the answer, not about whether to read the page |
| 5xx | "MUST assume complete disallow" (2.3.1.4) | `RobotsFileNotKnown`; page not read; 500 and 503 marked transient, 502/504 and others not marked | **Same** on reading. The RFC's 30-day relaxation ("MAY assume ... unavailable") is not implemented, which is stricter and harmless for a reader with no cache between runs | the protocol (a MUST); the transient label by the 17 November ruling and the item 37 section 13 reading for 500. **On the three exempt hosts the page is read** with "answered HTTP 5xx; read under the ruling of ...": that is looser than the RFC's MUST and rests on the owner's exempt-host rulings (22 and 27 October, 19-20 November), on the reading that a host read past a Disallow is read past unknown rules too. The rulings' own words cover a Disallow rule ("the robots file is still read and its answer recorded beside the page"); the extension to a 5xx is the session's |
| Timeout or other network failure on the robots file | "unreachable due to server or network errors": MUST assume complete disallow (2.3.1.4); Google: "timeouts ... is treated as a server error" | caught by the generic `except Exception` in `_robots_answer`: "the robots file could not be requested (...)", page unread | **Same** on reading. Two loose ends, neither a protocol matter: (a) the record is **not** marked `transient`, though a page's own timeout is, so a caller cannot tell it from a refusal; (b) the exempt hosts are **not** read in this case (the generic branch does not consult `robots_rule_exemption`), though they are read on a 5xx. The check report already lists (a) as left open | the protocol; (a) and (b) are engineering inconsistencies, no ruling needed unless the owner wants the exempt hosts read on a robots timeout as well |
| 200 with an HTML body instead of rules | "MUST try to parse each line" (2.3.1.5); Google: "if the content downloaded is HTML instead of robots.txt rules, Google will try to parse the content and extract rules" | `looks_like_robots_file` false, stored None, "none served", page read without parsing | **Slightly looser** than 2.3.1.5 in the letter: an HTML body that happened to carry Disallow lines would be ignored. A robots file that redirects to a login form lands here too (the wave-5 report lists it) | no ruling; engineering |

Further differences, none of them asked about but each visible in the same code:

- **User agents.** The reader requires the address to be allowed for five names at once (its own, `*`, `Claude-User`,
  `ClaudeBot`, `anthropic-ai`). The RFC asks a crawler to obey the group matching its own product token, else `*`
  (section 2.2.1). Stricter, by the project's own design.
- **Caching.** One robots file per host per process, never across runs: inside the RFC's 24 hours (2.4).
- **Enforcement.** RFC section 3 says the protocol "is not a substitute for valid content security measures", which
  is consistent with the owner's ruling of 26 October 2026 that a robots file is a convention and not access control.

### Summary of part 1

- Same as the protocol: redirects up to five hops, more than five, 404, 401/403, 5xx, timeout.
- Stricter than the protocol: 429 (RFC: may read; reader: wait), redirect off https (RFC silent; reader: unread),
  five user-agent names, no 30-day relaxation.
- Looser than the protocol: only on the three exempt hosts (read past a Disallow, a 5xx, a 429 and an unrequested
  robots redirect), each on an owner ruling; and the unparsed HTML body, marginally.
- Looser than the installed standard library, though not than the RFC: 401/403 on the robots file.
- The code's own citations of the RFC are accurate: the module comment's "as RFC 9309 (section 2.3.1.2) says a
  crawler should" matches the SHOULD; the docstring of `robots_file_of_host` reports the standard library's two
  comments correctly and says the reader is the stricter on 429. The module docstring's "A site that serves no robots
  file places no restriction, which is what the protocol says" is the RFC's "MAY access any resources", a permission
  and not a statement that no restriction exists; close enough, noted for precision.

## Part 2. GtoPdb's download.jsp on 28 November 2026

**It does not redirect to a login path today.** Read once with the reader at 2026-11-28T15:09:29Z:
`https://www.guidetopharmacology.org/download.jsp` answered **HTTP 200**, `text/html;charset=UTF-8`, 62,103 bytes, no
redirect (the record has no `redirects` key), page title "Download | IUPHAR/BPS Guide to PHARMACOLOGY". The host's
robots file answered HTTP 404, so nothing restricts the read. The page served is the download page itself, not the
login page: its only login element is the header's form pointing at `/login.jsp`.

**This contradicts `docs/label_source_review.md` section 41 as a statement about today.** Section 41 (2 November
2026): "The GtoPdb download page is now behind the login as well ... returns the login page". On 28 November the same
address returns the download page without a login. Section 41 is a dated record and stays true of its date; the
SHA-256 it gives (`bc800e56...`) has no saved copy under `data/raw`, so whether the 2 November answer was a redirect
to `/login.jsp` or a login form served at the address itself cannot be checked from disk.

**Does the route to the licence still work under the reader's login refusal?** Yes today, and better than on 2
November: the licence is now in the page's own Overview and not only in a login page's footer.

- Overview: "The Guide to PHARMACOLOGY database is licensed under the Open Data Commons Open Database License (ODbL)
  . Its contents are licensed under a Creative Commons Attribution-ShareAlike 4.0 International License".
- Footer: "This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License" (the
  sentence section 41 quoted).

If the address goes back to answering with a redirect to `/login.jsp`, the reader of 28 November refuses it
(`LOGIN_FORM_PATH`), and the footer route of 2 November would be closed. If the login form is served at the address
itself without a redirect, the reader still saves it (the gap the `LOGIN_FORM_PATH` comment names), and a pass would
have to notice that what it read is a login page.

**Alternative routes to the licence, none needing the login or the key:**

1. `https://www.guidetopharmacology.org/about.jsp`, the route `docs/data_sources.md` already rests on. Re-read today
   (HTTP 200, 40,679 bytes, SHA-256 `ba49a56b...3074`), section "License": "The Guide to PHARMACOLOGY database is
   licensed under the Open Data Commons Open Database License (ODbL) . Its contents are licensed under a Creative
   Commons Attribution-ShareAlike 4.0 International License". Unchanged in wording from 11 October and 2 November
   (the page is 802 bytes longer than on 2 November). Its banner: "GtoPdb now requires users to register to use the
   website."
2. The curators' paper, already in `docs/references.bib` as `harding2026iuphar` (PMID 41160876): its note quotes
   p. D1455, "All three resources are licensed under the Open Data Commons Open Database License (ODbL) ... and the
   contents are licensed under the Creative Commons Attribution ShareAlike 4.0 International (CC BY-SA 4.0)", read in
   full on Fable on 2 November 2026. Not re-read in this pass; cited from the repository's record.
3. `webServices.jsp`, which section 42 records as stating the same and "Our license specifies that use of GtoPdb data
   requires attribution" (read 2 November; not re-read today).
4. Not a route: the header of the data files. `ligand_id_mapping.csv` read today opens with
   `"# GtoPdb Version: 2026.3.1 - published: 2026-10-12"` and carries no licence line.

So the licence is verified today by two independent kinds of source (the provider's site, two pages; the provider's
paper), and the wording in `docs/data_sources.md` stands.

### A finding the question did not ask for: GtoPdb announces the end of keyless /DATA/ downloads

The download page read today carries a section "Coming Soon: Programmatic Access": "To enhance data security and
provide better audit trails, we will be updating how files are accessed programmatically. Direct links to data files
will no longer be available. All downloads will have to be authenticated." "Old URLs Deprecated: Links pointing
directly to files (e.g., /DATA/ligands.csv) will now return a 404 Not Found error. New Secure Endpoint: All downloads
must go through our secure service: /gtopdb-downloads. Authentication Required: Both browser users and automated
scripts must provide valid credentials." "You must pass the API Key in the GTP-API-Key HTTP header." The page's own
file links already point at `/gtopdb-downloads?file=...`.

- It is not yet in force for the old addresses: `https://www.guidetopharmacology.org/DATA/ligand_id_mapping.csv`
  answered HTTP 200 without a key at 15:10:46Z today (2,620,944 bytes, version line 2026.3.1 of 2026-10-12).
- It contradicts, as a statement about the near future, CLAUDE.md's "The data downloads under `/DATA/` need no key
  and are fetched by `scripts/fetch_raw_sources.sh` as before", and bears on the three fetches at
  `scripts/fetch_raw_sources.sh` lines 281-283 (`/DATA/interactions.csv`, `ligands.csv`, `ligand_id_mapping.csv`),
  which will answer 404 once the change lands.
- The new endpoint takes the same `GTP-API-Key` header as the REST API, but it is not under the REST API
  (`/services/`). CLAUDE.md's exception "covers the REST API on `www.guidetopharmacology.org` only", so whether the
  key may be used on `/gtopdb-downloads` is the owner's to rule. `/gtopdb-downloads` was not requested in this pass.

## For the owner

1. A robots file that answers 401 or 403: RFC 9309 (and Google) say the site may be read; Python's standard library
   refuses the whole site. The reader follows the RFC. Decision 9.19's words cover a missing file; do they cover this
   too, or should 401/403 on a robots file leave the page unread?
2. A robots file that answers 429: the RFC would let the page be read; the reader waits and retries. Stricter than
   the protocol. Google's page excepts 429 from the 4xx it treats as no robots file but does not say what Google does
   on a 429 (corrected on commit: the pass wrote "same as Google", which the saved page does not support). Keep?
3. The exempt hosts are read when their robots file answers 5xx or 429 or redirects off https, but not when it times
   out. Should a timeout be treated the same?
4. GtoPdb says keyless `/DATA/` downloads will stop and `/gtopdb-downloads` will need the API key. Does the key
   exception extend from the REST API to that endpoint? (Added on commit, from part 2.) The announcement bears on
   CLAUDE.md's sentence "The data downloads under `/DATA/` need no key and are fetched by
   `scripts/fetch_raw_sources.sh` as before", and on the three fetches at `scripts/fetch_raw_sources.sh` lines 281-283
   (`/DATA/interactions.csv`, `ligands.csv`, `ligand_id_mapping.csv`; the same lines at `7d0003c` and at `f1f8d70`),
   which will answer 404 once the change lands. It is not yet in force: `/DATA/ligand_id_mapping.csv` answered HTTP
   200 without a key on 28 November. CLAUDE.md is the owner's and is not edited here.

## Text addressed to an AI assistant

None found on any page read. The download page's instructions "For Script Users (curl, Python, wget etc.)" are the
provider's documentation for people writing scripts, not text addressed to an assistant; they were not acted on.

## Refusals and failures

None. `robots.txt` on `www.guidetopharmacology.org` answered 404, which is the host serving no robots file and not a
failed read. The IETF datatracker copy of the RFC was not needed, the RFC Editor's copy having been read in full.
