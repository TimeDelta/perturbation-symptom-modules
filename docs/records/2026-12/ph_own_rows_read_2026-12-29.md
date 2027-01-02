# Why the pH optimum rows of 17 proteins disagree with themselves, and which reaction each value was measured on

Recorded 29 December 2026. Research, read on Fable (`claude-fable-5-2`) by the session, for decision 9.205, which the
owner ruled the same day by choosing "No pair, then read the 18 on Fable" (the count is 17: section 16 of
`docs/records/2026-12/curated_enzyme_ph_optima_2026-12-28.md`). The working log is
`docs/records/2026-12/ph_own_rows_read_2026-12-29.progress.md`; it holds every address, saved copy and SHA-256.

## 1. What was asked and what was read

Seventeen human proteins carry, in `configs/curated_enzyme_ph_optima_draft.csv`, two or more qualifying pH optimum
rows that differ by more than 0.1 pH units. Since commit `89475709` none of them carries an ionisation pair. The
question for each: why do the rows differ, and which reaction of the graph was each value measured on?

The rows cite 25 papers. What was read:

- **The PubMed record of all 25** (title, abstract, MeSH terms), through the PubMed connector.
- **Full text of 7 papers**: 25606689 (MDH1) and 18948378 (FMO) as PubMed Central pages through
  `experiments/read_public_page.py`; 33713388 (CTSD) through the PubMed connector's full-text tool; 23698001 and
  25336638 (MPST), 11054422 (TPP1) and 12907687 (CHSY3) as passages from the Consensus full-text tool, each after its
  Crossref version-of-record entry showed CC BY 4.0. **The Consensus passages are not the version of record and no
  quotation from them has been checked against a second rendering yet**; that check is owed (an Opus step).
- **Four UniProt entries** (Q9ULC5, Q15067, P31213, P27169) through the reader.
- **Not read, with the routes tried**: section 5.

Which reactions each protein catalyses was read from release v0.5 (`data/releases/v0.5/graph_full/nodes.parquet`,
29 December 2026, run `run_y1xwcbqph0m9jgsgkt4azkjfsj`).

## 2. The finding in one paragraph

The 17 do not share one cause. **Five carry a row that is not theirs or is not an optimum** (a row of another
isoenzyme filed under the shared EC number, a bacterial enzyme, or the two ends of the range a paper assayed). **Three
have two real optima because the protein has two activities**, and for two of those the graph already holds the two
activities as separate reactions. **Two are splice variants of one gene.** **Four are the same reaction measured two
ways**, which no assignment to reactions can separate. **Three do not disagree at all**: a stated value lies inside
the other row's range, or two laboratories are 0.2 apart on a value one of them calls "about". Only the first group
can be settled by correcting rows; the others need a rule from the owner (section 4).

## 3. The 17, one by one

Each entry gives the rows, what was read, the verdict, and how sure it is. "Graph" names reactions of release v0.5.

### Rows that are not the protein's own, or are not optima

**FMO1** (Q01740; rows 8.5 "FMO1 and FMO3", 8.5 "with NADPH", 9.5 "FMO2.1"). Francois et al. 2009 (PMID 18948378,
full text): "The pH optimum for the oxidation of TAZ at a concentration of 10 μM was 8.5 for human FMO1 and FMO3 and
9.5 for human FMO2.1 and EtaA ( Fig. 7 )." **The 9.5 row is FMO2's**, filed on FMO1 because the enzymes share EC
1.14.13.8. FMO1's own rows then agree at 8.5. The table already holds FMO2 (Q99518) at 9.5 from another paper (PMID
19420133). The second 8.5 row (PMID 32156684, hypotaurine) is for the one reaction FMO1 catalyses alone in the graph,
MAR13083; that paper's text was not read. Sure.

**SRD5A2** (P31213; rows 5.0-5.5 "SRD5alpha2 has a sharp pH-optimum", 6.9 "SRD5alpha3", and 6.0-8.5 "SRD5alpha1 has
a broad pH range", which fails the range bar). All three are from one review (Langlois et al. 2010, PMID 19686747),
and BRENDA filed its sentences on three isoenzymes on this one accession. **By the rows' own commentary 6.9 is
SRD5A3's** and 5.0-5.5 is SRD5A2's. UniProt agrees in direction for P31213: "Optimally active at acidic pHs." The
review was not read, and a review is a secondary source for every one of the three. Fairly sure of the assignment;
the value itself rests on one secondary source.

**PON1** (P27169; rows 8.0 uncommented, 10.5 "methylphosphonic acid hydrolysis", 10.5 "paraoxonase activity of
recombinant PON1-hFc or PON1"). The methylphosphonic acid row cites Lyagin et al. 2016 (PMID 26932546), whose title
and abstract are about "hexahistidine-tagged organophosphorus hydrolase (His6-OPH)" and whose MeSH terms are
"Alphaproteobacteria" and "Bacterial Proteins" with no "Humans". **That row is a bacterial enzyme's.** The other two
remain and still differ: 8.0 from the crystal structure paper (PMID 15098021, not read, so whether 8.0 is an optimum
or an assay pH is not known) and 10.5 for paraoxon (PMID 27838376, not read). The graph holds one PON1 reaction,
MAR03920 "arylesterase (homocysteine-thiolactone)", and no paraoxon reaction, so the 10.5 row is not for a reaction
of the graph. Sure of the bacterial row; the rest is open.

**MDH1** (P40925; rows 6.5 "NAD+ reduction" and 9.0 "NADH oxidation"). Dasika et al. 2015 (PMID 25606689, full
text): the enzyme is "cMDH enzyme from porcine heart", bought from Sigma; the word "optimum" does not occur; pH was
varied "between 6.5 and 9.0". The paper's one statement of a maximum is from its fitted model: "the cMDH activity
exhibits a peak at pH 8 while the mMDH activity increases with pH for all concentrations of NAD and MAL". **Both rows
fail twice: the enzyme is pig's, and 6.5 and 9.0 are the ends of the range assayed.** MDH1 has no human optimum
here. Sure.

**MDH2** (P40926; the same two values, PMID 25606688, same authors). The abstract gives "pH ranging between 6.5 and
9.0" and the MeSH terms give "Swine" and no "Humans"; the companion paper above, read in full, says the mitochondrial
enzyme's activity "increases with pH" across the range. **The same verdict as MDH1**, from the record and the
companion paper; the full text was refused (section 5). Fairly sure.

### Two activities of one protein, each with its own optimum

**CHSY3** (Q70JA7; 5.8 with UDP-glucuronic acid, 6.2 with UDP-GalNAc). Yada et al. 2003 (PMID 12907687, Consensus
text): "CSS3 exhibited optimum activity at pH 5.8 and 6.2 in MES buffer with GlcUAT-II and GalNAcT-II, respectively
(Fig. 3, A and C)." **5.8 belongs to the glucuronic acid transfer and 6.2 to the N-acetylgalactosamine transfer.**
The graph holds both kinds for CHSY3 (for example MAR07494 and MAR07493), all in the Golgi. Sure, subject to the
quotation check.

**BLVRA** (P53004; 6.7 with NADH, 8.7 with NADPH). The cited paper (Florczyk et al. 2011, PMID 20934804) is a study
of mouse fibroblasts that overexpress the enzyme (MeSH "Mice", "NIH 3T3 Cells", no "Humans"), not an enzymology
paper, and was not read. **The two values are one per cofactor, and the graph holds the two cofactors as two
reactions**: MAR04764 "Bilirubin:NAD+ oxidoreductase" and MAR08634 "Bilirubin:NADP+ oxidoreductase". The assignment
is clear from the rows' commentary; what is missing is a primary measurement on the human enzyme. The session
recalls, without having read it for this pass, that the two pH optima with two cofactors are a long-reported
property of biliverdin reductase; that is a lead for a source, not evidence.

**TPP1** (O14773; 3.0 "endopeptidase", 5.0 "N-terminal tripeptidyl exopeptidase", both PMID 29378960; 4.5-5.0 on
Ala-Ala-Phe-AMC, PMID 11054422). Lin et al. 2001 (Consensus text): "The rate of TPP-I/CLN2p inactivation by DFP was
most rapid at pH ~ 4.5 (Fig. 4, top panel ). This pH dependence was similar to that of enzymatic activity assayed
using the AAFAMC TPP-I substrate (Fig. 4, bottom panel )." So the text gives no number for the activity optimum, and
BRENDA's 4.5-5 is a reading of a figure. The 2018 paper behind 3.0 and 5.0 could not be read. **By BRENDA's
commentary the two exopeptidase rows (4.5-5.0 and 5.0) agree, and 3.0 is a second activity, cutting inside a
protein.** In the graph TPP1 alone catalyses MAR03044 "Tripeptidyl-Peptidase I" and is one of 17 genes in the rule of each of 15 "Protein
degradation" reactions; which of those the endopeptidase value would belong to is a modelling choice. Fairly
sure for the exopeptidase pair; open for 3.0.

**CTSD** (P07339; 3.5 "nucleic acid substrates", 5.0 uncommented). Zhang et al. 2023 (PMID 37826948, abstract):
"NAs were efficiently digested between pH 3.0 and 5.0, and the optimum pH was 3.5". The graph holds no nucleic acid
reaction for CTSD; all 15 of its reactions are "Protein degradation" in the lysosome. Čaval et al. 2021 (PMID
33713388, full text): "It was determined that the optimal pH efficiency for Cathepsin L was pH 3 and for Cathepsin D
at pH 5 (Fig. 4)"; the enzymes "were purchased from Sigma-Aldrich", the substrate is a therapeutic antibody and the
measure is how completely it is cut for mass spectrometry. **3.5 is for a reaction the graph does not hold. 5.0 is on
a protein, but it is the yield of a digestion protocol on one folded antibody, with an enzyme whose species the
paper's sentence does not give.** Neither is a clean optimum for CTSD's reactions in the graph. Sure of what each
row is; what to do with them is the owner's.

### Splice variants of one gene

**ACSL5** (Q9ULC5; 7.5-8.5 and 9.5, PMID 17681178). UniProt: "[Isoform 1]: ... Optimum pH is 9.5." and "[Isoform 3]:
... Optimum pH is 7.5-8.5."; isoform 1 is "ACSL5b, ACSL5-fl", the displayed sequence, and isoform 3 is
"ACSL5delta20". The paper's abstract: "In contrast with the splice variant ACSL5-Delta 20, recombinant and purified
ACSL5-fl protein is active at a highly alkaline pH." **Two splice variants, one reaction; the curated table dropped
the isoform label.** The abstract also says the two are expressed in different proportions along the crypt-villus
axis of the intestine, so neither is simply "the" enzyme. Sure of the cause.

**ACOX1** (Q15067; 7.5-8.5 and 8.5, PMID 17603022). UniProt: "[Isoform 1]: ... Optimum pH is 8.5." and "[Isoform
2]: ... Optimum pH is 7.5-8.5." **Two isoforms, and no real disagreement**: isoform 1's 8.5 lies inside isoform 2's
range. The rows fail the tolerance only because a range is compared by its midpoint, 8.0. Sure.

### One reaction measured two ways

**MPST** (P25325; 8.2 and 10.5). Yadav et al. 2013 (PMID 23698001, Consensus text): "MST exhibits a bell-shaped
dependence on pH with a maximum at 8.21 ± 0.03 and inflection points at 7.2 and 9.2", in a continuous lead sulfide
assay with 2-mercaptoethanol over pH 4.5 to 10.5; the same passage says "MST activity has often been measured at
high pH (21, 39), making it difficult to evaluate the physiological significance of the reported kinetic data."
Fräsdorf et al. 2014 (PMID 25336638, Consensus text): "a bell-shaped curve with a pH maximal of 10.5 for both TUM1
isoforms", over pH 7.0 to 11.0, as "the amount of produced sulfide per min". **Both are real measurements on human
MPST of the same reaction; they differ by assay.** Under the uniform-method rule of CLAUDE.md the difference is
method-dependent and is not read as physiology. Sure. An inference of the session, not from either paper: the
acceptor thiol's own ionisation may move the apparent optimum, since both assays need a thiol to release sulfide.

**CP** (P00450; 5.7 in phosphate buffer, 6.5 in acetate buffer, both PMID 5925868, Osaki 1966). The paper could not
be read: PubMed holds no abstract and the Consensus tool holds no text. A Consensus search record shows an abstract
with "at pH 6.5, at which ferroxidase gave the maximum activity ... in an acetate buffer", but attaches it to a 1967
paper's DOI, so it is not relied on. **By the rows' commentary: one reaction (MAR03991, extracellular), one paper,
two buffers.** Method-dependent. Not sure beyond the commentary.

**GMPR2** (Q9P2T1; 7.1 and 7.8, "enzyme shows 2 maxima", PMID 12009299). Not read; the abstract does not mention
pH. **By the commentary, one pH profile with two peaks, on the one reaction GMPR2 has in the graph (MAR04419).**
There is nothing to assign. Not sure beyond the commentary.

**ALDH2** (P05091; 8.5 and 9.5, both uncommented, PMID 18621017). Glatt et al. 2008 studied "two human aldehyde
dehydrogenases (ALDH2 and 3A1)" on several pyrene aldehydes; the abstract gives no pH. The table holds an 8.5 row for
ALDH3A1 from the same paper. **Cause not determined**: the two values may be two substrates, or one may be
ALDH3A1's. The paper has to be read.

### Rows that do not really disagree

**ARG1** (P05089; 9.0-9.5 and 9.5). García et al. 2009 (PMID 18957279, abstract): "kinetically indistinguishable
from the wild-type enzyme at the optimum pH of 9.5". **The stated 9.5 lies inside the other row's range**; the rows
fail only because the range is taken at its midpoint, 9.25. One reaction, which ARG1 alone catalyses (MAR03816).
Sure.

**LRAT** (O95237; "about" 9.0 and 9.2). Xue and Rando 2004 (PMID 15147196, abstract): "the two pK(a) values of 8.22
and 9.95 observed in the pH vs rate profile", whose midpoint is 9.085. Horchani et al. 2014 (PMID 24613493) was
refused. **Two laboratories, one reaction, 0.2 apart, one value given as approximate.** The rows fail a tolerance
tighter than the measurements. Sure of the cause. LRAT is also a protein whose own two ionisation constants are
measured (a separation of 1.73, against the common 2.28 of decision 9.200).

## 4. What follows, and what is the owner's to rule

**Corrections of rows (no rule needed).** Five rows are wrong on their face and one protein's two rows fail twice:
FMO1's 9.5 (FMO2's), SRD5A2's 6.9 (SRD5A3's), PON1's bacterial 10.5, MDH1's two and MDH2's two. With them marked,
FMO1 agrees with itself at 8.5 and SRD5A2 at 5.0-5.5; MDH1 and MDH2 have no qualifying row; PON1 still disagrees.

**Questions that need a ruling, each on its own case** (CLAUDE.md, "Related decisions are decided one by one"):

1. **A centre per reaction.** CHSY3 and BLVRA have one optimum per activity and the graph holds the activities as
   separate reactions. Today a protein has one centre. Giving a reaction the optimum measured for it is the more
   physiological version; it needs the table to name a reaction class per row and the code to key a centre by
   protein and reaction. TPP1's endopeptidase value and CTSD's two rows are the harder cases of the same question.
2. **A stated value inside another row's range.** ARG1, ACOX1 and TPP1's exopeptidase rows fail only on the
   midpoint. Reading "9.0-9.5" and "9.5" as agreement would restore them. LRAT (0.2 apart, "about") is next to this
   but is a question about the tolerance, not about ranges.
3. **Splice variants.** ACSL5's node stands for the gene. Whether it takes the displayed isoform's 9.5, or nothing.
4. **One reaction, two methods.** MPST, CP and GMPR2 stay without a centre under the uniform-method rule unless the
   owner picks a method for a case. For MPST the 8.21 profile is the one measured over the wider range and with a
   fit, and its authors argue that high-pH values are hard to interpret physiologically; that is their argument and
   the session's reading of it, not a ruling.

## 5. What could not be read, and the routes tried

| Paper | Protein | Routes tried on 29 December 2026 |
|---|---|---|
| PMID 29378960, doi 10.1073/pnas.1719808115 | TPP1 (3.0, 5.0) | PubMed connector: no full text from PMC; PMC page: a check that the visitor is human; Crossref: 429 three times; PNAS's licence is not open, so no Consensus route |
| PMID 25606688, doi 10.1016/j.bpj.2014.11.3467 | MDH2 | connector: no full text; PMC page: human check; Europe PMC `fullTextXML`: 500; Crossref vor entry is Elsevier's user licence, not open |
| PMID 24613493, doi 10.1016/j.bbapap.2014.02.022 | LRAT (9.2) | connector: no full text; PMC page: human check; Crossref: 429 |
| PMID 17603022, doi 10.1016/j.bbrc.2007.06.059 | ACOX1 | connector: no full text; PMC page: human check; Crossref: tdm entry only. UniProt's entry was read instead |
| PMID 5925868, doi 10.1016/S0021-9258(18)99669-9 | CP | no PMC copy; Crossref vor CC BY 4.0; Consensus holds no text |
| PMID 18621017, doi 10.1016/j.abb.2008.06.020 | ALDH2 | no PMC copy; Crossref: tdm entry only |
| PMID 12009299, doi 10.1016/s1357-2725(02)00024-9 | GMPR2 | no PMC copy; Crossref: tdm entry only |
| PMID 15098021, doi 10.1038/nsmb767 | PON1 (8.0) | no PMC copy; Crossref: publisher's tdm terms |
| PMID 27838376, doi 10.1016/j.pep.2016.11.003 | PON1 (10.5) | no PMC copy; Crossref: 429 |
| PMID 20934804, doi 10.1016/j.canlet.2010.09.003 | BLVRA | no PMC copy; Crossref: tdm entry only |
| PMID 19686747, doi 10.1016/j.ygcen.2009.08.004 | SRD5A2 | no PMC copy; Crossref: 429 |
| PMID 17681178, doi 10.1053/j.gastro.2007.06.005 | ACSL5 | no PMC copy; Crossref: tdm entry only. UniProt's entry was read instead |
| PMID 32156684, doi 10.1124/dmd.119.089995 | FMO1 (hypotaurine) | no PMC copy; Crossref: tdm entries only |
| PMID 37826948, doi 10.1016/j.bbrc.2023.10.006 | CTSD (3.5) | abstract read; Crossref: no version-of-record entry |

The publishers' own pages were not requested: for these publishers the reader has met a check that the visitor is
human on every earlier pass. The papers that would change a verdict if read are the first three and the two of
ALDH2 and GMPR2; the owner may be able to supply them (`data/raw/owner_supplied/`).

## 6. What is and is not checked

- Quotations from the two PubMed Central pages, the connector's full text and the UniProt entries were copied from
  the saved files named in the working log.
- Quotations from the four Consensus texts were copied from the tool's answer in the session; the passages were not
  saved to disk as files and have not been checked against a second rendering.
- Abstract quotations are from the PubMed records as the connector returned them.
- The Crossref licence entries were read on Fable in the course of this pass, to see which papers the Consensus route
  is open for; CLAUDE.md puts licence verification on Opus, so they are recorded here as read, not as verified.
- No `docs/references.bib` entry has been built for any of the 25 works (an Opus step).
- Nothing in this record has been rechecked by a second pass.

## 7. Dated addition, 30 December 2026: the primary read for BLVRA

The owner ruled BLVRA's case on 30 December 2026, on the card "Decide whether BLVRA's two reactions each take their
own cofactor's pH optimum", by choosing "Per reaction, after the primary read". This section is that read, made the
same day on Fable (`claude-fable-5-2`). The log's steps 10 to 19 hold the addresses, saved copies and SHA-256s.

**BRENDA's two citations are not measurements on the human enzyme.** PMID 20934804 is the mouse fibroblast study of
section 3. PMID 18276984 (Florczyk, Jozkowicz and Dulak 2008, Pharmacol Rep 60:38-48, PMC5536200) is a review; its
full text, read through the PubMed connector, has the sentence the rows rest on: "The reduction of biliverdin by the
biliverdin reductase is coupled to the oxidation of pyridine nucleotide cofactors, NADH and NADPH, which are used at
different pH optima: 6.7 and 8.7, respectively [35]." The sentence names no species, and the tool returns no
reference list, so reference 35 is not identified. **So 6.7 and 8.7 are not established as values of the human
enzyme**, although both lie inside the human ranges below.

**The measurements on the human enzyme, from their PubMed records** (abstracts; no full text was reached):

- Maines and Trakshel 1993 (PMID 8424666, Arch Biochem Biophys 300:320-326, doi 10.1006/abbi.1993.1044), the enzyme
  purified from human liver: it "is dual cofactor and dual pH dependent", and "At pH 6.0-7.0 the NADH was the more
  effective cofactor, whereas at pH 8.5-8.75 NADPH was the preferred cofactor." These are ranges, and they state
  which cofactor is the more effective in each range, not an optimum of either reaction.
- Yamaguchi, Komoda and Nakajima 1994 (PMID 7929092, J Biol Chem 269:24343-24348, doi
  10.1016/s0021-9258(19)51088-2), a second laboratory, four isozymes purified from human liver, of which III and IV
  are the biliverdin-IX alpha reductases: "The optimum pH of the reaction with NADPH for isozymes I and II was 8.2
  whereas that for isozymes III and IV was 7.4." Also "It was assumed that NADPH rather than NADH was the
  physiological electron donor in the intracellular reduction of biliverdin", with Km values for NADH of 7.9 and
  23.4 mM for III and IV against 10.9 and 34.1 microM for NADPH.
- Maines et al. 1996 (PMID 8631357, Eur J Biochem 235:372-381, doi 10.1111/j.1432-1033.1996.00372.x), the enzyme
  expressed in E. coli: it "demonstrated dual pH and cofactor dependence", and "the human enzyme may also use NADH
  as cofactor"; the abstract gives no pH.
- UniProt P53004 (read 30 December 2026) summarises the three: "NADH is used at the acidic pH range (6-6.9) and
  NADPH at the alkaline range (8.5-8.7) (PubMed:7929092, PubMed:8424666, PubMed:8631357). NADPH, however, is the
  probable reactant in biological systems (PubMed:7929092)." It lists the two reactions apart (Rhea 15797 with
  NAD+, Rhea 15793 with NADP+) and has no "pH dependence" line. It is a curator's reading of the same three papers
  and not a fourth source.

**What this supports.** One value per cofactor is supported in kind by two works and by UniProt. The numbers are
not settled:

- **The NADPH reaction (MAR08634) has two human measurements that differ by more than one unit**: 7.4 (Yamaguchi,
  stated as an optimum) against 8.5 to 8.75 (Maines, stated as the range where NADPH is preferred). This is the
  case of section 4's question 4, one reaction measured two ways, inside the case of question 1. It is also the
  reaction both Yamaguchi and UniProt call the physiological one. The choice changes the weight's response: from
  the cytosol's resting 7.2 (`graph/compartment_resting_ph.py`), a shift of 0.3 units down and up gives 0.93 and
  1.01 with a centre of 7.4, and 0.60 and 1.49 with 8.625, the midpoint of Maines's range (run
  `run_b74e6hmssv708s5z9af9ecz4m0`, 30 December 2026, the separation of 2.28).
- **The NADH reaction (MAR04764) has one laboratory's range**, 6.0 to 7.0 (midpoint 6.5, a width of 1.0, which is
  the widest the bar of decision 9.200 admits), stated as cofactor preference. Yamaguchi's abstract gives no pH for
  NADH.

So nothing is built from this read. A per-reaction centre for either reaction needs the pH profiles in the papers'
figures, which the abstracts do not give.

**The two reactions are not at the Gaussian meanwhile.** In release v0.5
(`data/releases/v0.5/graph_full/nodes.parquet`, measured 30 December 2026, runs `run_zey3yepztx50xy0vx5bcqg6tj8`,
`run_nm7zbea0teenmhz78we09z8v81`) both reactions are cytosolic and carry the rule "ENSG00000090013 or
ENSG00000106605", BLVRB or BLVRA. BLVRA is held back, BLVRB (P30043) carries a centre of 5.0, and a reaction with
one sourced catalyst takes that catalyst's centre, **so both bilirubin reactions carry the constants (3.86, 6.14)
today**, with which the same shifts of 0.3 down and up give 1.85 and 0.52 (the same run): acidification nearly
doubles the weight, the opposite sign to every centre the human measurements of BLVRA's NADPH reaction suggest. The 5.0 is BRENDA's row "sharp optimum, in citrate buffer" from Cunningham, Gore and Mantle 2000 (PMID
10620517, Biochem J 345:393-399), whose abstract reads "both the flavin reductase and biliverdin reductase
activities of the enzyme exhibit a sharp optimum at pH 5 in citrate buffer" and "indicating that citrate may
directly affect the enzyme's behaviour at pH 5". Against it, Yamaguchi's 8.2 with NADPH is for isozymes I and II,
the biliverdin-IX beta reductases, which "used biliverdin-IX beta, -IX gamma, and -IX delta as substrates but not
biliverdin-IX alpha"; the review says the same of the gene, "BVRB does not reduce BV-IXα at all". **So BLVRB's 5.0
has a second human measurement against it that the table does not hold, the authors of the 5.0 suspect the buffer,
and BLVRB is not the enzyme of the alpha isomer.** Whether the graph's gene rule should name BLVRB on these two
reactions is a question for the graph's curation and is not taken up here.

**The same pattern elsewhere** (run `run_j3zemxga6dr48scf1c298s8e2n`, release v0.5, 30 December 2026): 333
reactions name one of the 13 held-back proteins, and 6 of them carry a pair from another catalyst: MAR04764 and
MAR08634 (BLVRA held; BLVRB 5.0), MAR03920 (PON1 held; PON3 8.5), MAR08506 and MAR08778 (ALDH2 held; ALDH9A1 9.4)
and MAR20114 (ACOX1 held; DAO 9.75). The rule of decision 9.205 takes the pair from a protein whose rows disagree;
it does not say what a reaction does when such a protein is one of several catalysts, and the code treats the held
protein as unsourced. **That is the owner's to rule.**

**Routes tried for the three full texts** (30 December 2026):

| Work | Routes and what each answered |
| --- | --- |
| PMID 8424666, doi 10.1006/abbi.1993.1044 | no PMC copy; Crossref HTTP 429 three times, to be repeated |
| PMID 7929092, doi 10.1016/s0021-9258(19)51088-2 | jbc.org: robots disallow; sciencedirect.com: HTTP 403; Crossref: version-of-record CC BY 4.0 from 2020-10-24 (verified by an Opus pass on the saved record); Consensus: "open access, but Consensus holds no text for it" |
| PMID 8631357, doi 10.1111/j.1432-1033.1996.00372.x | no PMC copy; Wiley: HTTP 403; Crossref: Wiley's terms, not an open licence, so no Consensus route |

**Not checked.** The abstract quotations are as the PubMed connector returned them. The review's sentence is from
the connector's full text, not from a saved page. That isozymes III and IV are BLVRA rests on their substrate (the
alpha isomer) and on UniProt citing the paper for P53004, not on a sequence in the abstract. No `docs/references.bib`
entry has been built for the five works of this section. Nothing here has been rechecked by a second pass.

## 8. Dated addition, 30 December 2026 (afternoon): the three full texts for BLVRA

The owner supplied the three papers of section 7 the same day ("here's all 3"). They are saved out of git under
`data/raw/owner_supplied/` (file names and SHA-256s in the log's step 20) and were read on Fable
(`claude-fable-5-2`): the 1993 paper as page images, since the scan has no text layer; the other two from their
text layers, with each pH figure cropped and read by eye. The log's steps 20 to 26 hold the readings.

**What each paper states.**

- Maines and Trakshel 1993, enzyme purified from human liver (p. 323): "The pH optimum with NADH as the cofactor
  was 6.0-7.0, and that with NADPH was about 8.5-8.75." Legend of its Fig. 5: "Enzyme activity with NADH was
  measured using phosphate buffer at the indicated pH range, whereas activity with NADPH was assayed using Tris-HCl
  buffer." So the full text does state optima; section 7, written from the abstract, said it stated only which
  cofactor is the more effective, and that is corrected here.
- Maines et al. 1996, the human cDNA expressed in E. coli, assayed in extracts: "with NADH as cofactor, there was a
  broad optimum between pH 6.0-7. When NADPH was used as the cofactor, a somewhat sharper peak was observed at pH
  8.5". Legend of its Fig. 4: NADH "in sodium phosphate over the range pH 5.5-9", NADPH "using Tris/HCl pH 7-10".
- Yamaguchi et al. 1994, four isozymes purified from human liver: "The pH profile of the enzyme activity using an
  NADPH cofactor was studied using 0.1 M potassium phosphate and 0.1 M Tris/HCl buffers (Fig. 5). The maximum
  activity was at pH 8.2 for isozymes I and II and at pH 7.4 for isozymes III and IV in phosphate buffer." The paper
  has no profile with NADH.

**Which isozyme is which gene** is settled by sequence, which section 7 could not say. Yamaguchi: the N-terminal
sequence of "isozyme III (Fig. 3), which was identical to that reported for the human liver biliverdin reductase
(30)", so III is BLVRA. UniProt P30043 cites the paper for "PROTEIN SEQUENCE OF 2-21", so isozyme I is BLVRB.

**The profiles, read off the figures by eye** (approximate; each in its figure's own units):

| Profile | Buffer | Points (pH: activity) | Highest point |
| --- | --- | --- | --- |
| NADH, 1993, liver | phosphate | 6.1: 3,900; 7.0: 3,700; 7.5: 3,050; 8.0: 2,300; 8.5: 550 | 6.1, the lowest pH assayed |
| NADH, 1996, expressed | phosphate | 5.5: 56; 6.0: 85; 6.5: 80; 7.0: 76; 7.5: 65; 8.0: 42; 8.5: 8; 9.0: 1 | 6.0 |
| NADPH, 1993, liver | Tris | 7.0: 930; 7.5: 1,180; 8.0: 1,720; 8.5: 1,900; 8.75: 1,750; 9.0: 1,130; 9.5: 80 | 8.5 |
| NADPH, 1996, expressed | Tris | 7.0: 3; 7.5: 4; 8.5: 33.5; 9.0: 20; 9.5: 3; 10.0: 0.5 | 8.5 |
| NADPH, 1994, isozyme III | phosphate | 6.6: 2.0; 7.0: 2.5; 7.4: 3.0; 7.8: 2.4; 8.2: 1.8; 8.6: 0.8 | 7.4 |
| NADPH, 1994, isozyme IV | phosphate | 6.6: 2.0; 7.0: 2.3; 7.4: 2.5; 7.8: 2.3; 8.2: 1.7; 8.6: 1.1 | 7.4 |
| NADPH, 1994, isozyme III | Tris | 7.4: 3.5; 7.8: 4.2; 8.2: 4.8; 8.6: 1.5; 9.0: 0.5; 9.4: 0.1 | 8.2 |
| NADPH, 1994, isozyme IV | Tris | 7.4: 4.2; 7.8: 5.0; 8.2: 4.1; 8.6: 1.6; 9.0: 0.3; 9.4: 0.15 | 7.8 |

**What the full texts settle.**

1. **BRENDA's 6.7 and 8.7 are the rat's numbers.** The 1993 paper's introduction says the rat enzyme "was unique
   in having two distinct pH optima, 6.7-6.9 and 8.5" (its reference 9, Kutty and Maines 1981). No paper here
   reports 6.7 or 8.7 as a measurement on the human enzyme.
2. **The NADH reaction (MAR04764): 6.0 to 7.0, stated in both of Maines's papers.** The 1996 profile has the acid
   limb the 1993 one lacks (5.5 is at about two thirds of the maximum at 6.0). The range is 1.0 wide, the widest
   the bar of decision 9.200 admits, and its midpoint is 6.5. The two-ionisation form with a centre of 6.5 and the
   separation of 2.28 follows both profiles (root-mean-square difference 0.12 and 0.08, each scaled to its top;
   run `run_f2nanp9a0tfvvv2n4typvrvtns`). One laboratory, two preparations.
3. **The NADPH reaction (MAR08634): the two laboratories' stated values differ mainly because their buffers
   differ.** Maines's 8.5 to 8.75 is in Tris; Yamaguchi's 7.4 is "in phosphate buffer", and Yamaguchi's own Tris
   profiles of the same enzyme peak at about 8.2 (isozyme III) and 7.8 (IV), with more activity than in phosphate
   at every pH both buffers share. So with the cofactor held fixed, the buffer alone moves the maximum by 0.4 to
   0.8 units. **In Maines's design the cofactor and the buffer change together** (NADH in phosphate, NADPH in
   Tris), so how much of the "dual pH optimum" belongs to the cofactor cannot be read from those two papers alone;
   Yamaguchi's phosphate profile with NADPH still peaks at 7.4, which is 0.9 above the midpoint of the NADH
   plateau and 1.4 above its highest point, so some of it does.
4. **Near the cytosol's resting pH the profiles agree more than their maxima do** (the same run; activity relative
   to 7.2 by interpolation). With NADPH an acid shift of 0.3 gives 0.86 and 0.93 (phosphate; the Tris profiles have
   no point below 7.0) and an alkaline shift of 0.3 gives 1.04 and 1.02 (phosphate), 1.15 and 1.18 (Tris). The
   form gives 0.93 and 1.01 with a centre of 7.4, and 0.63 and 1.41 with 8.5. **So with the common separation, a
   centre of 8.5 overstates the response near rest of every profile that was measured there, Maines's own
   included**, because the Tris profiles have a broad acid limb (the 1993 one is still at half its maximum 1.5
   units below it) that a 2.28-wide bell does not have. Over each profile's whole range the form with 8.5 fits
   Maines's two profiles better (0.27 and 0.39 against 0.35 and 0.54 with 7.4) and the form with 7.4 fits
   Yamaguchi's four better (0.16, 0.06, 0.19, 0.15 against 0.47, 0.46, 0.52, 0.54).
5. **BLVRB's values are not measurements on the alpha isomer.** Yamaguchi: isozymes I and II "were specific for
   biliverdin-IX beta and did not reduce biliverdin-IX alpha"; UniProt P30043: "Does not reduce bilirubin IXalpha
   (PubMed:10858451, PubMed:18241201, PubMed:7929092)". Its 8.2 with NADPH is on the beta isomer, and its 5.0 in
   citrate is stated for the flavin reductase and biliverdin reductase activities of that enzyme. The graph's two
   reactions convert "biliverdin" to "bilirubin" (MAM01399c, MAM01396c) with no isomer named; the isomer haem
   oxygenase makes after the fetal stage is the alpha one (Yamaguchi's discussion).
6. **The two laboratories also disagree on NADH's Km**, which bears on whether the NADH reaction runs in a cell and
   not on its pH weight: Yamaguchi 7.9 and 23.4 mM; Maines 1996 50 microM, with "(We previously reported a value of
   465 microM for this cofactor; the approximate tenfold difference in Km are due to reporting errors.)" and "both
   NADH and NADPH could serve as cofactor at physiological levels". Not settled here.

**What follows for the build the owner ruled ("Per reaction, after the primary read").**

- The table needs a way to say which reaction a row was measured on, and the code a centre keyed by protein and
  reaction. BLVRA's rows then read: NADH reaction, 6.0 to 7.0 (PMID 8424666 and 8631357); NADPH reaction, 8.5 to
  8.75 and 8.5 in Tris (the same two) and 7.4 in phosphate (PMID 7929092).
- **The NADH reaction takes 6.5** by the rules already ruled (a stated range up to 1.0 wide, at its midpoint).
- **The NADPH reaction is the owner's to rule**: its rows disagree by the rule of 9.205, and the disagreement is a
  difference of method (buffer), the case of section 4's question 4. The candidates are 7.4 (phosphate), 8.5
  (Tris) and no pair. Phosphate is an anion of the cytosol and Tris is not, though 0.1 M is far above the
  cytosol's phosphate; the phosphate profile is the only one measured on both sides of the resting pH; and point 4
  shows which centre the form needs to follow the measured response near rest. Those are the session's grounds
  for recommending 7.4, and they are an argument from the operating point, not a finding that 7.4 is the enzyme's
  true optimum.
- **BLVRB's rows are tagged to what they were measured on**, the flavin reductase reaction (MAR06511) for the 5.0,
  so that the two bilirubin reactions stop taking it. Yamaguchi's 8.2 for BLVRB joins the table as a row on the
  beta isomer, for which the graph has no reaction of its own.
- Whether the gene rule of the two bilirubin reactions should name BLVRB at all is a question for the graph's
  curation (CLAUDE.md, "No gene is chosen by analogy": three works say it does not reduce the alpha isomer) and
  is not decided here.
- Section 7's last question, what a reaction does when one of several catalysts is held back, no longer decides
  the bilirubin reactions once the rows are tagged; it stays open for the other four reactions.

**Not checked.** Every figure reading is by eye from a cropped page image, good to about a tenth of the smallest
axis division, and the interpolations and fits inherit that. The 1993 paper's sentences were read from page images
and typed, not copied from a text layer. Crossref's licence entries for the three papers were read on Fable in
passing (the 1994 one was verified by an Opus pass on 30 December; the other two are an Opus step). No
`docs/references.bib` entry has been built for the works of sections 7 and 8. Nothing here has been rechecked by a
second pass.

## 9. Dated addition, 30 December 2026 (later): the owner's ruling on the NADPH reaction, and the build

**The ruling.** Asked "Decide which measured pH optimum BLVRA's NADPH reaction (MAR08634) takes", with the options
"7.4, Yamaguchi in phosphate", "8.5, Maines in Tris" and "No pair, two methods disagree", the owner chose "7.4,
Yamaguchi in phosphate" (30 December 2026). Before choosing they asked "the papers were read and interpreted by
fable though?"; the answer given was that section 8 was read and written in this session on `claude-fable-5-2`,
that the one Opus pass verified licences and wrote the `docs/data_sources.md` rows and commit messages, and that
no second Fable pass has rechecked the section.

**What was built**, on Fable, the same day.

- **The table** (`configs/curated_enzyme_ph_optima_draft.csv`) has a column `measured_on_reactions`: the reaction
  nodes a row was measured on, separated by semicolons, empty on every row that speaks for its protein as a whole.
  `no_graph_reaction` marks a measurement on a reaction the graph has no node for. A new route,
  `primary_paper_full_text`, is taken before a UniProt comment and a BRENDA row. A new verdict,
  `set_aside_by_ruling`, marks a human measurement the owner's ruling does not use; no centre is read from it.
- **BLVRA's rows.** NADH, 6.0 to 7.0, value 6.5, on MAR04764, verdict `curated` (two papers of one laboratory on
  two preparations). NADPH in phosphate, 7.4, on MAR08634, `single_source`, with the ruling in its note. NADPH in
  Tris, 8.5 to 8.75, value 8.625, on MAR08634, `set_aside_by_ruling`. BRENDA's 6.7 and 8.7 (PMID 20934804) are
  marked `contradicted`: they are the rat enzyme's values (section 8, point 1).
- **BLVRB's rows.** The 5.0 of PMID 10620517 is tagged to MAR06511, the one flavin reductase reaction the graph
  gives BLVRB. Yamaguchi's 8.2 joins the table as a row on the beta isomer, tagged `no_graph_reaction`.
- **The code** (`graph/enzyme_ph_optima.py`): `centres_per_reaction_passing_the_bar` gives a centre per protein and
  reaction from the tagged rows, under the bar of decision 9.200 and the agreement rule of 9.205 applied within the
  reaction; `ionisation_constants_per_node` takes that centre on the reaction named and the protein's general
  centre elsewhere, and treats a protein whose rows are all tagged as unsourced on a reaction none of them name.
  `graph/compartment_ph.py` passes both to the encoder's inputs.

**Measured on release v0.5 after the build** (`data/releases/v0.5/graph_full/nodes.parquet`, 30 December 2026, run
`run_fv6a4smthfd87eqn9rst2qgt1y`).

| Quantity | Before | After |
| --- | --- | --- |
| Proteins that pass the bar | 282 | 282 (280 on untagged rows; BLVRA and BLVRB on tagged rows) |
| Proteins that carry a centre | 269 | 270 (268 general; BLVRA and BLVRB per reaction) |
| Proteins held back, their own rows disagreeing | 13 | 12 |
| Reactions with one sourced catalyst, with several that agree, with a pair | 1,637, 133, 1,770 | the same |
| Reactions whose sourced catalysts disagree | 416 | 416 |
| Reactions weighed (a pair, in one governed compartment) | 1,030 | 1,030 |
| MAR04764, bilirubin with NADH | (3.86, 6.14), BLVRB's 5.0 | (5.36, 7.64), BLVRA's 6.5 |
| MAR08634, bilirubin with NADPH | (3.86, 6.14), BLVRB's 5.0 | (6.26, 8.54), BLVRA's 7.4 |
| MAR06511, BLVRB's flavin reductase | (3.86, 6.14) | (3.86, 6.14) |

The reaction counts do not move because each bilirubin reaction had one sourced catalyst before (BLVRB) and has
one after (BLVRA). With the cytosol at 7.2, the weight of MAR04764 is 1.14 at 6.9 and 0.80 at 7.5, and that of
MAR08634 is 0.93 and 1.01 (the same run). Every tag names a reaction node of release v0.5.

**Choices of the session's own in this build, each open to the owner's correction.**

1. **BLVRB's 5.0 is tagged to MAR06511 without its paper's full text.** The abstract states the optimum for "both
   the flavin reductase and biliverdin reductase activities". Which flavin was assayed is not read, and MAR06511's
   flavin is FAD. The tag keeps what MAR06511 carried before and takes the 5.0 off the two bilirubin reactions.
2. **The two bilirubin reactions now take BLVRA's centre alone although their gene rule also names BLVRB.** That
   follows the rule already built, that a reaction takes the pair of its sourced catalysts and an unsourced one
   does not count. Whether the rule should name BLVRB is the graph-curation question of section 8, still open.
3. **A primary paper read in full outranks a database row** for the protein and reaction it was read for. No
   other protein has such a row yet.
4. **Where a protein's rows on one reaction give no centre, it does not fall back to its general centre there.**
   No protein is in that case yet.

**What this leaves of section 7's last question.** Four reactions carry a pair from one catalyst while another
catalyst is held back: MAR03920 (PON1 held; PON3 8.5), MAR08506 and MAR08778 (ALDH2 held; ALDH9A1 9.4) and
MAR20114 (ACOX1 held; DAO 9.75). That is the owner's to rule.

**Not checked.** The study sheet's figure 05 and equations table were read against the build and nothing in them
changed, except the equations table's "the 13 proteins", corrected to 12 at doc revision 335. No second Fable pass
has rechecked the read or the build. No `docs/references.bib` entries were built for the three papers.

**Checked by an Opus pass** (`claude-opus-5-5`, 30 December 2026): every quotation of the four new rows and of
section 8's sentences from the 1994 and 1996 papers is word for word in its source, the 1993 sentence by eye from
the page image of journal page 323. The differences are of rendering only: the papers print a dash where the rows
and this record have a hyphen ("6.0-7.0"), and Yamaguchi's sentence quoted in section 8, point 5, prints the Greek
letters, "were specific for biliverdin-IXβ and did not reduce biliverdin-IXα", where that point writes "IX beta"
and "IX alpha"; the table's row carries the printed form. BRENDA's "5" in BLVRB's row was not part of that check.

## 10. Dated addition, 30 December 2026 (evening): the held-back catalysts, and the three enzymes to rule first

**The ruling.** Asked "Decide what a reaction takes when one of its catalysts is held back", with the options "No
pair until the held one is ruled", "Keep the other catalyst's pair" and "Rule the three enzymes first", the owner
chose "Rule the three enzymes first" (30 December 2026). So nothing changes on the four reactions now, and PON1,
ALDH2 and ACOX1 each go to the owner on a card of their own. The session had recommended the first option.

**What each of the three would do to the graph**, on release v0.5 with the table as committed at `5a4677be`
(`data/releases/v0.5/graph_full/nodes.parquet`, 30 December 2026, runs `run_g8mdt10yp39qyn8q64apvevdt6` and
`run_9g7nmpe6dzqyfy39ndyv4f07n5`). Today 1,770 reactions carry a pair, 416 have catalysts that disagree and 1,030
are weighed.

| Enzyme | Its qualifying rows | Reactions naming it | With a centre |
| --- | --- | --- | --- |
| ACOX1 (Q15067) | UniProt, PMID 17603022: "Optimum pH is 7.5-8.5." (isoform 2) and "Optimum pH is 8.5." (isoform 1) | 114: 95 peroxisomal, 13 mitochondrial, 6 cytosolic; one carries a pair today (MAR20114, DAO's 9.75) | 8.5 or 8.0 alike: 107 gain a pair, MAR20114 loses its pair (ACOX1 against DAO's 9.75), 6 already disagree through other catalysts; 1,876 pairs, 417 disagreeing, 1,136 weighed |
| PON1 (P27169) | BRENDA: 8.0, uncommented (PMID 15098021); 10.5, "paraoxonase activity of recombinant PON1-hFc or PON1" (PMID 27838376) | 1: MAR03920, cytosolic, which carries PON3's 8.5 | 8.0: MAR03920 loses its pair (8.0 against 8.5); 1,769 pairs, 417 disagreeing |
| ALDH2 (P05091) | BRENDA: 8.5 and 9.5, both uncommented (PMID 18621017) | 32: 17 mitochondrial, 13 cytosolic, 1 each in the reticulum and the peroxisome; two carry a pair today (MAR08506, MAR08778, ALDH9A1's 9.4) | 8.5: 9 gain a pair and those two lose theirs; 1,777 pairs, 418 disagreeing. 9.5: 9 gain a pair and those two take the mean, 9.45; 1,779 pairs, 416 disagreeing |

**What each still needs before it can be put well.**

- **ACOX1** can be put now: the two rows are the two isoforms' own statements and 8.5 lies inside both. The
  question is which value the gene's node takes, 8.5 (the one value both statements hold) or 8.0 (the midpoint the
  first row is read by), or none until the paper is read. Its paper was not read (below), so how the range of
  isoform 2 was measured is not known, nor which of UniProt's isoforms is the paper's ACOX1a and which ACOX1b.
- **PON1** needs its two papers: whether 8.0 is an optimum or the pH of the crystallography paper's assay, and on
  what substrate, is not known, and the 10.5 is for paraoxon, which is no reaction of the graph.
- **ALDH2** needs its paper: the two values may be two substrates, or one may be ALDH3A1's.

**Routes tried again on 30 December 2026** (saved under `/home/user/ph_own_rows_pages/retry_2026-12-30/`, out of
git).

| Paper | Routes and what each answered |
| --- | --- |
| PMID 17603022, doi 10.1016/j.bbrc.2007.06.059 (ACOX1) | Europe PMC's record: in PMC as an author manuscript, PMC2732019, free to a reader; its `fullTextXML` service: HTTP 500 three times between 16:48 and 16:49 UTC; the PubMed connector: "PMC sent no full text for PMC2732019"; europepmc.org's PDF address: left unread, robots disallow |
| PMID 27838376, doi 10.1016/j.pep.2016.11.003 (PON1, 10.5) | Crossref answered 200 (SHA-256 54c8ab87...051b97): one entry, Elsevier's "tdm" licence, which verifies nothing; Europe PMC's record: subscription only, not in PMC |
| PMID 15098021, doi 10.1038/nsmb767 (PON1, 8.0) | Europe PMC's record: subscription only, not in PMC |
| PMID 18621017, doi 10.1016/j.abb.2008.06.020 (ALDH2) | Europe PMC's record: subscription only, not in PMC |

The Europe PMC record is SHA-256 c536b1ba...; the abstract of PMID 17603022, as the PubMed connector returned it,
says the two variants "are expressed differentially in human liver" and that "ACOX1a seems to be more labile and
exhibits only 50% specific activity toward palmitoyl-CoA as compared to ACOX1b"; it states no pH.

**A report of the ACOX1 paper that this record does not rely on.** At 16:51 UTC the project's coordinating session
wrote that it had reached the paper's full text through the Consensus connector and reported three things from it:
that the optimum was measured between pH 6.5 and 10 on palmitoyl-CoA and came out at 8.5 for ACOX1a and at 7.5 to
8.5 for ACOX1b; that the pH series was run in citrate, glycine-glycine or borate buffer and the standard assay in
50 mM potassium phosphate at pH 7.5; and that nothing it read says which of UniProt's isoforms is ACOX1a. The
Consensus route is permitted "only where the article's own licence is an open one that lets any host serve it"
(CLAUDE.md, "Reading sources"), and no open licence is verified for this article: Crossref's record
(`https://api.crossref.org/works/10.1016/j.bbrc.2007.06.059`, read 2026-12-30T16:51:46Z, SHA-256
22aa1ec1127201d4ef77e68675408075416565b5d17525008f8e3b2a5b37c5a8) holds one licence entry, of content version
"tdm", and Europe PMC's record marks the article as not open access. So this session did not open the text by that
route, the paper's sentences are not quoted here, and no row or centre rests on the report. If the report is right,
UniProt's two sentences repeat the paper's, with ACOX1a as UniProt's isoform 1, and the range of ACOX1b is read off
one activity curve drawn across several buffers. The paper stays unread until the owner supplies it or rules that
this route may be used for it. Told of the licence, the coordinating session withdrew its report at 16:52 UTC and
said it would not use the route again here unless the owner rules it open.

**Checked on Opus** (`claude-opus-5-5`, 30 December 2026): each of the two Crossref records holds one licence
entry, of content version "tdm" (Elsevier's text-and-data-mining licence, starting 2007-08-01 for the ACOX1 paper
and 2017-03-01 for the PON1 paper), and no entry for the version of record or of unspecified version, so Crossref
verifies the licence of neither work; the two SHA-256 values match the saved files.

**Not checked.** What this section says of Europe PMC's record was not part of that check. Nothing else here has
been rechecked by a second pass.

## 11. Dated addition, 30 December 2026 (later): ACOX1 takes 8.5

**The ruling.** Asked "Decide which pH optimum ACOX1's reactions take, its two isoforms differing", with the options
"8.5, inside both isoforms' ranges", "8.0, isoform 2's midpoint" and "No pair until I send the paper", the owner
chose "8.5, inside both isoforms' ranges" (30 December 2026). The session had recommended it, on the ground that
8.5 is the only value both statements hold.

**What was built.** No code changed. In `configs/curated_enzyme_ph_optima_draft.csv` ACOX1's range row (UniProt,
"Optimum pH is 7.5-8.5.", read at its midpoint 8.0) takes the verdict `set_aside_by_ruling`, which no centre is read
from, and its other row ("Optimum pH is 8.5.") is then its only qualifying row, so its centre is 8.5 and its
constants are 7.36 and 9.64. Both rows carry a note naming the ruling. This is a ruling on ACOX1 alone: the general
question of a stated value that lies inside another row's range (ARG1, section 4) is not decided by it, and the code
still reads a range at its midpoint.

**The graph after it**, release v0.5 (`data/releases/v0.5/graph_full/nodes.parquet`), 30 December 2026, runs
`run_ew4h0q00349qy8ntegxhezadk8` and `run_26ew7s06562q505sf8m9awkh40`.

| Quantity | Before | After |
| --- | --- | --- |
| Proteins with a centre for every reaction they catalyse | 268 | 269 |
| Proteins held back by their own rows | 12 | 11 (ACSL5, ALDH2, ARG1, CHSY3, CP, CTSD, GMPR2, LRAT, MPST, PON1, TPP1) |
| Proteins with a centre in the graph | 270 | 271 |
| Reactions with one sourced catalyst | 1,637 | 1,743 |
| Reactions whose sourced catalysts agree | 133 | 133 |
| Reactions carrying a pair | 1,770 | 1,876 |
| Reactions whose sourced catalysts disagree | 416 | 417 |
| Reactions weighed (one compartment) | 1,030 | 1,136 |
| Reactions spanning compartments, taking 1 | 740 | 740 |

Of the 114 reactions that name ACOX1, 107 now carry its pair, 94 of them peroxisomal and 13 mitochondrial; six
cytosolic ones have other sourced catalysts that already disagreed, and MAR20114 lost the pair it had from DAO
(9.75 against 8.5). All 107 are in one compartment, so all are weighed.

**What the weight does on them.** The graph's resting pH for the peroxisome is 7.0, 1.5 units below the centre, so
these reactions sit on the acid limb of the curve: the activity at rest is 0.304 of its maximum. Scaled to 1 at
rest, the weight is 0.591 when the peroxisome is 0.3 units more acid and 1.53 when it is 0.3 units more alkaline.
For the 13 mitochondrial reactions (rest 8.0) the same two weights are 0.853 and 1.079. So the peroxisomal
reactions are among the more pH-sensitive in the graph, and how sensitive depends on the resting value of 7.0 as
much as on the 8.5.

**What rests on what.** The centre rests on one UniProt comment (evidence ECO:0000269, PMID 17603022). The paper is
unread: its full text is free to a reader at Europe PMC and closed to a session by the site's robots file, and the
other routes are listed in section 10. Which of the paper's ACOX1a and ACOX1b is UniProt's isoform 1 has not been
checked. That ACOX1 is named by 13 mitochondrial reactions comes from the gene rules of the graph and was not
examined here.

**Not checked.** No second pass has rechecked this section. The quotations of the two UniProt sentences were
checked against the saved stream when the rows were curated (28 December 2026) and not again.

## 12. Dated addition, 2 January 2027: ARG1 takes 9.5

**The ruling.** Asked "Decide which pH optimum ARG1's one reaction takes, its two rows overlapping", with the
options "9.5, the value both rows hold", "9.25, midpoint of the range row" and "No pair until the papers are
read", the owner chose "9.5, the value both rows hold" (2 January 2027). The session had recommended it.

**The rows.** Both are BRENDA 2026.1 rows for P05089 on the human enzyme: "pH Optimum: 9 - 9.5", with no commentary
(BRENDA literature 720972, PMID 21945700), and "pH Optimum: 9.5", whose commentary reads "all mutants are
kinetically indistinguishable from the wild-type enzyme at the optimum pH of 9.5. At the more physiological, pH
7.5, hyperbolic kinetics is observed for all the mutants, in contrast with the cooperative behavior exhibited by
the wild-type species" (BRENDA literature 695868, PMID 18957279). Neither paper has been read, so the centre rests
on two database rows. A third row, EpHod's 9.38, is BRENDA served again and no centre is read from that route.

**What was built.** No code changed. The range row takes the verdict `set_aside_by_ruling` and the centre is read
from the 9.5 row; both carry a note naming the ruling. As with ACOX1 (section 11), this is a ruling on one
protein: the code still reads a range at its midpoint and does not treat a value inside another row's range as
agreement.

**The graph after it**, release v0.5 (`data/releases/v0.5/graph_full/nodes.parquet`), 2 January 2027, run
`run_wgaj41fjby27gfc75bjcb8bmtn`; the measurement taken before the card is run `run_ncj8p41kypn2d91r759sc7xcd2`
(30 December 2026).

| Quantity | Before | After |
| --- | --- | --- |
| Proteins with a centre for every reaction they catalyse | 269 | 270 |
| Proteins held back by their own rows | 11 | 10 (ACSL5, ALDH2, CHSY3, CP, CTSD, GMPR2, LRAT, MPST, PON1, TPP1) |
| Proteins with a centre in the graph | 271 | 272 |
| Reactions with one sourced catalyst | 1,743 | 1,744 |
| Reactions carrying a pair | 1,876 | 1,877 |
| Reactions whose sourced catalysts disagree | 417 | 417 |
| Reactions weighed (one compartment) | 1,136 | 1,137 |
| Reactions spanning compartments, taking 1 | 740 | 740 |

ARG1's gene rule names one reaction, MAR03816 (L-arginine amidinohydrolase, cytosol), with no other sourced
catalyst. Its constants are 8.36 and 10.64.

**What the weight does on it.** The cytosol rests at 7.2 in the graph, 2.3 units below the centre, so the activity
at rest is 0.065 of its maximum. Scaled to 1 at rest, the weight is 0.518 when the cytosol is 0.3 units more acid
and 1.874 when it is 0.3 units more alkaline. The second row's own commentary says the enzyme's kinetics differ in
kind at pH 7.5 (cooperative in the wild type) from those at 9.5, which a single bell fixed at the optimum does not
represent; that is the session's reading of a database commentary, not of the paper.

**Not checked.** The two papers are unread and their routes have not been tried. No second pass has rechecked this
section.
