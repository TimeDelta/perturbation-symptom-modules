# Decision 9.97, sheet No. 62: Jiang, Wang and Sternweis 2013 read in full, for a G beta gamma edge into ADCY7

A research pass on Fable 5.2, 12 December 2026 (pass N62). It proposes and rules nothing; what it finds goes to the
owner. Its progress log is `adcy7_jiang2013_reading_2026-12-12.progress.md` beside this file. Pages and notes saved by
the pass are outside git, in `scratchpad/fable_queue_1212/N62_pages/` (section 8).

## Summary

- **The paper does not support a G beta gamma edge into ADCY7 under the standard row 9.97 holds. The pass proposes no
  edge.**
- **Cells:** primary mouse bone marrow-derived macrophages (native cells), wild type or with AC7 deleted in the
  myeloid lineage, into which human AC7 or rat AC2 cDNA was put back by retroviral infection. No cell line and no
  transiently transfected cell is used. cAMP is read in live cells with a BRET sensor.
- **G beta and G gamma subunits by gene: none.** No G beta or G gamma subunit is named, added, expressed, knocked
  down or scavenged anywhere in the paper.
- **How "by Gβγ" was established: by a Gi-coupled ligand taken as its proxy.** The measurement is the second peak of
  cAMP that C5a raises after isoproterenol. The paper says of it: "This response is sensitive to pertussis toxin
  treatment and is presumably mediated by Gβγ on activation of the Gi pathway" (p. 589). This is the third of the
  three cases the filed answer to No. 62 set out, for which it said "the answer stays (a)".
- **What the paper does show:** in native macrophages the enhancement of a Gs-driven cAMP response by a Gi-coupled
  receptor needs AC7 and returns when AC7 is put back. That is a result about a receptor pathway and an isoform, at the
  same level as the 2008 knockout result the cyclase record already holds.
- **Second source:** none found that names a dimer for AC7 outside transfected cells (section 6).

## 1. What was asked, and the standard

The question: does Jiang et al. 2013 support a G beta gamma edge into ADCY7? The standard, from row 9.97 of
`docs/open_decisions.md` (read in full on this worktree, 12 December 2026) and CLAUDE.md:

- G beta gamma edges into ADCY3, ADCY4, ADCY7 and ADCY8 "are added only where they can be sourced", and "an edge
  resting on transfected cells alone does not count as sourced for them" (the owner, 7 December 2026).
- An edge is proposed only from the G beta and G gamma genes its sources name; "No gene is chosen by analogy"
  (CLAUDE.md; the owner, 8 December 2026, for No. 61 and then "general").
- No. 63: a positive cell-free test with purified, named protein counts as sourced; transfected intact cells alone do
  not.
- No. 62, as ruled on 8 December 2026: "ADCY7 takes no edge, option (c), until Jiang et al. 2013 (PMID 23229509) is
  read in full."

The filed answer to No. 62 (`answers_cyclase_sheet_2_58_to_65_2026-12-08.md`, its part 4) said what the read would
decide: "If the 2013 full text shows G beta gamma acting on AC7 in macrophages by a scavenger or an added subunit, AC7
becomes sourced in native cells and inherits No. 61's gene question; if it shows only a Gi-coupled ligand taken as a
proxy, the answer stays (a)."

## 2. The copy read

Jiang LI, Wang JE, Sternweis PC. "Regions on Adenylyl Cyclase VII Required for Selective Regulation by the G13
Pathway". Mol Pharmacol 83:587-593, March 2013. DOI 10.1124/mol.112.082446; PMID 23229509; PMC3583495.

- Read from the owner's supplied copy, `pmid23229509_jiang2013.pdf`, SHA-256
  `57e01b78271057331f90c1a9b2b73bafba740fbe563cf28b2575fa04fad8e7e2`, 7 pages, the publisher's PDF with a native text
  layer. **The path the brief gave, `data/raw/supplied_papers/` in the main checkout, does not exist on this disk**;
  the file with that hash was read at `scratchpad/supplied_papers_1208/pmid23229509_jiang2013.pdf` (the same file is
  in the `fable-queue-1208` and `record-answers-1208` worktrees).
- All seven pages were read, the reference list included. **Not read: the supplemental material** (Supplemental
  Figs. 1 to 5, cited in the text and held at the journal's site), which the supplied copy does not contain.
- The text layer writes Greek letters as Latin ones ("Gbg", "Ga13"). The quotations below restore the Greek (Gβγ,
  Gα13) and are otherwise word for word, with a line-end hyphen removed where a word was broken.
- Licence: verified on Opus on 12 December 2026 (`scratchpad/fable_queue_1212/N62_licence.md`): no open licence,
  "Copyright © 2013 by The American Society for Pharmacology and Experimental Therapeutics". This record therefore
  holds short attributed quotations only, and reproduces no figure or table.

## 3. What the paper did

**Cells.** Primary macrophages from mouse bone marrow: "Bone marrow–derived primary macrophages were isolated from
mouse femurs (mixed sex)" (p. 588). Two knockouts are used: "Knockout mice with a conditional deletion of AC7 in the
myeloid lineage were generated in our laboratory (Jiang et al., 2012)" (p. 588), and mice lacking Gα13 in the myeloid
lineage. These are native cells, not a cell line.

**What was put into them.** A cAMP sensor and, for the rescue, a cyclase cDNA from another species: "Human AC7 cDNA
was tagged with an N-terminal Flag epitope or a C-terminal myc epitope. Rat AC2 cDNA with the Flag epitope at the C
terminus was a gift from Dr. Ronald Taussig" (p. 588), and "All constructs were delivered into BMDMs via retroviral
infection" (p. 588). The paper calls the rescue "exogenous expression of AC7" and "overexpression of AC2" (p. 588).
So the system is a native cell with its own receptors and G proteins, in which the cyclase under test is, in the
rescue experiments, an exogenous one.

**The measurement.** cAMP in live cells by the BRET sensor CAMYEL. Cells are given 10 nM isoproterenol at time 0 (Gs,
through the cells' own beta-adrenergic receptors) and then, at 120 s, 50 nM C5a (the Gi-coupled ligand) or 4 nM S1P
(the G13-coupled one); the read-out is the second peak of cAMP (legends of Figs. 1 and 2).

**What it showed about C5a and AC7.**

- Wild-type macrophages, native AC7: "When C5a was used to stimulate the Gi pathway following the addition of ISO, a
  second peak of cAMP was elicited in both wild-type and Gα13-deficient BMDMs" (p. 589).
- Without AC7 the peak is gone. This is stated from the earlier work and shown again as the baseline of Fig. 2:
  "BMDMs deficient in AC7 are devoid of these synergistic responses, with only minor effects on stimulation of cAMP
  by Gs pathways" (p. 589).
- AC7 put back restores it: "Expression of AC7 using human AC7 cDNA rescued all the cAMP response defects in
  AC7-deficient BMDMs. As shown in Fig. 2, the response to the Gi pathway stimulus, C5a, is essentially restored to
  that observed with wild-type cells" (p. 589).
- AC2 put back restores the C5a peak too, and the S1P peak only weakly (about 20% of AC7's, p. 589). The macrophages'
  own AC2 does not do this: the paper cites "abundant amplification of AC7 but weak expression of AC2 (Duan et al.,
  2010)" (p. 589).
- Chimeras and a scan of the C1b domain with six-residue replacements then map which regions of AC7 serve the C5a
  response and which the S1P response (Figs. 3 and 4).

## 4. How "regulation of cAMP by Gβγ" was established

**By inference from the ligand, in one sentence.** After the AC2 rescue:

> "Overexpression of AC2 also rescued the second peak of cAMP in response to C5a (Fig. 2). This response is sensitive
> to pertussis toxin treatment and is presumably mediated by Gβγ on activation of the Gi pathway. Therefore, both AC2
> and AC7 are capable of mediating Gβγ regulation from the Gi pathway in BMDMs." (p. 589)

From there on the paper uses the C5a response and Gβγ regulation as one thing: "the Gi/Gβγ pathway" (p. 588),
"C5a/βγ" (p. 592), "the βγ pathway" (p. 592), and of two mutants with a normal C5a response it says they "showed no
defect to Gβγ regulation" (p. 592). The abstract's sentence, "both enzymes could fully restore regulation of cAMP by
Gβγ", is this C5a rescue.

What is and is not behind the sentence:

- **No experiment in the paper manipulates Gβγ.** No scavenger is expressed in the macrophages, no subunit is added
  or overexpressed, none is knocked down. The Grk2 PH domain appears once, in the introduction, as the earlier
  paper's result that the G13 effect is not Gβγ: "this regulation is distinct from that by Gβγ subunits as
  overexpression of the Grk2 PH domain failed to block stimulation of AC7 from the G13 pathway (Jiang et al., 2008)"
  (p. 587). That experiment was in transfected cells, as the cyclase record found from the 2008 full text.
- **The pertussis toxin result is stated, not shown here.** No figure of this paper tests the toxin on the C5a peak,
  and the sentence carries no citation. (The cyclase record holds the laboratory's 2007 result in the RAW 264.7
  line: the toxin "effectively ablated the effect of C5a on cAMP".) Pertussis toxin shows that the response runs
  through Gi or Go heterotrimers; it does not separate the alpha subunit from the dimer, and it does not show that
  the dimer acts on the cyclase itself.
- **That AC7 is of the Gβγ-stimulated class is taken on citation**: AC2 and AC7 share "sensitivity to Gβγ stimulation
  but inhibition by Gi) (Sunahara and Taussig, 2002)" (p. 587), and belong to one subclass by "enhancement of their
  activities by Gβγ in conjunction with Gs stimulation (Sunahara and Taussig, 2002; Diel et al., 2006)" (p. 589).
  Diel et al. 2006 tested AC2, and the cyclase record traced its citation for AC7 to Yoshimura et al. 1996, the
  transfected study. The only test "in vitro" the paper names is of AC2: AC2 is "reported to be regulated by Gβγ in
  vitro" (p. 587), with Diel et al. 2006 cited for it over the page break.
- **The authors mark the inference themselves**: "presumably".

**The paper's own results caution against carrying AC2's Gβγ findings over to AC7.** Replacing the conserved PFAHL
motif in AC2 "rendered it insensitive to Gβγ stimulation in membrane-based in vitro assays (Diel et al., 2006).
However, identical mutations in AC7 yielded only a partial or no defect in stimulation by Gβγ" (p. 591), where
"stimulation by Gβγ" of AC7 again means the C5a response. The authors do not resolve it: "it is not clear whether the
differences in βγ recognition by AC7 are due to actual conformational differences in the two cyclases or the study of
AC7 in living cells versus the analysis of AC2 in vitro" (p. 592). One reading they leave open is that what C5a does
to AC7 in a living macrophage is not the same event as purified Gβγ acting on AC2 on membranes.

**A note of this pass, not of the paper.** A pertussis-toxin-sensitive enhancement of a Gs response in an intact cell
could reach AC7 through the dimer directly, or through something the dimer or the Gi pathway sets off first; AC7 is
among the isoforms described as responsive to protein kinase C (Asbóth et al. 2001, abstract: "protein kinase
C-sensitive enzymes (for example, adenylyl cyclase types IV, V, VI or VII)"). The paper does not test or exclude an
indirect route for C5a. This is said only to mark what the experiment leaves open; nothing is proposed from it.

## 5. Which G beta and G gamma subunits, by gene

**None.** The subunits the paper names by type are alpha subunits or heterotrimer classes only: Gs, Gi, Gq, G13,
Gα13, and Gα12 (in the name of the mouse strain). The dimer is always "Gβγ" or "βγ". The mouse macrophages' own G
beta and G gamma genes are not identified, measured or discussed. (A search of the text layer for a numbered beta or
gamma subunit finds none; the one hit for "beta-subunit" is the title of Chen et al. 1997 in the reference list.)

## 6. Read against the standard, and the search for a second source

| test of the standard | what the paper gives |
| --- | --- |
| Not transfected cells alone | **Met in part.** Primary macrophages; the Gi-coupled receptor, the G proteins and, in wild-type cells, AC7 are the cells' own. In the rescue the AC7 is a human cDNA expressed in mouse cells by retrovirus |
| G beta gamma shown to act on AC7 (scavenger, added subunit, purified protein) | **Not met.** Inferred from a Gi-coupled ligand and a stated pertussis toxin sensitivity; "presumably" |
| A source names the G beta or G gamma gene for the step | **Not met.** No subunit named |
| No. 63's cell-free test with purified, named protein | **Not met.** No cell-free assay of AC7 in the paper |

So the paper moves AC7 no further than the cyclase record already had it from Jiang et al. 2008: in native
macrophages a Gi-coupled receptor's enhancement of a Gs response depends on AC7. What the 2013 paper adds is the
rescue (the dependence is on AC7 itself, since putting AC7 back restores the response) and the regions of AC7 that
serve it. Neither is evidence about a named dimer.

**Second source sought** (CLAUDE.md, "A failed source is not a finished search"; the paper did not fail, it answered,
but the brief asks for a second source for any edge, and a newer source could have named a dimer):

- PubMed, through the connector, 12 December 2026, two searches (AC7 by its names with Gβγ in title or abstract, 13
  records; AC7 with purified, cryo-EM or structure, 4 records). The eight abstracts the filed records did not already
  hold were read. None names a G beta or G gamma gene acting on AC7 and none reports a Gβγ test of AC7 with purified
  protein or on membranes. Two purified-domain studies of AC7 use Gsα and forskolin, not Gβγ (Yan et al. 2001;
  Qualls-Creekmore et al. 2017, abstracts). One abstract in a tumour cell line writes a sequence "Gαiβγ, AC7 and PKA"
  with no subunit named (Jung et al. 2019). Two native-cell abstracts report a cAMP effect that did not need Gβγ:
  rat striatal neurons, where AC5 and AC7 were reached through protein kinase C (Fan et al. 2009: "cAMP
  superactivation does not require G betagamma"), and cardiac fibroblasts, which express AC7 among six isoforms
  (Ostrom et al. 2003; not specific to AC7).
- The filed records' earlier searches (8 December 2026: PubMed twice, Consensus, the reference lists of Dessauer et
  al. 2017 and Jiang et al. 2008) found the same absence. The 2013 paper's own reference list (26 entries, read here)
  adds no test of AC7 with Gβγ: its Gβγ references are Diel et al. 2006 and Boran et al. 2011 (both AC2), Chen et al.
  1997 (a surface of the G beta subunit, by its title) and the review of Sunahara and Taussig 2002.

The only source in hand that names G beta and G gamma genes with AC7 stays Yoshimura et al. 1996 (Gβ1 and Gγ2 as
cotransfected cDNAs in HEK 293 cells; abstract), which the standard does not count.

## 7. What the pass proposes, and the questions for the owner

**Proposed: no G beta gamma edge into ADCY7.** No. 62's option (c) has run its course, the paper is read, and by the
condition the filed answer set the result is option (a): the branch as it is. Taking GNB1 and GNG2 from Yoshimura et
al. 1996 would rest the genes on transfected cells alone; taking them from the dimers named for AC2, AC5 or AC6 would
be a gene chosen by analogy. The conditional stimulation of AC7 would stay recorded as it now can be stated: in
native mouse macrophages a Gi-coupled receptor (C5a) enhances the Gs-driven cAMP response through AC7 (knockout,
Jiang et al. 2008; rescue, Jiang et al. 2013; one laboratory), attributed to Gβγ by the authors' presumption, with no
dimer named and no cell-free test found. ADCY7 would then take no G beta gamma edge, as ADCY4 takes none, for a
different reason: for AC4 cell-free tests state the conditional stimulation and no gene is named; for AC7 no cell-free
test was found (by searches of titles and abstracts, section 9), and the only dimer a source names (Gβ1 and Gγ2,
Yoshimura et al. 1996) is in transfected cells, which the standard does not count. This does not place ADCY7 in the
class row 9.97 names, "AC2, AC4, AC5 and AC6", of which AC4 is the member left with no edge: whether AC7 belongs to
that class is the thing not sourced under the standard.

Questions the record raises for the owner:

1. **Confirm that ADCY7 takes no G beta gamma edge**, No. 62 moving from option (c), waiting, to option (a), no edge
   until a source names a dimer for AC7 with a test the standard counts. The pass recommends this.
2. **Whether the supplemental figures are wanted.** Supplemental Figs. 1 to 5 were not in the supplied copy. From how
   the text cites them (the Gα13 protein level, expression controls, traces for the chimeras and mutants, a scan of
   the C1a domain) the pass expects no Gβγ experiment in them and does not recommend fetching them; they are named
   so the gap is on record.
3. **Whether the receptor-level finding should be kept anywhere but in the record.** It is not a G beta gamma edge by
   the standard, and the pass proposes nothing built from it. It is put to the owner only because it is the one
   native-cell result about AC7 that two papers now agree on.

For the session, not the owner: row 9.97's status cell still lists "Europe PMC asked again for Jiang et al. 2013" as
owed on Fable and the paper among the copies owed from the owner; both are met by the supplied copy. Europe PMC's
full-text service was asked again today for a second rendering and answered HTTP 500 (section 8).

## 8. Works relied on, copies read, and what was saved

| work | identifiers | copy read | used for |
| --- | --- | --- | --- |
| Jiang, Wang and Sternweis 2013, Mol Pharmacol 83:587-593 | PMID 23229509; DOI 10.1124/mol.112.082446; PMC3583495 | the owner's supplied publisher PDF, full text, 7 pages; supplement not held | everything in sections 3 to 5 |
| Jiang et al. 2008, J Biol Chem 283:23429-23439 | PMID 18541530; DOI 10.1074/jbc.M803281200; PMC2516994 | not re-read; as the cyclase record of 8 December 2026 holds it | the 2008 knockout and scavenger results named in sections 4 and 7 |
| Jiang et al. 2007, J Biol Chem 282:10576-10584 | PMID 17283075; DOI 10.1074/jbc.M609695200 | not re-read; as the cyclase record holds it | the pertussis toxin quotation in section 4 |
| Yoshimura et al. 1996 | PMID 8700117 | not re-read; abstract, as the cyclase record holds it | section 6, last paragraph |
| Asbóth et al. 2001, Reproduction 121:217-228 | PMID 11226046; DOI 10.1530/rep.0.1210217 | abstract, PubMed connector, 12 December 2026 | the pass's note in section 4 |
| Fan et al. 2009, Mol Pharmacol 76:526-533 | PMID 19549762; DOI 10.1124/mol.109.057802; PMC2730385 | abstract, PubMed connector | section 6 |
| Ostrom et al. 2003, J Biol Chem 278:24461-24468 | PMID 12711600; DOI 10.1074/jbc.M212659200 | abstract, PubMed connector | section 6 |
| Jung et al. 2019, J Cell Sci 132(20) | PMID 31562188; DOI 10.1242/jcs.232645; PMC6826009 | abstract, PubMed connector | section 6 |
| Yan et al. 2001, J Biol Chem 276:8500-8506 | PMID 11113152; DOI 10.1074/jbc.M010361200 | abstract, PubMed connector | section 6 |
| Qualls-Creekmore et al. 2017, Biochem Biophys Rep 10:157-164 | PMID 28955743; DOI 10.1016/j.bbrep.2017.03.011; PMC5614657 | abstract, PubMed connector | section 6 |

Licences: Jiang et al. 2013 was verified on Opus before this pass (section 2). The six works read by abstract today
have no licence verified by this pass; that is Opus work, and each is quoted here by a phrase of its abstract only.
No `docs/references.bib` entry was built by this pass; the table gives what the session needs to build them.

Saved in `scratchpad/fable_queue_1212/N62_pages/` (outside git):

| file | what | SHA-256 |
| --- | --- | --- |
| `jiang2013_raw.txt` | text layer of the supplied PDF, reading order, extracted 12 December 2026 | `2cf386ef83ce1785b390fa9746151ac10d113d6acb69c6ad8d26aeb675b45013` |
| `jiang2013_layout.txt` | the same, page layout kept | `842c37a2d232c794ed23131b9f9ff42ea601642e188e6a494bbe7343776ed291` |
| `pubmed_searches_2026-12-12.md` | the two PubMed queries, their record lists and the eight abstracts' relevant phrases, about 15:31 UTC | `6181b44605aad7ffc1f2eb0bf5dc223d5aa1085d6df82f9728b3c916f33fa086` |

Refusals, failures, permission requests, text addressed to an AI: no permission request was made or left unanswered;
no site refused the reader; no page read carried text addressed to an AI assistant. One transient failure: Europe
PMC's `fullTextXML` for PMC3583495 (see the progress log for the times); not a refusal, and not needed for the
reading, since the owner's copy is the version of record.

## 9. Limits of this pass

- The supplemental material was not read (section 2).
- Jiang et al. 2008 and 2007 and Yoshimura et al. 1996 were not re-read; what is said of them is what the filed
  cyclase record, checked on 8 December 2026, holds.
- The second-source search was of PubMed titles and abstracts; a Gβγ test of AC7 reported only in the body of a
  paper about something else would not be found by it.
- The quotations were taken from the text layer and compared with it by script (progress log); checking them against
  a second rendering is an Opus step and was not possible today, Europe PMC not answering.
