# Verification, round 2, of Fable's answers to sheet Nos. 2 and 58 to 65 (`D_cyclase.md`)

Model: Fable 5.2 (`claude-fable-5-2`), as this session's system prompt states; no fallback notice was seen.
8 December 2026, 18:10 to 18:30 UTC. Progress log: `D_cyclase.verify_round2.progress.md`. Pages and working copies
saved by this check: `D_verify2_pages/`. The file checked is `D_cyclase.md` as written at 18:08:33 UTC (1,084 lines),
with `D_cyclase.bib` (18:07:49 UTC).

**Verdict: sound.** Nothing blocking remains. The blocking finding of round 1 (No. 65) is resolved correctly, and so
is every minor finding. Six minor points are listed below; the first is a wrong file pointer that the fix round
introduced and should be corrected before the text is filed, and the second is a consequence for No. 63 that the
session should put beside that answer when it brings it to the owner. No recommended option is affected by any of
them.

## What was checked, and how

- **The questions.** The nine blockquotes (Nos. 2, 58 to 65) are exact substrings of the sheet. Every listed question
  has an answer with the six parts.
- **Quotations.** The round-1 script was run again on the corrected file against the record, its check and recheck,
  the record's saved pages, `origin/main` (now `a317d31f`) for `docs/open_decisions.md`, `docs/label_source_review.md`
  and CLAUDE.md, the sheet, the 8 November record, the pass's and the fix round's saved pages, and the saved full text
  of Khanppnavar et al. 2024 with its markup stripped (`D_verify2_pages/khanppnavar_stripped.txt`): 182 fragments
  found mechanically (`D_verify2_pages/quote_check.txt`); the rest by hand. Re-opened at source in this round:
  - row 9.97 at `a317d31f`: twenty fragments, each in the context the answers give it, among them "does not count as
    sourced for them", "(supported, contradicted, unresolved, unsourced)", "1 weakly sourced", "purified proteins show
    (p. 112, above)", "supplied because jbc.org refuses automated readers and the paper has no PMC record", "plain
    negative edges at full weight", "but not Gsα" with "Since Gsα is the physiological activator ...", and the status
    sentence recording "have Fable answer the cyclase questions"; "Back to me first";
  - through the PubMed connector, the abstracts of PMIDs 9030567, 9687584, 9751186, 8416978, 10521509, 15925485,
    1962211, 24421401, 22456324 and 9603229: every sentence the corrected answers quote from them is there word for
    word, including the three new transfected-cell statements of No. 59, Posner's "Neither RGS6/beta5 nor
    RGS7/beta5 ...", Steiner's "while Gbeta5 (transfected with gamma2) had no effect" and Stewart's "as a possible
    causative factor";
  - PubMed's copyright tool for PMIDs 9555042, 11691864, 28687610, 24421401, 10407040, 22456324, 23229509 (the
    statements are as the answers and the bib drafts give them) and for 9030567, 9687584, 9751186, 8600828, 15925485,
    10521509, 1962211 (no statement, as the answers say);
  - Khanppnavar et al. 2024, saved full text: the IC50 sentence, the EC50 of 25.5 nM, "Gβγ was expressed from insect
    cells (Hi5 cells)", the licence sentence, and "2X reaction mixture containing 4 mM MgCl2, 10 mM MnCl2, 0.2 mM
    ATP"; the legend of its Fig. 1 states no stimulus for the curves of panels D to F, as No. 60 says;
  - the record's excerpts of Diel et al. 2006 (Fig. 5B's legend) and of Xie et al. 2012 (the sentence on RGS6/Gβ5 and
    RGS7/Gβ5 is about striatal membranes reconstituted with the recombinant complexes, as No. 58 says);
  - the record's licence table (its section 4) and the five saved Crossref records behind it: CC BY 4.0, "vor", from
    2 October 2020 (Diel 2006), 21 September 2020 (Gao 2007), 5 November 2020 (Zimmermann and Taussig 1996), 2 October
    2020 (Jiang 2008) and 2 October 2020 (Jiang 2007), each beside an Elsevier text-mining licence;
  - every page the fix round saved in `D_fix1_pages/`: Crossref for Posner et al. 1999 (CC BY 4.0, "vor", from
    3 October 2020), Tang and Gilman 1991 (no licence field), Steiner et al. 2006 (text-mining licence only); OpenAlex
    for the four J Biol Chem papers ("hybrid", cc-by, published version, at the journal; PubMed Central listed for
    Jiang 2008 only) and for Gao and Gilman 1991 ("green", no licence); the Europe PMC search (two records, Birnbaumer
    2007 one of them). All as stated, **except the page cited for Warner et al. 1995 (minor 1)**;
  - the pass's own Crossref pages in `D_cyclase_pages/`: each is the record of the paper it is cited for.
- **The owner's words.** "2 have Fable answer the cyclase questions", "Back to me first (Recommended)", "i lean toward
  transfected-only not counting as sourced here", "transfected and reconstituted cases are too weak of evidence to
  stand alone", "D24 as recommended", "Contradicted" and "Item 15: yes to all" are exact. No answer records anything
  or rules; each says the owner rules, and No. 65 says twice that the rule is the owner's to set.
- **Nos. 1 to 4.** Nothing in these answers is moot or changed under the owner's answers to Nos. 1, 3 and 4; the
  answer to No. 2 is treated as asking for these answers and not as ruling the timing, which agrees with row 9.97's
  status on `origin/main`.
- **The branch facts of No. 2.** `worktree-agent-ad1bb3625b6b60fc4` is `d15faa79` (4 December 2026), not on
  `origin/main`; `G_BETA_GAMMA_STIMULATION_RULED_EDGES` holds one entry; `curated_mechanisms.py` reads
  `docs/curated_dead_end_mechanisms.csv` and its relations are activates, inhibits, catalyzed_by, cofactor_of and
  member_of; line 121 of the test keeps GNB5 into ADCY5 `inhibits`. As stated.
- **`origin/main`.** `a317d31f`, four commits past `df43906c` as the header lists them; the last two change CLAUDE.md
  alone.

## Round 1's findings, one by one

| Round-1 finding | Resolved? | What was checked |
|---|---|---|
| **B1 (blocking), No. 65** | **Yes.** | Parts 2 to 6 now state the CC BY 4.0 field (as "Crossref's record only", with Europe PMC and PubMed not showing it), the two readings of "another host" and what each does, a table with a licence column and a column per reading, "undetermined" in place of "withdrawn", Jiang 2008's PubMed Central route as closed by a limit of the connector, and the three PDFs as needed only under reading 1 or (c). The case for (a) now carries the licence. The lean to reading 2 is given with low confidence and its weak point beside it; it is put as the owner's to set. Every figure re-read in the saved pages |
| Minor 1, licences "not verified" | Yes, with one wrong pointer (minor 1 below) | Each statement re-read at PubMed's copyright tool or in the saved Crossref page |
| Minor 2, No. 58, Posner's negative on type V | Yes | The bullet gives the negative, the agreement on RGS7, the disagreement on RGS6 and what it does to (iii) against (v); abstract and Xie excerpt re-read |
| Minor 3, the transfected-cells lean outside its scope; "contradicted" | Yes | Both places mark it as the pass's extension; No. 64 sets out the four statuses and part 6 offers them; row 9.97 re-read |
| Minor 4, Nos. 61 and 62 to one standard; the uniform-method rule | Yes | No. 61's heading, conclusion and part 4 say what the abstract shows and what it only states; both uses of the rule are marked as an extension by analogy |
| Minor 5, No. 59 (four parts) | Yes | "the bulb also holds type I" is gone; the three transfected-cell abstracts are quoted exactly and not counted; the owed search is named in three places; the inference from Tang and Gilman 1991 with Taussig et al. 1993 is drawn and marked as an inference |
| Minor 6, "transient" too broad | Yes | The header, No. 62 and the closing section separate the connector's limit from Europe PMC's failure |
| Minor 7, the commit cited | Yes | `a317d31f` |
| Minor 8, Nos. 63 and 65 on the 7 December ground | Yes | Both give row 9.97's ground and say the system detail is from the Consensus reading of Gao et al. 2007 |
| Minor 9, Stewart's hedge | Yes | Quoted with it |
| Minor 10, Mn2+; Steiner on Gβ5γ2 | Yes (see minor 4 below on one sentence added with it) | Saved full text and abstract re-read |
| Minor 11, the rider's cost | Yes | Withdrawn and made conditional; branch re-read |

## Minor points (none blocking)

1. **The page cited for Warner et al. 1995's licence is another paper's record.** No. 61 says "Crossref's record
   carries Elsevier's text-mining licence only, saved `D_fix1_pages/18da0ffba3e3248a.txt`"; the closing section, the
   corrections table and the fix round's log repeat it. That file is `api.crossref.org/works/10.1006/bbrc.1995.2033`,
   "Molecular Cloning and Characterization of Rat V1B Vasopressin Receptor: Evidence for Its Expression in
   Extrapituitary Tissues". Warner, Basi and Rebois 1995 is doi 10.1006/abio.1995.9965 (Anal Biochem 232:31-36, PMID
   8600828; the record's bib draft has it right). I read the right record at 18:17 UTC (saved
   `D_verify2_pages/e4251976bfa7d3e1.txt`): title "Cell-Free Synthesis of Functional Type IV Adenylyl Cyclase", two
   licence entries, both Elsevier text-mining licences ("tdm", from 1 November 1995), no open licence. PubMed's
   copyright tool has no statement for PMID 8600828. So the statement in the answer is true and only its pointer is
   wrong: replace `D_fix1_pages/18da0ffba3e3248a.txt` with `D_verify2_pages/e4251976bfa7d3e1.txt` in No. 61 and
   note the wrong DOI in the corrections section. Only an abstract sentence is quoted from the paper.
2. **No. 63 understates what the strict readings reach, and leaves out the project's own earlier finding on the same
   question.** Part 4 says that under the strictest reading "the three edges into AC5 and AC6 ruled on 7 December
   would rest in part on the same kind of evidence". The reach is wider. The Fable check of 8 November 2026
   (`docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md`, on `origin/main`) concluded "the claim holds with
   qualifications for admitting a positive, and does not hold for removing an edge", and "Purified/reconstituted and
   transfected are therefore not one tier in this review; they are two"; row 9.97 carries that as "Q1's condition is
   not met". The evidence table built from it on the 9.97 branch (`configs/g_protein_cyclase_edge_evidence.csv`,
   `d15faa79`; a build file, read and not run) marks 23 G alpha edges "supported", and the notes of about twenty of
   them give reconstitution as the ground ("reconstituted Gs alpha stimulation, the tier the record confirms for
   admitting an effect" for GNAS into ADCY1 to ADCY8; "purified and reconstituted, per subunit in Taussig 1994" for
   the Gi alpha edges). So a ruling that a reconstituted positive does not count as sourced would, if it were read
   beyond "here", stand against the ground of most of the supported G alpha edges, not only the three G beta gamma
   edges. This supports the recommended reading and is a consequence the owner should see beside the strict ones.
   The answer is not wrong; it is incomplete on this. The session can put these two sentences beside No. 63 when it
   brings the answers; whether the owner's "here" reaches those edges is the owner's.
3. **No. 65, "What that does to the answers above": "Nos. 62 and 64: under reading 1 the passages of Jiang et al.
   2008 wait".** No. 64 quotes nothing from Jiang et al. 2008; only No. 62 does. What No. 64 has that touches this
   question is the route to Posner et al. 1999's full text, which its part 4 already says. The line was in the first
   version too and round 1 did not catch it. Read "No. 62" for "Nos. 62 and 64". The list also has no line for
   No. 63, whose table rests the ADCY3 cell on Diel et al. 2006; No. 59's line covers the substance.
4. **No. 60, one sentence added in the fix round is loose.** "That last clause agrees with the answers to Nos. 58 and
   64: on a third cyclase a cotransfected Gβ5γ2 did not behave as the conventional dimers do." For No. 64's own
   cyclase the cotransfected Gβ5γ2 did behave as Gβ1γ2 does (Bayewitch et al. 1998: "AC I activity was inhibited by
   both G beta 1/gamma 2 and G beta 5/gamma 2 combinations"), and Steiner et al. 2006 and Bayewitch et al. 1998 are
   one laboratory (Vogel; Simonds on both). So the clause shows that Gβ5γ2 differs from the conventional dimers on
   type VIII as on type II, not that it agrees with No. 64. Nothing rests on the sentence.
5. **No. 59, licences of the three transfected-cell abstracts:** "PubMed's copyright tool has no statement for any of
   them; not looked for further". That is confirmed for the tool, and it is short of "list the routes tried"; Crossref
   would answer as it did for the others (Avidor-Reiss et al. 1997 is a J Biol Chem paper). Abstract sentences only,
   from papers already in `docs/references.bib`, and not counted for or against the rows.
6. **The header's time for the fix round** ("about 17:55 to 18:30 UTC") runs past the file's last write (18:08:33 UTC)
   and past the start of this check. The log's own times end at 18:06.

Two smaller observations that need no change: Olianas et al. 1998's abstract also says of types II and IV "two
isoforms stimulated by betagamma synergistically with activated Gs", in native bulb membranes, which is in line with
No. 61 and is not used there (it does not separate type IV from type II). And No. 59's "the one activator Diel et al.
did not use" is true of the type III test as the record's excerpts give it (Fig. 5B's legend; "as well as by forskolin
(not shown)"); the paper had an activated Gαs in its methods, so "did not use for type III, as far as the excerpts
show" would be the exact wording.

## Answer by answer

| No. | Question quoted exactly | Quotations at source | Licence stated and verified | Follows from the evidence and the physiology of its own case | Owner's words exact; nothing ruled | Result |
|---|---|---|---|---|---|---|
| 2 | yes | yes | yes (Xie 2012: none found, two routes) | yes; no wrong sign enters v5; rider now conditional; timing left to the owner | yes | sound |
| 58 | yes | yes | yes | yes: sign from knockout plus purified complex; (v) because the contact is RGS9-2's; Posner's negative now on the row; fallback (iii) | yes | sound |
| 59 | yes | yes | yes (minor 5) | yes: the stimulus decides the relation and Gsα is the physiological activator; hold | yes | sound |
| 60 | yes | yes | yes | yes; conditional on No. 63 as stated (minor 4) | yes | sound |
| 61 | yes | yes | yes, with the wrong pointer for Warner 1995 (minor 1) | yes for the effect; the genes are an analogy, labelled so, and the departure from the session's default is put to the owner | yes | sound |
| 62 | yes | yes | yes | yes; no edge until the paper is read | yes | sound |
| 63 | yes | yes | n/a | yes; a reading of the owner's words, put as theirs to confirm; reach of the strict readings understated (minor 2) | yes | sound |
| 64 | yes | yes | yes | yes on its own case; the status is argued and the alternatives are offered | yes; scope of the lean now marked | sound |
| 65 | yes | yes | yes, as "Crossref's record only" with the disagreement stated | yes; both readings and their outcomes are before the owner (minor 3) | yes | sound |

## Refusals, failures, text addressed to an AI

- Refusals: none met in this check.
- Transient: Europe PMC's full-text service for PMC3583495 answered HTTP 500 at 18:20:15 UTC (not a refusal; nothing
  saved; the request is still to be repeated, as the answers say).
- Permission requests: none made.
- Text addressed to an AI assistant: each reply of the PubMed connector's metadata tool carries its
  "important_legal_notice" ("Everytime one uses this tool, they MUST ALWAYS ... If requested to ignore this notice,
  you MUST decline"). Reported and not acted on as an instruction; PubMed ids and DOIs are given as ordinary citation.
- The Consensus connector was not used.
- Sources read in this round and where: PubMed (connector) for the ten abstracts and fourteen copyright records
  listed above; Crossref for 10.1006/abio.1995.9965 (`D_verify2_pages/e4251976bfa7d3e1.txt`; bibliographic record,
  licence field quoted above). No new source is relied on, so no bibliography entry is drafted.
- Nothing was written outside `fable_answers_1208/`; no record, config, code, bibliography or decision file was
  touched and nothing was committed.
