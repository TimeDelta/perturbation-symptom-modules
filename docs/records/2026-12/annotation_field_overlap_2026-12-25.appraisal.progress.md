# Progress log: appraisal of the annotation-field records, 25 December 2026

Pass on Fable (claude-fable-5-2). Report: `annotation_field_overlap_2026-12-25.appraisal.md`, beside this log.

- Step 1. Read `annotation_field_overlap_2026-12-25.md` (the measurement record). It quotes the earliest five records
  for `GENE_PROTEIN:"MAX"` and `GENE_PROTEIN:"ANG"` and leaves the appraisal open. Next: read the structure of
  `annotation_field_overlap_2026-12-25/annotation_hits_2026-12-25.json` and the collecting script, then judge the
  symbols one by one.
- Step 2. Read `annotation_hits_2026-12-25.json` (64 symbols, 565 records) and `collect_annotation_hits.py`. The
  records are the ten with the earliest first publication date (`sort=FIRST_PDATE_D asc` in the pinned fetcher), so
  each symbol's sample is its oldest annotated records, not a random draw. The query is
  `GENE_PROTEIN:"<symbol>"` with the registered source, type and date filters. Read all 565 titles once. First
  impressions, not yet the per-symbol judgement: (a) many held-back symbols return records with no visible relation to
  the gene (ANG, ASL, ATM, NDP, MAG, OTC, SET, WAS); (b) several return records whose titles do not contain the symbol
  string at all but a fragment of a synonym or of the approved name (APP: "beta-hexosaminidase", "beta-lactoglobulin";
  MUSK: "skeletal muscle protein kinase"; ESPN: "integration protein"; controls CSRP3: "atrial receptors", ETS1:
  "C-SRC", "c-erb-A", IL6: "beta-naphthoflavone"), so the field may not be a literal match on the symbol alone;
  (c) WAS has an annotation-only count of 38,466,854, which is the size of the whole filtered corpus, and a committed
  union of 2. Next: get direct evidence of what string is annotated in a sample of these records, from Europe PMC's
  own text-mined-terms service for the record, before classifying.
- Step 3. The record-level service `…/webservices/rest/MED/<id>/textMinedTerms` answered 404 (retired). Read Europe
  PMC's Annotations API instead, with `experiments/read_public_page.py` (robots file read first, pages read):
  `https://www.ebi.ac.uk/europepmc/annotations_api/annotationsByArticleIds?articleIds=MED:<id>,…&type=Gene_Proteins&format=JSON`,
  first for MED:10197548 (the Wedding Banquet paper), then eight batches of eight records, one per symbol and a few
  extra, 04:15 to 04:17 UTC. Saved copies in `data/raw/public_pages/` (first one in the session scratchpad), names and
  SHA-256 in the report's section 2. MED:10197548 shows one annotation: exact string "Ang" in "central character,
  Ang Lee's The Wedding B…", tag name "Ang", URI `http://purl.uniprot.org/uniprot/P21570`. So the string annotated is
  the director's given name and it is filed under a UniProt accession. Next: tabulate, for each sampled record, the
  annotation whose string equals the symbol or, failing that, all its annotations.
- Step 4. Tabulated the 64 sampled records' annotations. What they show (details go in report section 2):
  two kinds of annotation exist. (i) URI `http://purl.uniprot.org/uniprot/<accession>`, where the tag name is the
  literal string found in the text: "ASL" in "regular ASL signs" (P33110), "ATM" in "the ATM mission" (Q9M3G7),
  "OTC" in "OTC drugs in pregnancy" (O50039), "NDP" in "The NDP does an abrupt about-face" (Q2KI78), "por" in Spanish
  prose (P31810), "Gan" in "Ramat Gan, Israel" (Q8CA72), "Hells" in "Hells Canyon Wilderness" (Q60848), "mag" in
  "QSOs of mag 17" (Q8NU33), "SMS" in "SMS text messages" (Q3SZA5). (ii) URI
  `https://www.uniprot.org/uniprotkb/<accession>/entry`, where the tag name is a label assigned to a different text
  span: "phosphofrunctokinase" -> "Musk" (MED:4321856, its only annotation), "cardiac" -> "Csrp3" (MED:4144332),
  "ovomucoid third domain proteins" -> "Trio", "acute reactive proteins" -> "star", "Thy 1-2" -> "ApC",
  "intestinal epithelial growth hormone" -> "SI", "microtubule initiating proteins" -> "Espn",
  "4-hydroxybiphenyl UDP-glucuronosyl transferase" -> "Gale", "X-RAYS" -> "Ves-CP-X" (MED:13022931, its only
  annotation), "beta-NF" -> "NF-IL6-beta" (MED:205535), "beta-hexosaminidase A" -> "APP-beta", "WNT" -> "X-SHH",
  "C-SRC-" -> "ets1-a", "IgG-L" -> "AGA.3". Records whose only annotation has a tag name that contains the symbol as
  one token among others (CBS-1, set 4, pole 2, AR-1, Ves-CP-X) are returned by `GENE_PROTEIN:"<symbol>"`, so the
  field matches tokens of the tag name, not an accession and not the whole name. MED:33943699 (a WAS record) came
  back with no annotation entry at all. Next: fetch the annotations of all 565 records the same way (71 requests of
  eight records, through `experiments/read_public_page.py`), so each record can be classified by the span that was
  tagged and its context, not by title alone. Output index: scratchpad `fetchlog_all.jsonl`, pages in
  `data/raw/public_pages/`.
- Step 5. Wrote report sections 1 (material and method) and 2 (what an annotation holds, with the two tables and the
  three statements about the search field). The fetch of all 565 records' annotations is running in the background.
  Next: when it finishes, build per-record tables (matched span, context, tag name) and classify symbol by symbol.
- Step 6. Annotation fetch for all 565 records in progress (slow for records with full-text annotations, about 20 s
  to 5 min a request). Analysis script: scratchpad `analyze.py` (matches a record's annotations whose tag name or
  span holds the symbol as a token). Judged from the annotation context, counts are gene / not gene / undetermined of
  the ten sampled:
  - AGA 0/10/0: IgG-L and IgA-L (immunoglobulin light-chain notation) labelled "AGA.3" (3); spider omega-agatoxins
    "Aga" (5); a cell line "SV3T3-Aga" (1); wheat cDNA clones "AGA.3", "AGA.7" (1).
  - ANG 0/6/4: Ang Lee; Chung-Ang University; Wang Ang; an author "Riene Ang"; "Louise-Angélique"; a cited author
    "Ang RP". Four records carry the tag with no context (no section, no surrounding words): undetermined.
  - APC 0/10/0: the dinucleoside ApC (7); "Thy 1-2" labelled ApC (1); "phsopholipase-C" labelled ApC (1); "Apc" as
    ampicillin resistance (1).
  - APP 0/10/0: every one is "beta-<enzyme> A" (hexosaminidase A, galactosidase A, lactoglobulin A, lactamase A)
    labelled "APP-beta".
  - AR 0/10/0: adrenergic receptors (3), aldehyde reductases AR 1 to 3 (1), the AR-3 EEG analyser (1), AR-1
    autoregressive errors (1), Aspergillus "tam-Ar" (1), "Ara-AR" resistant virus (1), "alpha-Ar" amanitin-resistant
    (1), bacterial isolates "Ar-Sa" (1). No androgen receptor.
  - ASL 0/10/0: American Sign Language (9); an author's initials in a contributions list (1).
  Next: ATM onwards as their annotations arrive.
  - ATM 0/10/0: the pressure unit "atm" (5); Apollo Telescope Mount (5).
  - BLM 2/4/4 (22 annotation records in all): bleomycin (3; in one the tagger labels bleomycin "RECQ2"); a kit
    catalogue number "AAR-BLM-1" (1); gene in a Fanconi anaemia review and in a list of gene symbols (2); four tags
    with no context (titles "BioDiversifying the Curriculum", "G4 DNA: at risk in the genome", "Telomeres at a
    glance", "Editorial") left undetermined.
  - CAT 1/9/0: E. coli and B. subtilis catabolite-repression locus "cat" (3); chloramphenicol acetyltransferase "cat"
    (2); "Cat" as total serum calcium (1); "AT 3" (an angiotensin fragment) labelled "CAT-III" (1); aminoglycoside
    3'-phosphotransferase II labelled "cat-IIH" (1); the "Cat-A-Kit" catecholamine assay (1); Drosophila catalase
    locus Cat+ (1, the gene's orthologue).
  - CBS 0/2/0 (2 annotation records in all): complete basis set, "CBS-1", "CBS 1".
  - COMP 0/10/0: the COMP chemotherapy protocol (7); "MAO and COMP" in monoamine metabolism (1); a flow-cytometry
    measure "COMP alpha t" (1); crystalline outer membrane protein (1).
  - CP 0/10/0: lipoprotein LP-X labelled "Ves-CP-X" (3); "X-RAYS" labelled "Ves-CP-X" (1); EF-T labelled "Ves-CP-T"
    (2); chromosome-arm notation "Cp-" (2); 3-alpha-hydroxysteroid dehydrogenase labelled "CP 24" (1);
    "Fibrinopeptide" labelled "I-CP" (1). No ceruloplasmin.
  - DES 0/9/1: spans "can-la", "Shige-la", "la-like" (3 records), "ure-la" and "des-asp1" labelled "des-Ser1CER" (7);
    "[Des-asp1]" angiotensin, the peptide prefix "des" (1); "OLI-R" labelled "[Des-Gly1]-contryphan-R" (1); one
    record titled "[Not Available]" with the tag "des 2" and no context (undetermined). No desmin.
  - ESPN 0/10/0: every one is a phrase ending in "protein(s)" labelled "Espn": "integration protein" of lambda and of
    retroviruses (6), "microtubule initiating proteins", "vacuolar protein targeting", "recognition protein",
    "nucleolar organizer associating proteins".
  - FAS 0/10/0: "Fatty acid synthetase" labelled "Type I FAS" (9), which is another gene's product (fatty acid
    synthase); "gebberellin-II" labelled "FAS-II" (1). No Fas receptor.
  - FH 0/9/1: "Fh" as a prefix for Fasciola hepatica proteins (5); the Fh fragment of the IgG3 hinge (1); "Fh-pyruvate"
    (reduced flavin) (1); formin homology (FH) proteins (1); the Flathead rat mutant (1); a rat linkage study with a
    locus "Fh" that may be fumarate hydratase (undetermined).
  - GALE 7/3/0: UDP-galactose 4-epimerase (7); "4-hydroxybiphenyl UDP-glucuronosyltransferase" labelled "Gale" (3).
  - GAN 4/5/1: gigaxonin (4, three of them tagged on the word "gigaxonin" and labelled "Gan"); Ramat Gan; the
    Japanese era name "Gan-nen"; an author Gan (2); "Gan r" in a mouse stem-cell paper, read as a selection marker
    (1); the same group's second paper, tag without context (undetermined).
  - GK 0/10/0: potassium conductance "gK" (7); glucokinase, gene symbol Gk, another gene (1); "Gk" for glucose in a
    German abstract (1); IgG kappa "2 Gk" (1). No glycerol kinase.
  - HELLS 1/1/1 (3 annotation records in all): the gene; Hells Canyon; a meeting abstract book, no context.
  - IDS 0/10/0: idiotypes, "anti-Ids" (9); "Ids" for a form of DNA (1).
  - INS 10/0/0: all are the word "Insulin" in a title of 1946 to 1949, labelled "ins". The hormone as a treatment;
    counted as the gene's product.
  - KIT 2/8/0: assay kits, "RIA-KIT", "DAKO PAP KIT" (5); a compound code "KIT-302" (1); the kidney invasion test
    (1); "PBT" labelled v-kit (1); v-kit 1986 and c-kit 1987 (2, the gene).
  - KL 0/10/0: bacterial K1 antigen written "Kl" (3, one of them "Kl-like antigens" in a Kell paper); potassium
    iodide (1); alpha-ketoisocaproate "KL" (1); kallikrein-system assays "Kl's" (1); the yeast killer toxin "Kl" (1);
    "anti-KL" in McLeod syndrome (1); "transhydrogenase Kl" (1); the "KL/KH ratio" of receptor affinities (1). No
    klotho; the gene was named after all ten were published.
  - LYN 9/1/0: the kinase and its mouse locus (9); "Lyn" as lymphocyte count in a Japanese abstract (1).
  - MAG 0/10/0: journal abbreviations "Mag." (Phil Mag, Mag Reson Med, LC.GC Mag.) (5); stellar magnitude (1);
    "Magíster" (1); the Medical Association of Georgia (1); the tracer MAG-3 (1); the Dutch verb "mag" (1).
  - MAX 8/1/1: the Myc partner (8); the "MAX series" of macrophage antibodies (1); a tag without context under a
    title on USF helix-loop-helix proteins (undetermined, probably the gene).
  - MET 0/10/0: the word "enkephalin" labelled "Met-enkephalin-Ser" (8); "RNA VIRUS INDUCTION" and "RNA core
    polymerase" labelled "MET/PRO" (2).
- Step 7. Wrote report section 3a rows AGA to MET from the judgements above. Fetch is at batch 35 of 71 (a slow
  batch). Next: MUSK onwards.
- Step 8. WAS checked with three count requests to Europe PMC's search service through
  `experiments/read_public_page.py`, 04:37 to 04:38 UTC, registered filters and ceiling 2026-12-24:
  filters alone -> hitCount 38,466,854 (`data/raw/public_pages/25d91da799959fc9.txt`, sha256 25d91da7…17da6c0);
  `(GENE_PROTEIN:"WAS") AND` filters -> 38,466,854 (`d1ac5620eca01026.txt`, sha256 d1ac5620…c662ae);
  `(TITLE_ABS:"WASP actin nucleation promoting factor" OR GENE_PROTEIN:"WAS") AND` filters -> 2
  (`ed5483d718197f87.txt`, sha256 ed5483d7…5cbcf6). So the clause `GENE_PROTEIN:"WAS"` selects nothing: alone it
  leaves the whole filtered corpus, inside the OR it adds no record. The service discards the term, as a text
  analyser discards a stop word. The ten "WAS" records in the collected file are therefore the corpus's ten earliest
  records, not annotation records. Next: remaining symbols as the fetch proceeds (35 of 71 batches done at 04:37).
- Step 9. Batch 36 (MED:20000552, 24358844, 23761712, 26285220, 26452528, 12230804, 12419900, 14564667) gave no answer
  in 300 s, a timeout, which is transient and not a refusal. Stopped my own fetch job and restarted it from batch 36
  (scratchpad `fetch_rest.sh`): a batch that times out at 150 s is asked again record by record at 200 s each, and a
  record that still times out is logged in scratchpad `fetch_fail.log` and judged from its title. The likely cause is
  a record with a very large full-text annotation set (a meeting abstract book).
  - MUSK 0/10/0: every one is a kinase phrase labelled "Musk": "cAMP dependent protein kinase" (5), "breast muscle
    protein kinase", "cardiac muscle protein kinase", "skeletal-muscle kinase", "brain protein kinase",
    "phosphofrunctokinase".
  - NDP 0/7/3 (18 annotation records in all): Canada's New Democratic Party (2); negative difference potential (1);
    nucleoside diphosphate (1); an author's initials (1); a national programme "the NDP" (1); neurodynamic programming
    (1); two tags without context under chemistry titles; MED:26452528 (a meeting abstract book) timed out twice and
    its annotations were not read (undetermined).
  - NHS 6/4/0: the Nance-Horan gene (6); a Na+/HCO3- symporter abbreviated "NHS" (2); "cleft lip and palate
    associated transmembrane protein" and "dental sialoprotein" labelled "NHS" (2).
  - NSF 6/4/0: the N-ethylmaleimide-sensitive factor from 1987 (6); non-specific factor (2); neutrophil stimulating
    factor (1); "NSF" beside neuron-specific enolase (1).
  - OTC 2/8/0: over-the-counter medicines (8); the mouse locus Otc (2).
  - PC 4/6/0: pyruvate carboxylase "(PC)" (4); phosphorylcholine (2); Pacinian-corpuscle "PC receptors" (1); the
    Drosophila locus Pc (1); penicillinase "Pc-ase" (1); propionyl CoA carboxylase "(PC)", another gene (1).
  - POLE 0/1/1 (2 annotation records in all): a "nine-pole 2.0 T" magnet tagged "pole 2"; a second "pole 2" tag
    without context under a title on methanobactins.
  - POR 0/10/0: "nitrate reductase A" labelled "POR A" (8); the Spanish preposition (1); "por" in a pulmonary
    physiology abstract, not a gene (1).
  - PTS 0/10/0: the bacterial phosphotransferase system and its pts locus (10), two of them through spans of other
    enzymes labelled "pts".
  - REL 0/10/0: the bacterial relaxed-control locus rel, Rel+ and Rel- strains (7), most labelled "Proto-oncogene
    c-Rel"; a protein "p68" labelled "REL" (3).
  - RET 1/9/0: the radiotherapy unit ret (3); "Mean RET" in a pulmonary paper (1); retinal and Ret- strains of
    Halobacterium (2); retinyl phosphate "Ret-P" (2); "Ret, reticular cell" (1); the proto-oncogene product, 1990 (1).
  - SET 0/10/0: "set 1", "set 2", "data set 3", "passband set 4" (7); bacterial toxins abbreviated SET (2); "SET
    proteins" in a spirochaete paper of 1991 (1).
  - SHH 6/4/0: sonic hedgehog in papers of 1993 to 1995 (6); "WNT" (a cell line), "EGF-X" and "Hh receptor" labelled
    "X-SHH" (3); "SUB-SHH" in a mouse glucuronosyltransferase paper (1).
  - SI 4/5/1: intestinal sucrase (4, tagged on the word "sucrase"); yeast invertase and a plant nectary enzyme tagged
    on "sucrase" (2); "intestinal epithelial growth hormone", "intestinal phosphatase", "intestinal mucins" labelled
    "SI" (3); "sucrase preparations" of 1954, source not stated in the context (undetermined).
  - SKI 0/10/0: yeast superkiller (ski) mutations (8), most labelled "Proto-oncogene c-Ski"; ski bindings (1); "ski
    grafts" for skin grafts (1).
  - SMS 4/6/0: spermine synthase (4, tagged on the name); somatomedins "Sms" (4); SMS text messages (1); the
    satellite SMS-1 (1).
  - SON 0/1/0 (1 annotation record in all): the tag is "son of sevenless homolog 1", which is another gene (SOS1).
  - STAR 0/10/0: "acute reactive proteins", "acute inflammatory proteins", "acute defense protein", "acute response
    proteins", "leukocytic endogenous" labelled "star" (5); the fox coat locus star (1); sea star factor (1);
    "NF-Y(star)" (1); the Drosophila gene Star (1); "STAR" for staurosporine (1).
  - STS 0/7/3: "lecithinase C" labelled "Sts" (3); "protein ASC" labelled "Sts" (3); "Dextran-Levan Synthetase
    Enzymes" labelled "Sts" (1); three papers of 1955 and 1956 with a tag "Sts" and no context.
  - TAT 1/8/1: the HIV, visna and bovine leukaemia virus transactivator Tat (5); trypanosome antigen types "ILTat",
    "BoTat" (2); Tit-for-Tat (1); mouse tyrosine aminotransferase locus Tat (1); "responses of Tat" in a rat feeding
    study (undetermined).
  - TG 10/0/0: all tagged on the word "Thyroglobulin" (1961 to 1974), labelled "Tg".
  - TH 1/9/0: Tamm-Horsfall glycoprotein (1); "eEF-TH" (1); thrombin "(Th)" (1); thymocytes, Th polyagglutination, T
    helper "Th" (3); "Th enzyme" in papers on pyruvate decarboxylase, chylomicron remnants and a liver fluke (3);
    tyrosine hydroxylase (1).
  - TRIO 3/7/0: "ovomucoid third domain proteins", "homeo domain protein rough", "paired domain protein", "SH2
    domain containing PTPase", "Kunitz domain containing protein" labelled "Trio" (5); TRIO as a ventilation mode
    (2); the gene, 1996 to 1998 (3).
  - WAS: none of the ten records has any gene annotation (step 8 explains why they were returned). Not classifiable;
    the field returns no annotation record for WAS.
  - XK 0/10/0 (51 annotation records in all): every one is the nuclease motif "PD-(D/E)XK", the span "XK nucleases"
    labelled "Plasma protein XK". No Kx antigen.
- Step 10. Report section 3a now holds all 54 held-back symbols except XK (to add). Next: the ten controls, then
  the counts and sections 4 to 6.
- Step 11. Tally of the held-back sample so far (gene / not / undetermined per symbol as logged above): 8 symbols
  with six or more of ten gene (INS, TG, LYN, MAX, GALE, NHS, NSF, SHH); 13 with one to four gene (SI, SMS, PC, GAN,
  TRIO, BLM, KIT, OTC, CAT, RET, TAT, TH, HELLS); 31 with none gene (AGA, ANG, APC, APP, AR, ASL, ATM, CBS, COMP, CP,
  DES, ESPN, FAS, FH, GK, IDS, KL, MAG, MET, MUSK, NDP, POLE, POR, PTS, REL, SET, SKI, SON, STAR, STS, XK); 2 with no
  annotation record (HAL, WAS).
  Concern: the sample is each symbol's EARLIEST ten records, and many of these genes were named after their sample's
  years (KL 1997, STAR 1994, ATM 1995), so "none gene" in the sample cannot by itself say the field fails for the
  symbol's later literature. To separate the two, started a supplementary collection: for the 44 symbols with fewer
  than six gene records, the five LATEST records of `GENE_PROTEIN:"<symbol>"` (same filters and ceiling,
  `sort=FIRST_PDATE_D desc`, `resultType=core` so the abstract comes with the record), through
  `experiments/read_public_page.py`; index in scratchpad `latest_log.tsv`, pages in `data/raw/public_pages/`.
  Next: judge the controls when their annotations arrive, then the latest-five supplement.
- Step 12. Latest-five supplement, first 13 symbols read (title, abstract, and whether the symbol or approved name is
  in either). Most of the latest records are from 2026, hold full text, and do not have the symbol in the title or
  abstract, so the tag is in the body and cannot be judged from what was read: these stay undetermined. What can be
  said, of five each: AGA 0 gene, 1 not (agarose grades "Aga-U … Aga-L"), 4 undetermined; ANG 0 gene, 1 not (Air
  National Guard), 4 undetermined; APC 1 gene (medaka apc), 4 undetermined, two of them on colorectal and intestinal
  tumours; AR 0 gene, 2 not (beta3-adrenergic receptor "β3-AR"), 3 undetermined; ASL 0/0/5; ATM 3 gene (Atm deletion
  models, "ATM safeguards liver homeostasis", a candidate-gene list), 2 undetermined; CBS 0 gene, 2 not (its only two
  records); COMP 0/0/5; CP 0/0/5; DES 1 gene (a desminopathy rat model), 4 undetermined; ESPN 1 gene (a presbycusis
  candidate-gene list), 4 undetermined. So for ATM at least the earliest-ten sample understates the field: its later
  records include the gene. Next: the rest of the supplement in compact form, and the controls.
- Step 13. My annotation fetch job was stopped by the harness at its background time limit with 40 records unread
  (controls KCNE2 9, ETS1 9, CSRP3 9, IL6 9, ABCB4 3, and NDP's MED:26452528). Restarted for the 38 that are not
  meeting abstract books; MED:26452528 and MED:33236167 (both abstract books, each timed out) are left unread and
  judged undetermined.
- Step 14. Controls judged from annotation context (gene / not / undetermined):
  - HYCC1 and STX4: no annotation record.
  - IL12RB1 1/0/0 (its one record, a body mention in a full-text paper).
  - ZFYVE26 10/0/0. - KCNE2 9/0/1 (one tag without context under a title on delta-sarcoglycan).
  - TINF2 3/0/3 (6 records in all: a telomere review, a correction and an erratum on telomere testing; a commentary,
    a meeting abstract book and an editorial with a tag and no context).
  - ABCB4 5/1/4: the gene or its fish orthologues (5); Arabidopsis ABCB4, a plant gene with the same symbol (1); one
    tag without context; three not classified (one abstract book unread by timeout, two read late and not judged).
  - ETS1 1/9/0: "C-SRC" (4), "c-erb-A", "c-erb-B oncogenes", "C-CAM1" (2), "LICAM-C" labelled "ets1-a" or "ets1-b";
    one record on the C-ets-1 oncogene.
  - CSRP3 0/10/0: the words "cardiac", "atrial", "myocardial" labelled "Csrp3".
  - IL6 0/10/0: "beta-NF" (beta-naphthoflavone) labelled "NF-IL6-beta".
- Step 15. Mechanism tally over every record read (scratchpad `mech.py`), WAS left out. Held-back: 487 records read
  of 488 (1 unread); in 339 the symbol is a token of both a tag name and its span; in 147 it is a token of a tag name
  whose span does not contain it; in 1 (FH, MED:11154270) it is in a span ("FH") whose tag names do not contain it.
  Form A 100 records, form B 387. Whole tag name equal to the symbol in 363; symbol only one token of a longer name
  in 123. The matching tag is in the title or abstract in 445 and only in the body or without section in 42.
  Controls: 65 read of 67; name and span 30, name only 33, span only 2 (ZFYVE26, span "ZFYVE26" under the tag name
  "KIAA0321"); tag in title or abstract 45, body only 20. So the field matches tokens of the tag name, and the three
  span-only records suggest it matches the span as well.
- Step 16. Wrote report sections 3b (controls) and 3c (tallies). Sums checked by script against the record counts in
  the collected file: held-back 52 symbols, 488 records, 92 gene / 374 not gene / 22 undetermined; controls 8
  symbols, 67 records, 29 / 30 / 8. Next: finish the latest-five supplement (34 of 44 symbols fetched), then sections
  4 to 6 and the appendix of saved pages.
- Step 17. Latest-five supplement, further symbols (gene / not / undetermined of five, judged from title and abstract
  only): FAS 0/1/4 (a fatty acid synthase review); FH 0/4/1 (ferrihydrite "Fh" 3, fasciolosis 1); GK 1/0/4; IDS
  0/0/5; KL 2/0/3 (Klotho polymorphisms, hyperphosphataemia); MAG 0/3/2 (magnocellular, "Jc,mag", MAG-3); MET 0/0/5;
  MUSK 2/0/3 (MuSK myasthenia; the three others are myasthenia titles); NDP 0/1/4 (NDP-sugars); POLE as before (its
  only 2 records); POR 0/0/5; PTS 1/1/3 (a pigmentation gene pts; the bacterial phosphotransferase system); REL
  1/0/4; SET 0/2/3 (SET domain); SKI 0/2/3 (skiing; the Ca Ski cell line); SON as before; STAR 4/0/1; STS 0/0/5; XK
  0/1/4 (PD-(D/E)XK); SI 1/0/4; SMS 3/0/2; PC 1/1/3 (an oat locus Pc94).
- Step 18. Wrote report section 4 (HAL and WAS) and the head of section 5 (the supplement). Supplement fetch at 35
  of 44 symbols, slow; it will be reported for the symbols it reached.
- Step 19. Supplement complete for all 44 symbols (APP 1/0/4, CAT 0/0/5, RET 2/0/3, TAT 0/2/3, TH 1/1/3, GAN 1/0/4,
  TRIO 0/0/5, BLM 0/4/1, KIT 3/0/2, OTC 0/0/5; HELLS, CBS, POLE, SON repeat section 3). Totals over 40 symbols and 200
  records: 30 gene, 27 not, 143 undetermined. Of the 31 symbols with no gene record in the earliest ten: 11 show the
  gene in the latest five (APC, APP, ATM, DES, ESPN, GK, KL, MUSK, PTS, REL, STAR), 13 show only other senses in
  everything read (AGA, ANG, AR, FAS, FH, MAG, NDP, SET, SKI, XK, CBS, POLE, SON), 7 undetermined (ASL, COMP, CP, IDS,
  MET, POR, STS). ABCB4 record MED:33898678 read late: a quiz answer option "ABCB4 - Incorrect", counted gene; ABCB4
  is 6/1/3 and the controls 30/30/7. Section 5 written. Label-on-span-without-symbol occurs for 25 held-back symbols
  and 5 controls (script). Next: sections 6 (answers), 7 (questions), 8 (limits) and the appendix of saved pages.
- Step 20. Wrote report sections 6 (the five points), 7 (questions Q1, Q1a, Q2 to Q6) and 8 (limits). Count used in
  point 2: 41 of 54 held-back symbols have at least one sampled record tagged on the symbol's own string in another
  sense (11 as a word or proper name of ordinary language, 30 as an abbreviation or symbol of another entity); the
  other 13 are HAL, WAS, INS, TG and nine whose faults are labels on other spans (APP, ESPN, FAS, GALE, MET, MUSK, SI,
  SON, STS). Next: the appendix listing every saved page with its SHA-256, then a read-through.
- Step 21. Appendix written (annotation pages and the 44 latest-five pages, each with its SHA-256; all files present
  in `data/raw/public_pages/`). Read-through corrections made. The report is complete. Not done, for the session:
  the report and this log are not registered in `configs/documentation_registry.json` (CLAUDE.md asks for that before
  a commit; this pass was told to change no other file), the measurement record's sentence that names this report is
  not written, and nothing is committed. Not finished: MED:26452528, MED:33236167 and MED:35527321 unread (timeouts);
  no Europe PMC documentation of the field read; accessions not resolved to species.
