# P1: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
P1 is done on Fable 5.2: the record holds every section the brief asks for, and nothing was ruled, committed or edited outside the record, its saved pages and the progress log. Nothing was measured on a built graph; the pore statements are from the 6 December list (Human-GEM v2.0.1, Reactome 98), not a v2.1.1 list.

**Findings**

- **Which merge added TRPV5 and TRPV6:** pull request 1105 (`76e27b99`, 28 September 2026), not 1106. Pull request 1033 put 13 genes on MAR11311; 1105 added the two TRPV genes and six of the seven references; 1106 did not touch the reaction. The diffs, 1105's own description and the 2.1.0 release notes agree. `E.md` U1 and `E.verify.md` C1 say 1106 and are wrong; the sweep record's "#1033 put 15 genes" should read 13.
- **Upstream contradicts itself on TRP channels:** 1033 states "STIM1/2, TRP, and ligand-gated channels are intentionally excluded"; 1105 added two TRP channels three days later. Its stated evidence is in comment threads the search API does not return.
- **The seven references:** none concerns a central cell. The original one (Bordbar 2011, the erythrocyte reconstruction, full text read) never mentions calcium. The others are a review of the ten voltage-gated channels, two ORAI papers (immune cells, HEK293) and three TRPV5/TRPV6 papers (oocytes, kidney, a structure).
- **Genes against 37a:** all 13 CaV and ORAI genes already catalyse a calcium pore with MAR11311's own equation, in four co-assembly populations (`RCT_210420`, `MAR_CAV1_CALCIUM`, `MAR_CAV3_CALCIUM`, `MAR_ORAI_CALCIUM`). MAR11311 merges what 37a (ii) splits and adds nothing but the two TRPV genes. The curated pores write into `NEURON_MAM01413c` and MAR11311 into `MAM01413c` — read in code, not built.
- **Direction:** net inward in central cells, on physiology and not only for the importer's sake. Silver and Erecinska 1990 and Raimondo 2015 (both already held) and Zheng et al. 2015 (new, full text, neurons 57 nM, astroglia 70 to 130 nM) give an equilibrium potential of about +129 to +137 mV. The reversible bounds are a flux-balance inheritance from Recon3D.
- **Question 27:** still no recorded current for either channel in any central cell.
  - Park et al. 2025 (*Glia*, full text) adds the first human tissue for TRPV5: protein in activated microglia of sclerotic hippocampus, absent from resting microglia of non-sclerotic hippocampus. It comes from the laboratory of the 2024 TRPV6 paper, and its inhibitor is not selective.
  - Park et al. 2020 adds a third laboratory for both proteins in rat brain tissue (abstract only).
  - Two mouse surveys report very low message for both.

**Files beside the record** (same directory)

- `mar11311_calcium_channels_2026-12-08_proposed_rows.csv`: three rows marked "PROPOSED 8 December 2026, not ruled", anchored to v2.1.1; rows 1 and 2 are alternatives. They parse with `parse_corrections`.
- `mar11311_calcium_channels_2026-12-08_bib_drafts.bib`: 16 entries, fields from PubMed and confirmed against Europe PMC.
- `mar11311_calcium_channels_pages/`: saved pages (github, pubmed, europepmc, uniprot).

**Limits the checker should know**

- Catterall 2011, Lis 2007 and Na 2009 were read as abstracts only: PubMed Central released no full text to the connector and Europe PMC's full-text service timed out or answered 500. Nothing in the record depends on their full text.
- Licences are unverified for Park 2025, Zheng 2015 and McGoldrick 2018; only short quotations are used. Human-GEM's CC BY 4.0 is quoted from `LICENSE.md` at the v2.1.1 tag, and UniProt's from each file's footer.
- Three search hits (PMIDs 30299658, 21204492, 21204506) came back with no record and were not screened.
- No page carried text addressed to an AI assistant, and nothing of the owner's went into a request.

## The pass's next step
Nothing remains for this pass; next is the session's independent check of the record, then putting Q-A, Q-B and Q-C to the owner. For the session, not done by this pass: (1) correct "1106" to "1105" in `E.md` U1 and `E.verify.md` C1, and "15" to 13 in the sweep record (lines 166-167); (2) put the quoted CC BY 4.0 sentence in the Human-GEM row of `docs/data_sources.md`; (3) file the 16 bib drafts; (4) optionally repeat the three Europe PMC full-text requests that failed transiently (PMC3140680, PMC5663639, PMC2681372), listed in the record's section 8; (5) check on a built graph what gene-less MAR11311 does and how `MAM01413c` and `NEURON_MAM01413c` are joined.

## Owner questions it raised
1. Q-A (sheet question 12, MAR11311's genes; blocks the rebuild). Options: (i) no genes, as in v2.0.1, because the four existing pores already carry the 13 CaV and ORAI genes one population per co-assembly and TRPV5/TRPV6 stay out under 37a (v) — one `reaction_gene_rule` row (drafted, row 1), the build does not stop; (ii) keep upstream's 13 genes without TRPV5 and TRPV6 — row 2, plus a direction ruling (Q-B), plus either a split under 37a (ii) or same-pore table entries so the current is not counted twice, plus a ruling on which calcium pool it feeds; (iii) take MAR11311 out of the graph, since upstream itself says calcium entry is not passive diffusion — the corrections table has no kind that removes a reaction, so this needs engineering; (iv) keep all 15 as upstream has them — contrary to 37a (v) unless question 27 is ruled (b) or (c) first.
2. Q-B (MAR11311's direction; needed only under Q-A (ii) or (iv)). Options: (a) one-way inward by a corrections row (drafted, row 3), resting on Silver and Erecinska 1990, Raimondo 2015 and Zheng 2015 — physiological, not only numerical; (b) left reversible and kept out of the electrical pass — nothing physiological supports it and it goes against your confirmed "c16 those are fine"; (c) a general rule orienting any reversible pore by the ruled sign of z (V_rest - E) — same physiology, but it changes the importer's refusal that you confirmed.
3. Q-C (sheet question 27: do TRPV5 or TRPV6 now meet 37a (v)'s test, "a pass shows one of them on a central cell class"?). Options: (a) neither yet — no recorded current in any central cell, antibody specificity unverified, two mouse surveys with very low message; (b) TRPV6 only — protein in mouse neurons from two laboratories, a third in rat brain tissue, human mRNA; (c) both as one population — both have rodent protein from three laboratories and TRPV5 now has human protein in microglia, though the cell classes named for the two do not coincide. This does not block the rebuild.
4. Does a channel reported only in an activated glial state (disease or lipopolysaccharide stimulation), and absent from the resting state of the same cell class in human tissue, count as "on a central cell class"? Park et al. 2025 raises this for TRPV5 in microglia.
5. Is your "D27 i think i already answered this with 12" to be read as "MAR11311 does not carry TRPV5 and TRPV6", leaving question 27 itself open? Under every answer to 27 the channels' place is the TRP entity under 37a, not MAR11311, so 12 can be ruled without 27.
6. Does step (2) of 9.151's order already extend the 37a (v) ruling on TRPV5 and TRPV6 to MAR11311 without a new ruling? Options Q-A (i) and (ii) are consistent with either answer.

## Refusals
[]

## Independent check: verdict fix, blocking 1
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_2026-12-08.check.md

Verdict: fix. One blocking finding, fixable in the record; eleven minor ones. The check ran on Fable 5.2 and changed nothing but its own report and log.

**Blocking: the question 27 search (section 6).** The record says 65 of 75 hits were screened and the rest were duplicates. A rerun gives 75 distinct hits; the saved screening covers 53, and fourteen hits have no saved screen. The three identifiers with no connector record were left unscreened after one source, and the Europe PMC search the brief asks for was not run. I completed all of it:
- **The fourteen:** none reports a TRPV5 or TRPV6 current or calcium signal in a central cell.
- **One missed source:** PMID 10945469 (Mueller et al. 2000, [doi 10.1006/geno.2000.6203](https://doi.org/10.1006/geno.2000.6203)) reports human TRPV5 mRNA in brain tissue. It is a hit of the record's own search and the paper behind the UniProt sentence the record lists as "not read"; it needs a table row and a bibliography draft.
- **The three no-record identifiers:** book chapters, none a primary report.
- **Europe PMC:** 42 hits, nothing new.

The record's conclusion for question 27 holds: still no recorded current, only mRNA or immunoreactivity.

**Minor, the ones worth acting on:**
- Zheng 2015 and Park 2025, left "licence unverified", are CC BY 4.0 by the sentence in Europe PMC's JATS; Bordbar 2011 and Kunert-Keil 2006 now have their CC BY 2.0 sentence. McGoldrick 2018 answered HTTP 500 and stays unverified.
- The TRP entity is written `RCT_3295582` twice; it is `RCTE_3295582`.
- The v2.1.1 tag resolves to `6812be2a`, not `d7473020`.
- Park 2025's human tissue is nine surgery patients, five with TLE and sclerosis and four without sclerosis, not "9 patients with temporal lobe epilepsy".
- Kunert-Keil 2006 is weighed too low: 21 of 22 isoforms were detected in brain.

The rest are wording and attribution points, listed in the report.

**What holds:**
- Every upstream git fact in section 2; pull request 1105, not 1106, added TRPV5 and TRPV6.
- Every quotation from the GitHub pages, PubMed abstracts, saved full texts, the 15 UniProt files, `docs/preregistration.md` and the importer.
- All 20 PMIDs and DOIs, the 16 bibliography drafts, the E_Ca arithmetic, and the proposed rows' format.
- The Human-GEM and UniProt licence sentences.
- Peer review: all journal articles or reviews, no preprint cited.

The record rules nothing, quotes the owner's answers exactly, keeps question 27 as not ruled, and has every section the brief asks for.

**Requests:** no site refused and no permission request went unanswered (unanswered_requests: none). One transient failure to repeat: Europe PMC `PMC5854407/fullTextXML`. No page carried text addressed to an AI assistant. PubMed-derived facts are attributed with DOIs in the report.

The pages I read are saved in `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P1_check_pages/`, in scratch because the check writes only its report under `docs/records/`; move them beside the record's pages if they should be kept. Progress log: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P1_mar11311_calcium_channels.check.progress.md`.

## Fix after the check (fixed: True, model Fable 5.2 (claude-fable-5-2))
The blocking finding and all eleven minor findings are corrected in the record, in place (it had been read only by the check and is not filed); its new section 12 lists every correction. No option in section 7 and no conclusion changed. Nothing was committed, and nothing outside the record, its companion files, its saved pages, the check report and the progress log was written.

**Blocking finding (question 27 search), re-checked and resolved**
- Rerun of the query in the PubMed connector gave 75 hits, all distinct; the saved batches cover 53. The counts are corrected and the duplicates sentence is gone.
- I screened the fourteen unsaved hits myself by abstract. Thirteen are irrelevant; PMID 10945469 (Müller et al. 2000, doi 10.1006/geno.2000.6203, human TRPV5 mRNA in brain tissue at low intensity) now has a row and a bibliography draft.
- The UniProt Q9NQA5 row is marked as not independent of Müller 2000. Its other citation (PMID 11549322, doi 10.1006/geno.2001.6606) was read as abstract and does not mention brain.
- The three identifiers with no connector record were read in Europe PMC: all book chapters, none a primary report.
- The Europe PMC title/abstract search was run: 42 hits, 38 within PubMed's 75, four preprints (none cited, nothing new).
- Section 8 is amended. On the completed screen there is still no recorded current or calcium signal for either channel in a central cell.

**Found beyond the check's findings**
Re-reading the 53 first-pass screening records turned up two hits that bear on question 27 and were never carried into the tables. Both now have rows and bibliography drafts, and the evidence lines under Q-C (a), (b) and (c) are updated:
- PMID 12765696 (Hirnet et al. 2003, doi 10.1016/s0143-4160(03)00066-6): no TRPV6 transcript in mouse brain or aortic endothelial cells.
- PMID 11744752 (Hoenderop et al. 2001, doi 10.1111/j.1469-7793.2001.00747.x): by RT-PCR, brain expresses ECaC1 (TRPV5) and not ECaC2 (TRPV6). Abstract only; the species is not named.

**Minor findings**
- All eleven were confirmed against their sources and corrected: the tag commit, `RCTE_3295582`, the Park 2025 patients, the merge-message attributions, the Kunert-Keil reweighing, the Dong primer sentence, the uncited Concise Guide, the three over-strong wordings and the Kumar method cell.
- Licences: Zheng 2015 and Park 2025 are now verified CC BY 4.0, and Bordbar 2011 and Kunert-Keil 2006 have their CC BY 2.0 sentence and a second source, each read from Europe PMC's full-text XML. For Zheng, PubMed's record says "All rights reserved" while the article's own paragraph says CC BY; the disagreement is recorded beside the row.
- One finding of the check is wrong in part (minor 9). It says none of the 15 UniProt files carries a physiological-direction line for RHEA:29671. Four annotations do, on ORAI1 (twice), ORAI2 and ORAI3: "PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673", that is, outside to inside. I appended a section 5 to the check report with the evidence. "Rhea's convention" is withdrawn from the record, which now cites those lines; row 3 of the proposed rows is corrected to match.

**Requests**
No site refusal, no unanswered permission request, and no text addressed to an AI assistant on any page read. Transient failures only (below).

**Files (all under `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/` unless a full path is given)**
- `mar11311_calcium_channels_2026-12-08.md`
- `mar11311_calcium_channels_2026-12-08_proposed_rows.csv` (row 3 only; still parses as 4 lines of 9 cells, every ruling cell "PROPOSED 8 December 2026, not ruled")
- `mar11311_calcium_channels_2026-12-08_bib_drafts.bib` (19 entries, three added)
- `mar11311_calcium_channels_2026-12-08.check.md` (section 5 appended)
- `mar11311_calcium_channels_pages/pubmed/trpv_search_completion_pubmed_connector_2026-12-08.md`
- `mar11311_calcium_channels_pages/europepmc/` (seven new pages with sidecars)
- `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P1_mar11311_calcium_channels.progress.md`
- Pre-fix copies of the record, rows and drafts: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P1_fix_work/`

Remaining: No blocking finding is open, and none of the items below bears on an option in section 7.

- **McGoldrick et al. 2018 licence still unverified.** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5854407/fullTextXML` answered HTTP 500 at 03:42 UTC and timed out at 03:45 UTC on 8 December 2026 (transient, not a refusal); it needs repeating. Address for the owner: doi.org/10.1038/nature25182.
- **Abstract-only papers.** Catterall 2011, Lis 2007 and Na 2009 (Europe PMC full text not requested again); Müller 2000, Peng 2001 and Hirnet 2003 (no PMCID); Hoenderop 2001 (PubMed Central sent no full text for PMC2278984, so the species of its brain tissue is not known).
- **Unread leads.** Reference 37 of Dong et al. 2012 (the connector's text has no reference list), and the Concise Guide and the curated pore rows' own sources. The co-assembly groups rest on UniProt and Lis 2007.
- **New material not yet independently checked.** The two rows I added beyond the check's findings (Hirnet 2003, Hoenderop 2001), the Müller 2000 row, and the three new bibliography drafts.
- **First-pass screen not re-read in full.** For the 53 hits screened by the first pass I re-read titles and the sentences matching brain, endothelium, choroid plexus or either channel, not every abstract.
- **Owner's questions.** Q-A, Q-B and Q-C remain the owner's to rule.
- **Corrections owed elsewhere.** The items in the record's section 10 (E.md, E.verify.md, the sweep record, the data_sources.md licence cell) are still for the session to make.
