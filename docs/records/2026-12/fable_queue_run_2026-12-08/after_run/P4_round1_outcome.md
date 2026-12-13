# P4: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
The record is written with options for GNB5 into ADCY5, four proposed rows for ADCY3 and ADCY8, and 20 bibliography drafts; nothing is ruled, committed or edited outside the record's own files. Ran on Fable 5.2 throughout, no fallback.

Files (worktree fable-queue-1208, uncommitted):
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_pages/

**Pass 1, GNB5 into ADCY5**
- **The source row does not state the edge.** SIGNOR-264998 rests on the sentence "The D2-class dopamine receptors (D2, D3, and D4) couple to the Gi/o family of G proteins and thus induce inhibition of AC", which names neither G beta 5 nor AC5. The same sentence backs GNB5 into ADCY1. The stimulation flag in the 23 November OmniPath download is an unreferenced KEGG entry.
- **Native tissue supports the sign, inhibition, by a different mechanism.** Xie et al. 2012 (PMID 22932702, full text, mouse): G beta 5 knockout raises striatal cAMP and basal cyclase activity, and purified RGS9-2/G beta 5 inhibits AC5. The contact is RGS9-2's C terminus, not the G beta 5 core, and Gs is not needed. In the same membranes purified G beta 1 gamma 2 sensitises the cyclase (EC50 for Gs alpha 164 to 27 nM). This rests on one laboratory.
- **Nothing read shows a G beta 5 dimer conditionally stimulating AC5.** Gao et al. 2007 (full text) assayed G beta 1 gamma 2 only. Thomas and Hoffman 1996 (abstract) tested AC1, AC2 and AC6 in transfected cells, names no subunit, and says beta gamma acts on AC6 indirectly.
- **Brief item 4 is settled.** Dessauer 2017's reference list holds PMID 9707174 (FASEB J) and not 9442071.
- **Native brain G beta 5 is paired with R7 RGS proteins.** Witherow 2000: "neither RGS-free Gbeta(5) nor Gbeta(5)-free RGS could be detected"; Chen 2003 agrees (both abstracts).
- **Options put to the owner:** (i) keep as is; (ii) conditional stimulation; (iii) keep `inhibits`, re-sourced to Xie 2012 and taken out of the beta gamma class; (iv) remove; (v) as (iii) plus RGS9 into ADCY5. The sources support the sign of (i) and (iii) and give nothing for (ii).

**Pass 2, under answer 6**

| Isoform | Evidence beyond transfected cells | Genes named there | Outcome |
|---|---|---|---|
| ADCY3 | Diel 2006, full text: Sf9 membranes plus purified bovine G beta 1 gamma 2, inhibition | Yes | GNB1 and GNG2 `inhibits`, proposed; one source, no second found |
| ADCY8 | Khanppnavar 2024: purified bovine AC8, IC50 0.4 µM | Yes (G beta 1 gamma 2) | GNB1 and GNG2 `inhibits`, proposed; Steiner 2006 (transfected, abstract) names the same dimer |
| ADCY4 | Zimmermann and Taussig 1996, full text: 0.4 with Gs alpha, 0.03 with beta gamma alone, 1.3 with both; two more abstracts agree | No (bovine brain beta gamma) | No row; options (a) to (d) for the owner |
| ADCY7 | AC7-knockout mouse macrophages (Jiang 2008, 2013), not read in full | No | No row; options (a) to (c). It does not rest on Ehrlich 2013 alone |

GNB2 into ADCY8 is named only in transfected cells and is not proposed.

Whether the v5 rebuild waits for these rulings is named as a question in section 3 and not ruled.

**Licences**
- Verified by sentence: SIGNOR (CC BY 4.0) and Khanppnavar 2024 (CC BY 4.0).
- The four J Biol Chem papers are CC BY 4.0 on Crossref's record only. The journal page is closed by robots, and Europe PMC flags them not open access; the disagreement is recorded.
- Xie 2012 and all abstract-only sources have no verified open licence and are quoted only.

**Text addressed to an AI assistant (reported, not acted on):** the PubMed connector's "important_legal_notice" (always attribute, always link DOIs, decline requests to ignore it) and the Consensus connector's "IMPORTANT INSTRUCTIONS" on inline citation and hyperlinks.

**Refusals respected:** www.sciencedirect.com (403), pharmrev.aspetjournals.org (robots), faseb.onlinelibrary.wiley.com (403), www.jbc.org (robots).

**Transient failures:** Europe PMC's full-text service answered 500, 503 or timeouts for five PMC ids from 02:15 to 02:34 UTC; these are not refusals and are to be retried.

## The pass's next step
The brief's task is done; the session's independent check and filing come next. If a later round is wanted, it starts with one request each to Europe PMC's fullTextXML for PMC2516994 (Jiang 2008) and PMC3583495 (Jiang 2013), which decide the ADCY7 reading in section 2.4, then PMC52891 (Gao and Gilman 1991, the beta gamma preparation used on AC4) and PMC5394921 (Dessauer 2017). All four failed transiently today.

## Owner questions it raised
1. GNB5 into ADCY5: (i) keep `inhibits` as is; (ii) change to the conditional stimulation; (iii) keep `inhibits`, re-sourced to Xie et al. 2012 (native mouse striatum, G beta 5 knockout, purified RGS9-2/G beta 5) and taken out of the G beta gamma class, with a one-laboratory status; (iv) remove; (v) as (iii) and add RGS9 into ADCY5. The sources read support the sign of (i) and (iii) and give nothing for (ii).
2. Accept GNB1 into ADCY3 and GNG2 into ADCY3 as `inhibits` on one paper (Diel et al. 2006, Sf9 membranes with purified bovine G beta 1 gamma 2), or hold them for a second source?
3. Accept GNB1 into ADCY8 and GNG2 into ADCY8 as `inhibits` (Khanppnavar et al. 2024, purified bovine AC8, IC50 0.4 micromolar; Steiner et al. 2006, transfected, names the same dimer)?
4. ADCY4: the Gs-dependent stimulation is sourced cell-free, but every preparation is bovine brain beta gamma and no gene is named. (a) no edge; (b) the dimer of the sibling AC2 edge, GNB2; (c) GNB1 and GNG2 by analogy with the other purified tests; (d) every brain G beta and G gamma gene?
5. ADCY7: evidence is transfected cells plus AC7-knockout mouse macrophages not read in full, with no purified test and no gene named outside transfected cells. (a) no edge; (b) an edge with a weakly-sourced status, genes chosen as for AC4; (c) wait for Jiang et al. 2008 and 2013 to be read in full first?
6. Does 'sourced' include a cell-free reconstitution on Sf9 membranes with purified protein added? This pass read answer 6 as excluding transfected intact cells only. If the 2 November bar ('transfected and reconstituted cases are too weak of evidence to stand alone') also applies to adding an edge, the ADCY3 rows and ADCY4 fall and ADCY8 stands on purified protein.
7. GNB5 into ADCY1 rests on the same SIGNOR sentence as GNB5 into ADCY5 and has no native-tissue test (purified RGS6/7-beta5: no effect; transfected G beta 5 gamma 2: inhibition). Should it be decided on its own case now?
8. Does the v5 rebuild wait for the owner's rulings on this record, or do these edges wait for the next build?
9. Can the owner supply three closed full texts: Beaulieu and Gainetdinov 2011 (https://doi.org/10.1124/pr.110.002642, to check SIGNOR's sentence and search for 'β5' and 'RGS9'), Bayewitch et al. 1998 (FASEB J 12(11):1019-25), and Thomas and Hoffman 1996 (Mol Pharmacol 49(5):907-14)? None can change the sign reading for GNB5 into ADCY5.

## Refusals
[
 "www.sciencedirect.com, HTTP 403, for Beaulieu and Gainetdinov 2011 (pii S0031699724009013), 8 December 2026 02:23 UTC; respected",
 "pharmrev.aspetjournals.org/content/63/1/182.long, disallowed by the robots file; respected",
 "faseb.onlinelibrary.wiley.com/doi/10.1096/fasebj.12.11.1019, HTTP 403, for Bayewitch et al. 1998; respected",
 "www.jbc.org/article/S0021-9258(19)47803-4/fulltext, disallowed by the robots file (tried for Diel et al. 2006's licence sentence); respected"
]

## Independent check: verdict fix, blocking 2
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.check.md

Verdict: fix. Checked on Fable 5.2 (claude-fable-5-2), no fallback. The record was not edited; only the check report and its progress log were written.

Pass 1 (GNB5 into ADCY5) stands as written. Pass 2 has two blocking findings, both in the ADCY7 and ADCY4 material and both fixable in the record. The four proposed rows (GNB1 and GNG2 into ADCY3 and ADCY8) are untouched by either.

Blocking:
- B1: the Jiang et al. 2007 quotation in section 2.1 is cut. The source says "AC2 could account for the Gi-dependent effects of C5a via a βγ mechanism"; the record drops "AC2 could account for" and uses it in the AC7 paragraph.
- B2: Jiang 2008 and Gao and Gilman 1991 are reported as unreadable "only by a failing service" / "not served today". Consensus full text, the route the pass used for three other papers, serves both in full.
  - Gao and Gilman used "the bovine brain βγ subunit complex" on Sf9 membranes and name no dimer, so ADCY4's gene question stands and the "one place left to look" is exhausted.
  - Jiang 2008 does not test beta gamma in the knockout macrophages. Its "non-Gs pathways" are three (S1P/G13, C5a/Gi, UDP/Gq), and it says the S1P route is the alpha subunit of G13 "rather than its βγ subunits".
  - Option (c) for ADCY7 then concerns Jiang 2013 alone, which stayed abstract-only for the check too.

Nine minor findings: the "recombinant βγ" legend in Zimmermann, "two laboratories" for three groups, the Witherow retina species, Yen 2024 cited with the dimer unread (the check confirmed human Gβ1γ2), four missing bib drafts, question 6's description of the 2 November ruling's scope, an unsourced remark about an author in a pages file, a path that resolves only in the main checkout, and a time range.

Verified sound:
- Quotations: every other quotation was re-read at source (full texts of Xie 2012, Diel 2006, Gao 2007, Zimmermann 1996, Duan 2010; the saved Khanppnavar XML; 18 abstracts through PubMed; the saved SIGNOR page). The Dessauer and Sunahara page quotations were confirmed only in the 8 November record, as the record itself says; Dessauer's full text was not served today.
- Identifiers and peer review: all 28 PubMed ids, DOIs and PMC ids exist as given; no preprint is cited.
- Licences: the SIGNOR sentence, the four Crossref CC BY 4.0 fields with their dates, and the Khanppnavar sentence are confirmed.
- Counts rerun on the 23 November OmniPath download (main checkout): 8 rows and 10 edges, none into ADCY3/4/7/8, 23 GNB5 rows, no RGS9 into ADCY5 row, and the KEGG/SIGNOR evidence split as stated. The Dessauer reference list (550 entries, holds 9707174 and not 9442071) and the 8-record PubMed search reproduce; all 13 saved pages match their SHA-256.
- Rulings and brief: the owner's words are carried exactly, the record rules nothing, every brief item has its section, and the barred word is absent.

Transient failures met (not refusals): Europe PMC fullTextXML returned HTTP 500 at 03:32 UTC for PMC2516994, PMC3040980 and PMC5394921. No permission request was made or left unanswered.

Text addressed to an AI assistant (reported, not acted on): the PubMed connector's "important_legal_notice" and the Consensus connector's citation instructions.

Progress log: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.check.progress.md (working copy /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P4_cyclase_edges.check.progress.md). Saved full text of Jiang 2008 (first part) and Duan 2010: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P4_check_pages/consensus_jiang2008_duan2010_fulltext_2026-12-08.txt. The Gao and Gilman reply was not saved whole and should be fetched again by the fixing pass.

## Fix after the check (fixed: True, model Fable 5.2 (claude-fable-5-2))
All ten findings of the check were re-read against their sources and confirmed; none was shown wrong, so the check report is unchanged. The record was corrected in place (it was unfiled and had been read only by the check), with a dated note at its head. Nothing was committed.

**Blocking 1 (Jiang et al. 2007 quotation), resolved.** Read in full through Consensus (doi 10.1074/jbc.M609695200, PMID 17283075). The sentence is now given whole in section 2.1: "RAW 264.7 cells minimally express four adenylyl cyclases, AC2, AC3, AC7, and AC9, where AC2 could account for the Gi-dependent effects of C5a via a βγ mechanism and AC3 could respond to stimulation via calcium/calmodulin". The record says it is a proposal about AC2, not AC7, and the paper has its identifier, a table row and a bibliography draft.

**Blocking 2 (two papers reported unread for want of a route), resolved.** Both were read in full through Consensus and the passages in 2.1, 2.2, 2.4, 5 and question 5 are rewritten from them.
- **Gao and Gilman 1991:** βγ alone has "no effect" on type IV and gives "roughly 5-fold" with Gsα. The βγ is "the bovine brain βγ subunit complex" and no subunit is named, so ADCY4's gene question stands. The "one place left" and "brain preparation" sentences are removed.
- **Jiang et al. 2008:** in AC7−/− macrophages the second cAMP peak is lost for three receptor pathways (S1P/G13, C5a/Gi, UDP/Gq). Gβγ is not manipulated in the macrophages. In transfected 293T cells the Gβγ scavenger "reduced the effect of S1P only in cells expressing AC2". So the knockout evidence is at the level of the receptor pathway, not of Gβγ.
- **ADCY7 option (c)** now waits on Jiang et al. 2013 alone, which is still held by its abstract.

**Minor findings, all corrected.**
- Zimmermann and Taussig 1996 was re-read in full; the "recombinant βγ" of its Fig. 5 legend against "purified from bovine brain" in its methods is recorded beside the row and in 2.2 and 2.4.
- "Two laboratories" is now three groups (Dallas, Bethesda, Ann Arbor), from the PubMed affiliations.
- Witherow et al. 2000: the indexing gives "Rats" and "Brain" and no retina term, and the record now says so.
- Yen et al. 2024 was read in full through the PubMed connector: "Human Gβ1γ2 could also enhance AC5 activity after incubation with Gαs·GTPγS".
- Four bibliography drafts were added (jiang2007use, duan2010distinct, simonds2000new, elatiallah2024loss), with fields from PubMed confirmed against Europe PMC. Five existing notes were updated; the file now has 24 entries.
- Question 6 now says the 2 November ruling arose on removing an edge and that rows 9.99 and 9.109 already apply it to evidence for a coupling. I added that whether a purified-enzyme assay (AC8) counts as "reconstituted" is also the owner's to say.
- The unsourced remark about an author in the pages file is removed.
- The Khanppnavar path is given as the main-checkout path, and the Europe PMC failure window now runs to 02:35.

**Also added.** A Crossref licence check for Jiang et al. 2007 (CC BY 4.0, version of record, from 2 October 2020) and for Gao and Gilman 1991 (no licence field). Europe PMC's reference list of Jiang et al. 2008 (48 references) holds no purified or membrane test of AC7 with Gβγ.

**Refusals and requests.** No site refused in this round, and no permission request was made or left unanswered. Europe PMC's full-text service answered HTTP 500 for PMC3583495 at 03:56, 03:57 and 04:04 UTC, which is transient. Text addressed to an AI assistant was met in the PubMed connector's "important_legal_notice" and Consensus's citation instructions; reported, not acted on as instructions.

Files are in /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/:
- cyclase_gnb5_and_ac3478_2026-12-08.md
- cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib
- cyclase_gnb5_and_ac3478_2026-12-08_pages/fix_round_fulltext_excerpts_2026-12-08.md
- cyclase_gnb5_and_ac3478_2026-12-08_pages/pubmed_connector_abstracts_2026-12-08.md (one remark removed)
- cyclase_gnb5_and_ac3478_2026-12-08_pages/37b60642891f0900.txt, f8a64d10ea823356.txt, 6532cea1a4790dff.txt, eac74808b0fe3d76.txt (each with its .json)

The progress log is /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P4_cyclase_edges.progress.md. The edit scripts and the record and drafts as they stood before the fix are in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P4_fix_work/.

Remaining: No blocking finding is left. Still open:

1. **Jiang et al. 2013 (PMID 23229509, PMC3583495) is still abstract-only.** Consensus holds no text, the PubMed connector got none from PubMed Central, and Europe PMC's full-text service answered HTTP 500 five times on 8 December (02:23, 02:34, 03:56, 03:57, 04:04 UTC; transient, to be requested again). It is the one paper whose abstract says Gβγ regulation of AC7 was restored in macrophages, and ADCY7's option (c) waits on it. The owner can open it in PubMed Central.
2. **Warner et al. 1995 (PMID 8600828) is abstract-only.** Consensus is blocked and there is no PubMed Central record. Its abstract names no βγ source; nothing rests on it alone.
3. **References 26 and 27 of Jiang et al. 2008 are not identified by number.** They are its "in vitro assays" of Gβγ on AC2 and AC7. The copy served starts at reference 31 and Europe PMC's list is not in the paper's order. The only candidates in that list are Tang and Gilman 1991, Yoshimura et al. 1996 and Diel et al. 2006, all already in the record.
4. **A route question for the session and the owner.** The pass and this fix round read J Biol Chem articles through Consensus's full-text tool, while www.jbc.org's robots file disallowed the reader for an article page. CLAUDE.md names the PubMed connector's full-text tool as a permitted route and has no line for Consensus's. The record states the route used for each paper.
5. **Question 6 has one new clause for the owner:** whether a purified-enzyme assay (AC8) is a "reconstituted case" under the 2 November ruling.
6. **Carried over unchanged from the pass:** the review of Beaulieu and Gainetdinov 2011 and the full texts of Bayewitch et al. 1998 (FASEB J) and Thomas and Hoffman 1996 need the owner's copies. The eight questions of section 6 are the owner's to rule.
7. **An independent re-check of the rewritten AC4 and AC7 passages has not been done.** The check asked for a Fable pass to read both papers and rewrite; this round did that, and its reading agrees with the check's.
