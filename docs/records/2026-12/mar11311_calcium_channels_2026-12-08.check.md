# Independent check of `mar11311_calcium_channels_2026-12-08.md` (pass P1 of 8 December 2026)

Check run on Fable (model stated by the session: Fable 5.2, `claude-fable-5-2`), 8 December 2026, 03:10 to 03:25 UTC.
Progress log: `fable_queue_1208/P1_mar11311_calcium_channels.check.progress.md` in the session's scratch, beside the
brief. Pages this check read itself are saved, each with its address, time and SHA-256, in
`fable_queue_1208/P1_check_pages/` in the same scratch (kept out of `docs/records/` because the check writes only
this report there; the session may move them beside the record's own pages).

Nothing was committed, pushed or edited outside this report and its log. The record, its proposed rows and its
bibliography drafts were read and not changed.

**Verdict: fix.** One finding is blocking and can be corrected in the record (section 1 below). Everything else
checked holds or is minor (section 2). The record rules nothing, carries the owner's rulings as its brief gives
them, and has every section its brief asks for.

Bibliographic facts below that come from PubMed are from the PubMed connector (read 8 December 2026), each with its
DOI.

## 1. Blocking: the question 27 search is not what the record says it is (section 6, second paragraph)

The record: "75 hits, of which the records of 65 distinct papers were screened by title and abstract (three
identifiers, PMIDs 30299658, 21204492 and 21204506, came back with no record and were not screened; the rest were
duplicates across pages)".

What the saved files and a rerun show:

- I ran the record's query again in the PubMed connector (`search_articles`, 100 results): `total_count` 75, and
  the 75 identifiers are all distinct. There are no duplicates, so "the rest were duplicates across pages" is wrong.
- `pages/pubmed/trpv_search_batch1.json` to `batch3.json` hold 56 records (16, 20 and 20). Three of them (PMIDs
  4091795, 6426464, 6433890) are not hits of this query. So the saved screening covers 53 of the 75 hits.
- Of the other 22 hits, five are the papers already known (PMIDs 37940780, 30194920, 28235149, 28039038, 22820212),
  three are the identifiers with no connector record, and **fourteen have no saved screening record**: PMIDs
  43125269, 24878626, 22179751, 22627147, 23284718, 20951692, 20008516, 19349416, 17299139, 17234578, 17035534,
  16998181, 10945469, 9681446. Only 17299139 is mentioned in the pass's progress log. So "65" cannot be shown; the
  files support 58 or 59. The search result itself (the list of 75) was not saved.
- The negative statements that follow ("No hit reports a recorded TRPV5 or TRPV6 current ... No hit concerns choroid
  plexus, ependyma or central vessels") were therefore made over hits that were not all screened. They feed the
  owner's ruling on question 27.

What this check did, so the fix is a correction and not a new pass:

- **The fourteen, screened by title and abstract** (connector `get_article_metadata`). None reports a TRPV5 or TRPV6
  current, or a calcium signal attributed to either, in a central cell; none reports either channel in choroid
  plexus, ependyma or central vessels. Five are indexed under the TRPV heading only through the unrelated "CAT1"
  (23284718, 20951692, 17234578, 16998181, 9681446); the rest are peripheral or about other channels (43125269 rat
  stomach; 24878626 lung cancer cells; 22179751 zebrafish larvae; 22627147 L-type channels and Nipsnap2; 20008516
  TRPC6; 19349416 Klotho and the renal potassium channel; 17299139 cochlea; 17035534 p11 in nociceptors).
- **One of the fourteen is relevant and is listed by the record as "not read".** PMID 10945469, Müller et al. 2000,
  *Genomics* 67(1):48-53, [doi 10.1006/geno.2000.6203](https://doi.org/10.1006/geno.2000.6203), abstract: "hECaC was
  highly expressed in kidney, small intestine, and pancreas, and less intense expression was detected in testis,
  prostate, placenta, brain, colon, and rectum." This is one of the two papers behind UniProt Q9NQA5's tissue
  sentence (the record's TRPV5 table, UniProt row: "cites PubMed 10945469 and 11549322 (not read)"; section 8 repeats
  it). It is human TRPV5 mRNA in brain tissue, one laboratory (Nijmegen), method not named in the abstract. It
  belongs in the TRPV5 table as a row of its own, read as abstract, and the UniProt row then stops being an
  independent source for that sentence. It needs a bibliography draft.
- **The three identifiers with no connector record**, tried on a second source (Europe PMC REST, `ext_id` lookup,
  through `experiments/read_public_page.py`, answered 200): 30299658 is a 2018 methods chapter, "Electrophysiological
  Methods for Recording CRAC and TRPV5/6 Channels", about non-excitable cells; 21204492 is a 2007 chapter on TRPV4;
  21204506 is a 2007 chapter on TRP channels in vascular function. None is a primary report of TRPV5 or TRPV6 in a
  central cell. The record left them unscreened after one source, which "A failed source is not a finished search"
  does not allow.
- **The Europe PMC search the brief asks for** (brief, "What to read", item 4: "Search Europe PMC and PubMed"), which
  the record did not run because the service was timing out. It answers now. Title-and-abstract search for
  (TRPV5 or TRPV6) with brain, neuron(s), astrocyte(s), microglia, oligodendrocyte, "choroid plexus", hippocampus,
  hippocampal, cerebral or ependymal: 42 hits, 38 of them among PubMed's 75, and four preprints PubMed does not
  hold (PPR1137532, a review of vitamin D receptor targets; PPR1229533 and PPR246111, *C. elegans* osm-9; PPR133047,
  the 2019 preprint of Park SY et al. 2020, which the record cites in its published form). No new primary source.

So the record's conclusion for question 27 stands on the completed screen (still no recorded current; the evidence
is mRNA or immunoreactivity), with one row to add. **To fix in the record:** correct the counts and strike "the
rest were duplicates"; say which hits were screened and where the screening is saved; add the Müller 2000 row and
its bibliography draft and amend the UniProt row and section 8; record the second-source lookup of the three
chapters; replace "A second search engine (Europe PMC) was not run" with the search above.

## 2. Minor findings (none changes a conclusion)

1. **The v2.1.1 commit.** The header says "v2.1.1 (tag, release commit `d7473020`)". The tag resolves to the merge
   commit `6812be2a` (7 October 2026, 23:59 +0200); `d7473020` is its ancestor "chore: version 2.1.1". MAR11311 is
   as the record says at the tag.
2. **An identifier that does not exist.** Sections 4 and 7 write Reactome's TRP entity as `RCT_3295582`. It is
   `RCTE_3295582` (`experiments/build_neuronal_graph_variant.py`, lines 102, 157, 163); `RCT_3295579` is the reaction
   it catalyses.
3. **Park et al. 2025, the human tissue.** The record: "resected hippocampus of 9 patients with temporal lobe
   epilepsy". The paper: "Tissue samples were obtained from nine patients who underwent epilepsy surgery ... Five
   patients were diagnosed with TLE associated with hippocampal sclerosis (HS) ... Four patients, without evidence of
   neuronal loss or gliosis, but diagnosed with other epileptic syndromes (one with Lennox-Gastaut syndrome, one with
   West syndrome, and two with lateral temporal lobe epilepsy), were classified as the No HS group." The comparison
   the record draws (activated microglia with HS, resting microglia without) is as the paper has it.
4. **Two licences the record leaves unverified can now be verified, and two can take their sentence.** Europe PMC's
   `fullTextXML` answered 200 for four of the five articles asked (two after one repeat of a timeout). From each
   article's `permissions` element:
   - Zheng et al. 2015 (PMC4622934): "This is an open access article under the CC BY license
     (http://creativecommons.org/licenses/by/4.0/)." CC BY 4.0.
   - Park et al. 2025 (PMC12436994): "This is an open access article under the terms of the
     http://creativecommons.org/licenses/by/4.0/ License, which permits use, distribution and reproduction in any
     medium, provided the original work is properly cited." CC BY 4.0.
   - Bordbar et al. 2011 (PMC3158119) and Kunert-Keil et al. 2006 (PMC1557673): "This is an Open Access article
     distributed under the terms of the Creative Commons Attribution License
     (http://creativecommons.org/licenses/by/2.0), which permits unrestricted use, distribution, and reproduction in
     any medium, provided the original work is properly cited." This is the licence sentence the record did not
     have, and a second source beside the connector's copyright tool.
   - McGoldrick et al. 2018 (PMC5854407): HTTP 500 at 03:18 UTC, transient; still unverified, to repeat.
   The record's Human-GEM and UniProt licence sentences are confirmed where it says they were read (`LICENSE.md` at
   the tag, line 15; the footer of each of the 15 flat files). The copyright-tool statements it quotes for the
   other papers are as the tool returns them.
5. **Where three upstream quotations are.** "uncoupled Ca2+ entry is channel-mediated" and "the other
   extracellular/cytosol Ca2+ reactions are antiporters and ATPases" are in the merge message of `73e24a02`, and
   "UniProt RHEA:29671, PMIDs 11097838, 19261737" in the merge messages of `76e27b99` and `6ce747e6` (line 111). The
   record attributes them to "1033" and "1105" without saying which text; the body of pull request 1033 reads
   "uncoupled Ca2+ influx is channel-mediated". The words are upstream's and the sense is the same.
6. **Kunert-Keil et al. 2006, weighed too low.** The record calls it "Neutral to weakly against" because the brain
   values for TRPV5 and TRPV6 are in a figure. But the sentence it quotes, "In brain TRPM3 and TRPM7 dominated and
   19 other isoforms were detected", means 21 of the 22 isoforms measured were detected in brain, so at most one of
   TRPV5 and TRPV6 was not. That is weak tissue-level support for at least one of them, at a low level, and the row
   should say so.
7. **Dong et al. 2012, one sentence not carried.** Its methods (full text, PMC3857022, read again by this check)
   say: "Primer pairs were previously found to positively detect the 28 TRP mRNAs in mouse brain tissue [37]", which
   includes TRPV5, in the same laboratory's earlier work. It qualifies "TRPV5 ... not detected" as a finding about
   the olfactory bulb. Reference 37 was not read; it is a lead.
8. **Section 11 lists `alexander2023conciseguideionchannels` as "cited here"**, but nothing in the record cites it.
   The Concise Guide and the sources named on the curated rows (the brief's candidate sources, item 3) were not
   read; the co-assembly groups rest on UniProt and Lis et al. 2007. The record should say that plainly.
9. **"Rhea's convention" is not sourced.** No Rhea page was read. What the saved pages do show: the 15 UniProt
   files carry the reaction 44 times as "Ca(2+)(in) = Ca(2+)(out)" and none carries a physiological-direction line
   for it. That supports "not evidence of reversal" and can be cited in place of the convention.
10. **Wording that says more than was read.** Section 4: "ORAI subunits assemble only with each other" (the sources
    read show that they assemble with each other, not that they assemble with nothing else). Section 7, Q-B (a):
    "The next upstream release will agree" (the proposed row's note has it right: "when a release carries develop's
    bound"). Section 5 uses UniProt's "inward rectifying" as a statement of direction; rectification describes the
    current-voltage relation, so it supports the reading without being the same claim. The derivation from the
    concentrations does not depend on it.
11. **Kumar et al. 2017 (TRPV5), method cell.** "RT-PCR of regions": the abstract says "We detected TRPV5 mRNA
    expression" and does not name the method.

## 3. What was checked and holds

**Upstream's record (section 2).** By git in `/home/user/sysbiochalmers/human-gem`: every row of the table (name,
bounds, gene rule, references, parent, date) at `v2.0.1`, `4dde3be2`, `73e24a02`, `ca86002b`, `76e27b99`, `6ce747e6`,
`v2.1.1` and `origin/develop` (`3c5fe86d`); the one-way bound from `92bb191e` (19 October 2026, on `develop` only,
in no tag). TRPV5 and TRPV6 entered with pull request 1105; 1106 left the reaction unchanged; both merge messages
carry the TRPV line. The 15 Ensembl identifiers map to the 15 symbols in `model/genes.tsv` at the tag (four checked
here). `E.md` line 436 and `E.verify.md` line 77 do say 1106, and the sweep record's lines 166-167 do say "#1033 put
15", so section 10's corrections are owed as stated.

**GitHub pages.** The three saved search results hold pull requests 1033, 1105, 1123 and 1177 and issues 1001 and
1173; every quotation of section 2 is in them or in the merge messages (minor 5); comment counts are 4, 4 and 5; the
issue 1173 row is quoted exactly.

**The seven references and the other papers.** All 20 PubMed identifiers the record or its drafts give exist with
the authors, journal, volume, pages and DOI given:
[10.1186/1752-0509-5-110](https://doi.org/10.1186/1752-0509-5-110),
[10.1101/cshperspect.a003947](https://doi.org/10.1101/cshperspect.a003947),
[10.1038/nature05122](https://doi.org/10.1038/nature05122),
[10.1016/j.cub.2007.03.065](https://doi.org/10.1016/j.cub.2007.03.065),
[10.1006/bbrc.2000.3716](https://doi.org/10.1006/bbrc.2000.3716),
[10.1152/ajprenal.90771.2008](https://doi.org/10.1152/ajprenal.90771.2008),
[10.1038/nature25182](https://doi.org/10.1038/nature25182),
[10.1042/bj2210897](https://doi.org/10.1042/bj2210897),
[10.1016/j.neuron.2015.09.043](https://doi.org/10.1016/j.neuron.2015.09.043),
[10.1085/jgp.95.5.837](https://doi.org/10.1085/jgp.95.5.837),
[10.1111/jne.12466](https://doi.org/10.1111/jne.12466),
[10.1016/j.neuroscience.2016.12.025](https://doi.org/10.1016/j.neuroscience.2016.12.025),
[10.1016/j.brainres.2018.09.005](https://doi.org/10.1016/j.brainres.2018.09.005),
[10.1016/j.neulet.2012.07.013](https://doi.org/10.1016/j.neulet.2012.07.013),
[10.1007/s12035-023-03748-3](https://doi.org/10.1007/s12035-023-03748-3),
[10.1002/glia.70068](https://doi.org/10.1002/glia.70068),
[10.1016/j.jchemneu.2020.101767](https://doi.org/10.1016/j.jchemneu.2020.101767),
[10.1007/s12272-012-1016-8](https://doi.org/10.1007/s12272-012-1016-8),
[10.1186/1471-2164-7-159](https://doi.org/10.1186/1471-2164-7-159),
[10.1146/annurev.cellbio.16.1.521](https://doi.org/10.1146/annurev.cellbio.16.1.521).
Every abstract quotation in sections 3, 5 and 6 is in the PubMed abstract as quoted, and says what the record says
it says. In the saved full texts: Bordbar's body has no "calcium", "Ca2" or "Ca^"; McGoldrick has HEK cells and no
"brain" or "neuron"; Zheng has all four quotations; Park 2025 has all four quotations, the antibody, the two
correlation coefficients, the statement that econazole lowered TRPV5 protein, and no patch-clamp, calcium-imaging or
knockout term; Kunert-Keil has the two body quotations. Dong's three quotations are in its full text. All are
journal articles or journal reviews; no preprint is cited; the GitHub pages are treated as leads.

**UniProt.** All 15 accessions, entry versions, RHEA:29671 and the quoted function, tissue and subunit sentences are
in the saved flat files.

**Repository facts.** Item 37a (i), (ii), (iv) and (v) are quoted exactly from `docs/preregistration.md`; the
importer's docstring quotation is exact; `CORRECTION_KINDS` has no kind that removes a reaction; the three curated
pores write `NEURON_MAM01413c`; rows 19, 53, 54 and 55 of the 6 December list carry the genes and the equation the
record gives; the 6 December build log has the "never enter the electrical pass" sentence; the notes of
`raimondo2015ion` and `silver1990intracellular` hold the values quoted; pass C's GTEx and HPA numbers are as in
`C.md` lines 169-172, and the record says they were not re-measured and are one source each.

**Arithmetic.** RT/F at 310.15 K is 26.727 mV; E_Ca is +137.1 mV for 2.0 mM and 70 nM, +128.8 mV for 2.0 mM and
130 nM; 1.5 against 2.0 mM outside moves it by 3.8 mV.

**The owner's rulings and the brief.** "c16 those are fine", "D27 i think i already answered this with 12", "c12
option c" and the 8 December answer on question 29 are where the record and brief say and are quoted exactly.
Question 27 is carried as not ruled. Sections 4, 5 and 7 say which form the sources favour, as the brief asks, and
leave every choice to the owner; each option names the row it needs. The proposed rows file has the header of
`configs/human_gem_corrections.csv`, three rows, each ruling cell "PROPOSED 8 December 2026, not ruled". The
bibliography drafts' fields match PubMed for all 16. Every section the brief asks for is present, question 29's
relation included. The excluded word for a therapeutic compound does not occur in the record, the rows or the
drafts.

## 4. Requests

- **Refused by a site:** none.
- **Unanswered permission requests:** none.
- **Transient, to repeat:** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5854407/fullTextXML` (HTTP 500 at
  03:18 UTC). The record's three abstract-only papers (PMC3140680, PMC5663639, PMC2681372) were not requested again
  by this check.
- **Text addressed to an AI assistant:** none on any page read. (The PubMed connector's own notice asks that its
  results be attributed with DOIs, which this report does.)

## 5. Lines added by the correction pass (8 December 2026, Fable 5.2)

Every finding above was re-checked against its source and corrected in the record (its section 12 lists the
corrections). One statement of this report is wrong in part and is corrected here, with the evidence:

- **Minor 9, "none carries a physiological-direction line for it".** Four annotations in the saved UniProt flat files
  do carry one, on the RHEA:29671 reaction itself: ORAI1 (Q96D31, `pages/uniprot/8dee3a62fddf8a1d.txt`, lines 415 and
  425), ORAI2 (Q96SN7, `8d72892651124492.txt`, line 192) and ORAI3 (Q9BRQ5, `3e2710c228af76bd.txt`, line 135), each
  "PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673", which for "Ca(2+)(in) = Ca(2+)(out)" is from outside
  to inside (`grep -n PhysiologicalDirection pages/uniprot/*.txt`). The ten CaV and two TRPV entries carry none, and
  the count of 44 undirected reaction lines is right. The finding's point stands (no Rhea page was read, and "Rhea's
  convention" is withdrawn from the record); the record now cites the ORAI direction lines as well, which support
  the inward reading for those three channels more directly than the absence of a line would.

Two details of the blocking finding, for the record: PMC5854407's `fullTextXML` again answered HTTP 500 (03:42 UTC)
and then timed out (03:45 UTC), so McGoldrick et al. 2018's licence is still unverified; and the Dong et al. 2012
text the connector returns has no reference list, so its reference 37 is not identified.

One addition beyond the findings, so that a later check does not take the blocking finding as the whole of what the
screen missed: reading the 53 first-pass screening records again, the correction pass found two hits that bear on
question 27 and were not in the record's tables, PMID 12765696 (Hirnet et al. 2003, [doi
10.1016/s0143-4160(03)00066-6](https://doi.org/10.1016/s0143-4160(03)00066-6): no TRPV6 transcript in mouse brain)
and PMID 11744752 (Hoenderop et al. 2001, [doi
10.1111/j.1469-7793.2001.00747.x](https://doi.org/10.1111/j.1469-7793.2001.00747.x): by RT-PCR brain expresses ECaC1
and not ECaC2). Both are now rows of section 6 (abstracts from PubMed). They are tissue-level message results and do
not change the statement that no current is recorded.
