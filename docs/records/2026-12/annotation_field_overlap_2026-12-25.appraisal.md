# Appraisal: are the records `GENE_PROTEIN:"<symbol>"` returns about the gene? 25 December 2026

A research pass on Fable (claude-fable-5-2), 25 December 2026, on the material of
`annotation_field_overlap_2026-12-25.md`. It appraises; it settles nothing, rules on nothing and changes no
registered text. Its progress log is `annotation_field_overlap_2026-12-25.appraisal.progress.md`.

Everything here is about Europe PMC as it answered on 25 December 2026 at the ceiling 2026-12-24. No graph enters:
the counts are of the literature, not of any release of the project's graph.

## 1. Material and method

**The material.** `annotation_field_overlap_2026-12-25/annotation_hits_2026-12-25.json`: 64 gene symbols, 54 that
`[P 21]` of item 38(g) searches by approved name alone and ten controls whose symbol the search uses; per symbol the
count of the name search, the count of `GENE_PROTEIN:"<symbol>"` alone, the committed union count of 24 December, and
up to ten annotation records. 565 records in all.

**What the ten records are.** They are the ten with the earliest first publication date (the pinned fetcher sorts by
`FIRST_PDATE_D asc`), not a random draw. A symbol with thousands of annotation records is therefore judged on its
oldest ones, mostly from 1946 to 1990. That biases the sample towards records published before the gene was named,
where a match cannot be the gene, and for a gene named late it understates how well the field serves the later
literature. Each per-symbol judgement below is a judgement of that sample; where the count gives independent evidence
(an annotation count far above any plausible literature on the gene, or equal to the whole corpus) it is said.

**How a record was classified.** By the title first. Then, because a title rarely shows why a record matched, by the
annotation itself: for every record, Europe PMC's Annotations API was asked for the record's gene and protein
annotations (section 2), which give the text span that was tagged, the words before and after it, the tag's name and
the UniProt address it is filed under. A record is

- **gene**: the tagged span, in its context, refers to the gene or its product (in any species; a paper on mouse or
  viral homologues is noted where it matters);
- **not gene**: the tagged span refers to something else, and the kind is given: a personal or place name, an
  abbreviation of another entity, a word of ordinary language (English or another), another gene or protein or a
  span that does not contain the symbol at all and was given the symbol as a label by the tagger;
- **undetermined**: neither the title nor the annotation's context settles it.

For sections 3 and 4 no abstract was read beyond the context the annotation carries; section 5 reads titles and
abstracts as the search service returns them. No PubMed record was read.

## 2. What the annotation of a record holds (the evidence for point 4)

**Source.** Europe PMC's Annotations API,
`https://www.ebi.ac.uk/europepmc/annotations_api/annotationsByArticleIds?articleIds=<SRC>:<id>,…&type=Gene_Proteins&format=JSON`,
read with `experiments/read_public_page.py` (the host's robots file read first; every request answered 200). The
older record-level service `…/webservices/rest/MED/<id>/textMinedTerms` answered 404 and was not used. A first
sample of 65 records, one or two per symbol, was read at 04:15 to 04:17 UTC in nine requests; the saved copies are
in `data/raw/public_pages/` (outside git, as every third-party page is):

| saved copy | SHA-256 | records |
|---|---|---|
| `ca631cbcffdcdd63.txt` | `ca631cbcffdcdd63f86365f5711db1896a6581e936022bc7f5fbd71eec91c458` | MED:10197548 |
| `332580d0d55ebdbd.txt` | `332580d0d55ebdbd840e999d9e858ff59546008f4738ae02aaf3e1385cbaf539` | MED:4269276, 293678, 4321856, 2546031, 2853294, 4144332, 205535, 2903027 |
| `bdfa02042aef4e50.txt` | `bdfa02042aef4e504ea36d2b6e760317d5ae0760dec695e9e00fcee82854b744` | MED:1070935, 16555871, 20168601, 25799, 780105, 20168547, 13252091, 3179264 |
| `3d88e62c01ed2731.txt` | `3d88e62c01ed27312eefdea2fcb8b5666782402472c20dff634facc658f2adfa` | MED:7354135, 1105154, 4901362, 1248573, 13022931, 127787, 804697, 184752 |
| `ada6c3af5c3e978a.txt` | `ada6c3af5c3e978a47a1ed0e3e44f3d5f6e176adaeb9fad94ee7718971550297` | MED:6190915, 778369, 6964044, 16068158, 8339179, 12230804, 1092612, 20469353 |
| `c7424e60a1bd3da2.txt` | `c7424e60a1bd3da28898dcd48b261a2a1a606cf7f5aa9bb67dcc73b2ae527b23` | MED:5767892, 15263557, 21279762, 4298731, 1107305, 807315, 14086756, 29278035 |
| `5c1bc7b42016291d.txt` | `5c1bc7b42016291d9292ce5c17632fa2bdf7ea340533c773dbc7bc21882091d0` | MED:362568, 27122901, 6977448, 6693173, 13892141, 844251, 15684412, 31531974 |
| `be55faf3747fc1f9.txt` | `be55faf3747fc1f9a6986ed7647788bf70cd6b71b442747f2fcba71bd8e22860` | MED:87213, 6025308, 24264102, 17247274, 3044599, 21691751, 31342511, 27241489 |
| `6f75f91ddd52b767.txt` | `6f75f91ddd52b767ef94a927a23e6735511a22e1bed03c27904de2aed701b70e` | MED:10974018, 27401342, 33943699, 12824462, 17131177, 26615423, 300749, 3353614 |

The annotations of all 565 records were then read the same way (section 3 names those copies).

**An annotation has four parts that matter here**: the text span tagged (`exact`), the words before and after it,
the tag's `name` and the tag's `uri`, a UniProt address. Two forms occur.

**Form A: the tag name is the string in the text.** The address is `http://purl.uniprot.org/uniprot/<accession>`.
What was tagged is whatever in the text is spelled like a name in the dictionary:

| record | span in its context | tag name | accession |
|---|---|---|---|
| MED:10197548 | "central character, **Ang** Lee's The Wedding B…" | Ang | P21570 |
| MED:12824462 | "(1836) Riene **Ang**." | Ang | P21570 |
| MED:17131177 | "…ss Inventory [AESI; **Ang** RP, Huan VS (2006)" | Ang | P21570 |
| MED:1070935 | "…ame mode as regular **ASL** signs in deaf disco…" | ASL | P33110 |
| MED:20168601 | "…he method of operation of the **ATM** mission." | ATM | Q9M3G7 |
| MED:20469353 | "**OTC** drugs in pregnancy" (title) | OTC | O50039 |
| MED:8339179 | "The **NDP** does an abrupt about-face on user f…" (title) | NDP | Q2KI78 |
| MED:21279762 | "…el número de usarios **por** método." | por | P31810 |
| MED:24264102 | "…n University, Ramat **Gan**, Israel" | Gan | Q8CA72 |
| MED:31531974 | "that overlooked the **Hells** Canyon Wilderness" | Hells | Q60848 |
| MED:16068158 | "B are two QSOs of **mag** 17 with 5.7 arc s s…" | mag | Q8NU33 |
| MED:362568 | "…t only in emails as **SMS** text messages were…" | SMS | Q3SZA5 |
| MED:87213 | "…uce cell killing by **BLM** and BCNU" | BLM | Q9I920 |
| MED:807315 | "…ical dose, the "gram-**ret**", is proposed" | ret | P67876 |
| MED:26615423 | "targets, CEP55 and **HELLS**, as indicators of m…" | HELLS | Q9NRZ9 |

The last row is the gene. The others are a film director's given name, a mathematician's or author's name, American
Sign Language, the Apollo Telescope Mount, over-the-counter medicines, Canada's New Democratic Party, the Spanish
preposition, a city, a canyon, stellar magnitude, text messages, bleomycin and a radiotherapy dose unit.

**Form B: the tag name is a label given to a different span.** The address is
`https://www.uniprot.org/uniprotkb/<accession>/entry`. The span tagged need not contain the symbol:

| record | span tagged | tag name | returned for |
|---|---|---|---|
| MED:4321856 | "phosphofrunctokinase" (the record's only annotation) | Musk | MUSK |
| MED:4144332 | "cardiac" in "not limited to cardiac receptors" | Csrp3 | CSRP3 (control) |
| MED:3179264 | "ovomucoid third domain proteins" | Trio | TRIO |
| MED:6977448 | "acute reactive proteins" | star | STAR |
| MED:300749 | "Thy 1-2" | ApC | APC |
| MED:14086756 | "intestinal epithelial growth hormone" | SI | SI |
| MED:293678 | "microtubule initiating proteins" | Espn | ESPN |
| MED:2903027 | "4-hydroxybiphenyl UDP-glucuronosyl transferase" | Gale | GALE |
| MED:4298731 | "d-fructose 6-phosphate kinase" | pts | PTS |
| MED:13022931 | "X-RAYS" (the record's only annotation) | Ves-CP-X | CP |
| MED:205535 | "beta-NF" (beta-naphthoflavone) | NF-IL6-beta | IL6 (control) |
| MED:4269276 | "beta-hexosaminidase A" | APP-beta | APP |
| MED:2546031 | "WNT" (a neuroblastoma cell line in a list) | X-SHH | SHH |
| MED:2853294 | "C-SRC-" | ets1-a | ETS1 (control) |
| MED:7354135 | "IgG-L" | AGA.3 | AGA |
| MED:780105 | "RNA core polymerase" | MET/PRO | MET |
| MED:13892141 | "Thyroglobulin" | Tg | TG |
| MED:17247274 | "Insulin" (title) | ins | INS |

The last two are the gene's product, correctly labelled. The rest are not.

**What this supports about the search field.**

1. *The field matches the tag's name, not the accession.* MED:4321856 holds one annotation, span
   "phosphofrunctokinase", name "Musk", and `GENE_PROTEIN:"MUSK"` returns it. The symbol occurs nowhere in the
   annotation but in the name. The accessions under a matching name are of several species and forms; they were not
   resolved here, and nothing below rests on which species an accession belongs to.
2. *The match is on tokens of the name, case ignored, not on the whole name.* MED:13022931 holds one annotation,
   name "Ves-CP-X", and `GENE_PROTEIN:"CP"` returns it. MED:16555871 holds one, "CBS-1", returned for CBS;
   MED:20168547 one, "set 4", returned for SET; MED:15263557 one, "pole 2", returned for POLE; MED:3353614 one,
   "AR-1", returned for AR. So a symbol also collects every tag name that contains it as one token among others:
   "NF-IL6-beta" for IL6, "APP-beta" for APP, "X-SHH" for SHH, "ets1-a" for ETS1, "AGA.3" for AGA, "MET/PRO" for MET,
   "Type I FAS" for FAS, "Ar-SETD4" for AR.
3. *What is not supported.* That the field indexes a normalised gene identifier: no record sampled is explained by
   an accession and several are explained only by the name. Why Form B labels a span as it does (what model or
   dictionary produced "cardiac" -> "Csrp3") was not read anywhere and is not asserted. Whether the two forms are two
   generations of Europe PMC's tagger is an inference from the two address formats and is not evidenced beyond that.
   The Annotations API and the search index are two services; that they hold the same annotations is assumed, and
   every sampled record is consistent with it.

## 3. The records, symbol by symbol

The annotations of all 565 records were read from the Annotations API in batches of eight (address form in section
2), 04:18 to 05:20 UTC on 25 December 2026; the saved copies are in `data/raw/public_pages/` and the appendix
lists each with its SHA-256 and the records it holds. Two records, both meeting abstract books, gave no answer within
200 seconds on two attempts and were not read (MED:26452528 for NDP, MED:33236167 for the control ABCB4), and a
third, MED:35527321 for ABCB4, timed out once; a timeout is not a refusal and they can be asked again. They are
counted undetermined.

Columns: **ann** is the count of `GENE_PROTEIN:"<symbol>"` alone and **names** the count of the approved-name search,
both from the collected file; **g / n / u** are the sampled records classified gene, not gene and undetermined. The
sample is the earliest ten annotation records (fewer where the symbol has fewer).

### 3a. The 54 symbols `[P 21]` holds back

| symbol | names | ann | g / n / u | what the tag was, where it is not the gene |
|---|---|---|---|---|
| AGA | 123 | 256 | 0 / 10 / 0 | spider omega-agatoxins "Aga" (5); "IgG-L", "IgA-L" labelled "AGA.3" (3); a cell line "SV3T3-Aga" (1); wheat clones "AGA.3", "AGA.7" (1) |
| ANG | 1,597 | 170 | 0 / 6 / 4 | personal and place names: Ang Lee, Wang Ang, Chung-Ang University, "Riene Ang", "Louise-Angélique", a cited author "Ang RP"; four tags carry no context |
| APC | 14 | 7,281 | 0 / 10 / 0 | the dinucleoside ApC (7); "Thy 1-2" and "phsopholipase-C" labelled "ApC" (2); "Apc" for ampicillin resistance (1) |
| APP | 518 | 4,027 | 0 / 10 / 0 | "beta-hexosaminidase A", "beta-galactosidase A", "beta-lactoglobulin A", "beta-lactamase A", each labelled "APP-beta" |
| AR | 26,754 | 2,037 | 0 / 10 / 0 | adrenergic receptors (3); aldehyde reductases "AR 1" to "AR 3" (1); the AR-3 EEG analyser (1); "AR-1" autoregressive errors (1); strain and mutant names "tam-Ar", "Ara-AR", "alpha-Ar", "Ar-Sa" (4) |
| ASL | 591 | 528 | 0 / 10 / 0 | American Sign Language (9); an author's initials (1) |
| ATM | 83 | 1,952 | 0 / 10 / 0 | the pressure unit "atm" (5); the Apollo Telescope Mount (5) |
| BLM | 7 | 22 | 2 / 4 / 4 | bleomycin (3); a kit catalogue number "AAR-BLM-1" (1); four tags carry no context |
| CAT | 86,771 | 21,191 | 1 / 9 / 0 | bacterial catabolite-repression locus "cat" (3); chloramphenicol acetyltransferase (2); "Cat" for total calcium (1); "AT 3" labelled "CAT-III" (1); an aminoglycoside phosphotransferase labelled "cat-IIH" (1); the "Cat-A-Kit" (1) |
| CBS | 1,355 | 2 | 0 / 2 / 0 | complete basis set, in quantum chemistry: "CBS-1", "CBS 1" |
| COMP | 1,418 | 6,791 | 0 / 10 / 0 | the COMP chemotherapy protocol (7); "MAO and COMP" (1); a cytometry measure "COMP alpha t" (1); crystalline outer membrane protein (1) |
| CP | 7,014 | 15,378 | 0 / 10 / 0 | "LP-X" and "X-RAYS" labelled "Ves-CP-X" (4); "EF-T" labelled "Ves-CP-T" (2); chromosome arm "Cp-" (2); a dehydrogenase labelled "CP 24" (1); "Fibrinopeptide" labelled "I-CP" (1) |
| DES | 11,388 | 3,116 | 0 / 9 / 1 | "can-la", "Shige-la", "la-like", "ure-la", "des-asp1" labelled "des-Ser1CER" (7); the peptide prefix in "[Des-asp1]" angiotensin (1); "OLI-R" labelled "[Des-Gly1]-contryphan-R" (1); one tag "des 2" without context |
| ESPN | 115 | 1,654 | 0 / 10 / 0 | phrases ending in "protein(s)" labelled "Espn": "integration protein" (6), "microtubule initiating proteins", "vacuolar protein targeting", "recognition protein", "nucleolar organizer associating proteins" |
| FAS | 106 | 9,943 | 0 / 10 / 0 | "Fatty acid synthetase" labelled "Type I FAS" (9), another gene's product; "gebberellin-II" labelled "FAS-II" (1) |
| FH | 1,048 | 226 | 0 / 9 / 1 | "Fh" prefix of Fasciola hepatica proteins (5); the IgG3 hinge fragment Fh (1); "Fh-pyruvate" (1); formin homology proteins (1); the Flathead mutant (1); a rat locus "Fh" undetermined |
| GALE | 266 | 610 | 7 / 3 / 0 | "4-hydroxybiphenyl UDP-glucuronosyltransferase" labelled "Gale" (3) |
| GAN | 86 | 438 | 4 / 5 / 1 | Ramat Gan; the Japanese era "Gan-nen"; an author Gan (2); "Gan r" in a mouse stem-cell paper (1); one tag without context |
| GK | 918 | 858 | 0 / 10 / 0 | potassium conductance "gK" (7); glucokinase "Gk", another gene (1); "Gk" for glucose in a German abstract (1); IgG kappa (1) |
| HAL | 149 | 0 | no records | the field returns nothing |
| HELLS | 29 | 3 | 1 / 1 / 1 | Hells Canyon (1); a meeting abstract book, no context (1) |
| IDS | 463 | 516 | 0 / 10 / 0 | idiotypes, "anti-Ids" (9); "Ids" for a form of DNA (1) |
| INS | 449,006 | 124,671 | 10 / 0 / 0 | all ten are the word "Insulin" in a title of 1946 to 1949, labelled "ins": the hormone as a treatment |
| KIT | 73 | 46,908 | 2 / 8 / 0 | assay kits (5); a compound code "KIT-302" (1); the kidney invasion test (1); "PBT" labelled v-kit (1) |
| KL | 4,301 | 8,745 | 0 / 10 / 0 | the K1 antigen written "Kl" (3); potassium iodide (1); alpha-ketoisocaproate (1); kallikrein assays (1); a yeast killer toxin (1); "anti-KL" (1); "transhydrogenase Kl" (1); a "KL/KH ratio" (1) |
| LYN | 7 | 6,641 | 9 / 1 / 0 | "Lyn" for lymphocyte count (1) |
| MAG | 1,723 | 137 | 0 / 10 / 0 | journal abbreviations "Mag." (5); stellar magnitude (1); "Magíster" (1); the Medical Association of Georgia (1); the tracer MAG-3 (1); the Dutch verb "mag" (1) |
| MAX | 0 | 2,860 | 8 / 1 / 1 | the "MAX series" of macrophage antibodies (1); one tag without context |
| MET | 82 | 16,842 | 0 / 10 / 0 | the word "enkephalin" labelled "Met-enkephalin-Ser" (8); "RNA VIRUS INDUCTION", "RNA core polymerase" labelled "MET/PRO" (2) |
| MUSK | 2 | 11,260 | 0 / 10 / 0 | kinase phrases labelled "Musk": "cAMP dependent protein kinase" (5), "breast muscle protein kinase", "cardiac muscle protein kinase", "skeletal-muscle kinase", "brain protein kinase", "phosphofrunctokinase" |
| NDP | 4 | 18 | 0 / 7 / 3 | Canada's New Democratic Party (2); negative difference potential (1); nucleoside diphosphate (1); an author's initials (1); a national programme (1); neurodynamic programming (1); two tags without context; one record's annotations not read (timeout) |
| NHS | 2 | 197 | 6 / 4 / 0 | a Na+/HCO3- symporter "NHS" (2); "cleft lip and palate associated transmembrane protein", "dental sialoprotein" labelled "NHS" (2) |
| NSF | 2 | 2,947 | 6 / 4 / 0 | non-specific factor (2); neutrophil stimulating factor (1); "NSF" beside neuron-specific enolase (1) |
| OTC | 1,608 | 387 | 2 / 8 / 0 | over-the-counter medicines (8) |
| PC | 2,198 | 8,396 | 4 / 6 / 0 | phosphorylcholine (2); Pacinian-corpuscle receptors (1); the Drosophila locus Pc (1); penicillinase (1); propionyl CoA carboxylase, another gene (1) |
| POLE | 16 | 2 | 0 / 1 / 1 | a "nine-pole 2.0 T" magnet tagged "pole 2"; one tag without context |
| POR | 433 | 1,544 | 0 / 10 / 0 | "nitrate reductase A" labelled "POR A" (8); the Spanish preposition (1); "por" in a physiology abstract (1) |
| PTS | 71 | 3,208 | 0 / 10 / 0 | the bacterial phosphotransferase system and its locus pts (10) |
| REL | 3 | 11,947 | 0 / 10 / 0 | the bacterial relaxed-control locus rel (7), most labelled "Proto-oncogene c-Rel"; "p68" labelled "REL" (3) |
| RET | 1,323 | 4,044 | 1 / 9 / 0 | the radiotherapy unit ret (3); "Mean RET" (1); retinal and Ret- strains (2); retinyl phosphate (2); "Ret, reticular cell" (1) |
| SET | 13 | 4,776 | 0 / 10 / 0 | "set 1", "data set 2", "passband set 4" and the like (7); bacterial toxins abbreviated SET (2); "SET proteins" of a spirochaete (1) |
| SHH | 12 | 47,024 | 6 / 4 / 0 | "WNT", "EGF-X", "Hh receptor" labelled "X-SHH" (3); "SUB-SHH" (1) |
| SI | 961 | 10,767 | 4 / 5 / 1 | "intestinal epithelial growth hormone", "intestinal" phosphatase, "intestinal" mucins labelled "SI" (3); yeast and plant sucrase (2); one sucrase of unstated source |
| SKI | 31 | 2,137 | 0 / 10 / 0 | yeast superkiller mutations (8), most labelled "Proto-oncogene c-Ski"; ski bindings (1); "ski grafts" for skin grafts (1) |
| SMS | 287 | 1,851 | 4 / 6 / 0 | somatomedins (4); SMS text messages (1); the satellite SMS-1 (1) |
| SON | 0 | 1 | 0 / 1 / 0 | the one record's tag is "son of sevenless homolog 1", another gene |
| STAR | 2,012 | 10,714 | 0 / 10 / 0 | "acute reactive proteins" and four similar phrases labelled "star" (5); a fox coat locus (1); sea star factor (1); "NF-Y(star)" (1); the Drosophila gene Star (1); staurosporine (1) |
| STS | 900 | 22,634 | 0 / 7 / 3 | "lecithinase C" (3), "protein ASC" (3), "Dextran-Levan Synthetase Enzymes" (1) labelled "Sts"; three tags without context |
| TAT | 1,682 | 20,556 | 1 / 8 / 1 | the viral transactivator Tat of HIV, visna and bovine leukaemia virus (5); trypanosome antigen types "ILTat", "BoTat" (2); Tit-for-Tat (1); one undetermined |
| TG | 13,886 | 15,975 | 10 / 0 / 0 | all ten tagged on the word "Thyroglobulin" |
| TH | 20,673 | 2,905 | 1 / 9 / 0 | Tamm-Horsfall glycoprotein (1); "eEF-TH" (1); thrombin (1); thymocytes, Th polyagglutination, T helper cells (3); "Th enzyme" in three unrelated papers (3) |
| TRIO | 4 | 3,525 | 3 / 7 / 0 | five "… domain protein" phrases labelled "Trio" (5); TRIO as a ventilation mode (2) |
| WAS | 2 | (38,466,854) | no records | the term is discarded by the service: see section 4 |
| XK | 0 | 51 | 0 / 10 / 0 | the nuclease motif "PD-(D/E)XK": the span "XK nucleases" labelled "Plasma protein XK" (10) |

### 3b. The ten controls, whose symbol the search uses

| symbol | names | ann | g / n / u | what the tag was, where it is not the gene |
|---|---|---|---|---|
| HYCC1 | 1 | 0 | no records | the field returns nothing |
| STX4 | 415 | 0 | no records | the field returns nothing |
| IL12RB1 | 255 | 1 | 1 / 0 / 0 | a mention in the body of one full-text paper |
| TINF2 | 131 | 6 | 3 / 0 / 3 | three tags without context (a commentary, an abstract book, an editorial); the three gene records are a review, a correction and an erratum |
| ABCB4 | 702 | 13 | 6 / 1 / 3 | Arabidopsis ABCB4, a plant gene with the same symbol (1); one tag without context; one abstract book unread and one record unread (timeouts); one of the six gene records is a quiz's wrong answer option |
| ZFYVE26 | 63 | 25 | 10 / 0 / 0 | |
| KCNE2 | 300 | 1,181 | 9 / 0 / 1 | one tag without context |
| ETS1 | 1,432 | 731 | 1 / 9 / 0 | "C-SRC" (4), "c-erb-A", "c-erb-B oncogenes", "C-CAM1" (2), "LICAM-C" labelled "ets1-a" or "ets1-b" |
| CSRP3 | 144 | 5,915 | 0 / 10 / 0 | the words "cardiac", "atrial", "myocardial" labelled "Csrp3" |
| IL6 | 89,551 | 673,924 | 0 / 10 / 0 | "beta-NF", that is beta-naphthoflavone, labelled "NF-IL6-beta" (10) |

### 3c. Tallies

**Held-back symbols.** 54 symbols; HAL has no annotation record and WAS's term is discarded (section 4), leaving 52
symbols and 488 sampled records. Classified: **92 gene, 374 not gene, 22 undetermined** (the sums of column g / n / u
of 3a, checked by script against the number of records each symbol has in the collected file). By symbol:

- six or more of ten are the gene: **8** (INS 10, TG 10, LYN 9, MAX 8, GALE 7, NHS 6, NSF 6, SHH 6);
- one to four are the gene: **13** (SI 4, SMS 4, PC 4, GAN 4, TRIO 3, BLM 2 of 10, KIT 2, OTC 2, CAT 1, RET 1,
  TAT 1, TH 1, HELLS 1 of 3);
- none is the gene: **31** (AGA, ANG, APC, APP, AR, ASL, ATM, CBS, COMP, CP, DES, ESPN, FAS, FH, GK, IDS, KL, MAG, MET,
  MUSK, NDP, POLE, POR, PTS, REL, SET, SKI, SON, STAR, STS, XK);
- no annotation record: **2** (HAL, WAS).

**Controls.** Ten symbols; HYCC1 and STX4 have no annotation record, leaving eight symbols and 67 sampled records:
**30 gene, 30 not gene, 7 undetermined**. Five of the eight are served well in the sample (IL12RB1, TINF2, ABCB4,
ZFYVE26, KCNE2: no record judged not the gene but one plant homonym) and three are not (ETS1 1 of 10, CSRP3 0, IL6 0).

**How the records matched** (every record whose annotations were read, WAS left out):

| | held-back (487 read) | controls (65 read) |
|---|---|---|
| the symbol is a token of a tag name and of the span it labels | 339 | 30 |
| the symbol is a token of a tag name whose span does not contain it | 147 | 33 |
| the symbol is in a tagged span but in no tag name | 1 | 2 |
| the tag name equals the symbol | 363 | 43 |
| the symbol is only one token of a longer tag name ("APP-beta", "Ves-CP-X", "set 1") | 123 | 20 |
| Form A (name is the string in the text) | 100 | 15 |
| Form B (name is a label) | 387 | 50 |
| the matching tag is in the title or abstract | 445 | 45 |
| the matching tag is only in the body, or carries no section | 42 | 20 |

The second row needs care: a label on a span without the symbol is right when the span is the gene's written-out
name ("Insulin" labelled "ins", "Thyroglobulin" labelled "Tg", "gigaxonin" labelled "Gan", "Spermine synthase"
labelled "Sms") and wrong otherwise. It occurs for 25 held-back symbols and 5 controls. The controls' counts were
taken before the last control record was read; one record more or less in a cell is possible there.

## 4. Two symbols the field does not serve at all, and one check made for it

**HAL** has no annotation record. **WAS** has none either, though the collected file shows a count of 38,466,854:
that number is the size of the whole filtered corpus. Three count requests to the search service at 04:37 to 04:38
UTC, registered filters and ceiling 2026-12-24, read with `experiments/read_public_page.py`:

| query, before the registered filters | hitCount | saved copy and SHA-256 |
|---|---|---|
| none (the filters alone) | 38,466,854 | `25d91da799959fc9.txt`, `25d91da799959fc913f15c7bbb18247ee6857a7511ef59720e6e37b6317da6c0` |
| `(GENE_PROTEIN:"WAS")` | 38,466,854 | `d1ac5620eca01026.txt`, `d1ac5620eca01026b974aae5c3f44bf0d17d22b0f6e17bd4ba83ec65e8c662ae` |
| `(TITLE_ABS:"WASP actin nucleation promoting factor" OR GENE_PROTEIN:"WAS")` | 2 | `ed5483d718197f87.txt`, `ed5483d718197f876a4e81db7bb2002f6def20e03391efdf42c63a5ceb5cbcf6` |

So the clause selects nothing: alone it leaves every record, and inside the OR it adds none. The ten "WAS" records in
the collected file are the corpus's ten earliest records, none of which carries a gene annotation. The committed
count for WAS (2) is therefore the name count and is not inflated. The service treats the word as a text analyser
treats a stop word; that is the behaviour observed, and the analyser's configuration was not read. Whether any other
gene endpoint among the 2,480 has a symbol the service discards in the same way was not checked, and for such a
symbol the annotation clause is silently inert.

## 5. A supplement: the five latest records, because the sample is the earliest ten

The earliest ten records of a symbol are often older than the gene's name (klotho was named in 1997, the
steroidogenic acute regulatory protein in 1994), so "none of ten is the gene" might be a fact about the 1970s and
not about the field. To separate the two, the five **latest** records of `GENE_PROTEIN:"<symbol>"` were collected
for the 44 held-back symbols with fewer than six gene records (same filters and ceiling, `sort=FIRST_PDATE_D desc`,
`resultType=core`), 05:06 UTC onwards, through `experiments/read_public_page.py`. They were judged from the title
and abstract alone, which is a weaker judgement than section 3's: most of the latest records are full-text papers of
2026 in which the symbol is in neither title nor abstract, so the tag is in the body and the record stays
undetermined.

| symbol | earliest ten, g / n / u | latest five, g / n / u | what the latest five show |
|---|---|---|---|
| AGA | 0 / 10 / 0 | 0 / 1 / 4 | agarose grades "Aga-U … Aga-L" |
| ANG | 0 / 6 / 4 | 0 / 1 / 4 | Air National Guard |
| APC | 0 / 10 / 0 | 1 / 0 / 4 | medaka apc; two of the undetermined are on colorectal and intestinal tumours |
| APP | 0 / 10 / 0 | 1 / 0 / 4 | amyloid-beta precursor protein in a cognition study |
| AR | 0 / 10 / 0 | 0 / 2 / 3 | beta3-adrenergic receptor "β3-AR" (2) |
| ASL | 0 / 10 / 0 | 0 / 0 / 5 | liver and cell-biology titles, symbol in the body |
| ATM | 0 / 10 / 0 | 3 / 0 / 2 | Atm deletion models; "ATM safeguards liver homeostasis"; a candidate-gene list |
| COMP | 0 / 10 / 0 | 0 / 0 / 5 | |
| CP | 0 / 10 / 0 | 0 / 0 / 5 | |
| DES | 0 / 9 / 1 | 1 / 0 / 4 | a desminopathy model |
| ESPN | 0 / 10 / 0 | 1 / 0 / 4 | a presbycusis candidate-gene list |
| FAS | 0 / 10 / 0 | 0 / 1 / 4 | a review of fatty acid synthase |
| FH | 0 / 9 / 1 | 0 / 4 / 1 | ferrihydrite "Fh" (3); fasciolosis (1) |
| GK | 0 / 10 / 0 | 1 / 0 / 4 | "CD177+GK+" cells in a paper on glycerol metabolism |
| IDS | 0 / 10 / 0 | 0 / 0 / 5 | three titles on lysosomal storage, symbol in the body |
| KL | 0 / 10 / 0 | 2 / 0 / 3 | Klotho polymorphisms; hyperphosphataemia |
| MAG | 0 / 10 / 0 | 0 / 3 / 2 | "magnocellular", "Jc,mag", MAG-3 |
| MET | 0 / 10 / 0 | 0 / 0 / 5 | |
| MUSK | 0 / 10 / 0 | 2 / 0 / 3 | MuSK myasthenia gravis; the other three are myasthenia titles |
| NDP | 0 / 7 / 3 | 0 / 1 / 4 | NDP-sugars |
| POR | 0 / 10 / 0 | 0 / 0 / 5 | |
| PTS | 0 / 10 / 0 | 1 / 1 / 3 | a pigmentation gene pts; the bacterial phosphotransferase system |
| REL | 0 / 10 / 0 | 1 / 0 / 4 | Rel in a list of regulons |
| SET | 0 / 10 / 0 | 0 / 2 / 3 | "SET domain" (2) |
| SKI | 0 / 10 / 0 | 0 / 2 / 3 | skiing injuries; the Ca Ski cell line |
| STAR | 0 / 10 / 0 | 4 / 0 / 1 | StAR among steroidogenic proteins (4) |
| STS | 0 / 7 / 3 | 0 / 0 / 5 | inflammasome and pharmacology titles, symbol in the body |
| XK | 0 / 10 / 0 | 0 / 1 / 4 | "PD-(D/E)XK-type nuclease"; three more nuclease titles; one title names Vps13A |
| SI | 4 / 5 / 1 | 1 / 0 / 4 | |
| SMS | 4 / 6 / 0 | 3 / 0 / 2 | |
| PC | 4 / 6 / 0 | 1 / 1 / 3 | an oat resistance locus "Pc94" |
| GAN | 4 / 5 / 1 | 1 / 0 / 4 | |
| TRIO | 3 / 7 / 0 | 0 / 0 / 5 | |
| BLM | 2 / 4 / 4 | 0 / 4 / 1 | computational methods "BLM-NII", "MKPUL-BLM" (2); two titles on professional identity and on racism |
| KIT | 2 / 8 / 0 | 3 / 0 / 2 | c-kit, "CD117 (KIT)", the KIT promoter |
| OTC | 2 / 8 / 0 | 0 / 0 / 5 | hepatocyte and metabolism titles, symbol in the body |
| CAT | 1 / 9 / 0 | 0 / 0 / 5 | |
| RET | 1 / 9 / 0 | 2 / 0 / 3 | RET-activated tumour; Ret in a proteomic panel |
| TAT | 1 / 8 / 1 | 0 / 2 / 3 | the bacterial Tat export pathway; HIV-1 Tat protein |
| TH | 1 / 9 / 0 | 1 / 1 / 3 | Th in a candidate-gene list; "Th and B-cell epitopes" |

CBS (2 records), POLE (2), SON (1) and HELLS (3) have five or fewer annotation records, so their latest five are the
records of section 3 and they are left out of this table. Over the 40 symbols and 200 records: **30 gene, 27 not
gene, 143 undetermined**.

**What the supplement changes.** Of the 31 symbols with no gene record among their earliest ten:

- **11 show the gene among their latest five** (APC, APP, ATM, DES, ESPN, GK, KL, MUSK, PTS, REL, STAR). For these
  the earliest ten understate the field: the old records are other things and the recent ones include the gene.
- **13 show only other senses in everything read** (AGA, ANG, AR, FAS, FH, MAG, NDP, SET, SKI, XK from both samples;
  CBS, POLE and SON, whose every record was read).
- **7 are undetermined in the latest five** (ASL, COMP, CP, IDS, MET, POR, STS).

So the per-symbol verdict of section 3 holds as a verdict on what the count contains, not on whether the field ever
finds the gene: for most held-back symbols the count is a mixture, and its old end is not the gene.

## 6. The five points

**1. Which held-back symbols the field serves well, and which it does not.** On the earliest ten records:

- *Well, six or more of ten are the gene*: INS, TG, LYN, MAX, GALE, NHS, NSF, SHH (8 symbols). Only INS and TG have no
  record judged not the gene, and both match through the written-out name ("Insulin", "Thyroglobulin"), not through
  the symbol.
- *Partly, one to four are the gene*: SI, SMS, PC, GAN, TRIO, BLM, KIT, OTC, CAT, RET, TAT, TH, HELLS (13).
- *Not at all in the sample*: 31 symbols (list in 3c). The supplement moves 11 of them to "the later records include
  the gene" and leaves 13 with nothing but other senses in everything read.
- *No annotation record*: HAL, and WAS, whose term the service discards.

Of the three genes item 56(b) gives as its reason, MAX is served (8 of 10 the gene; the earliest record is not). SON's
one record is tagged "son of sevenless homolog 1", which is another gene. XK's earliest ten of 51 are all the
nuclease motif "PD-(D/E)XK" and none of its latest five shows the gene. So the two counts that replaced a zero, SON 1
and XK 51, are not shown to contain a record about the gene; for SON the one record is shown not to be.

**2. Whether the field reintroduces the matching `[P 21]` exists to prevent, and for how many.** Yes. For **41 of the
54** symbols at least one sampled record is tagged on the symbol's own string where the string means something else:
AGA, ANG, APC, AR, ASL, ATM, BLM, CAT, CBS, COMP, CP, DES, FH, GAN, GK, HELLS, IDS, KIT, KL, LYN, MAG, MAX, NDP, NHS,
NSF, OTC, PC, POLE, POR, PTS, REL, RET, SET, SHH, SKI, SMS, STAR, TAT, TH, TRIO, XK. Two kinds are worth keeping apart:

- *a word or a proper name of ordinary language*, which is `[P 21]`'s stated ground: ANG (Ang Lee, Wang Ang), GAN
  (Ramat Gan), HELLS (Hells Canyon), KIT (assay kits), MAG (the Dutch verb, "Magíster", "Mag." in journal names),
  POLE (a magnet pole), POR (the Spanish preposition), SET (data set 1), SKI (ski bindings), STAR (sea star), TAT
  (Tit-for-Tat): **11 symbols**;
- *an abbreviation or symbol of another entity*: American Sign Language, Apollo Telescope Mount and the unit atm,
  over-the-counter, the New Democratic Party, adrenergic receptor, bleomycin, idiotypes, potassium conductance gK,
  complete basis set, the COMP protocol, bacterial loci cat, pts, rel and yeast ski and so on: the other 30.

The remaining 13 are HAL and WAS (no records), INS and TG (clean) and APP, ESPN, FAS, GALE, MET, MUSK, SI, SON, STS,
where the fault is of the second kind below and not the symbol's string.

There is a second fault `[P 21]` never addressed, because the title-and-abstract search cannot commit it: **a label
put on a span that does not contain the symbol**. 147 of the 487 held-back records read matched that way, across 25
symbols. It is right for INS, TG and the gigaxonin and spermine synthase records, and wrong for whole samples: APP
(every "beta-… A" enzyme), ESPN (every "integration protein"), FAS (fatty acid synthetase), MET (the word
"enkephalin"), MUSK (any protein kinase) and for part of CP, DES, POR, REL, STAR, STS, TRIO, SI.

**3. Whether the controls show the same thing.** In part, and the part matters. The first fault, the symbol's string
meaning something else, is all but absent from the controls, as it must be: their symbols were not held back because
they are not words (one case, Arabidopsis ABCB4, a homonymous plant gene). The second fault is in the controls as
strongly as in the held-back list: **three of the eight controls with records have no or one gene record in ten**,
all through labels: IL6 (ten of ten are "beta-NF", beta-naphthoflavone, labelled "NF-IL6-beta"), CSRP3 (ten of ten
are the words "cardiac", "atrial" or "myocardial" labelled "Csrp3") and ETS1 (nine of ten are "C-SRC", "c-erb-A",
"C-CAM1" and the like labelled "ets1-a"). The other five are served well (IL12RB1, TINF2, ABCB4, ZFYVE26, KCNE2).
So the ordinary-string matching is a problem of the held-back list, which the field brings back; the mislabelling is
a problem of the field, and it reaches symbols `[P 21]` never held back. Eight controls taken at fixed percentiles of
the count are too few to put a rate on it for the 2,426 other gene endpoints.

**4. Why: identifier or string.** What the records support (section 2, and the tally in 3c):

- The field does not behave as an index of a normalised gene identifier. Each annotation carries a UniProt
  accession, but records are returned on the tag's *name*: 147 held-back and 33 control records hold the symbol only
  as a token of a tag name, on a span that does not contain it.
- The match is on tokens of the name, case ignored: 123 held-back and 20 control records hold the symbol only as one
  token of a longer name ("APP-beta", "Ves-CP-X", "NF-IL6-beta", "set 1", "AR-1", "CBS-1").
- The name is of two kinds. In Form A it is the literal string in the text, so the field is a literal match on that
  string wherever a dictionary term is spelled that way: this is the route by which "Ang Lee", "ASL signs", "OTC
  drugs" and "por método" are returned. In Form B it is a label a tagger assigned to a span, so the field is a match
  on the tagger's output, right or wrong.
- Three records hold the symbol in a tagged span but in no tag name (FH once, ZFYVE26 twice), which suggests the span
  is matched too; three records do not establish it.
- The term goes through an analyser that drops "WAS" entirely (section 4).
- A record can match on a tag in the body of a full-text paper: 42 of 487 held-back and 20 of 65 control records in
  the earliest samples match only there, and most of the latest records do. Item 38(g) says of the name search that
  "A match in the body of a paper, which no title or abstract repeats, is never found, for any period"; with the
  field that is no longer true for gene endpoints, and only for records Europe PMC holds in full text.

What they do not support: any statement of how Europe PMC builds the field, which dictionary or model produces Form
B's labels, whether Forms A and B are two generations of one pipeline, which species an accession belongs to, or
that the Annotations API and the search index hold identical data. No Europe PMC documentation of the field was read
in this pass; that is a gap, and a second source for the mechanism (their help pages or their annotation papers)
would be the next thing to read.

**5. What to put to the owner.** Section 7.

## 7. Questions for the owner

These are questions. Nothing here is a ruling or a recommendation taken as one.

**Q1. Does item 56 need an amendment or a correction?** Sharpened: item 56(b) rests on the sentence "The annotation
field is a third route, the service's own gene annotation, so it is neither the bare symbol nor the written-out
name." The records show that for Form A annotations the field *is* the bare symbol, matched as a string in the text,
and that it returns the ordinary-language and abbreviation senses for 41 of the 54 symbols `[P 21]` holds back.
Two readings are open and they lead to different instruments:

- *the premise was a fact about the service that turned out wrong*, in which case the question is whether a wrong
  factual premise in a registered item is repaired as a correction to 56(b), with the query form left as registered;
- *the query form itself should change again* (for instance the clause dropped for the 54 held-back symbols, or for
  every gene given what the controls IL6, CSRP3 and ETS1 show or kept as it is and its counts reported as a
  different quantity), in which case item 56(a)'s own rule applies, "a change to it is an amendment and not a
  correction".

Which of these do you mean item 56 to be, and if the form changes, for which genes?

**Q1a. The three zeros.** Item 56 was registered to remove three zero counts. MAX's new count is mostly the gene.
SON's one record is another gene and XK's 51 are, as far as read, a nuclease motif. Do you want SON and XK reported
as counted (1 and 51), as zero or as "no reliable count by either route"?

**Q2. Do the counts of 24 December replace those of 20 December as item 53's baseline?** Sharpened by three findings:

- the 24 December count of a gene is a union whose annotation part is, for most held-back symbols sampled and for
  three of eight controls partly or wholly records that are not about the gene, and the share differs by gene from
  none (INS, TG) to all (IL6's and CSRP3's earliest ten, SON);
- it also counts mentions in the body of full-text papers, which the 20 December counts never do and which exist
  only for the part of the literature held in full text, so it changes what "study volume" measures and makes it
  depend on a record's era and access status;
- it is taken by one method for genes and another for compounds and constructs (the measurement record's own
  observation, and the uniform-method rule's case).

Do you want item 53 to read the 20 December counts until the annotation part has been measured on records drawn at
random, the 24 December counts as they are or both reported side by side with the difference marked
method-dependent?

**Q3. Is a precision measurement wanted before either decision, and how large?** This appraisal judged each
symbol's earliest ten records, which is the least favourable sample for a gene named late, and a soft second look at
the latest five. A sample drawn at random over publication dates, for genes drawn at random from all 2,480 and not
at fixed percentiles, would give a rate with an interval. The Annotations API answers slowly for full-text records
(up to five minutes for a batch of eight, and two meeting abstract books never answered), so the size is a real
cost. Do you want it, and for how many genes?

**Q4. Should the other gene symbols be checked for terms the service discards, as it discards WAS?** One count
request per symbol would show it. For such a symbol the clause is inert, which is harmless to its count but means
the registered query form does not do for it what item 56 says.

**Q5. Does the earliest-record rule of item 38(g) read the union?** For a held-back gene the earliest annotation
record is often decades older than the gene's name and is not the gene (APC 1975, a dinucleotide; KL 1976, a
bacterial antigen; XK 2005, a motif). If the earliest record of a gene endpoint is taken from the union query, its
date is then set by such a record. This pass did not open the committed file to see how often; do you want that
looked at?

**Q6. Is a second source for the mechanism wanted before anything in the registration cites it?** Section 6, point
4, is inferred from records alone. Europe PMC's own description of the field was not read.

## 8. Limits of this appraisal

- The sample is the earliest ten records per symbol, not a random sample; section 5 is a partial remedy judged on
  titles and abstracts only, with 143 of 200 records undetermined.
- One reader classified every record, from the tagged span and its few words of context. No abstract was read in
  full and no PubMed record was opened. "Gene" was applied generously: orthologues, the protein used as a
  treatment (insulin in 1946), a gene in a list and a quiz's wrong answer all count.
- Three records were not read because the service did not answer in time: MED:26452528, MED:33236167 and
  MED:35527321. A timeout is transient; they can be asked again.
- 22 held-back and 7 control records stay undetermined, most because a tag carries no context.
- Counts in "how the records matched" (3c) come from a script that splits names on non-alphanumeric characters; a
  different tokenisation by the service would move a few records between rows.
- Nothing was measured on the 2,416 gene endpoints outside the 64 symbols.
- No decision row, registered rule or other document was changed, and nothing was committed.

## Appendix: the pages read in this pass

All were read with `experiments/read_public_page.py` on 25 December 2026 and saved in `data/raw/public_pages/`,
outside git. Each file has the reader's metadata beside it. Times are UTC.

**Annotations API**, `https://www.ebi.ac.uk/europepmc/annotations_api/annotationsByArticleIds?articleIds=…&type=Gene_Proteins&format=JSON`
(the nine pages of the first sample are in section 2 and are not repeated):

| time | saved copy | SHA-256 | records (MED) |
|---|---|---|---|
| 04:18:21 | `231890954ff5cde2.txt` | `231890954ff5cde2952a426ea2010c4ad57727791cafd07b617b084e0ea481ed` | 7354135, 6435590, 3495871, 2456292, 2914898, 24271069, 2295621, 1685511 |
| 04:18:47 | `31d7ba8a6b0dae86.txt` | `31d7ba8a6b0dae869fb78f6ed1f35725efecd2019cf62615ab6a69daafafdd3d` | 1356813, 8107973, 10197548, 10751750, 11624695, 12000704, 12107083, 12824462 |
| 04:19:25 | `c9fb0f8e466f6fcf.txt` | `c9fb0f8e466f6fcf85772a2636a45b90041a0e599c0338eab10b0c7c9acdd166` | 18392121, 16060011, 16877336, 17131177, 1100409, 300749, 870035, 407743 |
| 04:20:40 | `08a5283473a38da3.txt` | `08a5283473a38da341cfb620986e660be0bc7461d2adb932e73f3c12c59f3915` | 198775, 909798, 71168, 678553, 396461, 503064, 4269276, 242317 |
| 04:21:13 | `969724f6078013cb.txt` | `969724f6078013cb3ea59a6db99d17df08a8813e3d609f680daaf0c93eeb4f3f` | 49891, 804170, 235319, 237976, 239016, 812620, 1043915, 1252465 |
| 04:21:17 | `7dc59472d76cf691.txt` | `7dc59472d76cf6912b87d656541301d3189996d7110d0b719bccafd84c84beca` | 1105154, 882205, 115854, 2984988, 3925988, 3353614, 2838071, 2560192 |
| 04:21:29 | `f547c254d2dd8578.txt` | `f547c254d2dd85786f686cea8549acda2ab554bd2f3de32439bba23409f494e4` | 16414647, 2554115, 1070935, 361032, 6717011, 4021451, 3343386, 2917283 |
| 04:21:33 | `ea64f64a4fac1532.txt` | `ea64f64a4fac15324279d4dcfe74d297b8e12bcfb30d9d0258baa1d3604054e0` | 2816671, 1799175, 7876408, 15579818, 20126155, 20168613, 20168611, 20168605 |
| 04:21:40 | `5dad8f3df03bbde9.txt` | `5dad8f3df03bbde9944b345dc3a99e16f483107e879f61d42392757d00cb14e8` | 20168603, 20168601, 20168883, 20174227, 20198059, 20212783, 87213, 19487496 |
| 04:21:45 | `2f32775034453d41.txt` | `2f32775034453d41bce6df96e366d2f005d9bd0d767203db4a888f2e90ceb6dd` | 21975374, 23135002, 26891294, 27153807, 27165003, 27322383, 27344392, 27693620 |
| 04:26:41 | `b53062674f5ebe81.txt` | `b53062674f5ebe81256830a9a32a5f5124871f61853ca98d58fe59341db486c5` | 4901362, 1090584, 202128, 194624, 97172, 17248908, 37238, 6244410 |
| 04:26:59 | `b544ee8f537b7277.txt` | `b544ee8f537b7277655fee3c47ea488f81a09454aa40c4fa0b819364fa67cb27` | 6247615, 6772343, 16555871, 36399072, 1248573, 532722, 6284360, 6366148 |
| 04:27:05 | `a6d3fff2d5133e74.txt` | `a6d3fff2d5133e74d14834ee17b053ccca0a9c758ad83990e538bf592a604e67` | 6086974, 3593856, 3327917, 3352536, 3062257, 2642543, 13022931, 5801463 |
| 04:27:10 | `844f940dc6996399.txt` | `844f940dc699639972a3ee39cf2f92d0cb8a42d2c346fc73ad52695df040ba46` | 4978447, 5365946, 4320681, 5480863, 4562752, 11344575, 11400440, 164686 |
| 04:27:34 | `575499b2b59db281.txt` | `575499b2b59db281a49801e4a38666dd550f4a9d55ba4cd715f36b636af96cfd` | 127787, 321800, 302341, 196831, 6969097, 20313535, 7337690, 6307553 |
| 04:27:44 | `60e47e6e75de007e.txt` | `60e47e6e75de007ef88379ecd7ae89408a147e227bfd4e69eaee79c59d59da1f` | 6836447, 6572735, 293678, 3024982, 3538017, 2555556, 2166782, 2164223 |
| 04:27:55 | `0f84f97223350fc4.txt` | `0f84f97223350fc4563b00b27c63a6f093c0e6031415382d54fe1fb177b89c3a` | 1973415, 2091420, 2171144, 2170022, 6025308, 24549311, 4392956, 5276305 |
| 04:28:14 | `f1ce30fe7af2edbb.txt` | `f1ce30fe7af2edbb0739596dceb21bfe0cbe662120cf0b6d8bd33e917bcd1de0` | 4941952, 4643329, 4354156, 164981, 1120138, 235526, 804697, 3803439 |
| 04:28:27 | `3dc56ba371867245.txt` | `3dc56ba3718672457c8f1adf9191fe4788c8804fcc1d9f1a6b37961f584152f4` | 2163840, 8719242, 11154270, 11557093, 15760659, 16645335, 18003812, 18612418 |
| 04:28:39 | `8accecfc497ec9fe.txt` | `8accecfc497ec9fe9980eb0019246f8e589ec9583ba544c56218420dc59b73f3` | 477411, 2903027, 1906977, 1478915, 8593531, 9326324, 9538513, 9540406 |
| 04:28:45 | `0233eb03919bcd8a.txt` | `0233eb03919bcd8ae42a2d11793d20d91798a5951a1b361764d66856e199a772` | 9700591, 9714549, 24264102, 11623966, 10359789, 11969953, 11304248, 11971098 |
| 04:28:48 | `9cc2bcdac607f17f.txt` | `9cc2bcdac607f17f3132228643292ee33fe7f7265d5684d0917e5551c6f25355` | 12052890, 12147674, 12398836, 12884740, 184752, 141272, 621492, 439033 |
| 04:28:59 | `450c740331ecbdb9.txt` | `450c740331ecbdb9252cc91805080b6b117656fa1bdf8220173ee6e27a85da46` | 7471752, 6271271, 6249463, 6770992, 6259363, 7304043, 26615423, 27077670 |
| 04:29:33 | `4c65a9f92e2289b5.txt` | `4c65a9f92e2289b558c3a9c455abb805da58199cdf9d6d90c4e5618aa720d601` | 31531974, 6190915, 3879805, 3516988, 2428915, 3492443, 3151084, 3509677 |
| 04:29:46 | `f41edfe6e0da41ca.txt` | `f41edfe6e0da41ca95866d13a1e9690fc2e6e481ffb6f3104cd02da5c28cb2e7` | 3496600, 3322615, 3267108, 21064877, 20786572, 20786696, 20248263, 18917857 |
| 04:29:55 | `f3a41c29a1fbcbe5.txt` | `f3a41c29a1fbcbe5c00140d96bfe939b99468850701dc7ad5d3917f00b1bb04f` | 17247274, 20476356, 18869895, 18877766, 18124960, 25799, 82631, 6415906 |
| 04:30:01 | `3248bc6d003980b1.txt` | `3248bc6d003980b1d5612f7639554bc51a3282ff219f330e955cdc7ace689d36` | 6197783, 4019248, 3007997, 3305823, 3667145, 2441086, 2448137, 778369 |
| 04:30:25 | `5d5e57b961ac1f48.txt` | `5d5e57b961ac1f4877495a71ad0c7b9bd93fd56b013b210c399740fb4c21a8ad` | 134126, 201701, 443371, 517884, 7191556, 17739223, 3676490, 3368935 |
| 04:30:45 | `34f4ed71c85a4c8c.txt` | `34f4ed71c85a4c8cba64f37187698f5f816575c5864865106e6784a273adf209` | 2833871, 6964044, 2759422, 2574141, 1702903, 1668889, 1715582, 1801928 |
| 04:30:49 | `70fcb45c72a2615c.txt` | `70fcb45c72a2615cfbc153de7e6c963ac449eed6da7c54cf53f67d909f2897e3` | 1371009, 1544885, 1599493, 16068158, 3448995, 3443609, 2677203, 20582081 |
| 04:31:06 | `fbb739ee3ef84738.txt` | `fbb739ee3ef84738785c643f41e8bcfe98396e81da6b8af5846ab344431d7bbe` | 8461884, 8449591, 9223052, 9704263, 26971740, 3044599, 1668890, 2006410 |
| 04:31:24 | `9f7f8cf3cfc6cdf2.txt` | `9f7f8cf3cfc6cdf22d5f9b5854a9c9630c1036611562cef3dc52921752d4a728` | 1661167, 1751543, 1935896, 1363364, 1490382, 1450663, 1730412, 4113509 |
| 04:31:51 | `54656970f08bc825.txt` | `54656970f08bc825d2179e5f29cfed4040eef1dee82caada19e24d8e573d2100` | 780105, 1064855, 59153, 11370520, 61819, 974367, 10625, 185068 |
| 04:32:00 | `caa7f23e1c3541d3.txt` | `caa7f23e1c3541d3505bb7c708cc07bddce5652ce005633bc70e01f821e1fd75` | 10049, 4321856, 162829, 163642, 203342, 224550, 27235, 218941 |
| 04:32:09 | `066ae16940d1f0b2.txt` | `066ae16940d1f0b2ad8d8b997a2393437e65d8e88e26941bfcf59d0009c04158` | 221200, 228656, 6246981, 8339179, 14719486, 15531225, 15647344, 18553155 |
| 04:45:22 | `78add4e9d136d03a.txt` | `78add4e9d136d03a353b3162f405d34de245f12513b170fb2668a9182ce13704` | 20000552 |
| 04:45:29 | `d7cb17d0102e2368.txt` | `d7cb17d0102e23683e0cf6132f04172b7b3d17de4f55ebce5e5a860445d7ec6b` | 24358844 |
| 04:45:34 | `da760a5fee899102.txt` | `da760a5fee8991022b37c4d759772aae225981da2bd0bc6d51830d23b9791936` | 23761712 |
| 04:45:42 | `d14e9be202ec9284.txt` | `d14e9be202ec9284eee5f680461e9fe3de180483164c67284df774d3b5d69d56` | 26285220 |
| 04:49:16 | `326e25788f014927.txt` | `326e25788f014927959480954ec277793c521d8a5e3839fc9235960fb8ed3282` | 12230804 |
| 04:49:25 | `87a750108ea37979.txt` | `87a750108ea379790a1a65ed57ab735c1b1e5b896e8ea83c8ce4895eaedf4182` | 12419900 |
| 04:49:33 | `d8599501d8cc8651.txt` | `d8599501d8cc8651365e19bfafbb1faab744ed7e23615a0cdc4b270e22375eab` | 14564667 |
| 04:49:36 | `546e3a5f5316e4f1.txt` | `546e3a5f5316e4f15350c42326eddede6fd5d298b230b36bcae09343fc975083` | 15466011, 16269908, 16675532, 16736028, 17256798, 17417607, 17888259, 1092612 |
| 04:49:51 | `4596d72928d840cb.txt` | `4596d72928d840cbc2a8270fabf68a2b0ad6c5903dbc877ea20e2de6a9d69318` | 6977824, 3877698, 3821906, 3390865, 3186695, 2541136, 2542798, 2127379 |
| 04:50:11 | `c38cfbd5f5969075.txt` | `c38cfbd5f596907595f89cb766c1eafab61e6ebb8d651671ceac3dc5fc244d11` | 2324202, 20469353, 6556393, 10272204, 3967579, 10286984, 3658859, 3037543 |
| 04:50:25 | `1501927f782d094a.txt` | `1501927f782d094a0873096eb83f1a54bd68dfd713f268b206cedbb854c82000` | 2906327, 10293367, 2725084, 5732499, 5767892, 4203578, 4808900, 1115133 |
| 04:50:34 | `b5dd35a5a63f1403.txt` | `b5dd35a5a63f1403b861049deb3c3ddf7453da2f497c4af1420ac5b9f3dff030` | 171802, 797669, 942746, 943465, 1254963, 15263557, 34271330, 21279762 |
| 04:51:21 | `08dc2e1e68edb4e3.txt` | `08dc2e1e68edb4e3c2b695c625316f0727798ee80023ad2140682b2503de4769` | 821543, 1020872, 797338, 797337, 995503, 869407, 911109, 754876 |
| 04:51:31 | `f8060f1815b4c04b.txt` | `f8060f1815b4c04b6458d33ad3d148f4dcc165b301b86045708388f5ea7379bc` | 657012, 4298731, 4562394, 4688137, 4277494, 1105147, 1105155, 1102954 |
| 04:51:57 | `473ba95e7691bd07.txt` | `473ba95e7691bd07e198f7aa6a795ae00f0298d66030e7a0b12576c9211da01c` | 1100602, 170246, 785237, 1107305, 334722, 341996, 352805, 232164 |
| 04:52:11 | `64401f3d9b768f9a.txt` | `64401f3d9b768f9ab1cf7021c83e4b553f019e074e86792a3dfa6e986f4d506c` | 115847, 6247440, 6791707, 6270152, 6287174, 807315, 1218306, 635945 |
| 04:52:24 | `8e6b8e1b1be59959.txt` | `8e6b8e1b1be59959c7357fe35515d45ae788a24709dbb6072d2bd19583f05102` | 438024, 6257635, 7159390, 3719002, 3344544, 2165604, 1310422, 20168547 |
| 04:52:40 | `66db06877bd880d4.txt` | `66db06877bd880d49995e59a52f8e34e8c2662f8b55988a262cec129d97ed9e6` | 6645860, 14964294, 6700217, 10312394, 2611023, 2185123, 1863720, 1886960 |
| 04:52:56 | `eb5fce13554b3807.txt` | `eb5fce13554b3807a5e383f7a2c949316242bec793dd65b911158ccf61dbaf15` | 1885384, 2546031, 2271602, 8269519, 7935794, 7720566, 8001153, 7854454 |
| 04:53:14 | `6e3f11d6c1e42659.txt` | `6e3f11d6c1e4265986c9cd54563be9e947a88ed4ea92dd18beced9f5b9464d88` | 7697724, 7677729, 7551564, 13159944, 14086756, 14223655, 5847791, 5850689 |
| 04:53:22 | `87901a50273f466d.txt` | `87901a50273f466d9fb53e81bdbc4ec948eeb38cb5a70fdab26b1b0793b7b931` | 6018758, 24550047, 6039726, 16742542, 5639922, 29278035, 363683, 17248905 |
| 04:53:30 | `a81b6f8a939bd0d0.txt` | `a81b6f8a939bd0d07d853d14dc0a0a1c8ace99723a320be12b83e873baf71794` | 6987655, 7049830, 7041367, 16789236, 24173451, 6371496, 3551912, 362568 |
| 04:53:33 | `3e98019ff956816e.txt` | `3e98019ff956816ef88ff889434dd416a10a0fc0b2ada061c68c45284eae015a` | 520313, 7396856, 6449152, 7419690, 6798961, 7035142, 17808490, 6313443 |
| 04:53:47 | `23386f22a0b21e99.txt` | `23386f22a0b21e995cf877704e94e861537418f4cc2c9e42710072a02d70409d` | 6200313, 27122901, 6977448, 7288139, 6844354, 3917864, 3476205, 3686891 |
| 04:54:07 | `fa1112e14dd36f7e.txt` | `fa1112e14dd36f7eaa3ffcd26b77f2a7cb02c91b104903a4ed1f1d376f881ef9` | 3209069, 2485692, 2158320, 2191039, 13252091, 13252090, 13367194, 5901498 |
| 04:54:18 | `c54544e7ff740690.txt` | `c54544e7ff740690d153a3e9bc727558023b155261f48bf619d3c8c2887a99fc` | 11945396, 4322282, 4205950, 4205522, 1105775, 804451, 6693173, 3013614 |
| 04:54:30 | `c90d006cb3cd6a14.txt` | `c90d006cb3cd6a14154d36a9f59e45097be5ec205966c3792bd2c14761065065` | 3444341, 2825027, 2832944, 2897121, 2847959, 2848258, 2601192, 2536163 |
| 04:54:49 | `6f6200f3de0584c7.txt` | `6f6200f3de0584c7a0dc1c099a33b26e764b1865ce239646cea1511183bcedd7` | 13714311, 13686328, 13892141, 5917084, 4971602, 5821729, 4797893, 4739914 |
| 04:54:53 | `27e6d371f5ef27f7.txt` | `27e6d371f5ef27f7427186e65e9f414785979469cb49995033b6da6ca9344804` | 4591173, 4279269, 844251, 738276, 6254765, 7213778, 7017731, 6283720 |
| 04:55:06 | `d96bd294b11ad2ee.txt` | `d96bd294b11ad2ee900ba44dcc8f39ff7d003f9b737e9a301e621f35008292db` | 6115031, 6284221, 7101429, 6213733, 3179264, 1974228, 1516825, 8191037 |
| 04:55:29 | `a013fd6ec5fb258c.txt` | `a013fd6ec5fb258c3590ec3de4be6bd977ce8c9b794f07a65e50ac28f8abc5ed` | 7666792, 8643598, 8629784, 9285789, 9464532, 9434156, 33943702, 33943700 |
| 04:55:43 | `4f53cda18c2baa0c.txt` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` | 33943699, 33943698, 29015921, 29015920, 29015918, 29015917, 29015916, 29015915 |
| 04:58:16 | `b5e5a9bd87984297.txt` | `b5e5a9bd8798429790598b7d4043f09f1e4be4ed93e322f95f79d3dea7430641` | 15684412 |
| 04:58:36 | `7f8ce7f08bcab98c.txt` | `7f8ce7f08bcab98c6b94eaa1fda139498cc0565f68eaccae3e07ff2efcf2782a` | 15720711 |
| 04:58:58 | `54f9bbdba2844260.txt` | `54f9bbdba2844260012cfc1ebb3795db83e4710abdbcf55d6ec7c6f54ece8211` | 16011798 |
| 04:59:37 | `b30c9649834e0dcb.txt` | `b30c9649834e0dcbcb39f6bc0f049106c84f0db57b9754a64925420e44361f5b` | 17242028 |
| 04:59:50 | `ac2f0a77d5612e53.txt` | `ac2f0a77d5612e533056b4cb5485967c1240455a5e614eef907320d82dcc5416` | 17584917 |
| 04:59:59 | `420bb0a0bac3b580.txt` | `420bb0a0bac3b58051f2ca47932475a5496785eb1b83416195ff709bbe1cdb2b` | 18164032 |
| 05:00:42 | `3290e37547b74dfc.txt` | `3290e37547b74dfc93d3fe4a59b620d9a27b6faa691c5530f857330415cef98e` | 19706170 |
| 05:00:46 | `6c9df019c71b9149.txt` | `6c9df019c71b91494bc680e1cb2509b197019ee1e857da6323e1a91ca43f5051` | 20071747 |
| 05:01:00 | `b6b3656608f31b28.txt` | `b6b3656608f31b28f28efb1e9beeb9fea8bcefc6d8b04b807ec12d7c86833fc1` | 20587501, 20961958, 18394578, 21691751, 24030950, 24367272, 24999486, 24967841 |
| 05:01:04 | `1225aed43f3a8e1e.txt` | `1225aed43f3a8e1ed6c26f4c378c41946ebeb9ba3ea65eba7055805ab8a0d648` | 25365221, 26284655, 26484344, 27149384, 23284015, 29686093, 31342511, 32374804 |
| 05:08:25 | `0b005467946a43a5.txt` | `0b005467946a43a52fb90d0a7aeb79f7d3d40b287a5d1bd15189e899e73f22d7` | 25197547 |
| 05:08:31 | `c1a635dc361769d1.txt` | `c1a635dc361769d1b86d6878ec1d411eaade19e0e4db25169dec5ba9bea11c6f` | 25755558 |
| 05:08:55 | `99cd432952506290.txt` | `99cd4329525062900c86a0ba7fae38f0994531f38c404d7044dc5dbd2704683c` | 27006468 |
| 05:10:47 | `1b61c9ca81a90306.txt` | `1b61c9ca81a903068525d499f20a1bf32f73ce4375e3f5624eec7d5e47bcb2a5` | 27058731 |
| 05:11:28 | `f5298a82eaa98cee.txt` | `f5298a82eaa98ceee3086d370b581fcb8e07fd8618e676ca95116fda7d3c7645` | 27241489 |
| 05:11:38 | `eea4f5a345b10976.txt` | `eea4f5a345b10976ed166d004f3eb72c23653878f02cdd15e3f7686bfdb2c754` | 30181712 |
| 05:12:57 | `0e38df3bcb3704e7.txt` | `0e38df3bcb3704e7c165bb344910ff5c33463137f2fb7ca143e17b1e407f122f` | 31127640 |
| 05:15:48 | `6ab84568c859a234.txt` | `6ab84568c859a2340870041830a934795a67cae87010b70b34b0ba60bbf2a491` | 11101505, 11289718, 11278781, 6951964, 2681803, 19210427, 2185686, 1691439 |
| 05:16:18 | `54153a9220c7dc0c.txt` | `54153a9220c7dc0c1ea1d7d61df10d30daf15a04fbb8eefac14dedaed588de18` | 1572549, 8215779, 8504806, 7687567, 172063, 1156058, 1251739, 953853 |
| 05:16:37 | `55b13574b0fa3e4f.txt` | `55b13574b0fa3e4f19b5d3ddfa34565da25484a61607af0f2e122cf0e12fc89a` | 181050, 994043, 592216, 745091, 463575, 210291, 498363, 7255859 |
| 05:16:55 | `b3428083e341ccc9.txt` | `b3428083e341ccc9db8bab3938cd17b18f1a047e4a61a45a999a88cbf720bcdb` | 6816211, 7133602, 7059996, 6877256, 6321017, 6620170 |
| 05:17:42 | `7c48ae7950780fd6.txt` | `7c48ae7950780fd63589a9554aff7a90422b34899ceddcd3d1cd72cad8f53711` | 10219239, 10987356, 10887935, 11034315, 10984545, 10973849 |
| 05:18:30 | `aab7805064e67652.txt` | `aab7805064e67652fa71ea5abb88af462caea9950c02446bed9e62fb24c862d6` | 33898678 |

90 pages.

**Search service, the latest five records per symbol** (section 5),
`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(GENE_PROTEIN:"<symbol>") AND <registered filters>&pageSize=5&resultType=core&sort=FIRST_PDATE_D desc`:

| time | symbol | saved copy | SHA-256 |
|---|---|---|---|
| 05:06:43 | AGA | `5a19ec7bc2504310.txt` | `5a19ec7bc2504310317006bd08d2cbb6d20a18dc9ba4ed49bbe84be6b2fa8658` |
| 05:07:11 | ANG | `2486126591a060b8.txt` | `2486126591a060b8c55a7c2bd0aca2f0c2ab8bbd10fea11b1aaa0dde48756438` |
| 05:07:37 | APC | `2d1d95fb6fcc5d7b.txt` | `2d1d95fb6fcc5d7bbe9934f1742268505c0ab1bc65f306a667d0ad60edab9dfe` |
| 05:07:41 | APP | `ffc61d3287a1c145.txt` | `ffc61d3287a1c1453366937663567deb932ee98bd25961ec1dcb85c7d9ef37e0` |
| 05:08:39 | AR | `ea801b8f8dae98ac.txt` | `ea801b8f8dae98ace6a95c8cdc9b566672bc9d0533e137b6ec1334aed169aa68` |
| 05:09:21 | ASL | `cacdf8c7d645d7c5.txt` | `cacdf8c7d645d7c5a1e35d3e5053f677b899d43726eb4a76164d1aedb746bdff` |
| 05:09:40 | ATM | `4c544382ac80a1fa.txt` | `4c544382ac80a1fa75e83fcc1bbd15725f9b9c99eed078822d26402f5a615d3b` |
| 05:09:54 | CBS | `5eb7a0a123462522.txt` | `5eb7a0a12346252211d16f252c1e30634c516609509c57f9d6b93d48575aa7bb` |
| 05:10:24 | COMP | `c0bfb3b2af077703.txt` | `c0bfb3b2af077703015fc91cccdea32acec9e0bcaecc8ed1331c4682dc518d03` |
| 05:10:59 | CP | `a434ecd1eb772ffa.txt` | `a434ecd1eb772ffa8fc29c75957bb0979fef69cd868b54020df670b30d26dc78` |
| 05:11:19 | DES | `cc93253749a55704.txt` | `cc93253749a55704d436d31a5cbb4ce5dd51aa31573d0d10a33f8aadb7f85aa3` |
| 05:12:13 | ESPN | `8bbb4d808a3f5cd5.txt` | `8bbb4d808a3f5cd5539d10a2f8f1bbd447092c863f740aa53ee95a168a5ff89c` |
| 05:12:43 | FAS | `99e60daf4234452f.txt` | `99e60daf4234452fd34e003fb7af94c889dcc7ddf9d46370e9504a26e656db43` |
| 05:13:37 | FH | `0d5bd15cb63e5e86.txt` | `0d5bd15cb63e5e863f6689893c4e1256048be9a2faffc8690ed1fe584a0c2212` |
| 05:13:54 | GK | `24fe169cb097cef0.txt` | `24fe169cb097cef0dd5e0214f368980635d22d06b04b43482c079b7f0d19b659` |
| 05:14:08 | IDS | `bcfaecc7197d6ab1.txt` | `bcfaecc7197d6ab11b0830db7e3192936f4a0470e5543309715579edfc3dce28` |
| 05:14:26 | KL | `08ce6c733ac99193.txt` | `08ce6c733ac991936b94eeb830227477b22552214cd304a13ea47402abf8bc51` |
| 05:14:47 | MAG | `9a511a1d4358ce0b.txt` | `9a511a1d4358ce0b9579ccd6cda70dfd103590f72f00094dad1b9d4015112423` |
| 05:15:10 | MET | `af5f63acea4e1622.txt` | `af5f63acea4e16228024d8c6dab84c4e2db4766621bd3735abb077b68d27e5a4` |
| 05:15:28 | MUSK | `206d137d0fe12a19.txt` | `206d137d0fe12a1901d292b5dd83b3506e4d6e923c25ac0356cad02a1d053b29` |
| 05:15:48 | NDP | `9e40247abaf3c683.txt` | `9e40247abaf3c6839870c6b4ba4fa6126e3cf47dbbe23e62c002f898edb767ca` |
| 05:15:56 | POLE | `889c25a70c42f4d2.txt` | `889c25a70c42f4d2f968ccc98ead8a88bf81a6e427456490d564ce37d0d58423` |
| 05:16:05 | POR | `5679664210163e30.txt` | `5679664210163e302f7867a381cfc1f0c4b712550cf9ca7a42c37c03ba0ff4b6` |
| 05:16:22 | PTS | `7900f98c3b964128.txt` | `7900f98c3b9641284a99ecd7677a592e1d5318ae482c2a5c39a1684898651b14` |
| 05:16:35 | REL | `04b5c10bc15d14d6.txt` | `04b5c10bc15d14d679d4a865803df0201ede4528727f7a152f0501a943094040` |
| 05:17:02 | SET | `7af3433e5b014fd8.txt` | `7af3433e5b014fd8fc1d5ab2db627be0c617ad778ed3ac9b0126008ff2b9f72a` |
| 05:17:44 | SKI | `806dd0f8ea8b746b.txt` | `806dd0f8ea8b746ba8ebcbbb465fbc7b6f763b4a885b66dafcf234681e6ce680` |
| 05:18:14 | SON | `233b502f5a1e2af7.txt` | `233b502f5a1e2af78aaf25836efbc9567e657cbd5a4415cdaadf4d4100e92875` |
| 05:18:20 | STAR | `0a3e736739b31108.txt` | `0a3e736739b311089ea1d1b47374b4c9c86d11b0aa14106b83d6cecbdad0e13f` |
| 05:18:24 | STS | `6474f335cf37b6e0.txt` | `6474f335cf37b6e02a519476377fcf2b9d7d4253ed9a403dc3e4da9d7433ee0f` |
| 05:18:28 | XK | `d118f215369dc876.txt` | `d118f215369dc876deef187c6e994568193fc5eaf53700fcdf5818f92b3dacb8` |
| 05:18:42 | SI | `b7bd4a1867fd1cd5.txt` | `b7bd4a1867fd1cd50deb39680e911192e4c0b10439d6757f5ad0ec2899e4fedc` |
| 05:18:50 | SMS | `8b0728d4b8164aba.txt` | `8b0728d4b8164aba3093a852f9f0ae6aac5a7baebc8d559f4af3b2d43bfaa607` |
| 05:19:11 | PC | `18a58d7f6027317f.txt` | `18a58d7f6027317f32d8ff0579b9a6f79203ffd28f3d1f07cafda7d72e974bc8` |
| 05:19:25 | GAN | `766c2794b3767ee6.txt` | `766c2794b3767ee6c59a5266fc038159cfd34be3a211af78f292e684fb77642f` |
| 05:20:28 | TRIO | `e062abd20f47b1f3.txt` | `e062abd20f47b1f30ffac2de031f0a0c662cb595633650dd4c92a77ed968e383` |
| 05:21:13 | BLM | `b20a178fcb054333.txt` | `b20a178fcb054333821ea68c179d6f891d910183a317e109af8129a54b5b0a82` |
| 05:21:25 | KIT | `6191d72d618547b8.txt` | `6191d72d618547b8a78712deacea456b9e7086d868cd32cfc1597d1fcf2f022c` |
| 05:21:35 | OTC | `2c5fcfecd837893b.txt` | `2c5fcfecd837893bfbf0398a40e48dd7c14590f96612d3d755cb3a59e63fd552` |
| 05:21:53 | CAT | `05b34f59ad348bd2.txt` | `05b34f59ad348bd24f9103d3f60ebfdf4de39b7d34d25ee488db751df2fab853` |
| 05:23:00 | RET | `2ef3beeaed19e82b.txt` | `2ef3beeaed19e82b85857e7316447316be2f8cd8e1bb50230ecfd07fec73801f` |
| 05:23:10 | TAT | `434113b157f2f9ff.txt` | `434113b157f2f9ff67bdaca933d48341cdf643867f1c13901b2d0fa1b0b05649` |
| 05:23:37 | TH | `a0340f48218ca478.txt` | `a0340f48218ca4785d94d04159d8c92e289dd2b5d7093c5589fc3fefc7e9afa2` |
| 05:23:46 | HELLS | `3d896e10ba94443b.txt` | `3d896e10ba94443bd01cc0f2dd4fcfc15a980f7dd868e0a07a1c12d9008e3454` |

44 pages. The three count requests for WAS are in section 4.
