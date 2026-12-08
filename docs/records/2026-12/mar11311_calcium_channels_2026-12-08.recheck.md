# Verification of the corrected record `mar11311_calcium_channels_2026-12-08.md` (pass P1)

## Round 1, 8 December 2026

Run on Fable (model stated by the session: Fable 5.2, `claude-fable-5-2`). Progress log:
`mar11311_calcium_channels_2026-12-08.recheck.progress.md`, beside this report. Nothing was committed, pushed or
edited outside this report and its log; the record, its rows, its drafts, its saved pages and the check report were
read and not changed.

Bibliographic facts and abstract quotations below are from PubMed, through the PubMed connector (read 8 December
2026), each with its DOI.

**Verdict: fix.** One blocking finding, fixable in the record (section 1). Every correction the fixer made to the
check's findings holds against its source (section 2). Five minor points (section 3). The record still rules
nothing and still answers every question of its brief (section 4).

### 1. Blocking: four screened hits that bear on question 27 are still not in the record, and they point the other way from the rows the correction added

The corrected section 6 says "75 hits, 75 distinct papers, all 75 now screened by title and abstract", and the
correction added two hits the first pass had screened without carrying (Hirnet 2003, Hoenderop 2001). The fixer's
summary says it re-read the 53 first-pass records by "titles and the sentences matching brain, endothelium, choroid
plexus or either channel, not every abstract". I rescreened all 53 saved records
(`pages/pubmed/trpv_search_batch1.json` to `batch3.json`), then read the full abstract of each candidate, in the
saved file and again in the connector. Four more hits state a result about brain tissue for one of the two channels.
None is in the record, the check report or the pass's log (`grep` of each PMID: 0 lines in each).

| PMID | Paper | What the abstract says | Bears on |
| --- | --- | --- | --- |
| 14569082 | Nijenhuis, Hoenderop, van der Kemp and Bindels 2003, *J Am Soc Nephrol* 14(11):2731-40, [doi 10.1097/01.asn.0000094081.78893.e8](https://doi.org/10.1097/01.asn.0000094081.78893.e8); University Medical Center Nijmegen | "TRPV6 mRNA levels were quantified in a large set of tissues, and in the order of decreasing expression level were detected: prostate > stomach, brain > lung > duodenum, kidney, bone, cecum, heart > colon > skeletal muscle > pancreas" (the study is in mouse; the abstract does not name the species of the tissue set) | **For TRPV6** message in brain tissue, ranked second of twelve. From the **same laboratory** as Hoenderop et al. 2001, which the record now counts as "a second laboratory with brain tested and negative for TRPV6" |
| 10428857 | Peng, Chen, Berger, Vassilev, Tsukaguchi, Brown and Hediger 1999, *J Biol Chem* 274(32):22739-46, [doi 10.1074/jbc.274.32.22739](https://doi.org/10.1074/jbc.274.32.22739); Brigham and Women's Hospital, Boston | "Based on Northern analysis of rat tissues, a 3-kilobase CaT1 transcript is present in rat duodenum, proximal jejunum, cecum, and colon, and a 6.5-kilobase transcript is present in brain, thymus, and adrenal gland" (CaT1 is TRPV6) | **For TRPV6** message in rat brain tissue, as a transcript of a different size from the intestinal one |
| 10875938 | Peng, Chen, Berger, Vassilev, Brown and Hediger 2000, *J Biol Chem* 275(36):28186-94, [doi 10.1074/jbc.M909686199](https://doi.org/10.1074/jbc.M909686199); same laboratory | "CaT2 is kidney-specific in the rat and was not detected in intestine, brain, adrenal gland, heart, skeletal muscle, liver, lung, spleen, thymus, and testis by Northern analysis or reverse transcription polymerase chain reaction" (CaT2 is TRPV5) | **Against TRPV5** in rat brain tissue: tested and negative by two methods. Disagrees with Kumar et al. 2017 (rat, mRNA) and with Hoenderop et al. 2001 |
| 32890712 | Wang, Shang and Fan 2021, *J Ethnopharmacol* 264:113342, [doi 10.1016/j.jep.2020.113342](https://doi.org/10.1016/j.jep.2020.113342); Nanjing University of Chinese Medicine | "examining the mRNA and protein expressions of TRPA1, TRPV1 and TRPV5 in both lung and brain tissues" of mice; a herbal treatment lowered them "in both lung and brain tissues (P < 0.01)" | **For TRPV5** message and protein in mouse brain tissue; a fourth laboratory; tissue level, method and antibody not named in the abstract |

Why this is blocking and not a detail:

- The lines the correction added to the options of Q-C are now one-sided. Q-C (a) lists "two tissue surveys finding no
  TRPV6 message in brain (Hirnet et al. 2003; Hoenderop et al. 2001)", and Q-C (b) says "Against TRPV6: two
  laboratories report brain tissue tested and negative for its message". The record's own search holds two reports
  of TRPV6 message in brain tissue from the same years (Peng 1999, rat; Nijenhuis 2003), one of them a later
  quantitative measurement from the Nijmegen laboratory itself. So "Nijmegen (... against TRPV6)" in the reading
  under the tables, and finding 5 of section 0 ("Two older tissue surveys report brain tested and negative for TRPV6
  message"), cannot stand as written: the older tissue surveys split two against two for TRPV6.
- For TRPV5 the added lines lean the other way. Q-C (c) cites Müller 2000 and Hoenderop 2001 for TRPV5 message in
  brain; Peng 2000 reports rat brain tested and negative for it by Northern analysis and by RT-PCR, and is not
  weighed.
- These lines are what the owner reads to rule question 27. The statement that carries the record's conclusion (no
  recorded current, no calcium signal attributed to either channel, in any central cell) is not touched by the four:
  all are tissue-level message or protein. So the fix is rows and wording, not a new pass.

**To fix in the record:** add a row for each of the four (Nijenhuis 2003 and Peng 1999 to the TRPV6 table; Peng 2000
and Wang 2021 to the TRPV5 table), each read as abstract, with a bibliography draft and a second-index confirmation
as for the three added drafts; mark Nijenhuis 2003 and Hoenderop 2001 as one laboratory disagreeing with itself;
rewrite section 0 item 5, the reading under the tables, and the evidence lines of Q-C (a), (b) and (c) so that each
states both sides; correct section 12's "Found by the correction pass" paragraph and the sentence "they add
tissue-level evidence against TRPV6 and ... for TRPV5". A second laboratory count changes with it: TRPV5 protein in
rodent brain tissue would have a fourth laboratory (Nanjing), tissue level only.

One further hit is marginal and I do not count it: PMID 34331199 (Ahlström et al. 2021, *Mol Neurobiol*,
[doi 10.1007/s12035-021-02447-1](https://doi.org/10.1007/s12035-021-02447-1)) names trpv6 among genes with sexually
dimorphic expression changes in rat "DRG and SC" after nerve injury, without saying in which of the two tissues. It
could take one line in section 6 as read and not weighed.

### 2. The check's findings, each confirmed resolved against its source

**The blocking finding (search counts and completeness).**
- Search rerun in the connector: `total_count` 75, 75 distinct identifiers, the same set as the list saved in
  `pages/pubmed/trpv_search_completion_pubmed_connector_2026-12-08.md`. The three batch files hold 56 records, 53 of
  them hits; the three that are not hits are 4091795, 6426464 and 6433890. 53 + 5 + 14 + 3 = 75. The counts in
  section 6 are right and "the rest were duplicates" is gone.
- The fourteen: the table in the completion file matches what the check found; Cha et al. 2009 (PMID 19349416,
  [doi 10.1124/mol.109.055780](https://doi.org/10.1124/mol.109.055780)) does place Klotho, not TRPV5, in the
  choroid plexus.
- Müller et al. 2000 (PMID 10945469, [doi 10.1006/geno.2000.6203](https://doi.org/10.1006/geno.2000.6203)): the row's
  quotation is exact; affiliation Nijmegen; no PMCID. UniProt Q9NQA5 cites it and PMID 11549322 for the tissue
  sentence (flat file lines 24, 34, 168-171), and the UniProt row is correctly marked as not independent. Peng,
  Brown and Hediger 2001 ([doi 10.1006/geno.2001.6606](https://doi.org/10.1006/geno.2001.6606)): the abstract has
  quantitative PCR in intestine, kidney and placenta and no mention of brain, as the record says.
- The three identifiers with no connector record: `pages/europepmc/a23589ccdd202a15.txt` holds all three as book
  chapters with the authors, titles and volumes the record gives.
- The Europe PMC search: `pages/europepmc/ce562254eb496135.txt`, `hitCount` 42, 38 of them among the 75, and the four
  PPR records with the posting dates the record gives. None is cited.

**The eleven minor findings.**
1. Tag: `git rev-parse v2.1.1^{commit}` gives `6812be2a5c15` (7 October 2026, 23:59 +0200); `d7473020` "chore:
   version 2.1.1" is its ancestor. Correct.
2. `RCTE_3295582`: at lines 102, 157 and 163 of `experiments/build_neuronal_graph_variant.py`; `RCT_3295582` no longer
   occurs in the record outside section 12's account. Correct.
3. Park et al. 2025: the nine patients, five with sclerosis and four without, are as in the saved XML
   (`pages/europepmc/ae6e76cec49abc65.txt`). Correct.
4. Licences: the four sentences are in the `permissions` element of the saved XML for PMC3158119, PMC1557673,
   PMC12436994 and PMC4622934, word for word; the saved files are byte-identical to the check's copies. The Zheng
   disagreement between PubMed's record and the article's paragraph is recorded beside the row. McGoldrick stays
   unverified with its routes and address named. Correct.
5. Merge messages: "uncoupled Ca2+ entry is channel-mediated" and "antiporters and ATPases" are at lines 6 and 8 of
   the message of `73e24a02`; "UniProt RHEA:29671, PMIDs 11097838, 19261737" is line 111 of `76e27b99` and
   `6ce747e6`. Correct.
6. Kunert-Keil: "We have characterized the mRNA expression of 22 TRP channels" and "19 other isoforms were detected"
   are in the saved XML; 2 + 19 = 21 of 22. Correct.
7. Dong 2012 primer sentence: carried, reference 37 named as unread.
8. `alexander2023conciseguideionchannels`: now stated as not cited, with what the groups rest on.
9. "Rhea's convention" withdrawn. **The fixer's dispute of the check is right.** The saved UniProt files carry
   "Reaction=Ca(2+)(in) = Ca(2+)(out); Xref=Rhea:RHEA:29671" 44 times, and four of those annotations are followed by
   "PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673": ORAI1 (`8dee3a62fddf8a1d.txt`, lines 415 and 425),
   ORAI2 (`8d72892651124492.txt`, line 192) and ORAI3 (`3e2710c228af76bd.txt`, line 135). Each direction line sits
   inside the catalytic-activity annotation of the RHEA:29671 reaction, so right-to-left is from outside to inside.
   The check's sentence "none carries a physiological-direction line for it" was wrong, and its section 5 says so
   accurately. The ten CaV and two TRPV files carry no such line.
10. The three over-strong wordings are replaced. The new ORAI quotation "Oligomerizes in homomeric and heteromeric
    ORAI complexes" is in all three ORAI files; "the current exhibits an inward rectification" is in both TRPV files;
    `92bb191e` (19 October 2026) is in no tag.
11. Kumar 2017 method cell: says the abstract does not name it.

**The fixer's own additions.** Hirnet et al. 2003 (PMID 12765696,
[doi 10.1016/s0143-4160(03)00066-6](https://doi.org/10.1016/s0143-4160(03)00066-6), Homburg) and Hoenderop et al.
2001 (PMID 11744752, [doi 10.1111/j.1469-7793.2001.00747.x](https://doi.org/10.1111/j.1469-7793.2001.00747.x),
Nijmegen): both quotations are exact, and both rows say what the abstracts say. The three new bibliography drafts
match PubMed and the saved Europe PMC records field for field (authors, journal, year, volume, issue, pages, DOI);
the file has 19 entries and balanced braces. All three are journal articles; no preprint is cited.

**Proposed rows.** Four lines of nine cells; every ruling cell reads "PROPOSED 8 December 2026, not ruled"; rows 1
and 3, and rows 2 and 3, each parse with `parse_corrections`. Row 3's new UniProt wording matches the files.

### 3. Minor

1. **PubMed's 75 include a preprint.** PMID 41509450 is a bioRxiv record (the *osm-9* paper), the same work as
   PPR1229533. So "75 distinct papers" holds one preprint, and Europe PMC's four preprints add three works, not
   four, to the 38. Nothing is asserted from it.
2. **Hoenderop et al. 2001, species.** The record says the abstract does not name the species, which is true.
   PubMed's MeSH terms for the record include "Mice" and no other animal; that can be noted beside the row as an
   indexer's term, not the paper's statement.
3. **"Nijmegen, with Leuven"** in the Hoenderop row: no saved page shows Leuven (PubMed and Europe PMC give the
   Nijmegen affiliation only). Source it or drop it.
4. **"The one human mRNA report among the papers read"** (Müller row): true of papers; GTEx and HPA are named in
   the same cell and in Q-C, so no change is needed, only care when the four rows above are added.
5. **Hirnet row, "Disagrees with Kumar 2017 and 2018 and with Dong 2012's bulb tissue"**: once Peng 1999 and
   Nijenhuis 2003 are rows, the disagreement list should name them too.

### 4. Rulings, the brief, and the rules on reading

- **Nothing is ruled.** Sections 4, 5 and 7 say which form the sources favour and leave each choice to the owner;
  question 27 is carried as not ruled; the reading of "D27 i think i already answered this with 12" is put as the
  owner's to confirm.
- **The owner's words.** "c16 those are fine", "c12 option c" and "D27 i think i already answered this with 12" are
  as the brief gives them; none is on `origin/main` (`5a6cd996`), and the brief says they are recorded only in
  scratch. The 8 December answer on question 29 is word for word in
  `questions1207/owner_answers_1208.md` (D3), also scratch. Item 37a (v) with the owner's "Yea", and step (2) of
  9.151, are quoted exactly from `docs/preregistration.md` and `docs/open_decisions.md` on `origin/main`. The record
  should keep saying, as the brief does, that the sheet answers are not yet on `main`.
- **The brief's questions** (genes, direction, one reaction or the populations, question 27, the relation to
  question 29, the corrections owed elsewhere) each have their section.
- **Wording.** The excluded word for a therapeutic compound does not occur in the record, the rows, the drafts or
  the check report.

### 5. Requests

- **Refused by a site:** none. **Unanswered permission requests:** none (unanswered_requests: none).
- **Read by this round:** the PubMed connector only (one search, one metadata call for nine records). No page was
  fetched from the web, so nothing new is saved; the nine records are quoted above and logged.
- **Still to repeat, from earlier rounds:** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5854407/fullTextXML`
  (transient failures; McGoldrick 2018's licence). Not requested again by this round.
- **Text addressed to an AI assistant:** none on any page. The connector's own notice asks for attribution with
  DOIs, which this report gives.

## Round 2, 8 December 2026

Run on Fable (model stated by the session: Fable 5.2, `claude-fable-5-2`). Progress log: the "Round 2" part of
`mar11311_calcium_channels_2026-12-08.recheck.progress.md`. Nothing was committed, pushed or edited outside this
report and its log.

Bibliographic facts and abstract quotations below are from PubMed, through the PubMed connector (read 8 December
2026), each with its DOI.

**Verdict: sound.** The blocking finding of round 1 is resolved and resolved correctly; the fifth omitted hit the
fixer found (Barley et al. 2001) is real and correctly carried; my own rescreen of the saved records finds no sixth.
Every minor finding of round 1 is applied. Four minor points remain (section 3 below), none bearing on an option of
the record's section 7. The record rules nothing.

### 1. Round 1's blocking finding: resolved

**The four hits round 1 named.** Each now has a row in the right table (Peng et al. 2000 and Wang et al. 2021 under
TRPV5; Peng et al. 1999 and Nijenhuis et al. 2003 under TRPV6), read as an abstract. Re-read in the connector:

- Nijenhuis et al. 2003, PMID 14569082 ([doi](https://doi.org/10.1097/01.asn.0000094081.78893.e8)): the row's
  quotation is exact; the list has twelve tissues, brain in the second rank with stomach; "In mouse kidney" and MeSH
  "Mice" are as the row says, and the abstract does not name the species of the tissue set.
- Peng et al. 1999, PMID 10428857 ([doi](https://doi.org/10.1074/jbc.274.32.22739)): exact; Northern analysis; rat.
- Peng et al. 2000, PMID 10875938 ([doi](https://doi.org/10.1074/jbc.M909686199)): exact, with "84.2 and 73.4%"
  identities as the row gives them. Kumar 2017's rat mRNA regions, which the row says it disagrees with, are seven.
- Wang, Shang and Fan 2021, PMID 32890712 ([doi](https://doi.org/10.1016/j.jep.2020.113342)): both quotations exact
  apart from the full-width less-than sign, which the row and the draft's note say. The row's caution (detection
  implied by a reported change, assay and region unnamed, a disease model) is what the abstract supports.

**The fifth hit, which no earlier round saw.** Barley, Howard, O'Callaghan, Legon and Walters 2001, *Am J Physiol
Gastrointest Liver Physiol* 280(2):G285-90, PMID 11208552
([doi](https://doi.org/10.1152/ajpgi.2001.280.2.G285)), Imperial College School of Medicine, London; a journal
article; no PMCID. The abstract reads: "We amplified from human duodenum a 446-base partial cDNA probe (ECAC2)
having a predicted amino acid similarity of 97% to rat CaT1. Duodenum, but not ileum, colon, or kidney, expressed a
3-kb transcript. A larger transcript was also found in placenta and pancreas, and a different, faint transcript was
found in brain." The row quotes this exactly and reads it as the abstract allows (for TRPV6 message in human brain
tissue, faint, as a transcript unlike the duodenal one, identity not given). It is in `batch3.json`, so it was a
first-pass hit.

**Is the screen now complete?** I rescreened the 56 saved records (`trpv_search_batch1.json` to `batch3.json`)
independently, with a wider tissue pattern than the fixer's (adding microglia, oligodendrocyte, pituitary,
olfactory, thalamus, medulla, amygdala, cochlea, synapse and disease terms) and a second scan for abstracts that
state a tissue distribution without naming brain ("ubiquitous", "all tissues", "tissue distribution"). Every record
with a matching sentence that is not in the record is about another protein (Klotho, the vitamin D receptor, TRPM3,
SGK1, stanniocalcin, Mdr1), another TRPV member, a peripheral cell, or is a review sentence without a result. No
sixth omitted hit. The counts stand: 53 + 5 + 14 + 3 = 75.

**Both sides stated.** Section 0 item 5, the reading under the tables, Q-C (a), (b) and (c) and section 12's
paragraph now each give the negative and the positive reports for each channel, and the tallies agree with the rows:
TRPV6, two negative (Hirnet 2003; Hoenderop 2001) against three positive (Peng 1999; Barley 2001; Nijenhuis 2003);
TRPV5, two positive from one laboratory (Müller 2000; Hoenderop 2001) and the mouse disease-model study (Wang 2021)
against one negative by two methods (Peng 2000). Nijmegen is counted on neither side for TRPV6, and the Hoenderop
row in the TRPV6 table says the laboratory's later survey reports the opposite. The withdrawn wordings ("Two older
tissue surveys report ...", "Nijmegen (... against TRPV6)", "Against TRPV6: two laboratories ..." standing alone,
"they add tissue-level evidence against TRPV6 and ... for TRPV5") no longer occur outside the account of what was
withdrawn. The statement that carries the conclusion (no recorded current and no calcium signal attributed to
either channel in a central cell) is untouched by the five rows, as the record says: all five are tissue-level
message or protein.

### 2. Round 1's minor findings, and the other new text

1. **The preprint among the 75.** PMID 41509450: article types "Journal Article" and "Preprint", journal "bioRxiv :
   the preprint server for biology", posted 30 December 2025
   ([doi](https://doi.org/10.64898/2025.12.30.697040)). The record says "75 distinct records", names it as not peer
   reviewed, asserts nothing from it, and says the four Europe PMC preprint records add three works. Correct. It is
   within 18 months and not cited, so the preprint rule is met.
2. **Hoenderop et al. 2001** ([doi](https://doi.org/10.1111/j.1469-7793.2001.00747.x)): MeSH has "Mice" and no
   other animal; the one affiliation is Nijmegen. The row says both, and "Leuven" is gone from the row.
3. **Hirnet row and the laboratory tally**: the disagreement list names the three positive TRPV6 reports; the tally
   carries Boston, London, Nijmegen (2001 and 2003) and Nanjing; "four laboratories for TRPV5 (NISER, Yonsei,
   Chungbuk, Nanjing) and three for TRPV6" agrees with the rows.
4. **Read and not weighed.** Ahlström et al. 2021, PMID 34331199, *Mol Neurobiol* 58(10):5396-5419
   ([doi](https://doi.org/10.1007/s12035-021-02447-1)): the quoted words are in the abstract, and the abstract does
   not say which tissue. Kent-Dennis and Klotz 2024, PMID 39438841, *BMC Vet Res* 20(1):481
   ([doi](https://doi.org/10.1186/s12917-024-04319-x)): fifteen tissues, brain among them; the quoted clause is
   exact; no brain value for TRPV6 in the abstract. Both have PMC ids (PMC8497331, PMC11494806), unread, as the
   record says.
5. **The owner's words.** "c16 those are fine" is in `questions1207/draft_partC_answers_1207.md` (line 4), "D27 i
   think i already answered this with 12" in `questions1207/partD_drafts/pores_humangem.md` (line 15), and the D3
   sentence in `questions1207/owner_answers_1208.md` (line 34): each exact. `git grep -F` of each on `origin/main`:
   no file. `origin/main` is still `5a6cd996` after a fetch. The header and section 9 say so. The 37a (v) sentence
   is on `origin/main` in `docs/preregistration.md`.
6. **Bibliography drafts.** 24 entries, braces balanced. The five new entries match PubMed on authors, title,
   journal, year, volume, issue, pages, DOI and PMID, and match the saved Europe PMC records
   (`pages/europepmc/f33035b15ff088a4.txt`, four records; `cafb71129c0f8341.txt`, three) on the same fields; Europe
   PMC prints two DOIs in lower case, which is the same DOI. None of the five has a PMCID in either index, so
   "abstract only" is right. All five are journal articles. The extended notes of `hirnet2003trpv6` and
   `hoenderop2001function` say what the rows say. `peng2000rat` is distinguished from `peng2000human` in the note
   and in the row of MAR11311's own references.
7. **Unchanged files.** The proposed-rows CSV is byte-identical to the pre-fix copy; the pages folder differs from
   it only by the two new Europe PMC files, whose side files record status 200 at 07:07:07Z and 07:08:00Z.
8. **Sections 12 and 13** describe the corrections as they were made; section 13's list of withdrawn wordings and
   of what was added agrees with the diff against `fable_queue_1208/P1_round2_prefix/`.

### 3. Minor (none blocking)

1. **Section 0 item 5, "The older tissue-level reports ... are split for each channel"**: the TRPV5 side of that
   sentence includes Wang et al. 2021, which is not an older tissue survey. The reading under the tables words it
   correctly ("Added by the two corrections ..."). A word, not a claim.
2. **Barley row, "In line with GTEx's brain medians (below), an independent measurement"**: the abstract calls the
   brain transcript "different" and does not say what it is, and the same cell says so. "Not contradicted by GTEx"
   is as far as the abstract goes; "in line with" reads slightly further.
3. **Nijenhuis 2003 against Hoenderop 2001, one more point the abstracts show**: the 2001 abstract says "kidney and
   brain only express ECaC1", and the 2003 paper detects TRPV6 in mouse kidney by immunohistochemistry and reports
   its renal mRNA and protein. So the laboratory's later paper contradicts the 2001 RT-PCR result for kidney as well
   as for brain, in the same sentence of the 2001 abstract. The record lists "species, primers and sensitivity" as
   candidates and could add this, since it bears on how much weight the 2001 negative for brain carries. It is the
   owner's to weigh; the record should only state it.
4. **The old names.** The rows map CaT2 to TRPV5 by the identity percentages and ECAC2 to TRPV6 by the 97%
   similarity to rat CaT1. The saved completion file already holds the sentence that states the mapping, from Peng,
   Brown and Hediger 2001 ([doi](https://doi.org/10.1006/geno.2001.6606)): "The genes encoding CaT1 and CaT2, ECAC2
   and ECAC1, respectively". Citing it beside the two rows would give the mapping a stated source.

Carried from round 1 and still open, as the record says: McGoldrick 2018's licence unverified
(`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5854407/fullTextXML` to repeat; not requested by this round);
the full texts of the five added papers unread (no PMCID); the two open full texts read as abstracts only.

### 4. Rulings, the brief, wording

- **Nothing is ruled.** Q-C still gives (a), (b), (c) and the separate reading on an activated glial state, each
  with evidence for and against and its effect; question 27 is carried as the owner's; the reading of "D27 i think
  i already answered this with 12" is still put as "the owner's to confirm". Section 9 keeps question 29's ruling
  apart from MAR11311 under "Related decisions are decided one by one".
- **The brief's questions** each keep their section; the second correction changed only section 6's evidence, the
  evidence lines of Q-C, and the housekeeping sections.
- **For the session when filing** (not defects of the record): the three owner answers are in scratch only and
  need recording on `main`; the five new drafts need adding to `docs/references.bib`.
- **Wording.** The excluded word for a therapeutic compound does not occur in the record, the drafts or the fix
  log.

### 5. Requests

- **Refused by a site:** none. **Unanswered permission requests:** none (unanswered_requests: none).
- **Read by this round:** the PubMed connector only (one metadata call, ten records: PMIDs 11208552, 14569082,
  10428857, 10875938, 32890712, 34331199, 39438841, 41509450, 11744752, 12765696). No page was fetched from the web;
  the saved copies of the same records are in `pages/pubmed/trpv_search_batch2.json` and `batch3.json`.
- **Text addressed to an AI assistant:** none on any page. The connector's own notice asks for attribution to
  PubMed with DOI links, which this report gives.
