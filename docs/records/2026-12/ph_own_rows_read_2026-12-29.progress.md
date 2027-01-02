# Progress log: the read decision 9.205 owes (17 proteins whose own pH optimum rows disagree)

Started 29 December 2026 by the session, on Fable (claude-fable-5-2), after the owner chose "No pair, then read the 18
on Fable". The question for each protein: why do its qualifying rows differ, and which reaction of the graph was each
value measured on? Inputs on disk: `configs/curated_enzyme_ph_optima_draft.csv` (the rows and the databases' own
commentary, tabulated in section 16 of `docs/records/2026-12/curated_enzyme_ph_optima_2026-12-28.md`). Saved pages go
to `/home/user/ph_own_rows_pages/` on the container's disk, outside git.

## Log

- Step 0. The 25 PMIDs behind the rows: PON1 15098021, 26932546, 27838376; MDH1 25606689; MDH2 25606688; MPST
  23698001, 25336638; TPP1 29378960, 11054422; BLVRA 20934804; SRD5A2 19686747; CTSD 37826948, 33713388; ACSL5
  17681178; ALDH2 18621017; FMO1 18948378, 32156684; CP 5925868; GMPR2 12009299; ACOX1 17603022; CHSY3 12907687; ARG1
  21945700, 18957279; LRAT 15147196, 24613493. Next: their PubMed records through the PubMed connector.
- Step 1 (PubMed records, read through the PubMed connector 29 December 2026; the records are not saved to disk, the
  connector returns them in the session). What each record's title, abstract and MeSH terms show:
  - 15098021 (PON1 8.0), doi 10.1038/nsmb767: Harel et al. 2004, crystal structure of a PON1 variant from directed
    evolution. Abstract gives no pH optimum. No PMC copy listed.
  - 26932546 (PON1 10.5), doi 10.1007/s00253-016-7407-x: Lyagin et al. 2016, "hexahistidine-tagged organophosphorus
    hydrolase (His6-OPH)"; MeSH "Alphaproteobacteria", "Bacterial Proteins", no "Humans". A bacterial enzyme of the same
    EC number, not human PON1. LEAD: this row is not PON1's.
  - 27838376 (PON1 10.5), doi 10.1016/j.pep.2016.11.003: Yun et al. 2017, recombinant human PON1-hFc from Drosophila
    S2 cells, paraoxon and DFP hydrolysis. Abstract gives no pH optimum. No PMC copy listed.
  - 25606689 (MDH1), doi 10.1016/j.bpj.2014.11.3466, PMC4302200: Dasika et al. 2015, cardiac cytosolic MDH; MeSH
    "Swine", no "Humans". Abstract: "varying pH between 6.5 and 9.0". LEAD: 6.5 and 9.0 are the two ends of the range
    assayed, and the enzyme is pig's.
  - 25606688 (MDH2), doi 10.1016/j.bpj.2014.11.3467, PMC4302198: same authors, mitochondrial MDH; MeSH "Swine".
    Abstract: "pH ranging between 6.5 and 9.0". Same lead.
  - 23698001 (MPST 8.2), doi 10.1074/jbc.M113.466177, PMC3707699: Yadav et al. 2013, human MST; abstract: "many
    studies on MST have been conducted at high pH", kinetics "studied at pH 7.4".
  - 25336638 (MPST 10.5), doi 10.1074/jbc.M114.605733, PMC4263862: Fräsdorf et al. 2014, two human TUM1 isoforms,
    "comparable pH and temperature dependence".
  - 29378960 (TPP1 3.0 and 5.0), doi 10.1073/pnas.1719808115, PMC5816203: Solé-Domènech et al. 2018, TPP1 endoproteolysis
    of fibrillar amyloid beta.
  - 11054422 (TPP1 4.75), doi 10.1074/jbc.M008562200: Lin et al. 2001, human CLN2p/TPP1. No PMC copy listed.
  - 20934804 (BLVRA 6.7 and 8.7), doi 10.1016/j.canlet.2010.09.003: Florczyk et al. 2011; MeSH "Mice", "NIH 3T3 Cells",
    no "Humans". A cell study of overexpression, not an enzymology paper. LEAD: the two values are likely the assay
    pHs for the two cofactors, cited from earlier work.
  - 19686747 (SRD5A2), doi 10.1016/j.ygcen.2009.08.004: Langlois et al. 2010, a review of the SRD5alpha family.
  - 37826948 (CTSD 3.5), doi 10.1016/j.bbrc.2023.10.006: Zhang et al. 2023, abstract: "NAs were efficiently digested
    between pH 3.0 and 5.0, and the optimum pH was 3.5". MeSH "Humans", "Animals", "Cattle": the source of the enzyme is
    not clear from the record.
  - 33713388 (CTSD 5.0), doi 10.1111/febs.15813, PMC8518856: Čaval et al. 2021, cathepsins D and L as tools to cut
    antibodies for mass spectrometry. LEAD: 5.0 is likely a digestion condition, not a measured optimum.
  Next: the other 12 records, then the curated rows themselves (organism column), then the PMC full texts.
- Step 1b (the other 12 PubMed records, same route and date):
  - 17681178 (ACSL5 8.0 from "7.5-8.5", and 9.5), doi 10.1053/j.gastro.2007.06.005: Gassler et al. 2007. Abstract: "In
    contrast with the splice variant ACSL5-Delta 20, recombinant and purified ACSL5-fl protein is active at a highly
    alkaline pH." LEAD: the two values are two splice variants of one gene. No PMC copy listed.
  - 18621017 (ALDH2 8.5 and 9.5), doi 10.1016/j.abb.2008.06.020: Glatt et al. 2008, human ALDH2 and ALDH3A1 expressed in
    bacteria. LEAD: one value may be ALDH3A1's, filed under the shared EC number. No PMC copy listed.
  - 18948378 (FMO1 8.5 and "FMO2.1" 9.5), doi 10.1124/dmd.108.024158, PMC2683658: Francois et al. 2009, human FMO1,
    FMO2.1 and FMO3 on thiacetazone.
  - 32156684 (FMO1 8.5), doi 10.1124/dmd.119.089995: Veeravalli et al. 2020, human FMO1 converts hypotaurine to taurine.
  - 5925868 (CP 5.7 and 6.5): Osaki 1966, J Biol Chem 241(21):5053-9, human ceruloplasmin, ferrous ion oxidation. No
    abstract, no DOI in the record.
  - 12009299 (GMPR2 7.1 and 7.8), doi 10.1016/s1357-2725(02)00024-9: Deng et al. 2002, human GMPR2. Abstract does not
    mention pH; it does mention "the bimodal saturation curve noted with the purified human erythrocyte GMP reductase".
  - 17603022 (ACOX1 8.0 and 8.5), doi 10.1016/j.bbrc.2007.06.059, PMC2732019: Oaxaca-Castillo et al. 2007, human ACOX1a
    and ACOX1b. LEAD: two isoforms of one gene.
  - 12907687 (CHSY3 5.8 and 6.2), doi 10.1074/jbc.M304421200: Yada et al. 2003, CSS3, "both glucuronyltransferase and
    N-acetylgalactosaminyltransferase activities". Two activities of one protein.
  - 21945700 (ARG1 9.25 from 9.0-9.5), doi 10.1016/j.pep.2011.09.001: Zakalskiy et al. 2012, His-tagged human arginase I
    from yeast. No PMC copy listed.
  - 18957279 (ARG1 9.5), doi 10.1016/j.abb.2008.10.015: García et al. 2009. Abstract: "kinetically indistinguishable
    from the wild-type enzyme at the optimum pH of 9.5. At the more physiological, pH 7.5, hyperbolic kinetics".
  - 15147196 (LRAT about 9.0), doi 10.1021/bi049556f: Xue and Rando 2004. Abstract: "the two pK(a) values of 8.22 and
    9.95 observed in the pH vs rate profile". The midpoint of the two is 9.085.
  - 24613493 (LRAT 9.2), doi 10.1016/j.bbapap.2014.02.022, PMC4469483: Horchani et al. 2014, truncated LRAT.
  Next: print the 17 proteins' curated rows with organism and commentary, then the nine PMC full texts.
- Step 2 (the curated rows printed from `configs/curated_enzyme_ph_optima_draft.csv`). All the bar-passing rows are
  from `brenda_2026.1_ph_optimum_page` except ACSL5's and ACOX1's, which are UniProt comments. Every BRENDA row says
  "Organism: Homo sapiens", including MDH1's and MDH2's (papers on pig enzyme by MeSH) and PON1's 26932546 row (a
  bacterial enzyme by MeSH). SRD5A2's accession also carries a third row, 6.0-8.5 "SRD5alpha1 has a broad pH range",
  which fails the 1.0 bar. So one review's three sentences on three isoenzymes are all filed on SRD5A2.
- Step 3 (full texts). PubMed connector full-text tool, 29 December 2026: PMC sent no full text for PMC4302200,
  PMC4302198, PMC3707699, PMC4263862, PMC5816203, PMC2683658, PMC2732019, PMC4469483 ("Some publishers do not let PMC
  give out their full text as XML"). It sent PMC8518856 (CTSD, 33713388), saved as
  `/home/user/ph_own_rows_pages/pubmed_connector_PMC8518856.txt`, SHA-256
  6513ab448c74afe31d0b9476c92b836db9b87faed2e1234c392d57a4c0aa8bf8.
  Europe PMC `fullTextXML` through `experiments/read_public_page.py`: HTTP 500 for PMC4302200, PMC4302198 and
  PMC3707699 at 19:54 UTC and again for the first two at 19:55-19:56 UTC. Transient by the 429/500/503 rule; to be
  requested again.
- Finding, CTSD 5.0 (33713388, full text): "It was determined that the optimal pH efficiency for Cathepsin L was pH 3
  and for Cathepsin D at pH 5 (Fig. 4)". The enzymes "were purchased from Sigma-Aldrich"; the substrate is a
  therapeutic antibody and the read-out is how completely it is cut for mass spectrometry. So 5.0 is a measured
  optimum, of proteolysis of an intact folded IgG, by a commercial cathepsin D whose species the sentence does not
  give. It is a protein substrate, which is CTSD's own reaction class; 3.5 (37826948) is for nucleic acids, a
  reaction the graph does not hold for CTSD.
- Step 4 (routes). Europe PMC core search (saved `fc3b2a31cc09b2b3.txt`): all eight unread PMC copies are
  `isOpenAccess` "N" (so `fullTextXML` will not serve them); PMC3707699 and PMC4263862 carry licence "cc by".
  `https://europepmc.org/articles/PMC4302200?pdf=render`: the reader refused, "the site's robots file disallows this
  address". Respected.
  Crossref licence entries (read through the reader into `/home/user/ph_own_rows_pages/crossref/`, 29 December 2026;
  read on Fable in the course of this pass, to see which papers the Consensus route is open for):
  10.1074/jbc.M113.466177 vor CC BY 4.0 from 2020-09-07; 10.1074/jbc.M114.605733 vor CC BY 4.0 from 2020-10-10;
  10.1074/jbc.M008562200 vor CC BY 4.0 from 2020-10-14; 10.1074/jbc.M304421200 vor CC BY 4.0 from 2020-09-27.
  10.1016/j.bpj.2014.11.3466 and .3467: vor `elsevier.com/open-access/userlicense/1.0/` from 2016-01-20, which is
  not a licence that lets any host serve the text, so the Consensus route stays closed for them. tdm entries only:
  10.1124/dmd.108.024158, 10.1016/j.bbrc.2007.06.059, 10.1053/j.gastro.2007.06.005, 10.1016/s1357-2725(02)00024-9.
  Still answering 429: 10.1073/pnas.1719808115, 10.1016/j.bbapap.2014.02.022, 10.1016/j.abb.2008.06.020.
- Step 5 (Consensus full-text tool, passages by query, 29 December 2026; these are Consensus texts, not the version of
  record, and each quotation below is to be checked against a second rendering).
  - MPST 8.2, 10.1074/jbc.M113.466177 (Yadav 2013), Results: "The effect of pH on human MST activity was therefore
    determined in the lead sulfide assay in the presence of 2-mercaptoethanol as reductant and over a pH range of
    4.5-10.5. MST exhibits a bell-shaped dependence on pH with a maximum at 8.21 ± 0.03 and inflection points at 7.2
    and 9.2, respectively (Fig. 2 c )." Methods: three buffers, "fitted using a Gaussian function". The same passage:
    "MST activity has often been measured at high pH (21, 39), making it difficult to evaluate the physiological
    significance of the reported kinetic data."
  - MPST 10.5, 10.1074/jbc.M114.605733 (Fräsdorf 2014): "the pH dependence of the activity of TUM1-Iso1 and TUM1-Iso2
    was determined in a pH range of 7.0 to 11.0 with 3-MP as substrate. The results in Fig. 3 show a bell-shaped curve
    with a pH maximal of 10.5 for both TUM1 isoforms." Fig. 3 legend: "the amount of produced sulfide per min at
    varying pH values in overlapping buffer systems" (HEPES, Tris-HCl, CHES, CAPS).
    VERDICT MPST: both rows are real measurements on human MPST and on the same reaction (sulfide from
    3-mercaptopyruvate). They differ by method (continuous lead sulfide assay with 2-mercaptoethanol against an
    end-point sulfide assay), not by reaction. No assignment to reactions can separate them. Method-dependent; the
    protein stays without a centre unless the owner picks a method.
  - TPP1 4.5-5.0, 10.1074/jbc.M008562200 (Lin 2001): "The rate of TPP-I/CLN2p inactivation by DFP was most rapid at
    pH ~ 4.5 (Fig. 4, top panel ). This pH dependence was similar to that of enzymatic activity assayed using the
    AAFAMC TPP-I substrate (Fig. 4, bottom panel )." The text gives no number for the activity optimum itself; BRENDA's
    4.5-5 is a reading of Fig. 4. This is the tripeptidyl exopeptidase activity on a synthetic tripeptide.
  - CHSY3, 10.1074/jbc.M304421200 (Yada 2003): "CSS3 exhibited optimum activity at pH 5.8 and 6.2 in MES buffer with
    GlcUAT-II and GalNAcT-II, respectively (Fig. 3, A and C)."
    VERDICT CHSY3: one paper, one protein, two transferase activities, one optimum each. 5.8 belongs to the
    glucuronic acid transfer and 6.2 to the N-acetylgalactosamine transfer. Reaction-specific.
  Next: PMC pages of the six closed PMC copies through the reader; then which graph reactions each protein catalyses.
- Step 6 (PMC pages through the reader, 29 December 2026).
  - `https://pmc.ncbi.nlm.nih.gov/articles/PMC5816203/` (TPP1, 29378960): "the site answered with a refusal or a check
    that the visitor is human (HTTP 200)". A refusal; not requested again. PNAS's licence is not an open one, so the
    Consensus route is closed too. CLOSED so far: the paper behind TPP1's 3.0 and 5.0.
  - `https://pmc.ncbi.nlm.nih.gov/articles/PMC4302200/` (MDH1, 25606689): read, saved
    `/home/user/ph_own_rows_pages/f62ced1a2a2f2993.html`, SHA-256
    f62ced1a2a2f2993c4054bc6b1db1e3771c81a59dabcb9e4e0b512e85e6c702a (text extract `PMC4302200_text.txt`).
    Materials: "cMDH enzyme from porcine heart in ammonium sulfate suspension, were purchased from Sigma". The word
    "optimum" does not occur in the text. The one sentence on a pH maximum: "the cMDH activity exhibits a peak at pH 8
    while the mMDH activity increases with pH for all concentrations of NAD and MAL", for the forward direction (NAD
    and malate), from simulations of the fitted model "with pH values varying from 6.5 to 9.0".
    VERDICT MDH1: both rows fail. The enzyme is pig's, not human (BRENDA's "Homo sapiens" is wrong for this
    reference), and 6.5 and 9.0 are the two ends of the range assayed, not optima. What the paper does give is a
    peak at pH 8 for malate oxidation by the pig enzyme at high substrate, in a model. MDH1 has no human optimum here.
  - PMC pages requested 20:00-20:01 UTC: PMC4302198 (MDH2), PMC2732019 (ACOX1) and PMC4469483 (LRAT) each answered a
    check that the visitor is human. Refusals; PMC is not requested again in this pass.
  - `https://pmc.ncbi.nlm.nih.gov/articles/PMC2683658/` (FMO, 18948378): read, saved
    `/home/user/ph_own_rows_pages/4184860a03358a17.html`, SHA-256
    4184860a03358a179a2ba2dc2758f0bb080ff72fd15aa099181685b53adf61c3 (text extract `PMC2683658_text.txt`). Results:
    "The pH optimum for the oxidation of TAZ at a concentration of 10 μM was 8.5 for human FMO1 and FMO3 and 9.5 for
    human FMO2.1 and EtaA ( Fig. 7 )."
    VERDICT FMO1: the 9.5 row is FMO2's, filed on FMO1's accession because the three enzymes share EC 1.14.13.8.
    FMO1's own optimum in this paper is 8.5 (thiacetazone), and BRENDA's row from 32156684 gives 8.5 again for
    hypotaurine with NADPH (that paper's text not read; its abstract gives no pH). With the 9.5 row moved to FMO2
    (and 8.5 also true of FMO3), FMO1's rows agree at 8.5.
- Step 7 (UniProt entries through the reader, `https://rest.uniprot.org/uniprotkb/<accession>.txt`, 29 December 2026;
  saved in `/home/user/ph_own_rows_pages/`: Q9ULC5 `e173920c2e6f7ac5.txt` SHA-256
  e173920c2e6f7ac54137aa37ed8fe364e891b6f195a73dddf5b96933f749da70; Q15067 `1b69fa1ceaaec707.txt` SHA-256
  1b69fa1ceaaec707ceac00488b3f7b86b1a8e3ac660669b28666a5836d992be7; P31213 `fd82940800128e02.txt`; P27169
  `68224e9a436259cf.txt`).
  - ACSL5 (Q9ULC5): "BIOPHYSICOCHEMICAL PROPERTIES: [Isoform 1]: ... Optimum pH is 9.5." and "[Isoform 3]: ... Optimum
    pH is 7.5-8.5.", both citing PubMed 17681178. Isoform 1 is "ACSL5b, ACSL5-fl", the displayed sequence; isoform 3
    is "ACSL5delta20". The paper's abstract agrees: "In contrast with the splice variant ACSL5-Delta 20, recombinant
    and purified ACSL5-fl protein is active at a highly alkaline pH."
    VERDICT ACSL5: the two rows are two splice variants of one gene, same reaction. The curated table dropped the
    isoform label. 9.5 is the full-length (displayed) isoform's, 7.5-8.5 the exon-20-lacking variant's. Which the
    node stands for is a choice for the owner; the paper's text is not read (no free copy).
  - ACOX1 (Q15067): "[Isoform 1]: ... Optimum pH is 8.5." and "[Isoform 2]: ... Optimum pH is 7.5-8.5.", both citing
    PubMed 17603022. Isoform 1 is "ACOX1a", isoform 2 "ACOX1b".
    VERDICT ACOX1: two isoforms, same reaction, and no real disagreement: isoform 1's 8.5 lies inside isoform 2's
    range. The rows fail the 0.1 tolerance only because a range is compared by its midpoint (8.0).
  - SRD5A2 (P31213): UniProt has no number, "Optimally active at acidic pHs.", which agrees in direction with BRENDA's
    5.0-5.5 for "SRD5alpha2" and not with the 6.9 row labelled "SRD5alpha3".
    VERDICT SRD5A2: BRENDA filed one review's sentences on three isoenzymes on this accession. By the rows' own
    commentary 5.0-5.5 is SRD5A2's, 6.9 is SRD5A3's (Q9H8P0), 6.0-8.5 is SRD5A1's (P18405, too wide for a centre).
    The review itself (19686747) is not read; a review is a secondary source for all three.
  - PON1 (P27169): UniProt holds no pH comment.
- The curated table already holds FMO2 (Q99518) at 9.5 from another paper (19420133), so moving FMO1's 9.5 row to FMO2
  agrees with FMO2's own row. ALDH3A1 (P30838) holds an 8.5 row from the same paper as ALDH2's two (18621017).
- Step 8 (which reactions of release v0.5 each protein catalyses; `data/releases/v0.5/graph_full/nodes.parquet`,
  29 December 2026, run `run_y1xwcbqph0m9jgsgkt4azkjfsj`, by the Ensembl id in `gene_reaction_rule`):
  MDH1 3 (c; MAR04139 malate:NAD+ oxidoreductase, reversible); MDH2 3 (m; MAR04141, sole catalyst of all 3);
  PON1 1 (MAR03920 "arylesterase (homocysteine-thiolactone)", c, 3 genes in the rule): the graph holds no paraoxon
  reaction; MPST 3 (MAR06515, MAR06518 in c, MAR06520 in m); TPP1 18 (MAR03044 "Tripeptidyl-Peptidase I", l, sole
  catalyst; 15 "Protein degradation" reactions shared by 17 genes); BLVRA 2: MAR04764 "Bilirubin:NAD+
  oxidoreductase" and MAR08634 "Bilirubin:NADP+ oxidoreductase", so the two cofactors are two reactions of the graph;
  SRD5A2 4 (3 genes in each rule); CTSD 15 (all "Protein degradation", l, 17 genes in each rule; no nucleic acid
  reaction); ACSL5 146; ALDH2 32; FMO1 4 (MAR13083 hypotaurine, sole catalyst; MAR04009, MAR07138, MAR09514 with 5
  genes); CP 3 (MAR03991 "Fe(II):oxygen oxidoreductase", e; two bilirubin transports that span compartments); GMPR2 1
  (MAR04419); ACOX1 114; CHSY3 8 (g; N-acetylgalactosaminyltransferase reactions such as MAR07493 and
  glucuronosyltransferase reactions such as MAR07494, so its two activities are separate reactions of the graph);
  ARG1 1 (MAR03816, sole catalyst); LRAT 4.
- Step 9 (the rest of Crossref, and ceruloplasmin). Crossref entries read 20:06-20:12 UTC: tdm entries only for
  10.1016/j.abb.2008.06.020 (ALDH2), 10.1016/j.canlet.2010.09.003 (BLVRA), 10.1124/dmd.119.089995 (FMO1 hypotaurine),
  10.1016/j.pep.2011.09.001 and 10.1016/j.abb.2008.10.015 (ARG1); 10.1038/nsmb767 (PON1) vor and tdm both
  `springer.com/tdm`; 10.1016/j.bbrc.2023.10.006 (CTSD) no version-of-record entry. None opens the Consensus route.
  Still 429 after two rounds: 10.1073/pnas.1719808115, 10.1016/j.bbapap.2014.02.022, 10.1016/j.pep.2016.11.003,
  10.1016/j.ygcen.2009.08.004, 10.1021/bi049556f.
  10.1016/S0021-9258(18)99669-9 (Osaki 1966, CP; saved `crossref/b5fce9284ad92dc2.txt`): vor CC BY 4.0 from
  2020-10-24, so the Consensus route is open. The Consensus full-text tool answered "no matching passages: no text
  found for this query" twice (by DOI and by its paper id): it holds no text of the paper. Its search record for the
  paper shows an abstract: "Two Km values with respect to Fe(II) ... were obtained at pH 6.5, at which ferroxidase
  gave the maximum activity of 550 Fe(II) per ferroxidase per min in an acetate buffer." Consensus attaches that
  record to "Osaki and Walaas, 1967-06" and DOI 10.1016/s0021-9258(18)99620-1 while answering to the 1966 DOI with
  the same paper id, so which of the two papers the abstract belongs to is not settled by this route; PubMed holds
  no abstract for 5925868.
- This log moved from `docs/drafts/ph_own_rows_2026-12-29/report.progress.md` to this path when the report was
  written. Next: the report, `docs/records/2026-12/ph_own_rows_read_2026-12-29.md`.

## Dated addition, 30 December 2026: the primary read for BLVRA

The owner ruled on 30 December 2026, by the card "Decide whether BLVRA's two reactions each take their own cofactor's
pH optimum": "Per reaction, after the primary read". Model checked before reading: claude-fable-5-2.

- Step 10 (PubMed records, PubMed connector, 30 December 2026). PMID 18276984 (BRENDA literature 689373, Florczyk,
  Jozkowicz and Dulak 2008, Pharmacol Rep 60:38-48, PMC5536200) is a review ("Review" among its article types). PMID
  20934804 (BRENDA literature 711662) is the mouse fibroblast study already logged. So neither work BRENDA cites for
  6.7 and 8.7 measured the human enzyme.
- Step 11 (full text of the review, PubMed connector's full-text tool, PMC5536200, 30 December 2026). The sentence
  BRENDA's rows rest on: "The reduction of biliverdin by the biliverdin reductase is coupled to the oxidation of
  pyridine nucleotide cofactors, NADH and NADPH, which are used at different pH optima: 6.7 and 8.7, respectively
  [35]." No species is named in the sentence and the tool returns no reference list, so reference 35 is not
  identified. Next: the measurements on the human enzyme.
- Step 12 (UniProt P53004 through the reader, https://rest.uniprot.org/uniprotkb/P53004.txt, saved
  /home/user/ph_own_rows_pages/a9f6b95ed503e3e9.txt, SHA-256
  a9f6b95ed503e3e9b51762926bab51a97de3baf5a910cb0eee0baf0597cb4981). FUNCTION: "Uses the reactants NADH or NADPH
  depending on the pH; NADH is used at the acidic pH range (6-6.9) and NADPH at the alkaline range (8.5-8.7)
  (PubMed:7929092, PubMed:8424666, PubMed:8631357). NADPH, however, is the probable reactant in biological systems
  (PubMed:7929092)." No "pH dependence" line under BIOPHYSICOCHEMICAL PROPERTIES, only KM=3.2 uM for NADPH and
  KM=50 uM for NADH (PubMed:8631357). The entry lists the two reactions apart (Rhea 15797 with NAD+, Rhea 15793 with
  NADP+).
- Step 13 (PubMed records of the three works UniProt cites, PubMed connector, abstracts only).
  - PMID 8424666, Maines and Trakshel 1993, Arch Biochem Biophys 300:320-326, doi 10.1006/abbi.1993.1044, human
    liver enzyme (MeSH "Humans", "Liver", "Hydrogen-Ion Concentration"): "is dual cofactor and dual pH dependent"
    and "At pH 6.0-7.0 the NADH was the more effective cofactor, whereas at pH 8.5-8.75 NADPH was the preferred
    cofactor." Ranges, and stated as which cofactor is more effective, not as an optimum.
  - PMID 7929092, Yamaguchi, Komoda and Nakajima 1994, J Biol Chem 269:24343-24348, doi
    10.1016/s0021-9258(19)51088-2, human liver, a second laboratory: isozymes III and IV are the biliverdin-IX alpha
    reductases, and "The optimum pH of the reaction with NADPH for isozymes I and II was 8.2 whereas that for
    isozymes III and IV was 7.4." Also "It was assumed that NADPH rather than NADH was the physiological electron
    donor", with Km for NADH in the millimolar range (7.9 and 23.4 mM for III and IV). **This is an optimum of 7.4
    for the NADPH reaction against Maines's 8.5-8.75: the two human measurements differ by more than one unit.**
  - PMID 8631357, Maines et al. 1996, Eur J Biochem 235:372-381, doi 10.1111/j.1432-1033.1996.00372.x, the enzyme
    expressed in E. coli: "demonstrated dual pH and cofactor dependence"; no number in the abstract.
- Step 14 (routes to the three full texts, 30 December 2026). jbc.org: the reader left the PDF unread, robots
  disallow. sciencedirect.com: HTTP 403, a refusal. Crossref record of the 1994 paper, saved
  /home/user/ph_own_rows_pages/crossref/03e248f91adf593a.txt: a version-of-record licence entry
  http://creativecommons.org/licenses/by/4.0/ starting 2020-10-24 (read on Fable in passing; the verification is an
  Opus step). Crossref record of the 1996 paper, saved .../crossref/99f523bc505b0e2b.txt: version-of-record entry
  http://onlinelibrary.wiley.com/termsAndConditions#vor, not an open licence, so the Consensus route is closed for
  it. Crossref for 10.1006/abbi.1993.1044: HTTP 429 twice, to be repeated. Next: the Opus licence check for the 1994
  paper, then its Consensus text if the licence holds.
- Step 15 (Opus licence check, 30 December 2026). An Opus pass read the saved Crossref record of
  10.1016/s0021-9258(19)51088-2 (SHA-256 03e248f91adf593a4860913fa45a39035a56efe511eea88bd9f545fabb8b1b68, fetched
  from https://api.crossref.org/works/10.1016/s0021-9258(19)51088-2 at 2026-12-30T12:35:22Z): three licence entries,
  two "tdm" and one "vor", http://creativecommons.org/licenses/by/4.0/, start 2020-10-24. The licence is verified
  by that entry. The Consensus full-text tool then answered twice for the DOI: "no matching passages: no text found
  for this query" and "no full text: open access, but Consensus holds no text for it". So the 1994 paper is open and
  still unread. Wiley's page of the 1996 paper (febs.onlinelibrary.wiley.com): HTTP 403, a refusal. Crossref for
  10.1006/abbi.1993.1044: HTTP 429 a third time.
- Step 16 (release v0.5, `data/releases/v0.5/graph_full/nodes.parquet`, 30 December 2026, run
  `run_zey3yepztx50xy0vx5bcqg6tj8`). MAR04764 "Bilirubin:NAD+ oxidoreductase" and MAR08634 "Bilirubin:NADP+
  oxidoreductase", both compartment c, both with the rule "ENSG00000090013 or ENSG00000106605" (BLVRB or BLVRA).
- Step 17 (the table and the constants as built, run `run_nm7zbea0teenmhz78we09z8v81`). BLVRB (P30043) carries a
  centre of 5.0, from one qualifying row: BRENDA "pH Optimum: 5 ... sharp optimum, in citrate buffer", PMID 10620517.
  BLVRA carries none. So both bilirubin reactions have one sourced catalyst and carry (3.86, 6.14), as does MAR06511
  "FADH2:NADP+ oxidoreductase" (BLVRB alone). Counts unchanged: 269 centres, 13 held back, 1,770 pairs.
- Step 18 (PubMed record of PMID 10620517, Cunningham, Gore and Mantle 2000, Biochem J 345:393-399, PMC1220769):
  "both the flavin reductase and biliverdin reductase activities of the enzyme exhibit a sharp optimum at pH 5 in
  citrate buffer" and "indicating that citrate may directly affect the enzyme's behaviour at pH 5". Yamaguchi 1994
  gives 8.2 with NADPH for the biliverdin-IX beta reductases (isozymes I and II), so BLVRB's 5.0 has a second human
  measurement against it that the table does not hold.
- Step 19 (run `run_j3zemxga6dr48scf1c298s8e2n`). Of 333 reactions that name one of the 13 held-back proteins, 6
  carry a pair from another catalyst: MAR04764 and MAR08634 (BLVRA held; BLVRB 5.0), MAR03920 (PON1 held; PON3 8.5),
  MAR08506 and MAR08778 (ALDH2 held; ALDH9A1 9.4), MAR20114 (ACOX1 held; DAO 9.75). Next: section 7 of the record.

## Dated addition, 30 December 2026 (afternoon): the three full texts, supplied by the owner

The owner attached the three papers at 10:19 (New York) with "here's all 3". Model checked before reading:
claude-fable-5-2. Saved out of git under `data/raw/owner_supplied/`:

- Step 20. `maines_trakshel_1993_abb_human_biliverdin_reductase.pdf` (the owner's file name
  1-s2.0-S0003986183710441-main.pdf), 676,230 bytes, SHA-256
  c313dd2447f0417003235f2190fc40701da9065a91166f5884f7651fe487b3df, 7 pages, a scan with no text layer.
  `yamaguchi_1994_jbc_biliverdin_ix_alpha_beta_reductases.pdf` (PIIS0021925819510882.pdf), 3,239,957 bytes, SHA-256
  f1084601424dce5473bfaef6b50199ec9b9a81e40ccd4212aeb8a708a40c8d83, 6 pages, with a text layer.
  `maines_1996_ejb_human_biliverdin_ix_alpha_reductase_zinc.pdf` (European Journal of Biochemistry - January 1996 -
  Maines - Human Biliverdin IX Reductase is a Zinc-Metalloprotein.pdf), 1,268,378 bytes, SHA-256
  265423854d86089609e93b5ec3655eb68e5ed6ea44d3c00204f6801cc5cd40c0, 10 pages, with a text layer. Next: read each
  paper's pH results.
- Step 21 (Yamaguchi 1994, the supplied PDF; text layer for the sentences, page 24347 rendered at 5x and Fig. 5
  cropped to /tmp/blvra_text/yamaguchi_fig5.png for the points). Text, Results, "Optimum pH": "The pH profile of the
  enzyme activity using an NADPH cofactor was studied using 0.1 M potassium phosphate and 0.1 M Tris/HCl buffers
  (Fig. 5). The maximum activity was at pH 8.2 for isozymes I and II and at pH 7.4 for isozymes III and IV in
  phosphate buffer." Legend of Fig. 5: 2 microM biliverdin (IX beta for I and II, IX alpha for III and IV), 0.1 mM
  NADPH, open circles phosphate, filled circles Tris/HCl. **The 7.4 is the phosphate-buffer maximum only.** Read off
  the figure by eye (activity in the figure's units, approximate): isozyme III, phosphate 2.0 at pH 6.6, 2.5 at 7.0,
  3.0 at 7.4, 2.4 at 7.8, 1.8 at 8.2, 0.8 at 8.6; Tris/HCl 3.5 at 7.4, 4.2 at 7.8, 4.8 at 8.2, 1.5 at 8.6, 0.5 at
  9.0, 0.1 at 9.4. Isozyme IV, phosphate 2.0 at 6.6, 2.3 at 7.0, 2.5 at 7.4, 2.3 at 7.8, 1.7 at 8.2, 1.1 at 8.6;
  Tris/HCl 4.2 at 7.4, 5.0 at 7.8, 4.1 at 8.2, 1.6 at 8.6, 0.3 at 9.0, 0.15 at 9.4. So in Tris/HCl the maximum is
  at about 8.2 (III) and 7.8 (IV), above the phosphate maximum in height at every shared pH, with a steep fall
  above 8.2. No NADH profile in the paper. Also, Results: "isozyme III (Fig. 3), which was identical to that
  reported for the human liver biliverdin reductase (30)" and "it is evident that isozyme III is a human counterpart
  of the rat biliverdin reductase", which settles that III is BLVRA. Discussion: isozymes I and II "were specific
  for biliverdin-IX beta and did not reduce biliverdin-IX alpha". Next: Maines and Trakshel 1993 (a scan, read as
  page images).
- Step 22 (Maines and Trakshel 1993, the supplied scan, all 7 pages read as page images; Fig. 5 cropped at 5x to
  /tmp/blvra_text/maines1993_fig5.png). Results, p. 323: "Human enzyme, as did the purified (9, 11) and expressed
  (10) rat enzyme, displayed pH-dependent activity with NADPH and NADH (Fig. 5). The pH optimum with NADH as the
  cofactor was 6.0-7.0, and that with NADPH was about 8.5-8.75. These values and pattern of pH dependence resemble
  those of both the cloned and the purified rat enzyme (9-11). NADPH was a more effective cofactor; the apparent Km
  at pH 8.7 for NADPH was 2.62 microM, while at pH 6.5 the Km for NADH was 465 microM." So the text does state
  optima, which the abstract did not. Legend of Fig. 5: "Enzyme activity with NADH was measured using phosphate
  buffer at the indicated pH range, whereas activity with NADPH was assayed using Tris-HCl buffer." Assay (p. 321):
  0.1 M buffer, "either potassium phosphate from pH 6.0 to 8.5 or Tris-HCl from pH 7.0 to 9.5", 10% glycerol,
  biliverdin IX alpha 5.0 microM, NADH 1.0 mM or NADPH 0.1 mM, 30 degrees C. Read off Fig. 5 by eye (nmol/mg/min,
  approximate): NADH 3,900 at pH 6.1, 3,700 at 7.0, 3,050 at 7.5, 2,300 at 8.0, 550 at 8.5; NADPH 930 at 7.0, 1,180
  at 7.5, 1,720 at 8.0, 1,900 at 8.5, 1,750 at 8.75, 1,130 at 9.0, 80 at 9.5. **The NADH curve has no acid limb:**
  its highest point is the lowest pH assayed, so "6.0-7.0" is a plateau that ends where the measurements end, and
  the optimum may lie at or below 6.0. Introduction, p. 320: the rat enzyme "was unique in having two distinct pH
  optima, 6.7-6.9 and 8.5" (reference 9, Kutty and Maines 1981), which is where numbers like BRENDA's 6.7 come
  from: the rat. Next: Maines et al. 1996.
- Step 23 (Maines et al. 1996, the supplied PDF; text layer for the sentences, Fig. 4 on its sixth page cropped at
  4x to /tmp/blvra_text/maines1996_fig4.png). The enzyme is the human cDNA expressed in E. coli as a lacZ fusion,
  assayed in cell extracts. Methods: "assays were performed using 1 mM NADH over the pH range 5.5-9 or with 100
  microM NADPH over pH 7-10"; legend of Fig. 4: NADH "in sodium phosphate", NADPH "using Tris/HCl". Results: "As
  shown in Fig. 4, with NADH as cofactor, there was a broad optimum between pH 6.0-7. When NADPH was used as the
  cofactor, a somewhat sharper peak was observed at pH 8.5". Read off Fig. 4 by eye (nmol/min/mg, approximate):
  NADH 56 at pH 5.5, 85 at 6.0, 80 at 6.5, 76 at 7.0, 65 at 7.5, 42 at 8.0, 8 at 8.5, 1 at 9.0; NADPH 3 at 7.0, 4
  at 7.5, 33.5 at 8.5, 20 at 9.0, 3 at 9.5, 0.5 at 10 (a point at 8.0 is hidden where the curves cross, near 21).
  **This profile has the acid limb the 1993 one lacks**: the NADH maximum is at 6.0 and 5.5 is at about two thirds
  of it. Also: the Km for NADH is 50 microM here, and "(We previously reported a value of 465 microM for this
  cofactor; the approximate tenfold difference in Km are due to reporting errors.)"; and "both NADH and NADPH could
  serve as cofactor at physiological levels", against Yamaguchi's "nearly 8 mM". Introduction: the enzyme "has two
  distinct ranges of pH optima, ~6.0-6.7 and 8.5-8.7". Next: BLVRB's identity with isozyme I (UniProt P30043), a
  check of the profiles against the two-ionisation form, then section 8 of the record.
- Step 24 (UniProt P30043 through the reader, saved /home/user/ph_own_rows_pages/21361f196fe3ddda.txt, SHA-256
  21361f196fe3ddda418f63ee58006480e5c20c048740f0a457c7464922c10ac6). The entry cites Yamaguchi 1994 for "PROTEIN
  SEQUENCE OF 2-21", so isozyme I is BLVRB by sequence (the entry's residues 2 to 21 are AVKKIAIFGATGQTGLTTLA).
  FUNCTION: "Does not reduce bilirubin IXalpha (PubMed:10858451, PubMed:18241201, PubMed:7929092)" and "catalyzing
  reduction of biliverdin IXbeta into bilirubin IXbeta". No pH line.
- Step 25 (run `run_f2nanp9a0tfvvv2n4typvrvtns`, 30 December 2026; the figure readings of steps 21 to 23 against
  the two-ionisation form with the separation of 2.28; release v0.5 for the metabolites). Observed activity
  relative to pH 7.2, by linear interpolation between the read points, at 6.9 and at 7.5: NADH, 1.08 and 0.89
  (1993), 1.07 and 0.91 (1996); NADPH in phosphate, 0.86 and 1.04 (isozyme III), 0.93 and 1.02 (IV); NADPH in Tris,
  no point below 7.0, and 1.15 (1993) and 1.18 (1996) at 7.5. The form gives, at 6.9 and 7.5: centre 5.0, 1.85 and
  0.52; 6.5, 1.14 and 0.80; 7.4, 0.93 and 1.01; 8.5, 0.63 and 1.41; 8.625, 0.60 and 1.49. Root-mean-square
  difference over each profile's whole range, each scaled to its top: the NADH profiles 0.12 and 0.08 with centre
  6.5; Maines's NADPH profiles 0.27 and 0.39 with 8.5 (0.35 and 0.54 with 7.4); Yamaguchi's four NADPH profiles
  0.16, 0.06, 0.19 and 0.15 with 7.4 (0.47, 0.46, 0.52 and 0.54 with 8.5). The graph's two reactions convert
  MAM01399c "biliverdin" and MAM01396c "bilirubin", with no isomer named.
- Step 26 (Crossref for 10.1006/abbi.1993.1044, fourth request, HTTP 200, saved
  /home/user/ph_own_rows_pages/crossref/5f494340bc992219.txt, SHA-256
  5f494340bc9922198fe1a934e27e269377d9dafad67044d11d4f18ee63d29120). Its licence entries are read in the line
  below this log's step by the session; the verification and the `docs/data_sources.md` cells are an Opus step.
  Next: section 8 of the record.
- Step 27 (Opus pass, `claude-opus-5-5`, 30 December 2026, on the saved Crossref records). 10.1006/abbi.1993.1044:
  two "tdm" entries and one "vor", http://creativecommons.org/licenses/by-nc-nd/4.0/, start 2003-05-25, so CC
  BY-NC-ND 4.0 is verified. 10.1111/j.1432-1033.1996.00372.x: one "vor" entry,
  http://onlinelibrary.wiley.com/termsAndConditions#vor, start 2004-08-31, so the licence is the publisher's terms
  at that address. The same pass wrote the three rows of `docs/data_sources.md`. The read ends here; the build
  waits for the owner's ruling on the NADPH reaction's value.

- Step 28 (30 December 2026, Fable). The owner chose "7.4, Yamaguchi in phosphate" for MAR08634. Built the
  per-reaction centres: the column `measured_on_reactions`, the route `primary_paper_full_text`, the verdict
  `set_aside_by_ruling`, three new rows for BLVRA and one for BLVRB, BLVRB's 5.0 tagged to MAR06511, BRENDA's 6.7 and
  8.7 for BLVRA marked `contradicted`. Release v0.5 re-measured in run `run_fv6a4smthfd87eqn9rst2qgt1y`: 268 general
  centres, 12 held back, 270 proteins with a centre, 1,637 + 133 = 1,770 pairs, 416 disagreeing, 1,030 weighed;
  MAR04764 (5.36, 7.64), MAR08634 (6.26, 8.54), MAR06511 (3.86, 6.14). Written up as section 9 of the record.
- Step 29 (30 December 2026, Fable). The owner chose "Rule the three enzymes first" for the held-back catalysts.
  Measured what a centre for ACOX1, PON1 or ALDH2 would do on release v0.5 (runs `run_g8mdt10yp39qyn8q64apvevdt6`,
  `run_9g7nmpe6dzqyfy39ndyv4f07n5`). Routes tried again, saved in `/home/user/ph_own_rows_pages/retry_2026-12-30/`:
  Crossref for 10.1016/j.pep.2016.11.003 answered 200 (`54c8ab877834a18b.txt`, tdm entry only); Europe PMC's search
  record for the four PMIDs (`c536b1baf156818a.txt`): three subscription only, PMID 17603022 in PMC as PMC2732019;
  its `fullTextXML` 500 three times; the PubMed connector sent no full text; europepmc.org's PDF address is
  disallowed by robots and was left unread. Written up as section 10. Next: ACOX1's card, and ask the owner for
  the four papers.
- Step 30 (30 December 2026, Fable). The coordinating session reported the ACOX1 paper's pH passage from a Consensus
  full text. Read Crossref's record for 10.1016/j.bbrc.2007.06.059 (`22aa1ec1127201d4.txt` in the same directory):
  one licence entry, "tdm". No open licence verified, so the Consensus route stays closed for it under CLAUDE.md;
  the report is described in section 10 and nothing rests on it. Next: commit, pages, full suite, push; then wait
  for the owner's answer on ACOX1's card and for the papers.
- Step 31 (30 December 2026, Fable). The owner chose "8.5, inside both isoforms' ranges" for ACOX1. Set its range
  row to `set_aside_by_ruling` in the curated table, measured release v0.5 (runs `run_ew4h0q00349qy8ntegxhezadk8`,
  `run_26ew7s06562q505sf8m9awkh40`): 269 general centres, 11 held back, 1,876 pairs, 417 disagreeing, 1,136
  weighed. Updated the counts in the module, the encoder's docstring, the test, item 22 and rows 9.135, 9.200 and
  9.205. Written up as section 11. Next: the study sheet's two places that state the counts, then commit and push.
- Step 32 (30 December 2026, Fable). ACOX1's build is on `main` (`fc15f8fe`, pages `2373bf88`; full suite 3,887
  passed, 58 skipped). Measured ARG1 for its card (run `run_ncj8p41kypn2d91r759sc7xcd2`, release v0.5): two BRENDA
  rows, "9 - 9.5" uncommented (PMID 21945700) and 9.5 with a commentary (PMID 18957279); one reaction, MAR03816,
  cytosolic, no other sourced catalyst; with a centre of 9.5 or 9.25 alike 1,877 pairs and 417 disagreeing; at the
  cytosol's rest of 7.2 the activity is 0.065 of maximum at 9.5 (weights 0.518 and 1.874 at rest -0.3 and +0.3)
  and 0.11 at 9.25 (0.53 and 1.799). Neither paper has been read. Not yet in the record; this step is uncommitted
  until the owner rules. Next: ARG1's card.
- Step 33 (2 January 2027, Fable). The owner chose "9.5, the value both rows hold" for ARG1. Set its range row to
  `set_aside_by_ruling`, measured release v0.5 (run `run_wgaj41fjby27gfc75bjcb8bmtn`): 270 general centres, 10
  held back, 1,877 pairs, 417 disagreeing, 1,137 weighed. Updated the counts in the module, the encoder's
  docstring, the test, item 22 and rows 9.135, 9.200 and 9.205. Written up as section 12. Next: the study sheet's
  two places that state the counts, commit and push, then the next held-back protein's card.
