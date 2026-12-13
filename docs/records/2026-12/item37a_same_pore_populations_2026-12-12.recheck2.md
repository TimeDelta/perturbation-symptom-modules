# Second recheck of `item37a_same_pore_populations_2026-12-12.md` after its second fix pass (12 December 2026)

On claude-fable-5-2 (named by the system prompt; no reply was stopped). This recheck edited nothing but this report and
its log, `item37a_same_pore_populations_2026-12-12.recheck2.progress.md`. Nothing was requested from any site: every
check is against the record, its CSV, the build's `counts.json` and the saved pages of the pass
(`P1-SAMEPORE_pages`, `MECH2-SAMEPORE_pages` in the session's scratch folder `fable_queue_1212`).

**What the numbers are measured on.** As the record says: a scratch build of 6 December 2026 (commit `4fc91c9c`,
Human-GEM 2.0.1, Reactome release-98 exports of 4 December 2026), not a committed graph and not the v5 rebuild.

## Verdict

All three findings are met. **No finding is still blocking.** Two points are left for the session, neither blocking
(below).

## Finding 1 (substance): Storch et al. 2012's statement in the crossings and the range. Met.

- **The source.** `P1-SAMEPORE_pages/work/PMC3271006.plain.txt` holds, once, in the abstract and as the authors' own
  result: "by electrophysiological analysis TRPC1 was shown to form functional heteromeric, receptor-operated channel
  complexes with TRPC3, -4, -5, -6, and -7 indicating that TRPC1 proteins can co-assemble with all members of the
  TRPC subfamily". The record's quotation (used three times: tie-break 2, the section 4 row, and by content in
  section 6) is a substring of it after whitespace collapse.
- **(i) Section 4.** The crossing table now ends with the row "TRPC1/4 and TRPC1/5 with TRPC3/6/7 (TRPC1 with TRPC3,
  TRPC6, TRPC7)" on `RCT_3295579`, quoting Storch 2012, state "apart by ruling (37a (v)); against Hofmann 2002 and
  Bröker-Lai 2017", placed with the other "apart by ruling" rows. Tie-break 3's "Section 4 lists them all" now holds
  for every crossing the pass read.
- **(ii) The range.** The row "Every channel-forming statement read joins ... the ruled splits too" is 84 and names
  what it reopens, the split of TRPC1/4 and TRPC1/5 from TRPC3/6/7 included. 89 is unchanged. The bare-interaction
  figure is 81.
- **(iii) Where the lower end is carried.** 84 stands in: the head paragraph (as "from 85 to 84"); section 1 item 2
  ("from 84 or 89"); the section 3 heading; the range table; the "From 98" paragraph (which keeps "(85)" only as the
  step before "(84)"); the No. 48 paragraph ("between 84 and 98, or above"); section 8 ("53, 84, 89 and 92"); option
  A (b) ("89 or 84"). No "85" is left as a count anywhere else, and no "82".
- **(iv) Where the crossings come from.** Section 3 now reads "from Cui 2001, Tien 2013 and Storch 2012".
- **The arithmetic, recounted from the CSV.** The build's `counts.json` holds 98 strict populations and 56 at the
  reaction grain; the CSV holds the same 98 identifiers plus `nAChR_a9`, which the record says is counted in neither.
  From 98, with the CSV's populations: TWIK1, TREK, TASK and TRESK as one (95); TRPV1 with TRPV3 (94); Kv2, Kv3, Kv10
  and Kv11 as one (91); Kir4.1/5.1 with Kir2 (90); GABA_A-rho with GABA_A (89); K_ATP (88); ANO1 with ANO2 (87);
  alpha-7 with the heteromeric set (86); TRPC1/4 with TRPC1/5 (85); TRPC3/6/7 with them (84). Bare "Interacts with":
  Kv3.4 and Kv4 into the Kv set and P2X7 into P2X, three fewer (81). Each step matches the record.
- **Whether Storch 2012 holds a further crossing that would move 84.** The saved text was searched for a statement
  joining a TRPC population to another TRP population of the column (TRPV4, TRPV6, TRPP/PKD2) and holds none. Its
  one other statement of the kind, citing Strübing et al. 2003 ("heteromeric channel complexes consisting of
  TRPC4/5–3/6 can only assemble in the presence of TRPC1"), is the same bridge through TRPC1 and joins nothing new.
  84 stands on what was read.
- **The CSV.** Not changed (md5 `e4ea395a...`; git shows only the record modified). Its TRPC1/4 note already says
  "Storch 2012 ... has TRPC1 also with TRPC3, -6 and -7; Hofmann 2002 and Broeker-Lai 2017 do not", which agrees
  with the record.

## Finding 2 (mechanical): the jbc.org address of Seharaseyon et al. 2000. Met in the record.

- Section 11 keeps the address requested at 19:50 (`...S0021-9258(19)83275-0/fulltext`), says it went to another
  article's identifier, gives the paper's own (`www.jbc.org/article/S0021-9258(19)83278-7/fulltext`), and says that
  address was not requested and is disallowed as well. Section 6's row says the same in brief and points to
  section 11; "Not read" stands.
- Checked against the saved pages: the Europe PMC record for PMID 10837494 (`P1-SAMEPORE_pages/5f25b06abdef05d9.txt`,
  doi 10.1074/jbc.275.23.17561) links `jbc.org/article/S0021925819832787/pdf` three times; the saved robots file
  (`MECH2-SAMEPORE_pages/1efefe4420e0d8f9.txt`, requested 2026-12-12T21:29:47Z) has "User-agent: anthropic-ai" and
  "User-agent: ClaudeBot", each with "Disallow: /"; `experiments/read_public_page.py` checks both agents and needs
  every checked agent allowed. PubMed's identifier is attributed in the record to the check, which is right: no saved
  page of the pass holds it.
- **Left as it is, not blocking:** line 100 of the first pass's log (`.progress.md`) still gives the ...83275-0
  address. It is true as a log of what was requested at 19:50; what it lacks is that the identifier was another
  article's. The fix pass could not edit that file. The record's section 11 is the correction; a dated line added to
  that log by the session would close it.

## Finding 3 (mechanical): "five crossing rows ... between 98 and 89". Met.

Section 4 now reads "the eight unruled crossing rows are left as crossings for the owner ... the count carries them
as the difference between 98 and 89 (the five that cross two reactions take 98 to 93; TRPV1 with TRPV3 and the two Kv
rows take 93 to 89, section 3)". The table has eight rows marked "crossing, not joined"; the first five cross two
reactions (three K2P rows merging four families, minus 3; Kir, minus 1; GABA_A-rho, minus 1: 93) and the other three
lie inside one reaction (TRPV, minus 1; the two Kv rows merging four populations, minus 3: 89). Tie-break 3's "three
of the unruled crossings lie inside one reaction" agrees.

## For the session, not blocking

1. **TRPV1 with TRPV3: unruled crossing, or apart by ruling.** The fix pass raised it and left it. 37a (v) reads "the
   non-selective TRP reaction `RCT_3295579` is split into one node per co-assembled population ... with TRPC1/4 and
   TRPC1/5 two populations rather than one". Only the TRPC1/4, TRPC1/5 split is ruled by name. TRPV1 apart from
   TRPV3 and TRPC3/6/7 apart from the TRPC1 populations both come from the same sentence, so the record treats two
   like cases differently: the TRPC3/6/7 row is "apart by ruling (37a (v))" and the TRPV row is "crossing, not
   joined" on the pass's own boundary (tie-break 3). Read one way, both are ruled and "the ruled splits kept" is 90
   with seven unruled rows; read the other way, the ruling's own rule ("per co-assembled population") would join
   either pair on a source naming the co-assembly, and both are the pass's reading of which populations co-assemble.
   The ends of the range, 84 and 98, do not move under either reading; only 89 or 90 and "eight" or "seven" do. This
   is a reading of the owner's ruling, so it is a question for the sheet and not a correction a pass should make. A
   sentence beside the 89 row saying it is 90 if TRPV1/TRPV3 is taken as ruled would make the record complete on it.
2. **The first pass's log, line 100** (finding 2 above).

## What was not rechecked

The quotations of the other crossing rows (UniProt, Cui 2001, Tien 2013), the GTEx and HPA figures, and sections 5
and 7: the earlier checks covered them and the second fix pass did not touch them (the diff is 34 insertions and 15
deletions, all within the passages named above).
