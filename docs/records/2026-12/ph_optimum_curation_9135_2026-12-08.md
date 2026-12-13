# Decision 9.135: the per-protein curation of pH optima, localisations and pH-curve widths. First return: coverage and tranche 1 (two rounds)

Research pass S1 of the Fable queue of 8 December 2026, run in two rounds on Fable 5.2 (claude-fable-5-2) with no fallback; what the second round added is in section 12, and the statements above it were corrected in place where the second round changed them. **It was corrected again on 8 December 2026 after its independent check** (`ph_optimum_curation_9135_2026-12-08.check.md`): every finding of the check was re-checked against the source and found real, the statements concerned are corrected in place, and section 13 lists each correction and what was read for it. It is the
pass row 9.135 of `docs/open_decisions.md` names as "owed before the build: the curation pass on Fable (measured
optima, localisations and pH-curve widths per protein)" (row read on `origin/main` at `5a6cd996`). It proposes and
rules nothing. Nothing in `docs/open_decisions.md`, `docs/preregistration.md`, `configs/`, the code or the study sheet
was edited.

**How far it got, plainly.** Stage 1 (coverage) is complete for every protein of Human-GEM 2.0.1 and 2.1.1. Stage 2
(hand curation) is done for a first tranche of 29 proteins out of the 262 that carry a UniProt pH comment, and out of
about 2,860 in the model: 43 rows in `ph_optimum_curation_9135_2026-12-08_rows.csv`. Stage 3 (localisation) is done for
those 29 only, and from two sources for 19 of them. For the 10 that the Human Protein Atlas holds no subcellular data
for, the second source is the Gene Ontology annotation set with the abstracts of the papers it names; that leaves three
of the 10 (MAN2B2, ACER3, DSE) and the lysosomal placement of two more (NEU4, HYAL1) resting on one primary paper
(section 5; this sentence said "from two sources ... for those 29" before the check). Stage 4 (another species) is not started, apart from one value met by the way.
Stage 5 (widths) rests on 9 width readings from 4 of the 29 proteins, which is too few to set bounds on. So the table
is a small, partial result, and the build of 9.135's repair cannot start from it yet.

**How every value here was read.** Unless a row says "abstract" or "FULL TEXT READ", I did not open the paper: I read
UniProt's or BRENDA's reading of it. A row marked "abstract" quotes the abstract from Europe PMC or PubMed. Three full
texts were read, in the second round (DAO, PLA2G15, GCK); eight others asked for could not be obtained (section 12). UniProt and the paper it cites count as one line of evidence, as do BRENDA and the paper it cites; "two
papers" below means two different primary papers.

Files beside this record: `ph_optimum_curation_9135_2026-12-08_rows.csv` (the rows),
`ph_optimum_curation_9135_2026-12-08_pages/` (about 520 files, 13 MB: every answer read, each with its address, time and
SHA-256 in a `.json` beside it), `ph_optimum_curation_9135_2026-12-08_bib_drafts.bib`. The scripts, the indexes of
what was fetched and the intermediate tables are in the session scratchpad under `fable_queue_1208/S1_work/` and are
named in the progress log `fable_queue_1208/S1_9135_ph_optimum_curation.progress.md`; they are not in the repository.

## 1. Stage 1: coverage (measured 8 December 2026)

Model files: Human-GEM 2.0.1 (`data/raw/Human-GEM/model/`, dated 2026-03-26, `genes.tsv` SHA-256 `7b37ce03...`) and
Human-GEM 2.1.1 (`/home/user/sysbiochalmers/human-gem` at `6812be2a`, dated 2026-10-07, `genes.tsv` SHA-256
`3d56ce63...`). These are counts on the two model files, not on any built graph release. UniProt was read on 8
December 2026 from `rest.uniprot.org/uniprotkb/accessions` in 29 batches of 100 (fields accession, reviewed, primary
gene, EC number, pH dependence, temperature dependence, subcellular location, organism), through
`experiments/read_public_page.py`; the two flat files read carry entry versions dated 04-NOV-2026.

| Count | Human-GEM 2.0.1 | Human-GEM 2.1.1 |
|---|---|---|
| Genes in `genes.tsv` | 2,848 | 2,870 |
| Distinct UniProt accessions | 2,841 | 2,863 |
| Accessions UniProt answered | 2,840 | 2,862 |
| Proteins with a pH-dependence comment | 262 | 262 |
| ... of which a numeric optimum parsed by script | 252 | 252 |
| ... evidence: experimental (ECO:0000269) / curator inference (ECO:0000305) / no code | 250 / 4 / 8 | same |
| ... with no EC number (mostly transporters) | 46 | 46 |
| Proteins with any subcellular-location comment | 2,588 | 2,613 |
| Proteins with a location term carrying experimental evidence (ECO:0000269) | 1,596 | 1,614 |
| ... of which the term maps to a Human-GEM compartment | 1,317 | 1,324 |
| ... experimental only for cell membrane, vesicles/endosomes or an unmapped term | 279 | 290 |
| Proteins whose location comment has no experimental term | 992 | 999 |
| Proteins with no location comment | 252 | 249 |
| Proteins experimentally placed in two or more Human-GEM compartments | 399 | 401 |
| ... in compartments of different resting pH | 205 | 206 |
| Reactions / with a gene rule | 12,877 / 7,776 | 12,748 / 7,746 |
| Gene-rule reactions in one compartment / spanning two or more | 5,356 / 2,420 | 5,302 / 2,444 |
| One-compartment reactions with an "or" rule over two or more genes | 2,772 | 2,746 |
| ... "or" over proteins whose experimental compartment sets differ | 1,381 | 1,361 |
| ... differing in resting pH | 1,133 | 1,124 |
| ... one gene sourced in the node's compartment and another sourced only elsewhere (strict / cell membrane counted for cytosolic and extracellular nodes) | 734 / 658 | 719 / 643 |
| ... every gene of the rule has an experimental location | 444 | 443 |
| Gene-rule reactions naming at least one protein with a pH comment / every gene has one | 2,560 / 966 | 2,534 / 965 |

The three numbers pass B left unmeasured (its section 6, item 5) are therefore: **262 proteins carry a pH comment
(9% of the model's proteins); about 1,600 carry an experimental localisation (56%), about 1,320 of them in a
compartment Human-GEM has; and about 1,370 reaction nodes (half of the one-compartment "or" rules) join proteins of
different sourced compartments.**

What these counts are and are not:

- The one accession not answered is Q3LFD5 (USP41, `ENSG00000161133`), which the endpoint does not return; UniSave
  shows it as an unreviewed entry of 2005 to 2006. It was not pursued.
- "A numeric optimum parsed" is a script's reading of the comment's wording. Ten comments give no optimum (for example
  SRD5A1 "Optimally active at alkaline pHs", CTSC "High activity at pH 4.5-6.8"). The script takes the first optimum
  of each sentence and misses a second value in the same sentence ("7.0 for PNP, and 5.5 for PPi"), so only the
  hand-read rows of section 3 should be used as values.
- A UniProt location term was mapped to a Human-GEM letter by keyword (lysosome, peroxisome, Golgi, endoplasmic
  reticulum or microsome, mitochondrion with inner membrane and intermembrane space separate, nucleus, secreted,
  cytoplasm). Cell membrane, endosomes and vesicles have no Human-GEM compartment and were counted apart. The tab-
  separated answer flattens isoforms: a location given for one isoform is counted for the protein.
- **Restricting to the experimental code is too strict for the acid compartments.** ARSA's lysosome carries a
  curator-inference code and CTSL's lysosome a by-similarity code, so neither counts as experimentally lysosomal above
  (section 5). The counts are the floor of what UniProt sources.

**Sizes of the stage 2 tranches the brief proposed**, from the script's parse (Human-GEM 2.1.1; identical on 2.0.1):
(i) optimum 0.5 or more from the resting pH of a compartment the protein sits in: 95 by UniProt's experimental
compartments, 134 by Human-GEM's placements of its reactions, 149 by either; (ii) acid-compartment proteins not
already in (i): 12; (iii) the rest with a parsed optimum: 91; plus 10 comments with no optimum. The 2,605 proteins
with no UniProt pH comment are outside all three and can only be reached through BRENDA or the literature.

## 2. Tranche 1 of stage 2: which proteins, and why these

Tranche 1 is the top of tranche (i), where the repair changes the model most: the 29 proteins, transporters set
aside, whose parsed UniProt optimum lies furthest from the resting pH of a compartment UniProt places them in by
experiment. **The rule as it was applied (corrected after the check; section 13).** The script kept every protein
whose distance, as computed in floating point, was 1.6 or more. Four proteins sit at a nominal 1.6, and rounding error
split them: POLN and NEU2 (stored as 1.6000000000000005) are in; **ENPP2** (Q13822, UniProt: "Optimum pH is 9.0
(isoform 1), 8.0 (isoform 3)", secreted, resting pH 7.4) and the transporter SLC7A5 (both stored as
1.5999999999999996) are out. So the tranche is not "every protein at 1.6 or more": ENPP2 belongs with POLN and NEU2 by
the stated rule and was left out by the arithmetic, not by a choice. It is not curated here and is the first protein
owed in the next tranche. Transporters set aside: in this range there are two, not six as this section said before the
check, SLC29A3 (distance 3.5) and SLC7A5 (nominal 1.6); SLC11A2 (1.5), SLC22A4 (1.0), SLC15A3 (0.8) and SLC44A1 (0.5)
lie below it. Whether transporters belong in the table is a question for the owner (section 10, question 7). The
distances are in `S1_work/stage1_deviation_2.1.1.json` and are identical on 2.0.1. The 29 are named by 369 gene-rule
reactions of Human-GEM 2.1.1 (370 of 2.0.1).

For each protein I read: the UniProt comment; the Europe PMC record (abstract) of every paper the comment cites (36
papers); BRENDA's pH Optimum and pH Range tables for each of its EC numbers (70 pages over 35 EC numbers, release
2026.1) and the BRENDA literature page of each row used (67 pages); the Human Protein Atlas subcellular columns (and, after the
check, the Gene Ontology annotations of the 10 proteins the atlas has no data for, section 5); and, for single-source
proteins, a PubMed or Europe PMC search for a second measurement.

## 3. The rows (43 rows, 29 proteins)

The CSV holds every field the brief lists. In short (optimum; what it was measured on; papers; status):

| Protein | Optimum (substrate or direction) | Papers | Status |
|---|---|---|---|
| NEU4 | 3.2 (4MU-NeuAc) | Monti 2004 | one source |
| HYAL1 | 3.5-4.0 and 3.7; 4.5 | Hofinger 2007, Stair-Nawy 1999; Reitinger 2009 | three papers, disagree by 0.5 to 1.0 |
| MAN2B2 | 4.0 | Park 2005 (and Venkatesan 2009, same UniProt comment) | one line of evidence |
| ACER3 | 9.5; 9.4 | Mao 2001; Yi 2022 | two papers, one laboratory |
| MAN2B1 | 4.5; 4.0-4.5 | Liao 1996; Orlacchio 2001 | two papers |
| PLA2G15 | 4.0-4.5 (UniProt's reading of the paper's Fig. 3); the paper's text names 4.5 only in a hypothesis | Hinkovska-Galcheva 2018 (full text read) | one source for the number |
| ITPA | 10.0 | Lin 2001 | one source |
| ARSA | 4.3, 4.5, 4.6 (cerebroside sulfate); 5.2-5.3 (artificial substrates) | Matzner 2009, Porter 1972, Stevens 1975, Stinshoff 1975 | four papers; substrate- and buffer-dependent |
| PPT1 | 4.0 (P0 peptide); 5; 6.5-7.4 (H-Ras, other peptides) | Cho 2000, Cho 1998, Verkruyse 1996 | substrate-dependent over 3 units; UniProt gives only 7.4 |
| ALDH3A2 | 9.8; about 9.5 | Kelson 1997; Lloyd 2007 | two papers, agree |
| DAO | 9.5 (D-serine), 10 (D-alanine) | Murtas 2017 (full text read) | one source |
| FLAD1 | 6.5-7.5 (FAD synthesis); 7.5 (FAD hydrolysis) | Torchetti 2011; Leone 2019 | one laboratory; activity-dependent |
| ASAH1 | 3.8-4.3 and 4.5 (hydrolysis); 5.5-6 (synthesis) | Bernardo 1995, He 2003 | two papers with shared authors; direction-dependent |
| FPGS | 9.4-9.6; 8.2-8.4 | Chen 1996 and Atkinson 1997 (one laboratory); Clarke 1987 | disagree by 1.2 |
| ACSL5 | 9.5 (isoform 1); 7.5-8.5 (isoform 3) | Gassler 2007 | one source; isoform-dependent |
| PPT2 | 7.0 | Soyombo 1997 | one source |
| DBH | 5.2; 5 | Li 1996; Frigon 1978 | two papers, agree |
| PNPLA4 | 7.4 (hydrolysis); 5.8 (esterification) | Gao 2005 | one source; direction-dependent |
| ALDH9A1 | 7.4-7.5 (4-aminobutanal); 9.4-9.5 (propanal) | Koncitikova 2019, Kurys 1989 | two papers for 7.5; substrate-dependent |
| FAAH | 9.0; about 9.0 | Maccarrone 1998; Wei 2006 | two papers, agree |
| GCK | 6-8; 8.5-8.7 | Xu 1995; Simcikova 2019 (full text read) | two papers, disagree; the second says the human optimum had not been measured before it |
| HSD17B2 | 9 (oxidation); 5.5 (reduction) | Wu 1993 | one attributable source; direction-dependent |
| PLAAT3 | 9 | Uyama 2009 | one source |
| CTSL | 5.5-6 (peptide substrate); 4.5-5.5 (elastin, gelatin); 3.5 (glomerular basement membrane) | Fairhead 2008, Nomura 1996, Baricos 1988, Korenc 2015; Mason 1986, Hashimoto 2015; Baricos 1988 | six papers; substrate-dependent over 2.5 units |
| ACP5 | 5.5-5.7; 5.4-5.6; 5.2 and 5.8 by form | Hayman 1989, Fagerlund 2006, Janckila 2002 | three papers; form-dependent |
| GLB1 | 4.2 (UniProt writes 4.5-5.5 and cites no paper) | Sopelsa 2000 | one paper (corrected after the check); Hubbes 1992 states 4.3 in its abstract, full text not read |
| DSE | 5.6; 6.5 | Malmstrom 1982; Malmstrom 1984 | one laboratory, differ by 0.9; **species of the 5.6 not confirmed** (section 12) |
| POLN | 8.8 | Takata 2006 | one source |
| NEU2 | 5.6; 5.5 | Tringali 2004; Li 2011 | two papers, agree |

**Two or more papers: 16 proteins. One paper or one line of evidence: 13** (NEU4, MAN2B2, PLA2G15, ITPA, DAO, FLAD1,
ACSL5, PPT2, PNPLA4, HSD17B2, PLAAT3, POLN, GLB1). These counts were 17 and 12 before the check: GLB1 had been counted
as two papers although its second line is a UniProt sentence with no evidence code and no paper, against the
definition above. For each of the 13 the CSV names the second sources tried. The second round read the full
texts for PLA2G15, DAO and GCK; those of MAN2B2 and DBH could not be obtained (section 12).

**How often is the optimum one number?** Of the 29 proteins, 13 (11 if DAO's half unit between two substrates and
FPGS's difference between two preparations are set aside) have an optimum that depends on something a single
"protein, optimum" row cannot hold: the substrate (ARSA, PPT1, ALDH9A1, CTSL, GCK with glucosamine, DAO slightly), the
direction of the reaction (ASAH1, PNPLA4, HSD17B2, FLAD1), the isoform or processed form (ACSL5, ACP5, FPGS by
preparation). That is nearly half of this tranche, which was not chosen for it.

## 4. Disagreements found (recorded, not settled)

1. **PPT1: UniProt's 7.4 against the abstract it cites.** UniProt: "Optimum pH is 7.4" (Cho, Dawson and Dawson 2000).
   The abstract of that paper: a P0 tetrapeptide "was as good a substrate as the octapeptide Po, with optimal activity
   at pH 4.0", while deacylation of other peptides "was more efficient at neutral pH (7.4) than at acidic pH (4.0)".
   So the optimum depends on the substrate, from 4.0 to 7.4, and BRENDA's rows add 5 and 6.5 to 7 from two earlier
   papers. The protein is lysosomal (4.7) and secreted (7.4).
2. **GCK: 6 to 8 against 8.5 to 8.7.** Simcikova and Heneberg 2019 report an alkaline optimum and attribute earlier
   values to ATP acidifying the assay buffer (abstract: "Even relatively low concentrations of ATP (up to 5 mM)
   shifted pH of reaction mixtures to acidic values"). If so the bias is not specific to this enzyme.
3. **FPGS: 9.4 to 9.6 (recombinant, one laboratory) against 8.2 to 8.4 (liver enzyme, Clarke and Waxman 1987).**
4. **HYAL1: 3.5 to 4.0 (two papers) against 4.5 (Reitinger 2009).**
5. **DSE: 5.6 against 6.5**, two papers of one laboratory; UniProt writes 5.5.
6. **ARSA: 4.3 to 4.6 on the natural lipid against 5.2 to 5.3 on artificial substrates**, and 4.5 against 5.3 by the
   concentration of the buffer (Stinshoff and Jatzkewitz 1975).
7. **NEU2's activity at pH 7.0**: "almost inactive" (Li et al. 2011, BRENDA's comment) against 4% to 64% of the
   optimum's activity by substrate (Tringali et al. 2004, abstract). The optimum itself agrees (5.5, 5.6).
8. **Another species, met once**: medaka neu4 has "Optimal pH ... 4.6" (Shiozaki et al. 2014) against human NEU4's
   3.2. One fish orthologue, one substrate each; not a rate.
9. **BRENDA rows that do not belong to the protein they name**: "4 | Q9NUN7 | assay at" (ACER3) is from a paper on acid
   ceramidase; "9.6 | Q12794 | assay at" (HYAL1) is an assay pH; several rows carry a list of five accessions for one
   value (3.5.1.23: "4 - 4.5 | Q5QJU3, Q9NR71, Q13510, Q8TDN7, Q9NUN7", from a review). An accession on a BRENDA row is
   not by itself an assignment.
10. **GCK, whether the human optimum was measured before 2019** (second round; section 12): Simcikova and Heneberg
    say it was not; UniProt attributes 6 to 8 to Xu et al. 1995.
11. **CTSL, 3.5 on glomerular basement membrane against 6.0 on a peptide**, in one paper (Baricos et al. 1988; second
    round).
12. **DSE, the species of the 5.6**: BRENDA and UniProt take it as human; PubMed's indexing of the paper names cattle
    and not humans (second round; not resolved).
13. **NEU4, whether it is in the lysosome** (added after the check; section 5): Seyrantepe et al. 2004 call it "a
    novel lysosomal lumen sialidase"; the Gene Ontology annotations carry "not located in the lysosome" from Monti et
    al. 2004, the paper its optimum of 3.2 comes from; Yamaguchi et al. 2005 and Bigi et al. 2010 place it on
    mitochondrial and ER membranes, and Bigi et al. write that "Contradictory data are present in the literature". An
    optimum of 3.2 is 1.5 below the lysosome's resting pH and 4.0 or more below the others'.

## 5. Stage 3 for the tranche: localisation from two sources

Sources: UniProt's subcellular-location comment with its evidence codes; the Human Protein Atlas subcellular columns
(`www.proteinatlas.org/api/search_download.php`, as served on 8 December 2026, which is **HPA version 26.0**, released
11 November 2026 on Ensembl 109: section 12; whether that is the HPA release the project pins is for the session to
check before the values are used); and Human-GEM's own placement of the
protein's reactions, shown for comparison and not as a source. HPA returned subcellular data for 19 of the 29 genes
and none for 10 (NEU4, HYAL1, MAN2B2, ACER3, DAO, ASAH1, FPGS, PNPLA4, DSE, NEU2). **For those 10 the localisation
rested on UniProt alone when this record was first written, and it did not say so** (check finding B4). The second
source tried after the check is set out under the table.
HPA's class "Vesicles" covers lysosomes, endosomes and other vesicles, so it does not by itself confirm a lysosome.

Disagreements, each also in the CSV row:

| Protein | UniProt (evidence) | HPA (where it has no data: Gene Ontology annotations, see below) | Human-GEM places its reactions in |
|---|---|---|---|
| ARSA | ER (experimental); lysosome (curator inference) | Golgi apparatus; cytosol (reliability Uncertain) | lysosome |
| CTSL | nucleus, isoform 2 (experimental); lysosome, secreted (by similarity to mouse) | Golgi apparatus, vesicles | lysosome |
| MAN2B1 | lysosome lumen, secreted (experimental) | nucleoplasm, vesicles | lysosome |
| MAN2B2 | secreted (experimental) | no data. GOA: the same one paper read as lysosomal lumen by MGI; Reactome: lysosomal lumen | lysosome |
| PLA2G15 | lysosome, secreted, membrane (experimental) | nucleoplasm, vesicles | cytosol, nucleus |
| PPT1 | lysosome, secreted, Golgi, ER (experimental) | Golgi apparatus, vesicles | cytosol, peroxisome |
| PPT2 | lysosome (experimental) | Golgi apparatus, vesicles | peroxisome |
| DBH | secretory vesicle lumen and membrane, secreted (experimental) | vesicles; ER | cytosol |
| PNPLA4 | mitochondrion (experimental) | no data. GOA: mitochondrion from two papers, one high-throughput; Reactome: cytosol | cytosol, extracellular |
| PLAAT3 | cytoplasm (experimental); six further membranes by similarity to mouse or rat | mitochondria; cytosol | cytosol, lysosome, ER |
| ACP5 | secreted (experimental); lysosome (by similarity) | cytosol (reliability Uncertain) | cytosol, extracellular, lysosome |
| FLAD1 | nucleus; mitochondrial matrix (isoform 1); cytosol (isoform 2) (experimental) | plasma membrane, cytosol | cytosol |
| NEU4 | ER, mitochondrial and cell membranes (isoform 1); lysosome lumen, mitochondrial membranes (isoform 2) (experimental) | no data. GOA: mitochondrial membranes from two papers; lysosome from one, and "not in the lysosome" from another | cytosol, lysosome |
| ITPA | cytoplasm (experimental) | nucleoplasm, cytosol | cytosol, extracellular |

Agreeing: ALDH3A2 (ER; HPA ER and cytosol), ALDH9A1, FAAH, GCK (cytosol), HSD17B2 (ER), POLN (nucleus), ACSL5
(mitochondria; UniProt adds ER and cell membrane), GLB1 (lysosome; HPA vesicles and Golgi).

**The second source for the 10 proteins HPA has no data for (added 8 December 2026 after the check).** I read the
Gene Ontology cellular-component annotations of each from QuickGO (`www.ebi.ac.uk/QuickGO/services/annotation/search`,
through `experiments/read_public_page.py`, saved pages named in section 13), and the Europe PMC abstracts of the papers
those annotations name. Two cautions. Most of the experimental annotations are assigned by UniProt's own curators, so
the annotation set is not a curator independent of the UniProt comment; what it adds is the list of primary papers
behind each location, and the readings of other groups (Reactome, MGI, HGNC-UCL, CAFA). And I read abstracts, not the
papers. "Reactome states" below is a curator's statement, not an experiment. The full wording is in the CSV column
`localisation_second_source`.

| Protein | What the second source shows | Papers behind the location |
|---|---|---|
| NEU4 | Mitochondrial membranes: Yamaguchi 2005 ("long form of NEU4 was concentrated in mitochondria") and Bigi 2010 (long form "bound to the outer mitochondrial membrane", short form "also associated with the endoplasmic reticulum"). Lysosomal lumen: Seyrantepe 2004 only, while the annotations carry "not located in the lysosome" from Monti 2004; Reactome states lysosomal lumen. Cell surface: Shiozaki 2011 | two for mitochondria; **one for the lysosome, and the sources disagree** |
| HYAL1 | Secreted: three papers named, abstracts not read. Lysosome: two papers named, but by abstract only Gasingirwa 2010 supports it ("active endocytosed Hyal-1 is mainly present in early lysosomes"); the other, Chow 2006, is about hyaluronidase-2. Reactome states lysosomal lumen | three for secreted; **one for the lysosome** |
| MAN2B2 | One paper, Park 2005, read by UniProt as secreted and by MGI as active in the lysosomal lumen; its title calls the enzyme lysosomal; Reactome states lysosomal lumen. No abstract read reports a localisation experiment | **one; single-source, and its two readings differ** |
| ACER3 | Mao 2001: "localized in both the Golgi apparatus and endoplasmic reticulum"; Reactome states ER membrane | **one; single-source** |
| DAO | Peroxisomal matrix from six papers and cytosol from two, by the annotations' listing; the two abstracts I read say nothing of the enzyme's location; Reactome states both | six and two, by listing only |
| ASAH1 | Lysosome: Okino 2003 (annotation; no sentence in the abstract) and Ferlinz 2001 (mature enzyme formed "in the endosomes/lysosomes"); secreted: three papers named, though Ferlinz 2001 says "Secretion of hAC ... is extraordinarily low"; Reactome states lysosomal lumen | two, with shared authors |
| FPGS | Mitochondrial matrix or inner membrane: Nair and McGuire 2005, Chen 1996, Lin 1993; cytosol: Chen 1996 | two or more, two laboratories |
| PNPLA4 | Mitochondrion: Kohda 2016 and the mitochondrial proteome of Morgenstern 2021 (high-throughput); **Reactome states cytosol** | two, one high-throughput; Reactome disagrees |
| DSE | Nakao 2000 ("a characteristic of an endoplasmic reticulum-resident protein"), read by UniProt and by HGNC-UCL; Reactome states Golgi membrane | **one; single-source** |
| NEU2 | Cytosol: Monti 1999 ("its cytosolic localization was demonstrated with cell fractionation experiments") and Wang 2015 | two |

So of the 10, the location has two or more primary papers for NEU4's mitochondrial membranes, FPGS, NEU2, ASAH1, PNPLA4
and DAO (the last by listing only), and **one primary paper for MAN2B2, ACER3 and DSE and for the lysosomal placement
of NEU4 and HYAL1**. Second sources not tried for those five: the full texts of the papers named, and the atlas's
earlier versions. They are single-source rows and are marked so in the CSV.

Three things follow for the rule of row 9.135 that a protein's compartments are its sourced localisation ("sourced
localization is fine", the owner, 7 December 2026), with, in the row's words, "Human-GEM's placements of its reactions
only where no source localises it" (before the check this sentence ran the owner's words and the row's together inside
one pair of quotation marks):

- For PPT1, PPT2, PLA2G15 and DBH, Human-GEM's placement names a compartment no source gives, so the rule as ruled does
  move them. PPT1 and PPT2 are lysosomal enzymes that the model puts in the peroxisome and cytosol. PNPLA4 stood in
  this list before the check: its experimental sources give the mitochondrion, but Reactome's curators state the
  cytosol, which is where Human-GEM puts it, so whether "a source" gives the cytosol depends on question 6. MAN2B2 is
  the reverse case: UniProt's comment gives only "secreted", and the lysosome that Human-GEM, Reactome and MGI give
  rests on the same single paper.
- DBH's compartment, the secretory vesicle lumen (its optimum of 5.0 to 5.2 fits it), is not a Human-GEM compartment;
  a vesicle lumen reaches the graph only through the Reactome import (`compartment_ph.py`).
- A membrane protein's location does not say which side its active site faces, and so which compartment's pH it
  reads. UniProt gives the side for some (ALDH3A2: "Cytoplasmic side", by similarity); the stage 1 answers hold 52
  "Matrix side" annotations (52 proteins), 9 "Lumenal side" (8 proteins) and 10 "Intermembrane side" (9 proteins) in
  all (recounted after the check; this line gave 51, 7 and 7).

## 6. Stage 4 (another species): not started

No protein without a human optimum was curated in this round, so no orthologue value was sought on purpose. The one
met is in section 4, item 8. Stage 4 concerns the roughly 2,600 proteins with no UniProt pH comment, and the practical
route to it is BRENDA's rows for other organisms under the same EC number, which need the full release (section 8).

## 7. Stage 5: the widths found, set beside S3a's 0.7 to 2.8

The model's width `w` in `exp(-((pH - optimum)/w)^2)` is the distance at which activity falls to 1/e; half-maximal
activity is at 0.83 `w` (`linear_response_encoder.py`, lines 407 to 408). A source gives a width in one of four
ways, kept apart here (the fourth was added after the check; section 13):

- **(a) a stated fraction of maximal activity at a stated pH** (BRENDA's pH Range comments such as "pH 4.0: about 50%
  of maximal activity", or two points in an abstract). From fraction `f` at distance `d`: `w = d / sqrt(ln(1/f))`.
  This is the only reading used for the numbers below.
- **(b) a range "in which the enzyme is active" with no fraction** (ASAH1 3.5 to 4.6, MAN2B1 4.3 to 6, ACP5 4.8 to
  6.6, CTSL 4 to 7, NEU2 4.5 to 6.5). It becomes a width only by assuming what fraction the ends stand for; I did
  not assume one (question 4).
- **(c) digitised from a figure.** None was digitised. Of the three full texts read in the second round, those of
  PLA2G15 and GCK give their curves only as figures (PLA2G15's text adds that only three variants "retained activity
  above pH 6", so the wild type did not; no fraction is given). DAO's gives more, under (d).
- **(d) the fitted parameters of the pH-activity curve.** One source so far, DAO. The legend of Figure 1 of Murtas et
  al. 2017 reads: "the value at pH 8.0 was reported as 100%. Data points were interpolated based on the equation for
  three dissociations (pK_a_s of 5.7, 9.6, 10.2 and of 5.6, 7.9, 10.5 for D-alanine and D-serine, respectively)". The
  Methods give the equation, a sum of three titration steps with amplitudes a, b, c and d. The amplitudes are not
  reported, so the constants place the steps of the curve but do not alone give the distance at which activity falls
  to 1/e, and I did not convert them to a `w`. They do show two things: this curve's shape is on the page without
  digitising, and it is not the Gaussian the model's `w` assumes (the text has "good activity" four pH units below
  the optimum and a quick fall above it).

Reading (a) gave 9 width values for 4 of the 29 proteins:

| Protein, source | Reading | w |
|---|---|---|
| ARSA, Matzner 2009 | half-maximal at 3.75 and 4.75, optimum 4.3 | 0.60 |
| ARSA, Porter 1972 | 20% at 4 and 5, optimum 4.5 | 0.39 |
| ARSA, Stinshoff 1975 | 20% at 4.0 and at 5.8, optimum 5.3 (10 mM formate) | 1.02 acid side, 0.39 alkaline side |
| CTSL, Mason 1986 (elastin) | 50% at 4.0, 15% at 6.0, optimum taken as 5.0 | 1.20 acid side, 0.73 alkaline side |
| FPGS, Clarke 1987 | 50% at 7.5 and 9, optimum 8.2 to 8.4 | 0.90 |
| NEU2, Tringali 2004 | at pH 7.0, 4% (ganglioside GD1a) to 64% (a glycoprotein) of the activity at 5.6 | 0.78 to 2.10 |

| Group | n | median | tenth percentile | ninetieth percentile |
|---|---|---|---|---|
| Tranche proteins, all | 9 | 0.78 | 0.39 | 1.38 |
| ... lysosomal (ARSA, CTSL) | 6 | 0.67 | 0.39 | 1.11 |
| ... not lysosomal (FPGS, NEU2) | 3 | 0.90 | 0.80 | 1.86 |
| Other human isozymes in the same 70 BRENDA tables (not tranche proteins) | 12 | 1.12 | 0.91 | 2.46 |
| All 21 | 21 | 0.98 | 0.60 | 2.24 |

The 12 further values come from seven of the nine other human pH Range rows with a percent comment in the 70 tables
(aldehyde dehydrogenase isoenzymes, lysophospholipase, a DNA polymerase, intestinal lactase, NEU3, a ceramide
deacylase); the isozyme is not assigned on most of them and none has a second source. They are listed in
`S1_work/width_observations.json`. Two rows were left out, which this paragraph did not say before the check: EC
1.2.1.3 "8.5 - 10.5" (literature 348710), whose percentages are of other isoenzymes' activity and not of a maximum,
and EC 2.7.1.1 "7 - 9" ("activity increases more than 40% over the range of pH 7-8, after which the activity remains
constant until pH 9", literature 640230), which gives no fraction of a maximum. The optimum each of the 12 is read
around is the BRENDA pH Optimum row of the same literature id: EC 1.2.1.3 "8.6 | isoenzyme 1" and "9 | above,
isoenzyme 2" (348720); EC 2.7.7.7 "7.8" (661096); EC 3.1.1.5 "7" (94374); EC 3.2.1.18 "4.5" (171114 and 666315); EC
3.2.1.23 "6" (171297); EC 3.5.1.109 "5" (711127 and two other ids). The isoenzyme 2 optimum is only "above 9.0" and
was taken as 9.0, so that width is the least firm of the 12.

Set beside S3a (seed 1.5, bounds 0.7 to 2.8, "the tenth to ninetieth percentile of 71 BRENDA rows over 25 EC
numbers", median 1.47): **the widths read here are narrower** (median about 0.8 to 1.0 against 1.47), and the
lysosomal ones narrower still, with a tenth percentile of 0.39 that lies below S3a's lower bound of 0.7. But n is 9
from 4 proteins (21 with unassigned isozymes), the sides of one curve are counted as separate values, and two of
the curves (ARSA in 10 mM formate, CTSL on elastin) are asymmetric by a factor of 2.6 and 1.6, which a single symmetric `w`
cannot hold. **I do not think this is
enough to move the bounds**; it is enough to say that a lower bound of 0.7 would exclude curves that were measured
(ARSA's, on its natural substrate, from two papers), and that the question is live.

**Did the 71 rows behind S3a include assay-pH rows (pass B, section 6, item 6)?** Not traceable from what is in the
repository. The code comment says the Fable pass of 20 November 2026 "read 71 BRENDA pH-range rows"; pH Range is a
different BRENDA field from pH Optimum, and "assay at" is a comment on pH Optimum rows, so the assay-pH problem as
pass B described it does not apply to that field. What cannot be traced is how each range became a `w` (reading (a)
or reading (b) above): neither `docs/item37_rulings_draft_2026-11-13.md` (lines 1833 to 1867) nor any file under
`docs/records/` or `docs/drafts/` holds the 71 rows or the conversion (searched by the phrases "71 BRENDA", "25 EC
numbers" and "1.47"). In the 70 tables read here, 14 of 31 human pH Range rows carry a fraction and 17 do not. If the
71 rows were read as (b) with the range ends taken as, say, half-maximal, the widths would come out wider than reading
(a) gives, which is the direction of the difference seen. That is a conjecture about a pass I could not read.

## 8. BRENDA: what the page-by-page route showed, and the release still missing

The full BRENDA release 2026.1 the owner downloaded on 14 October 2026 is not on this machine, and the subset on disk
holds no `ph_optimum` or `ph_range`. I did not download it. BRENDA's pH fields were read page by page from
`www.brenda-enzymes.org/all_enzymes.php?ecno=<EC>&table=pH_Optimum` and `...&table=pH_Range`, which its robots file
allows and which state "Release 2026.1 (March 2026)". **The owner is asked to supply the archive again** (question 2).

What the 70 tables (35 EC numbers) hold for *Homo sapiens*, which is the share pass B could not measure (297 human
rows, from 31 of the 35 EC numbers; four have no human row in either table):

- pH Optimum: 266 human rows. **105 (39%) are "assay at" rows**, an assay pH and not an optimum. 82 (31%) carry a
  UniProt accession, 17 of those a list of several. **31 rows (12%) carry an accession and are not assay rows.**
- pH Range: 31 human rows, 3 with an accession, 14 with a fraction of maximal activity.
- So for these EC numbers about one human row in eight can be joined to a protein without reading its paper, and
  section 4, item 9 shows that even those need checking. This is 35 EC numbers chosen by the tranche, not a sample of
  BRENDA.

The full release would not remove the hand work (assigning accession-less rows, dropping assay rows), but it would
replace some 390 page requests (two tables for each of the 193 remaining EC numbers of the 262 proteins, which carry
228 complete EC numbers in all, and 21 partial ones such as 2.3.1.- that have no BRENDA table), give the other-organism rows stage 4
needs, and let the assay-row share be measured over all of BRENDA.

## 9. What a build would need that this table does not give

1. **A rule for a protein with several optima** (11 to 13 of 29 here): by substrate, direction or isoform. The CSV keeps
   every row; it does not choose. A reversible Human-GEM node with a direction-dependent enzyme (ASAH1, HSD17B2,
   PNPLA4) would need the optimum of the direction the flux runs in.
2. **Isozyme weights for a multi-isozyme node** (pass B, section 4.4, item 2). Not sourced here. About 1,370 nodes
   join proteins of different sourced compartments, and only 444 "or" nodes have every gene experimentally located.
3. **Complexes** ("and" rules): none of the 29 was curated as a complex; NEU1's complex is outside this tranche.
4. **A compartment for the secretory vesicle lumen and the endosome** in the Human-GEM part of the graph (DBH; 147
   proteins have an experimental vesicular or endosomal term).
5. **Sidedness for membrane enzymes** (section 5).
6. **Widths**: 4 proteins of 29 have one. Every other curated protein has an optimum with no measured width, so
   "takes its own optimum and width" cannot be met for them without a rule (question 4).
7. **The in-vitro alkaline optima.** Nine of the 29 have an optimum of 9 or above while their compartments rest at
   7.0 to 7.4, with three exceptions on the list: ACSL5 and FPGS are also mitochondrial (8.0) and ACER3 is also in the
   Golgi (6.4) (ITPA 10,
   DAO 9.5 to 10, ALDH3A2 9.5 to 9.8, FPGS 9.4 to 9.6, ACSL5 9.5, ACER3 9.5, FAAH 9, PLAAT3 9, HSD17B2 9 for oxidation).
   With such an optimum and a narrow width the node is nearly off at rest: at a distance of 2.8 units, `w` = 0.7
   gives a weight of 1e-7 and `w` = 1.5 gives 0.03. Whether the weight is rescaled to 1 at rest is one of the two
   questions the row leaves open and is not this pass's to settle; these rows are the cases it decides.
8. **Second measurements for the 13 single-source proteins** (none found in the second round, section 12; GLB1 is the
   thirteenth since the check, with two candidate papers found, section 13), and the eight full texts that could not
   be obtained.

## 10. Questions for the owner

Each with the options the sources support. Nothing here is ruled.

1. **The order and the stopping point of stage 2.** After this tranche, 120 proteins of tranche (i) remain, then 12
   of (ii) and 91 of (iii): 223 proteins with a UniProt optimum, at roughly the effort of this round per 30. Options:
   (a) finish all of tranche (i) (149 proteins) and stop there, since (iii) by definition lies within 0.5 of rest and
   changes the model least; (b) curate all 262; (c) stop at tranche 1 plus its 12 open second sources, and build the
   repair on the learned fallback for everything else; (d) go beyond UniProt's 262 through BRENDA, which needs the
   release (question 2). The 2,605 proteins with no pH comment stay on the fallback under (a) to (c).
2. **Is the full BRENDA release 2026.1 supplied again?** Without it, BRENDA is read page by page (about 390 more
   pages for the 193 remaining EC numbers of the 262 proteins, at 2 seconds a page), and stage 4 has no systematic route.
3. **What a protein with substrate-, direction- or isoform-dependent optima takes.** Options the rows support: (a)
   the value on the physiological substrate and in the direction of the Human-GEM reaction, one row per reaction
   where they differ (the closest to physiology; needs a per-reaction key, not a per-protein one, for ASAH1,
   HSD17B2, PNPLA4, ALDH9A1); (b) one optimum per protein, chosen by a stated rule (natural substrate first); (c) such
   proteins go to the learned fallback, started from their measured range. (b) and (c) are numerical shortcuts over
   (a) and would need the justification the modelling rule asks for. The owner's ruling was "curate per protein"; a
   per-reaction value for these is a change to that and is theirs to make.
4. **How a width is read from a source that gives only an optimum, or a range with no fraction.** Options: (a) only
   readings with a stated fraction count as measured widths, and every other curated protein keeps its measured
   optimum but learns its width (a mixed row the ruling does not yet describe); (b) the ends of an "active range" are
   taken as a fixed fraction, which is an assumption to be stated and which the asymmetric curves here contradict; (c)
   widths are digitised from the papers' figures, as a recorded method, which needs the full texts and much more time;
   (d) where a paper reports the fitted constants of its pH curve, as Murtas et al. 2017 does for DAO (section 7), the
   curve is taken from them, which raises whether such a protein keeps its measured, non-Gaussian shape or is reduced
   to one `w` (option added after the check).
5. **The learned width's start and bounds.** What was found: 9 measured values from 4 proteins, median 0.78, tenth to
   ninetieth percentile 0.39 to 1.38; 21 values including unassigned isozymes, median 0.98, 0.60 to 2.24; against
   S3a's 1.5 and 0.7 to 2.8, whose 71 rows I could not trace. Options: (a) wait for more widths before ruling (my
   suggestion: the sample is too small); (b) keep S3a's start and widen only the lower bound, since measured curves
   lie below 0.7; (c) rule now on the 21. Also for the owner: whether one symmetric width is acceptable where the
   measured curve is asymmetric (ARSA, CTSL).
6. **Which evidence counts as "sourced localization".** UniProt's experimental code alone leaves ARSA and CTSL without
   a lysosome. Options: (a) experimental only; (b) experimental, curator inference and by-similarity to a mammalian
   orthologue, each recorded with its code; (c) (b) plus HPA where its reliability is Approved or better. And whether
   HPA's "Vesicles" may stand for the lysosome. Since the check there is a further case: whether a curator's statement
   in Reactome, with no experiment behind it in the annotation, counts as a source (it is the only support for
   PNPLA4's cytosol, and it sides with Human-GEM on MAN2B2's lysosome).
7. **Do transporters belong in this table?** 46 of the 262 pH comments are on proteins with no EC number, mostly
   carriers whose "optimum" is the extracellular or luminal pH of best transport (SLC29A3 5.5, SLC5A7 9.5). Two of them
   fall in tranche 1's range and were set aside, SLC29A3 and SLC7A5 (section 2). Their
   reactions span two compartments, where `compartment_ph.py` has no single compartment to read.
8. **The alkaline in-vitro optima** (section 9, item 7): taken as measured, or flagged where the measurement is of
   the non-physiological direction or an artificial substrate (ALDH9A1's 9.5 against 7.5 is the clear case)?
9. **The compartments Human-GEM lacks** (secretory vesicle lumen, endosome): is a protein sourced only there (DBH)
   given the vesicle lumen's pH of item 37o, or left on Human-GEM's cytosolic placement?
10. **The UniProt release to pin.** The values were read from the live service on 8 December 2026 (entry versions of
    4 November 2026 in the two saved flat files; the service's response headers named release 2026_04 when I saw them
    in the second round, but they were not saved, so the release number rests on my reading and not on a file:
    section 12). Should the next round read a pinned release file instead, as the proteome row of
    `docs/data_sources.md` does (release 2026_03)?

## 11. Sources, licences, and what failed

- **UniProtKB** (`rest.uniprot.org`): CC BY 4.0. Read in the footer of the flat file of Q8WWR8
  (`rest.uniprot.org/uniprotkb/Q8WWR8.txt`, saved `03bbbf4bf65c3263.txt`): "Copyrighted by the UniProt Consortium,
  see https://www.uniprot.org/terms" and "Distributed under the Creative Commons Attribution (CC BY 4.0) License".
  The licence help page was read in the second round, by a plain shell request after the reader was answered HTTP 500
  five times (section 12, a flagged deviation): "We have chosen to apply the Creative Commons Attribution 4.0
  International (CC BY 4.0) License to all copyrightable parts of our databases." (`rest.uniprot.org/help/license`,
  saved `shell_uniprot_help_license.json`, with a sidecar written afterwards from the progress log,
  `shell_uniprot_help_license.sidecar.json`). The licence does not depend on that page: the footer above was read
  through the reader. `www.uniprot.org/help/license` serves a page with no text without scripts.
- **Gene Ontology annotations** (read from QuickGO, `www.ebi.ac.uk/QuickGO`, after the check): CC BY 4.0.
  `geneontology.org/docs/go-citation-policy/` (saved `af4924318ba53bda.html`): "Gene Ontology Consortium data and data
  products are licensed under the Creative Commons Attribution 4.0 Unported License". The annotations of human
  proteins are distributed by the GOA project at EBI; I did not find a separate licence statement for QuickGO's
  service itself and did not look beyond the consortium's page.
- **BRENDA** (`www.brenda-enzymes.org`, release 2026.1): CC BY 4.0. Each page read carries "Use of this online
  version of BRENDA is free under the CC BY 4.0 license. See terms of use for full details." (for example
  `c561681aef41bfe5.html`). The `docs/data_sources.md` row covers six regulation fields only; pH optimum and pH range
  would be an addition to it.
- **Human Protein Atlas** (`www.proteinatlas.org`): CC BY 4.0. `proteinatlas.org/about/licence` (saved
  `d42a414190930de7.html`): "The Human Protein Atlas is licensed under the Creative Commons Attribution 4.0
  International License for all copyrightable parts of our database." The search service answered from version 26.0
  (section 12).
- **Abstracts** were read from Europe PMC's REST service and the PubMed connector and are quoted in short extracts.
  Europe PMC's own licence field reads "cc by" for the J Biol Chem papers and for Murtas 2017, Hinkovska-Galcheva
  2018 and Simcikova 2019, and is empty for the others; I did not verify any article's licence at its publisher,
  because no article's text or data is taken beyond a quoted sentence. If a figure is digitised later, that
  article's licence must be verified first.
- **According to PubMed** (connector): Maccarrone et al. 1998, [doi 10.1074/jbc.273.48.32332](https://doi.org/10.1074/jbc.273.48.32332);
  Shiozaki et al. 2014, [doi 10.1007/s10695-014-9940-9](https://doi.org/10.1007/s10695-014-9940-9); Shayman, Abe and
  Hiraoka 2004, [doi 10.1023/B:GLYC.0000016739.32089.55](https://doi.org/10.1023/B:GLYC.0000016739.32089.55); Bouley
  et al. 2019, [doi 10.1021/acs.biochem.8b01124](https://doi.org/10.1021/acs.biochem.8b01124). The connector keeps no
  saved copy; the sentences used are quoted in the CSV.
- No preprint is cited. Four works have undetermined peer review and are not relied on alone: Shane et al. 1993 (a
  book chapter, FPGS 9.4), the two *Methods in Enzymology* chapters (Atkinson 1997, Linke 1999), and Orlacchio et al.
  2001 (MAN2B1's second paper), which PubMed files as a Letter with no abstract (PMID 12013588,
  [doi 10.1007/pl00007827](https://doi.org/10.1007/pl00007827); added after the check). Liao et al. 1996 stands beside
  it.
- **Refusals: none.** No robots rule and no check that the visitor is human was met. **Permission requests left
  unanswered: none** (no request was made; every address was read with `experiments/read_public_page.py`, a search
  connector or the PubMed connector). **Text addressed to an AI assistant: none met.** Nothing of the owner's went
  into a request.
- One mistaken request, a UniProt search for CYP2D7 (`88517402f73a2c98.txt`), bears on nothing here.
- The bibliography drafts (`ph_optimum_curation_9135_2026-12-08_bib_drafts.bib`, 59 entries since the check) take
  every field from Europe PMC's record; the first 55 were confirmed against the PubMed record in the second round
  (section 12), with five DOIs that only Europe PMC holds. Four papers the rows cite had no entry and got one after the
  check, each read from PubMed and confirmed against Europe PMC: Koncitikova et al. 2019, Korenc et al. 2015,
  Malmstrom 1984 and Paciotti et al. 2017 (section 13). Still without an entry: two works known only through BRENDA
  (Linke et al. 1999, for which Europe PMC returned no record under the title BRENDA gives; Shane et al. 1993, a book
  chapter), Martinez-Zorzano et al. 1996 (met after the check on a BRENDA row shared with NEU2's), and the papers met
  only in searches and named with their identifiers in sections 12 and 13.

## 12. Second round (8 December 2026, Fable 5.2): what was added

The second round did the five things the first left owed. It curated no new protein: continuing stage 2 waits on the
owner's answers to questions 1 to 4.

**Full texts.** Eleven were asked for through the PubMed connector's full-text tool. Three came and were read:

- **DAO**, Murtas et al. 2017 ([doi 10.3389/fmolb.2017.00088](https://doi.org/10.3389/fmolb.2017.00088), saved
  `connector_fulltext_PMC5737116.txt`): "The activity of hDAAO on D-alanine and D-serine increases with pH, reaching a
  maximal value at pH 10 and 9.5, respectively, and decreases quickly at higher values (Figure 1A)". The values in
  the table stand. The text gives no fraction of maximal activity ("a good activity on both D-alanine and
  D-serine in the 6-10 pH range"), and the curve is asymmetric by the authors' own description. **Corrected after the
  check:** this bullet said the curve was only a figure. The legend of Figure 1 gives the fitted curve's dissociation
  constants ("pK_a_s of 5.7, 9.6, 10.2 and of 5.6, 7.9, 10.5 for D-alanine and D-serine, respectively"), which is a
  description of the curve's shape in text: section 7, reading (d).
- **PLA2G15**, Hinkovska-Galcheva et al. 2018 ([doi 10.1194/jlr.M084012](https://doi.org/10.1194/jlr.M084012), saved
  `connector_fulltext_PMC6027918.txt`): the text has "the pH 4.5 optimum of LPLA2", not UniProt's 4.0 to 4.5; the pH
  profile itself is a figure (Fig. 3). **Corrected after the check.** This bullet said the wild type showed "no
  activity at pH 7.4" on three phosphatidylcholines; the paper does not say that. What it says, form by form: of the
  wild type on dioleoyl-phosphatidylcholine, "The transacylase activity of WT was very low at pH 7.4"; "When POPC or
  OPPC were used as substrates of the D13F variant, there was no observed activity at pH 7.4", which is about a
  variant; "When OMPC was used, the WT, D13F, and D13A variants showed results similar to OPPC at pH 4.5 with no
  activity at pH 7.4 (data not shown)"; and "only SOPG and SOPA exhibited measurable activity with WT" at pH 7.4. Of the
  pH curve the text says only that "The D13F, D13C, and ToLCF variants were the only ones that retained activity above
  pH 6 (Fig. 3)". And the 4.5 stands in a sentence of hypothesis ("We hypothesized that the pH 4.5 optimum of LPLA2 in
  part reflects the requirement for protonation of this side chain"): the text cites the optimum there and does not
  report it as this paper's measurement, whose data are Fig. 3. The row keeps UniProt's range, which is UniProt's
  reading of that figure, and records the 4.5 as cited.
- **GCK**, Simcikova and Heneberg 2019 ([doi 10.1038/s41598-019-47883-1](https://doi.org/10.1038/s41598-019-47883-1);
  not saved in the second round; read again through the connector after the check and saved as
  `connector_fulltext_PMC6684659.txt`): "setting the pH optimum of human GCK to pH 8.5-8.7, high above physiological
  intracellular pH", measured on GST-tagged enzyme with 1 mM ATP and 50 mM glucose at 23 C, the pH taken on the whole
  reaction mixture. The buffer is 100 mM Tris (pH 7.5 to 8.8) or 100 mM glycine (8.6 to 10.3) in the Methods and 200 mM
  Tris (up to 8.5) or 200 mM glycine (from 8.1) in the Results and the legend of Fig. 1F; the paper is not consistent
  with itself, and the row follows the Methods and says so. The paper also says "the pH optimum of human GCK was never determined experimentally and was only
  inferred from seminal studies by Salas et al. that used rabbit GCK" (rabbit: 7.5 to 8.0). Its body text does not name Xu et
  al. 1995 (the connector's text has no reference list and no Table S1, where the paper lists earlier assays, so this
  is established for the body text only), to which UniProt attributes "6-8 with glucose" for the human enzyme. **That is a tenth disagreement**: either
  Xu 1995 did measure it and the 2019 authors missed it, or UniProt's sentence is not a measurement of an optimum. Xu
  1995 is not open and was not read. The paper adds that the S0.5 for glucose falls "by over one half with a pH increase
  from 6.6 to 8.4": pH moves affinity as well as rate, which one activity curve does not hold.

For the other eight the connector answered "PMC sent no full text": MAN2B2 (PMC1351102, PMC2788279), ARSA (PMC2666589),
and five *Biochemical Journal* papers held only as page scans (DBH PMC1216909, DSE PMC1163673, ACP5 PMC1138867, CTSL
PMC1153120 and PMC1149139). The second route, Europe PMC's `fullTextXML` service through
`experiments/read_public_page.py`, answered one timeout and four HTTP 500 for the two it was asked for, the MAN2B2 pair (PMC1351102: the
timeout and three; PMC2788279: one; this sentence said five before the check). The other six, the five *Biochemical
Journal* scans among them, were not asked for by that route. Those are
transient answers and not refusals, and the requests are owed again; but see the next paragraph for why they will keep
failing through the reader as it is.

**The reader and HTTP 500 on two EBI-hosted services (for the session; a flagged deviation).** The reader was answered
HTTP 500 with the same 287-byte body by `rest.uniprot.org/help/license` (five times over the two rounds) and by Europe
PMC's `fullTextXML`. A plain shell request to the UniProt address, with no special headers, was answered 200 at once.
So the 500 is those services' answer to the reader's request headers (its Accept line asks for HTML first), not a
busy service. I read the UniProt licence page by that plain request: the same host and address, whose robots file the
reader had read and which allows it, but not through the script, which is what the standing rule names. I did not
fetch the Europe PMC full texts that way. A change to the reader's headers is engineering and is the session's.

**The UniProt release.** The licence answer's headers read `x-uniprot-release: 2026_04` and `x-uniprot-release-date:
04-November-2026`. **Those headers were not saved** (noted after the check): nothing on disk holds them, and the only
saved evidence is the entry-version date 04-NOV-2026 in the two flat files, which agrees with them. On my reading of
the headers, then, and not on a saved file, the stage 1 answers of 8 December were served from release 2026_04 (question 10: the
proteome row of `docs/data_sources.md` pins 2026_03).

**The HPA version.** `www.proteinatlas.org/about/download` (saved `75dc39a3eb19594c.html`): the search download
"contains a subset of the data in the Human Protein Atlas version 26.0"; `/about/releases` (saved
`2c371b785aa480c2.html`): "Protein Atlas version 26.0 Release date: 2026.11.11 Ensembl version: 109". Earlier versions
stay readable at `vXX.proteinatlas.org`, so a pinned version can be read instead if the project's pin differs.

**The 55 bibliography drafts were confirmed against PubMed** (connector, 8 December 2026): title, authors, journal,
year, volume, issue, pages, DOI and PMCID agree for all 55. Five DOIs are in Europe PMC's record and not in PubMed's,
which gives a publisher item identifier only (Cho 2000, Frigon 1978, Kurys 1989, Stevens 1975, Wu 1993); each note says
so. One key was mangled by the accent in the first author's name and is corrected to `simcikova2019identification`.
The entries are still drafts: nothing is in `docs/references.bib`.

**What the PubMed abstracts added to the rows** (each quoted in the CSV):

- **CTSL, a new row**: "The pH optimum for GBM degradation by cathepsin L was 3.5" (Baricos et al. 1988, human kidney
  enzyme, glomerular basement membrane), in the same paper that gives "approx. 6.0" on a peptide substrate. CTSL's
  optimum now spans 3.5 to 6.0 by substrate.
- **DSE, a warning**: PubMed indexes Malmstrom and Aberg 1982 (the 5.6) with "Animals" and "Cattle" and without
  "Humans"; the abstract says only "Microsomes from cultured fibroblasts". BRENDA files the row under *Homo sapiens*
  and UniProt cites it for the human protein. The full text is a page scan I could not obtain, so **the species of
  this value is not confirmed**. The cattle term may refer to the chondroitin substrate; I do not know.
- HYAL1: Hofinger 2007's abstract confirms BRENDA ("an activity maximum at pH 3.5-4.0"); Reitinger 2009's says the
  wild type "is active solely below pH 5.1", an upper edge of the curve with no fraction.
- PPT1: Cho and Dawson 1998's abstract confirms BRENDA's 5 ("optimal enzyme activity at pH 5.0", cell and brain
  homogenates, P0 octapeptide).
- ACP5: the abstracts confirm 5.7 (Hayman 1989, on 4-methylumbelliferyl phosphate), 5.4 to 5.6 shifted to 6.2 to 6.4
  "by ascorbate and trypsin cleavage" (Fagerlund 2006), and 5.2 against 5.8 by form (Janckila 2002).

**Second measurements for the 12 single-source proteins: none found; the count stays 12** (13 since the check, which
moved GLB1 into the list: section 13). PubMed searches of the
second round: HSD17B2, PLAAT3 and ACSL5, no hit; MAN2B2, only Park 2005 itself; FLAD1, one hit, Giancaspero et al.
2013 ([doi 10.1074/jbc.M113.500066](https://doi.org/10.1074/jbc.M113.500066)), whose abstract reports in rat liver
nuclei "a FAD pyrophosphatase that hydrolyzes FAD with an optimum at alkaline pH": rat, no number, the enzyme not
identified as FLAD1 and the same laboratory, so not a second measurement. PNPLA4 (19 hits) and POLN (16 hits) were
searched and the hits **not opened**; that is an unfinished search, not an absence. These searches match abstracts
only; a full-text search (Europe PMC) is the route not yet tried for all twelve (thirteen with GLB1, for which it was tried after the check: section 13).

**Widths: unchanged.** No new width with a stated fraction was found; the three full texts give their curves as
figures. Section 7's nine values from four proteins stand. This sharpens question 4: for PLA2G15 and GCK the
width exists only in a figure, so option (c), digitising, is the only way those two get a measured width. **Corrected
after the check:** this paragraph named DAO with them. DAO's paper gives the fitted constants of its curve in a figure
legend (section 7, reading (d)), so digitising is not the only way for it.

**Sources of this round.** According to PubMed (connector): the 55 records of the bibliography drafts, each with its
DOI in the `.bib` file; the three full texts and Giancaspero 2013 above; Baricos et al. 1988
([doi 10.1042/bj2520301](https://doi.org/10.1042/bj2520301)); Cho and Dawson 1998 (PMID 9648881); Hofinger et al. 2007
(PMID 17227790); Reitinger et al. 2009 ([doi 10.1074/jbc.C109.004358](https://doi.org/10.1074/jbc.C109.004358));
Fagerlund et al. 2006 (PMID 16620768); Janckila et al. 2002 (PMID 12417102); Hayman et al. 1989
([doi 10.1042/bj2610601](https://doi.org/10.1042/bj2610601)); Malmstrom and Aberg 1982
([doi 10.1042/bj2010489](https://doi.org/10.1042/bj2010489)). Licences of the two saved full texts: Europe PMC's
record gave "cc by" for both in round 1; neither was verified at the publisher, and only short quotations are taken.
No refusal by a robots rule or a human check was met in this round, no permission request was made or left
unanswered, no text addressed to an AI assistant was met, and nothing of the owner's went into a request.

**Where the pass stands.** Stage 1 is complete. Stage 2 covers 29 of 262 proteins. Stage 3 covers those 29. Stage 4 is
not started. Stage 5 rests on nine values. By the brief's stop rule this is a complete first return; the curation
itself is about one ninth done, and what comes next is the owner's choice under question 1. Owed whatever the answer:
the eight full texts (after the reader's headers are fixed, or by a library route), the species of the DSE value, Xu
1995 for GCK, and a full-text search for the single-source proteins (thirteen since the check). What the check
changed is in section 13.

## 13. Corrections after the independent check (8 December 2026, Fable 5.2)

The check (`ph_optimum_curation_9135_2026-12-08.check.md`) made 18 findings, five of them blocking. I re-checked each
against the saved source or the file it names. **All 18 are real; none was shown wrong**, so nothing was added to the
check report. The statements concerned are corrected in place above, each marked "after the check", and the CSV and
the bibliography drafts were corrected with them. This section says what changed and what was read for it. It curated
no new protein and rules nothing.

**Blocking findings.**

- **B1, PLA2G15's "no activity at pH 7.4".** Real: the saved full text says it of the D13F variant on POPC and OPPC,
  and of three forms together on OMPC with data not shown; of the wild type on its main substrate it says "very low".
  The 4.5 stands in a sentence of hypothesis. Corrected in section 12, in the table of section 3 and in the CSV row
  (`width_how_read`, `substrate_or_reaction`, `source_1_how_read`, `notes`). Re-reading the text also gave one sentence
  on the curve itself: only three variants "retained activity above pH 6 (Fig. 3)".
- **B2, the tranche rule and the transporters.** Real: by `stage1_deviation_2.1.1.json` only SLC29A3 (3.5) and SLC7A5
  (nominal 1.6) are in the range, and ENPP2 was split from POLN and NEU2 by rounding error at the same nominal 1.6.
  Section 2 now states the rule as applied, names ENPP2 as left out by arithmetic and owed first in the next tranche,
  and gives the right transporter list; question 7 follows it. I did not curate ENPP2 here: that is new curation, and
  the next tranche waits on question 1.
- **B3, GLB1 counted as two papers.** Real. `independent_papers` is now 1; the counts are 16 and 13 in section 3,
  section 9 item 8 and section 12. The second-measurement search GLB1 was then owed was made (below): two candidate
  papers, neither yet a measured value assigned to GLB1, so it stays at one.
- **B4, localisation on one source for 10 proteins.** Real. The summary and section 5 now say so. A second source was
  then tried for all 10, the Gene Ontology annotations with the abstracts of the papers they name: section 5 has the
  table, the CSV a new column `localisation_second_source`. Result: two or more primary papers for six (one of them
  by the annotations' listing only), **one primary paper for MAN2B2, ACER3 and DSE and for the lysosome of NEU4 and
  HYAL1**, which stay single-source and are marked so. Two disagreements came out of it (NEU4's lysosome, section 4
  item 13; Reactome's cytosol for PNPLA4), and PNPLA4 was taken out of the list of proteins whose Human-GEM
  compartment "no source gives".
- **B5, DAO's curve in text.** Real: the legend of Figure 1 of the saved full text gives the fitted dissociation
  constants. Section 7 has a fourth way a source gives a width, (d); section 12's DAO bullet and its paragraph on
  widths, question 4 (new option (d)) and the CSV row are corrected. I did not turn the constants into a `w`: the
  amplitudes of the fitted equation are not reported.

**Minor findings.**

- **M1, the licence page read outside the reader.** Real, and already flagged in section 12. The saved copy now has a
  sidecar (`shell_uniprot_help_license.sidecar.json`: address, time to the minute, SHA-256, how it was read), written
  afterwards from the progress log. I asked the reader for the page once more in this round: HTTP 500, the sixth. I did
  not read it any other way. **For the session to tell the owner:** one page was read by a plain shell request and not
  through `experiments/read_public_page.py`; the UniProt licence does not rest on it.
- **M2, the release headers.** Real: nothing on disk holds them. Section 12 and question 10 now say the release number
  2026_04 rests on my reading of headers that were not saved, with the flat files' date 04-NOV-2026 as the only saved
  evidence. **For the session:** the reader does not keep response headers, so a release named only in a header cannot
  be saved through it.
- **M3, the GCK full text.** Real. It was read again through the PubMed connector and is saved
  (`connector_fulltext_PMC6684659.txt` with its sidecar). The three quotations are there. "Does not mention Xu 1995"
  is now limited to the body text, and the 100 mM against 200 mM buffers are recorded in section 12 and the row.
- **M4, side annotations.** Real: 52, 9 and 10 (section 5).
- **M5, Europe PMC answers.** Real: one timeout and four HTTP 500, for two of the eight full texts (section 12).
- **M6, bibliography drafts.** Real. Four entries added (Koncitikova 2019, Korenc 2015, Malmstrom 1984, Paciotti
  2017), each from the PubMed record and confirmed against Europe PMC; the key `malmstrm1982biosynthesis` is now
  `malmstrom1982biosynthesis`; the note of `atkinson1997cytosolic` states that its peer review is undetermined. 59
  entries.
- **M7, Orlacchio et al. 2001.** Real: PubMed files it as a Letter with no abstract. It is listed in section 11 with
  the works of undetermined review, and its CSV row and bibliography note say so. It is not cited alone.
- **M8, the 12 further widths.** Real: two percent rows were left out without saying, and the optima were not
  sourced. Section 7 now names the two rows and why each gives no width, and the BRENDA optimum row behind each of the
  12.
- **M9, the owner's words.** Real. Section 5 now quotes only "sourced localization is fine" as the owner's and gives
  the rest as the row's sentence, read again on `origin/main`.
- **M10, small wording.** Real on all six points; corrected in section 8 (31 of 35 EC numbers; 228 complete and 21
  partial EC numbers), section 9 item 7 (the mitochondrial and Golgi exceptions) and the CSV rows of NEU2 (the second
  literature id is Martinez-Zorzano et al. 1996, a colon sialidase with the isozyme not assigned), FPGS (UniProt also
  cites Leil et al. 2007, not read, so "one laboratory" is now limited to the values read through BRENDA) and HSD17B2
  (the "6.5" row is an assay pH and is not counted).

Also corrected, not in the check: the CSV's licence column pointed to "record section 8" for the licences, which are
in section 11.

**What was read in this round.**

- Through `experiments/read_public_page.py`, robots read first and allowing each address: ten QuickGO annotation
  answers (saved `6e931ee9f63951ad.txt` NEU4, `fb3dc18a97f57429.txt` HYAL1, `4b49f16eb4e76286.txt` MAN2B2,
  `044ab2621750a4be.txt` ACER3, `dd34a8fcd2156158.txt` DAO, `bd9cee7aee3f539b.txt` ASAH1, `dd9d52e5ef28f219.txt` FPGS,
  `c805f98af5236d02.txt` PNPLA4, `7a857b2fe3a6e86e.txt` DSE, `53cf80165c0d78b4.txt` NEU2); three Europe PMC searches
  (`dac0e26d578515de.txt`, the 17 location papers; `7523cb749998d2a5.txt`, the four bibliography records and Orlacchio
  2001; `e0716f428f3376ac.txt`, GLB1); the Gene Ontology licence page (`af4924318ba53bda.html`); one BRENDA literature
  page (`e4a1a8640c173c48.html`, EC 3.2.1.18, literature 171181). The index is `S1_fix_work/fix_index.jsonl` in the
  scratchpad.
- According to PubMed (connector, 8 December 2026): the full text of Simcikova and Heneberg 2019
  ([doi 10.1038/s41598-019-47883-1](https://doi.org/10.1038/s41598-019-47883-1), saved); the records of Koncitikova et
  al. 2019 ([doi 10.1042/BSR20190558](https://doi.org/10.1042/BSR20190558)), Korenc et al. 2015
  ([doi 10.1111/febs.13499](https://doi.org/10.1111/febs.13499)), Malmstrom 1984 (PMID 6706927; PubMed holds no DOI),
  Paciotti et al. 2017 ([doi 10.2741/4478](https://doi.org/10.2741/4478)), Orlacchio et al. 2001
  ([doi 10.1007/pl00007827](https://doi.org/10.1007/pl00007827)), Hubbes et al. 1992
  ([doi 10.1042/bj2850827](https://doi.org/10.1042/bj2850827)) and Asp 1971
  ([doi 10.1042/bj1210299](https://doi.org/10.1042/bj1210299)). The connector keeps no copy of the records; the
  sentences used are quoted here, in the CSV and in the progress log.
- The location papers whose abstracts are quoted in section 5, read in Europe PMC's records: Yamaguchi et al. 2005
  ([doi 10.1042/bj20050017](https://doi.org/10.1042/bj20050017)), Bigi et al. 2010
  ([doi 10.1093/glycob/cwp156](https://doi.org/10.1093/glycob/cwp156)), Seyrantepe et al. 2004
  ([doi 10.1074/jbc.m404531200](https://doi.org/10.1074/jbc.m404531200)), Shiozaki et al. 2011
  ([doi 10.1074/jbc.m111.231191](https://doi.org/10.1074/jbc.m111.231191)), Gasingirwa et al. 2010
  ([doi 10.1042/bj20100711](https://doi.org/10.1042/bj20100711)), Chow et al. 2006
  ([doi 10.1016/j.joca.2006.02.009](https://doi.org/10.1016/j.joca.2006.02.009)), Ferlinz et al. 2001
  ([doi 10.1074/jbc.m103066200](https://doi.org/10.1074/jbc.m103066200)), Okino et al. 2003
  ([doi 10.1074/jbc.m303310200](https://doi.org/10.1074/jbc.m303310200)), Nair and McGuire 2005
  ([doi 10.1016/j.bbamcr.2005.08.004](https://doi.org/10.1016/j.bbamcr.2005.08.004)), Lin et al. 1993
  ([doi 10.1016/s0021-9258(20)80594-8](https://doi.org/10.1016/s0021-9258(20)80594-8)), Kohda et al. 2016
  ([doi 10.1371/journal.pgen.1005679](https://doi.org/10.1371/journal.pgen.1005679)), Morgenstern et al. 2021
  ([doi 10.1016/j.cmet.2021.11.001](https://doi.org/10.1016/j.cmet.2021.11.001)), Nakao et al. 2000
  ([doi 10.4049/jimmunol.164.5.2565](https://doi.org/10.4049/jimmunol.164.5.2565)), Monti et al. 1999
  ([doi 10.1093/glycob/9.12.1313](https://doi.org/10.1093/glycob/9.12.1313)) and Wang et al. 2015
  ([doi 10.3390/biom5031499](https://doi.org/10.3390/biom5031499)). None has a bibliography draft yet; the fields
  above are Europe PMC's alone and are not confirmed against PubMed.

**GLB1's second measurement, searched for after B3.** PubMed: no hit. Europe PMC: ten hits, three relevant. Hubbes,
D'Agrosa and Callahan 1992, on human placental GM1-ganglioside beta-galactosidase: "at pH 4.3, the pH optimum of
beta-Gal", a statement in the abstract that is not shown there to be that paper's measurement. Asp 1971: "An acid
beta-galactosidase, optimum pH4.0-4.5, in the human small-intestinal mucosa", measured, but the abstract does not
assign the protein. Zhang et al. 1994 (PMID 7998946): the secreted precursor "displays the same pH optimum ... as the
mature placental enzyme", no number. All three sit close to Sopelsa's 4.2 and none agrees with UniProt's unsourced 4.5
to 5.5. Their full texts are owed; two are *Biochemical Journal* papers held in PMC.

**Met on the way.** Malmstrom 1984, the DSE paper with 6.5, is indexed by PubMed with "Humans" and used "cultured
embryonic skin fibroblasts"; that makes a human preparation in the same laboratory's 1982 paper likelier and does not
settle it (section 4, item 12 stays open).

**Still open after this round.** ENPP2, uncurated; the full texts behind the five single-source localisations and
behind GLB1's two candidates; everything section 12 lists as owed. The reader is still answered HTTP 500 by
`rest.uniprot.org/help/license` and by Europe PMC's `fullTextXML`, which is engineering for the session.

No robots rule and no check that the visitor is human was met in this round. No permission request was made or left
unanswered. No text addressed to an AI assistant was met. Nothing of the owner's went into a request. The round ran on
Fable 5.2 with no fallback.
