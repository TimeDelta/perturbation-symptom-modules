# The 117 HGNC synonym terms added to item 38(g)'s held-back genes: gene, disease or shared name (25 December 2026)

A research pass on Fable 5.2, started by the session of 25 December 2026. It classifies terms and rules on nothing.
Its progress log is `hgnc_synonym_terms_2026-12-25.progress.md` beside this file.

## 1. What was asked

Item 38(g) of `docs/preregistration.md` counts literature per endpoint with a Europe PMC query over title and
abstract. Its pin `[P 21]` searches 54 genes by approved name alone. The repair on branch
`claude/study-volume-synonyms-2026-12-25` (commit `a5be0f79`, not on `main`) adds each symbol's HGNC `alias_name` and
`prev_name` as further title-and-abstract terms: 117 terms over 46 symbols. HGNC's two fields hold disease names as
well as protein names. Shown three measured cases and asked whether the disease-derived terms should be dropped before
the counts are used, the owner answered "Yes" (25 December 2026, as the session's brief reports it).

The task: for each of the 117 terms, one verdict.

- `gene_or_product`: a title or abstract using the phrase most likely means this gene or its product.
- `disease_or_phenotype`: it most likely means a disease, phenotype or syndrome. The owner's ruling covers these.
- `shared_or_generic_name`: it most likely means another gene, or an enzyme activity or protein class that is not
  this gene in particular. The session added this verdict during the pass, after counting every term alone. The owner
  has not ruled on it, so these drops are listed as a separate group.
- `undetermined`.

The test for both rejecting verdicts is the one the brief sets: which meaning a title or abstract using the phrase is
more likely to carry. A count shows what a verdict costs and does not decide it.

## 2. Sources and how each was read

| Source | What it gave | How read |
|---|---|---|
| HGNC complete set, archive file of 2 October 2026, `data/raw/hgnc/hgnc_complete_set.txt` | approved name, `alias_name`, `prev_name`, UniProt accession per symbol | in the working tree; sha256 `2b4224ea847df2fc6982f5b2a52804c5d92fbb8810b134afb636f6029452dc03`, equal to the pin at line 305 of `scripts/fetch_raw_sources.sh` |
| UniProtKB entries of the 46 accessions | recommended and alternative protein names, EC numbers, disease comments with their MIM numbers | `experiments/read_public_page.py`, `rest.uniprot.org/uniprotkb/<accession>.json?fields=protein_name,gene_names,cc_disease`, 25 December 2026 06:25 to 06:29 UTC, all status 200; saved pages with SHA-256 in the session scratchpad, `hgnc_terms/pages/`, index `hgnc_terms/uniprot_fetch.log` |
| SNOMED CT International | whether a phrase is a disorder term | the SNOMED CT connector's term search, branch MAIN, 25 December 2026; concept ids in section 4 |
| Europe PMC REST search | each term's count alone, and the words around the phrase in sampled titles and abstracts | `www.ebi.ac.uk/europepmc/webservices/rest/search`, one request a second, backoff on 429, 500 and 503; robots file of `www.ebi.ac.uk` read first (sha256 `7323e61e8b2366dd673a609e50b7541d1f4bc05ab17cc69f6d563e450b470845`, no rule on the REST path); scripts and outputs in the scratchpad, `hgnc_terms/count_terms.py`, `term_counts.jsonl`, `contexts.py`, `contexts.jsonl`, `cnt.py`, `subcounts.jsonl` |

Licences, for the session to verify on Opus where a value is relied on: UniProt (names and disease comments are quoted
here as evidence for a verdict), SNOMED CT International (concept ids and term strings are quoted) and Europe PMC
(counts and short word windows from abstracts). `docs/data_sources.md` may already hold rows for some of them; this
pass did not check and verified none.

Not used: OMIM directly (UniProt's disease comments carry the MIM numbers), NCBI Gene and GeneCards (UniProt and HGNC
answered every term; no term was left needing them).

The scratchpad is not durable. What a verdict rests on is copied into this report: the HGNC field, the UniProt name
or disease comment, the SNOMED CT concept, the count, and the sub-counts and context tallies, in the table of section 4.

## 3. Method

1. Each term is located in HGNC's `alias_name` or `prev_name` for its symbol (all 117 are found).
2. It is compared with the UniProt entry's protein names and with the diseases UniProt ties to the gene.
3. A disease-shaped term is looked up in SNOMED CT.
4. Each term is counted alone in item 38(g)'s query form, with the ceiling 2026-12-20. All 117 counts equal the
   session's `term_counts_2026-12-20.json`; 36 are zero.
5. Titles and abstracts are sampled and the four words before and after each occurrence of the phrase are tallied.
   A term with more than 100 records is sampled from the first-publication years 2000, 2012 and 2023, so that the
   sample is not ordered by relevance; a smaller term is sampled in the service's default order. The first 12 terms
   were sampled at up to 100 or 50 records a window, the rest at 25, because the service answered full records slowly. 42
   terms were sampled before the pass stopped the run; they are the terms with most records and the borderline ones.
   The word that follows the phrase separates the readings: "gene", "protein", "kinase", a symbol in brackets on one
   side; "patients", "syndrome", a full stop on the other.
6. For the borderline terms the same question is put as exact counts: the phrase extended by its next word
   ("adenomatous polyposis coli gene"), or ANDed with a marker word (the phrase AND "klotho"), in item 38(g)'s query
   form. These counts cover every record, not a sample, and the verdicts rest on them first. 149 such counts were
   taken.
7. For an enzyme activity or a class name, one further reading is used: a record that carries the added term and also
   the approved name is counted already, so the term adds to the symbol only the records that lack the approved
   name. If those are mostly another gene's, the term is `shared_or_generic_name` even where the name is in UniProt
   for this protein.

Europe PMC drops punctuation inside a quoted phrase, so a bracketed HGNC name is searched as its bare word sequence:
"ceruloplasmin (ferroxidase)" is the phrase "ceruloplasmin ferroxidase". A phrase is also matched inside a longer
name: "Wiskott-Aldrich syndrome" is matched by "Wiskott-Aldrich syndrome protein". This is why a disease phrase can
return some gene literature and why steps 5 and 6 are needed for the borderline terms.

A zero-count term gets its verdict from steps 1 to 3 alone; its verdict changes no count.

## 4. Verdicts for the 117 terms

Counts are records for the term alone in item 38(g)'s query form, ceiling 2026-12-20, measured 25 December 2026 on
Europe PMC's live index; each equals the session's count. "prev" and "alias" are HGNC's `prev_name` and `alias_name`.
UniProt accessions are those HGNC gives the symbol. Sub-counts in the reasons are in the same query form.

Totals: `gene_or_product` 78, `disease_or_phenotype` 24, `shared_or_generic_name` 15, `undetermined` 0.

| Symbol | Term | HGNC field | Records | Verdict | Reason and source |
|---|---|---|---:|---|---|
| AGA | glycosylasparaginase | alias | 70 | `gene_or_product` | UniProt P20933 alternative name "Glycosylasparaginase"; contexts: the enzyme (human and Flavobacterium) |
| AGA | N(4)-(beta-N-acetylglucosaminyl)-L-asparaginase | alias | 0 | `gene_or_product` | UniProt P20933 recommended name |
| ANG | ribonuclease A family member 5 | alias | 0 | `gene_or_product` | UniProt P03950 "Ribonuclease 5"; HGNC alias |
| ANG | Homo sapiens epididymis luminal protein 168 | alias | 0 | `gene_or_product` | HGNC alias_name only (not among UniProt names); a clone-derived protein name |
| ANG | angiogenin, ribonuclease, RNase A family, 5 | prev | 2 | `gene_or_product` | HGNC prev_name; both records are gene lists naming ANG |
| APC | protein phosphatase 1, regulatory subunit 46 | alias | 0 | `gene_or_product` | HGNC alias_name (the PPP1R46 naming); single source |
| APC | APC regulator of WNT signaling pathway | prev | 14 | `gene_or_product` | HGNC prev_name; contexts are gene lists naming APC |
| APC | adenomatosis polyposis coli | prev | 80 | `gene_or_product` | followed by "(APC)" 45, "gene" 9, "protein(s)" 5 of 92 occurrences; 8 are "adenomatosis polyposis coli down-regulated 1" (APCDD1, another gene) |
| APC | adenomatous polyposis coli | prev | 3,504 | `gene_or_product` | BORDERLINE, went gene. UniProt P25054 "Adenomatous polyposis coli protein"; SNOMED CT also has the phrase as a synonym of Familial adenomatous polyposis (72900001). Of 3,504 records: followed by "(APC)" 2,270, "gene" 420, "protein" 127, "tumor suppressor" 63; "familial adenomatous polyposis coli" 186 (5%) |
| APC | APC, WNT signaling pathway regulator | prev | 3 | `gene_or_product` | HGNC prev_name; gene lists |
| APP | peptidase nexin-II | alias | 0 | `gene_or_product` | UniProt P05067 "Protease nexin-II"; HGNC alias |
| APP | Alzheimer disease | prev | 20,406 | `disease_or_phenotype` | SNOMED CT 26929004 (synonym "Alzheimer disease"); UniProt disease comment Alzheimer disease 1 (MIM 104300). HGNC lists it as a prev_name. Of 20,406 records 1,206 (6%) also name the amyloid precursor protein; none continue "amyloid A4 protein" |
| APP | amyloid beta (A4) precursor protein | prev | 34 | `gene_or_product` | UniProt "Amyloid-beta (A4) precursor protein"; followed by "(APP)" 16 of 38 |
| AR | testicular feminization | alias | 870 | `disease_or_phenotype` | SNOMED CT 12313004 Androgen resistance syndrome (synonym "Testicular feminization syndrome"); followed by "syndrome" 14 of 19; 142 of 870 records name the androgen receptor; includes the mouse Tfm mutation (58) |
| AR | Kennedy disease | alias | 130 | `disease_or_phenotype` | SNOMED CT 230253001 Bulbospinal neuronopathy (synonym "Kennedy syndrome"); UniProt disease comment SMAX1 (MIM 313200) |
| AR | dihydrotestosterone receptor | prev | 73 | `gene_or_product` | UniProt P10275 alternative name "Dihydrotestosterone receptor"; contexts: "[5 alpha-]dihydrotestosterone receptor complex(es)" |
| AR | spinal and bulbar muscular atrophy | prev | 676 | `disease_or_phenotype` | UniProt disease comment "Spinal and bulbar muscular atrophy X-linked 1" (MIM 313200); followed by "(SBMA)" 42 of 93; 402 of 676 records also name the androgen receptor, which the approved name already counts |
| ATM | TEL1, telomere maintenance 1, homolog (S. cerevisiae) | alias | 0 | `gene_or_product` | HGNC alias_name, an orthology name for this gene |
| ATM | ataxia telangiectasia mutated (includes complementation groups A, C and D) | prev | 0 | `gene_or_product` | HGNC prev_name of the gene |
| ATM | ataxia telangiectasia mutated | prev | 3,797 | `gene_or_product` | BORDERLINE in form only. UniProt Q13315 alternative name "Ataxia telangiectasia mutated"; SNOMED CT has no such term (0 hits). Of 3,797 records: followed by "(ATM)" 2,384, "kinase" 232, "gene" 167, "protein" 153. Leak: "ataxia telangiectasia mutated and Rad3-related" 244 (6%), which is ATR |
| BLM | Bloom syndrome | prev | 734 | `disease_or_phenotype` | SNOMED CT 4434006; UniProt disease comment Bloom syndrome (MIM 210900); the protein name is "Bloom syndrome protein". Of 734 records: followed by "protein" 76, "helicase" 66, "gene" 22, "(BLM)" 25, at most 189 (26%) |
| BLM | Bloom syndrome RecQ like helicase | prev | 2 | `gene_or_product` | HGNC prev_name of the gene; the phrase includes the helicase |
| CBS | cystathionine-beta-synthase | prev | 1,355 | `gene_or_product` | spelling variant of the approved name; UniProt P35520 recommended name; EC 4.2.1.22, one human gene. Leak: "... domain" 17 and "... domains" 17 of 1,355 (CBS domains of other proteins) |
| COMP | thrombospondin-5 | alias | 38 | `gene_or_product` | UniProt P49747 alternative name "Thrombospondin-5" |
| COMP | multiple epiphyseal dysplasia | alias | 443 | `disease_or_phenotype` | SNOMED CT 59708000; UniProt disease comment Multiple epiphyseal dysplasia 1 (MIM 132400); 129 of 443 records name COMP; UniProt and SNOMED CT number the disease by type, that of COMP being type 1 |
| COMP | cartilage oligomeric matrix protein (pseudoachondroplasia, epiphyseal dysplasia 1, multiple) | prev | 0 | `gene_or_product` | HGNC prev_name; the searched word sequence begins with the protein name, so any match names the protein |
| CP | ferroxidase | alias | 1,175 | `shared_or_generic_name` | BORDERLINE, went shared. UniProt P00450 "Ferroxidase ceruloplasmin", EC 1.16.3.1, an activity also of ferritin H chain (FTH1), hephaestin (HEPH) and yeast Fet3. Of 1,175 records: with ceruloplasmin 472 (40%), with ferritin 456 (39%), hephaestin 78, Fet3/yeast/multicopper 151. The 703 records without "ceruloplasmin" are all the term adds to CP, and they are mostly ferritin literature ("ferroxidase center/site") |
| CP | caeruloplasmin | alias | 524 | `gene_or_product` | British spelling of the approved name |
| CP | ceruloplasmin (ferroxidase) | prev | 66 | `gene_or_product` | searched as "ceruloplasmin ferroxidase", which names ceruloplasmin ("ceruloplasmin ferroxidase activity") |
| DES | intermediate filament protein | alias | 1,796 | `shared_or_generic_name` | a protein class. Of 1,796 records: with desmin 282 (16%), vimentin 685, GFAP 311, nestin 284, keratin 273. Mostly returns vimentin literature |
| DES | cardiomyopathy, dilated 1I | alias | 0 | `disease_or_phenotype` | UniProt disease comment "Cardiomyopathy, dilated, 1I" (MIM 604765) |
| ESPN | deafness, autosomal recessive 36 | prev | 0 | `disease_or_phenotype` | UniProt disease comment "Deafness, autosomal recessive, 36" (MIM 609006); a disease-locus name (DFNB36) |
| FAS | TNF receptor superfamily member 6 | alias | 21 | `gene_or_product` | UniProt P25445 recommended name "Tumor necrosis factor receptor superfamily member 6"; 19 of 21 name Fas or CD95; no "member 6B" match |
| FAS | tumor necrosis factor receptor superfamily, member 6 | prev | 29 | `gene_or_product` | UniProt recommended name |
| FAS | Fas (TNF receptor superfamily, member 6) | prev | 5 | `gene_or_product` | HGNC prev_name; gene lists naming FAS |
| FH | fumarase hydratase | alias | 8 | `gene_or_product` | HGNC alias_name, a variant of the approved name; the 8 records concern FH |
| FH | fumarase | alias | 997 | `gene_or_product` | BORDERLINE, went gene. UniProt P07954 alternative name "Fumarase"; EC 4.2.1.2, which one human gene encodes. Of 997 records 53 also say "fumarate hydratase" and 151 carry a human or clinical marker; the rest is the same enzyme in other species (bacteria, yeast, plants), not another human gene |
| GALE | short chain dehydrogenase/reductase family 1E, member 1 | alias | 0 | `gene_or_product` | HGNC alias_name (the SDR1E1 naming); single source |
| GALE | UDP-glucose 4-epimerase | alias | 186 | `gene_or_product` | UniProt Q14376 recommended name; EC 5.1.3.2, one human gene; 61 of 186 carry a human marker, the rest is the enzyme in other species |
| GALE | galactose-4-epimerase, UDP- | prev | 4 | `gene_or_product` | HGNC prev_name; searched as "galactose 4 epimerase UDP" |
| GAN | kelch-like family member 16 | alias | 0 | `gene_or_product` | UniProt Q9H2C0 alternative name "Kelch-like protein 16" |
| GAN | giant axonal neuropathy (gigaxonin) | prev | 0 | `gene_or_product` | HGNC prev_name; the searched word sequence ends in "gigaxonin", so any match names the product. The disease phrase alone (SNOMED CT 128207002) is not what is searched |
| HELLS | SWI/SNF2-related, matrix-associated, actin-dependent regulator of chromatin, subfamily A, member 6 | alias | 2 | `gene_or_product` | UniProt Q9NRZ9 alternative name (SMARCA6) |
| HELLS | proliferation-associated SNF2-like protein | alias | 0 | `gene_or_product` | UniProt alternative name |
| HELLS | Senescence Associated Long Non-coding RNA | alias | 4 | `shared_or_generic_name` | names the lncRNA SALNR, a transcript at the HELLS locus and not the helicase (title: "Lost in HELLS: Disentangling the mystery of SALNR existence"); of 4 records, 2 name SALNR, 1 another lncRNA and 1 uses the phrase generically. HGNC alias_name only |
| IDS | Hunter syndrome | alias | 693 | `disease_or_phenotype` | SNOMED CT 70737009 Mucopolysaccharidosis type II (synonym "Hunter syndrome"); UniProt disease comment MPS2 (MIM 309900); 314 of 693 records also name the enzyme or IDS |
| INS | insulin-dependent diabetes mellitus 2 | prev | 15 | `disease_or_phenotype` | a disease-susceptibility locus name (IDDM2); UniProt disease comment "Type 1 diabetes mellitus 2" (MIM 125852); the 15 records are diabetes papers, one on the locus |
| KIT | mast/stem cell growth factor receptor Kit | alias | 42 | `gene_or_product` | UniProt P10721 recommended name |
| KIT | piebald trait | prev | 14 | `disease_or_phenotype` | UniProt disease comment Piebald trait (MIM 172800); the protein name is "Piebald trait protein", which no record uses (0) |
| KIT | v-kit Hardy-Zuckerman 4 feline sarcoma viral oncogene homolog | prev | 37 | `gene_or_product` | UniProt alternative name; former approved name |
| KL | beta-glucuronidase | alias | 9,512 | `shared_or_generic_name` | UniProt Q9UEF7 gives klotho EC 3.2.1.31, but of 9,512 records 12 (0.1%) name klotho. The phrase returns GUSB (lysosomal enzyme, mucopolysaccharidosis VII: 1,688 with those markers), the bacterial GUS reporter (2,252 with GUS, GUSB or "reporter") and glucuronide hydrolysis (916) |
| KL | alpha-klotho | alias | 129 | `gene_or_product` | the usual name of the product in the literature; HGNC alias_name; 129 records |
| LYN | v-yes-1 Yamaguchi sarcoma viral related oncogene homolog | prev | 5 | `gene_or_product` | UniProt P07948 alternative name |
| MAG | sialic acid binding Ig-like lectin 4A | alias | 0 | `gene_or_product` | UniProt P20916 alternative name "Siglec-4a" |
| MAX | MYC associated factor X | prev | 86 | `gene_or_product` | UniProt P61244 alternative name |
| MAX | MAX protein | prev | 108 | `gene_or_product` | UniProt recommended name "Protein max"; 82 of 108 records also name Myc or Mad. Leak: "Glycine max protein" (soybean) 9 |
| MET | hepatocyte growth factor receptor | alias | 725 | `gene_or_product` | UniProt P08581 recommended name |
| MET | met proto-oncogene | prev | 527 | `gene_or_product` | former approved name; UniProt "Proto-oncogene c-Met"; 304 of 527 also carry HGF or c-Met markers |
| MUSK | muscle, skeletal, receptor tyrosine kinase | prev | 10 | `gene_or_product` | UniProt O15146 recommended name |
| NDP | exudative vitreoretinopathy 2 (X-linked) | prev | 0 | `disease_or_phenotype` | UniProt disease comment "Vitreoretinopathy, exudative 2" (MIM 305390) |
| NDP | Norrie disease (pseudoglioma) | prev | 17 | `gene_or_product` | BORDERLINE, went gene. Searched as "Norrie disease pseudoglioma", which the 17 records use as the gene's name ("Norrie disease pseudoglioma (NDP) gene"). The bare disease name (SNOMED CT 15228007) would not match without "pseudoglioma" following |
| NHS | Nance-Horan syndrome (congenital cataracts and dental anomalies) | prev | 0 | `disease_or_phenotype` | SNOMED CT 445257004; UniProt disease comment Nance-Horan syndrome (MIM 302350) |
| NSF | N-ethylmaleimide-sensitive factor-like protein | alias | 0 | `gene_or_product` | HGNC alias_name only; no record. Any match would also match the term below |
| NSF | N-ethylmaleimide-sensitive factor | prev | 1,797 | `shared_or_generic_name` | BORDERLINE, went shared, against the note in commit a5be0f79. HGNC prev_name and this gene's own historical name; UniProt P46459 has "N-ethylmaleimide-sensitive fusion protein". Of 1,797 records, 1,241 (69%) continue "... attachment protein", 1,151 of them "... attachment protein receptor(s)": the written-out SNAP and SNARE, which are other genes (NAPA, NAPB, NAPG; the SNARE proteins). 283 continue "(NSF)". Sampled: preceded by "soluble" 71 of 92 |
| NSF | N-ethylmaleimide sensitive factor | prev | 1,797 | `shared_or_generic_name` | the same word sequence as the term above once the hyphen is dropped; same 1,797 records |
| OTC | ornithine transcarbamylase deficiency | alias | 772 | `disease_or_phenotype` | SNOMED CT 80908008 (synonym "Ornithine transcarbamylase deficiency"); UniProt disease comment OTCD (MIM 311250). Every match also matches the approved name "ornithine transcarbamylase", so dropping it changes no count |
| OTC | ornithine carbamoyltransferase | prev | 595 | `gene_or_product` | UniProt P00480 alternative name; EC 2.1.3.3, one human gene; contexts: the enzyme (serum OCT, deficiency 58, bacterial orthologues) |
| POLE | DNA polymerase epsilon catalytic subunit A | alias | 16 | `gene_or_product` | UniProt Q07864 recommended name |
| POLE | polymerase (DNA directed), epsilon | prev | 1 | `gene_or_product` | HGNC prev_name |
| POLE | polymerase (DNA) epsilon, catalytic subunit | prev | 0 | `gene_or_product` | HGNC prev_name |
| POR | NADPH--hemoprotein reductase | alias | 0 | `gene_or_product` | HGNC alias_name; the enzyme name of EC 1.6.2.4, the EC number UniProt P16435 gives (the EC list itself was not read) |
| POR | P450 (cytochrome) oxidoreductase | prev | 10 | `gene_or_product` | HGNC prev_name; records name the POR gene |
| REL | v-rel avian reticuloendotheliosis viral oncogene homolog | prev | 31 | `shared_or_generic_name` | HGNC prev_name of this gene, but all 31 records continue "... homolog A", the former name of RELA ("... homolog B", RELB, 2). The term returns RELA records and none that is REL alone |
| RET | cadherin-related family member 16 | alias | 0 | `gene_or_product` | HGNC alias_name (CDHR16); UniProt P07949 has "Cadherin family member 12", so the two sources differ on the number; no record either way |
| RET | RET receptor tyrosine kinase | alias | 230 | `gene_or_product` | names the product |
| RET | rearranged during transfection | alias | 841 | `gene_or_product` | the expansion of the symbol; 772 of 841 records also carry RET; followed by "(RET)" 34, "proto-oncogene" 10 of 78 |
| RET | multiple endocrine neoplasia and medullary thyroid carcinoma 1 | prev | 0 | `disease_or_phenotype` | HGNC prev_name from the disease loci; UniProt disease comments MEN2A (MIM 171400), MTC (MIM 155240) |
| RET | Hirschsprung disease 1 | prev | 5 | `disease_or_phenotype` | UniProt disease comment Hirschsprung disease 1 (MIM 142623); SNOMED CT 204739008 for the disease; the 5 records are surgical papers |
| SET | protein phosphatase type 2A inhibitor | alias | 3 | `shared_or_generic_name` | the 3 records are about small-molecule inhibitors (norcantharidin among them), not I2PP2A; UniProt Q01105 has "Phosphatase 2A inhibitor I2PP2A" |
| SET | Template-Activating Factor-I | alias | 26 | `gene_or_product` | UniProt alternative name "Template-activating factor I"; titles name TAF-I |
| SET | chromatin remodelling factor | alias | 78 | `shared_or_generic_name` | a class; of 78 records none names SET, TAF-I or I2PP2A; contexts: BRG1, ATRX, PICKLE, RSF1 |
| SET | HLA-DR-associated protein II | alias | 0 | `gene_or_product` | UniProt alternative name |
| SET | inhibitor of granzyme A-activated DNase | alias | 0 | `gene_or_product` | UniProt alternative name |
| SET | SET translocation (myeloid leukemia-associated) | prev | 1 | `gene_or_product` | HGNC prev_name of the gene |
| SHH | SHH signaling molecule | alias | 7 | `gene_or_product` | contains the symbol; the 7 records concern sonic hedgehog signalling ("Shh signaling molecules") |
| SHH | sonic hedgehog (Drosophila) homolog | prev | 0 | `gene_or_product` | HGNC prev_name |
| SI | Oligosaccharide alpha-1,6-glucosidase | alias | 0 | `shared_or_generic_name` | an activity name (EC 3.2.1.10), judged with the next row; no record |
| SI | Oligo-1,6-glucosidase | alias | 63 | `shared_or_generic_name` | the enzyme name of EC 3.2.1.10, the number UniProt P14410 gives the isomaltase subunit; of 63 records 10 name sucrase or isomaltase and 36 carry a bacterial marker (Bacillus thermoglucosidasius, B. cereus). Mostly returns the bacterial enzyme, which is not an orthologue of SI |
| SI | alpha-glucosidase | alias | 4,540 | `shared_or_generic_name` | an activity several human genes carry (GAA and MGAM among them; see the caveat in section 8). Of 4,540 records: with "sucrase" 144 (3%); "alpha-glucosidase inhibitor(s)/inhibitory/inhibition" 1,776; "acid alpha-glucosidase" 847 (GAA, Pompe disease). Mostly returns the inhibitor (antidiabetic) literature, then GAA |
| SI | Alpha-methylglucosidase | alias | 2 | `shared_or_generic_name` | the 2 records are on the yeast enzyme (MAL genes) |
| SI | sucrase-isomaltase (alpha-glucosidase) | prev | 0 | `gene_or_product` | HGNC prev_name; the searched word sequence begins with "sucrase isomaltase" |
| SKI | Sloan-Kettering Institute proto-oncogene | alias | 6 | `gene_or_product` | the expansion of the symbol; titles on Ski and SnoN |
| SKI | v-ski avian sarcoma viral oncogene homolog | prev | 2 | `gene_or_product` | HGNC prev_name |
| SMS | Snyder-Robinson X-linked mental retardation syndrome | prev | 0 | `disease_or_phenotype` | SNOMED CT 702416008 Snyder-Robinson syndrome; UniProt disease comment MRXSSR (MIM 309583) |
| SON | NRE-binding protein | alias | 11 | `shared_or_generic_name` | UniProt P18583 has "NRE-binding protein", but of 11 records 3 name SON, NREBP or hepatitis B; the others are proteins binding other negative regulatory elements (IL-2 receptor alpha, COMP, mouse mammary tumor virus) |
| SON | negative regulatory element-binding protein | alias | 3 | `gene_or_product` | UniProt alternative name; 2 of 3 records are on NREBP/SON, 1 is on another element. Weak either way |
| SON | Bax antagonist selected in Saccharomyces 1 | alias | 0 | `gene_or_product` | UniProt alternative name |
| SON | SON DNA binding protein | prev | 5 | `gene_or_product` | former approved name |
| STAR | StAR related lipid transfer (START) domain containing 1 | alias | 0 | `gene_or_product` | UniProt P49675 "START domain-containing protein 1" (STARD1) |
| STAR | steroidogenic acute regulator | prev | 26 | `gene_or_product` | 18 of 26 records carry StAR or steroidogenesis markers; 9 continue "... protein". Leak: 5 are on STARD4 and other START-domain genes ("steroidogenic acute regulator-related lipid transfer") |
| STS | arylsulfatase C | alias | 65 | `gene_or_product` | UniProt P08842 alternative name; 37 of 65 also name steroid sulfatase or ichthyosis |
| STS | steryl-sulfatase | alias | 12 | `gene_or_product` | UniProt recommended name |
| STS | steroid sulfatase (microsomal), arylsulfatase C, isozyme S | prev | 0 | `gene_or_product` | HGNC prev_name |
| STS | steroid sulfatase (microsomal), isozyme S | prev | 0 | `gene_or_product` | HGNC prev_name |
| TH | tyrosine 3-monooxygenase | alias | 294 | `shared_or_generic_name` | BORDERLINE, went shared. UniProt P07101 recommended name and EC 1.14.16.2, one human gene. But of 294 records 143 (49%) continue "/tryptophan 5-monooxygenase activation protein", the written-out name of the 14-3-3 genes (YWHAZ, YWHAE, YWHAB and others); 59 also say "tyrosine hydroxylase" and are counted already, 92 are neither. Of the 235 records the term adds to TH, 143 (61%) are 14-3-3 |
| TRIO | triple functional domain (PTPRF interacting) | prev | 1 | `gene_or_product` | HGNC prev_name; UniProt O75962 "Triple functional domain protein" |
| WAS | eczema-thrombocytopenia | alias | 31 | `disease_or_phenotype` | a historical name of the syndrome; the 31 records are Wiskott-Aldrich syndrome case reports. No SNOMED CT term for the exact string |
| WAS | thrombocytopenia 1 (X-linked) | prev | 0 | `disease_or_phenotype` | UniProt disease comment Thrombocytopenia 1 (MIM 313900) |
| WAS | Wiskott-Aldrich syndrome (eczema-thrombocytopenia) | prev | 0 | `disease_or_phenotype` | the disease name with its historical synonym |
| WAS | Wiskott-Aldrich syndrome | prev | 2,490 | `disease_or_phenotype` | SNOMED CT 36070007; UniProt disease comment (MIM 301000). Of 2,490 records 1,104 (44%) continue "... protein"; of those, "neural Wiskott-Aldrich syndrome protein" 181 is N-WASP (WASL) and "... protein family" 109 is WAVE (WASF1-3). Disease reading in the majority; a quarter of the protein share is other genes |
| XK | Kx antigen | alias | 30 | `gene_or_product` | UniProt P51811 alternative name; the antigen the protein carries |
| XK | McLeod syndrome | alias | 202 | `disease_or_phenotype` | SNOMED CT 234411007 and 724172004; UniProt disease comment (MIM 300842); 95 of 202 records carry XK |
| XK | Kell blood group precursor (McLeod phenotype) | prev | 0 | `gene_or_product` | HGNC prev_name; the searched word sequence begins "Kell blood group precursor", a product name, so any match names it |
| XK | XK, Kell blood group complex subunit (McLeod syndrome) | prev | 0 | `gene_or_product` | HGNC prev_name; begins with the symbol and product name |
| XK | neuroacanthocytosis | prev | 218 | `disease_or_phenotype` | a syndrome group; SNOMED CT 724172004 McLeod neuroacanthocytosis syndrome. Of 218 records 80 carry XK or McLeod and 70 carry VPS13A or chorea-acanthocytosis, another gene's disease |
| XK | neurocanthocytosis | prev | 1 | `disease_or_phenotype` | misspelling of the term above; 1 record |
| XK | X-linked Kx blood group | prev | 4 | `gene_or_product` | the opening of the approved name; the 4 records name XK |

## 5. What the drops cost, by symbol

Records are for each term alone and overlap within a symbol, so they do not sum to the change in a symbol's count; the
session's recount gives that.

| Symbol | Dropped as disease or phenotype (records) | Dropped as shared or generic (records) | Added terms kept | Kept terms with records |
|---|---|---|---:|---:|
| APP | Alzheimer disease (20,406) | - | 2 | 1 |
| AR | testicular feminization (870); Kennedy disease (130); spinal and bulbar muscular atrophy (676) | - | 1 | 1 |
| BLM | Bloom syndrome (734) | - | 1 | 1 |
| COMP | multiple epiphyseal dysplasia (443) | - | 2 | 1 |
| CP | - | ferroxidase (1,175) | 2 | 2 |
| DES | cardiomyopathy, dilated 1I (0) | intermediate filament protein (1,796) | 0 | 0 |
| ESPN | deafness, autosomal recessive 36 (0) | - | 0 | 0 |
| HELLS | - | Senescence Associated Long Non-coding RNA (4) | 2 | 1 |
| IDS | Hunter syndrome (693) | - | 0 | 0 |
| INS | insulin-dependent diabetes mellitus 2 (15) | - | 0 | 0 |
| KIT | piebald trait (14) | - | 2 | 2 |
| KL | - | beta-glucuronidase (9,512) | 1 | 1 |
| NDP | exudative vitreoretinopathy 2 (X-linked) (0) | - | 1 | 1 |
| NHS | Nance-Horan syndrome (congenital cataracts and dental anomalies) (0) | - | 0 | 0 |
| NSF | - | N-ethylmaleimide-sensitive factor (1,797); N-ethylmaleimide sensitive factor (1,797) | 1 | 0 |
| OTC | ornithine transcarbamylase deficiency (772) | - | 1 | 1 |
| REL | - | v-rel avian reticuloendotheliosis viral oncogene homolog (31) | 0 | 0 |
| RET | multiple endocrine neoplasia and medullary thyroid carcinoma 1 (0); Hirschsprung disease 1 (5) | - | 3 | 2 |
| SET | - | protein phosphatase type 2A inhibitor (3); chromatin remodelling factor (78) | 4 | 2 |
| SI | - | Oligosaccharide alpha-1,6-glucosidase (0); Oligo-1,6-glucosidase (63); alpha-glucosidase (4,540); Alpha-methylglucosidase (2) | 1 | 0 |
| SMS | Snyder-Robinson X-linked mental retardation syndrome (0) | - | 0 | 0 |
| SON | - | NRE-binding protein (11) | 3 | 2 |
| TH | - | tyrosine 3-monooxygenase (294) | 0 | 0 |
| WAS | eczema-thrombocytopenia (31); thrombocytopenia 1 (X-linked) (0); Wiskott-Aldrich syndrome (eczema-thrombocytopenia) (0); Wiskott-Aldrich syndrome (2,490) | - | 0 | 0 |
| XK | McLeod syndrome (202); neuroacanthocytosis (218); neurocanthocytosis (1) | - | 4 | 2 |

## 6. The examples the session asked to be checked, and where this pass differs

The three disease examples hold as measured.

- APP, "Alzheimer disease": 20,406 records alone; the branch's count for APP is 21,034. 1,206 of the 20,406 also name
  the amyloid precursor protein.
- WAS, "Wiskott-Aldrich syndrome": 2,490 alone; the branch's count for WAS is 2,503. This one is less one-sided than
  the commit message implies: 1,104 records continue "Wiskott-Aldrich syndrome protein", which is UniProt's name for
  the product. The verdict stays `disease_or_phenotype` because 56% of the records do not carry the protein phrase at
  all, and because of the 1,104 that do, 181 are "neural Wiskott-Aldrich syndrome protein" (N-WASP, gene WASL) and
  109 "... protein family" (WAVE, the WASF genes).
- BLM, "Bloom syndrome": 734 alone; the branch's count for BLM is 742. At most 189 continue with "protein",
  "helicase", "gene" or "(BLM)".

The three contrasts hold too, with one leak each.

- "ataxia telangiectasia mutated" is the gene's name (3,797; 2,384 followed by "(ATM)"). 244 records are "ataxia
  telangiectasia mutated and Rad3-related", which is ATR.
- "adenomatous polyposis coli" is the hard case the brief names. It is both a disease term (SNOMED CT synonym of
  familial adenomatous polyposis) and the gene's former approved name. In titles and abstracts it is the gene: of
  3,504 records, 2,270 continue with "(APC)", 420 with "gene", 127 with "protein" and 63 with "tumor suppressor"
  (a record can carry more than one), and 186 are "familial adenomatous polyposis coli". Writing on the disease
  says "familial adenomatous polyposis" without "coli": 5,458 records carry that phrase and 4,515 of them do not
  carry "adenomatous polyposis coli" at all.
- "N-ethylmaleimide-sensitive factor" is NSF's own name, **but this pass does not find the term sound**. 1,241 of its
  1,797 records (69%) continue "attachment protein": "soluble N-ethylmaleimide-sensitive factor attachment protein
  receptor" is SNARE written out, and "... attachment protein" is SNAP. Those are other genes. 556 records (31%) are
  not that expansion. By the brief's test the verdict is `shared_or_generic_name`, and it is the most consequential
  one in group B after the three activity names, since NSF's approved name returns 2 records on its own.

The session's three examples of the shared kind hold.

- KL, "beta-glucuronidase": 12 of 9,512 name klotho.
- SI, "alpha-glucosidase": 144 of 4,540 name sucrase. The session named GAA as the owner of the phrase; measured,
  the inhibitor literature (1,776 records for "alpha-glucosidase inhibitor(s)", "inhibitory" or "inhibition") is
  about twice GAA's ("acid alpha-glucosidase" 847).
- DES, "intermediate filament protein": 282 of 1,796 name desmin; vimentin has 685.

The session's three contrasts of the shared kind: two hold and one does not.

- "fumarase" (FH) and "cystathionine-beta-synthase" (CBS): each is the name of an enzyme that one human gene encodes.
  Records on the enzyme in other species are the same enzyme, as they are for any gene searched by name.
- "ferroxidase" (CP), called borderline: it goes to `shared_or_generic_name`. 703 of its 1,175 records do not name
  ceruloplasmin, and 456 name ferritin, whose H chain has a ferroxidase centre.

Three findings nobody framed.

- REL, "v-rel avian reticuloendotheliosis viral oncogene homolog": all 31 records continue "homolog A", the former
  name of RELA. The term adds RELA's records to REL.
- TH, "tyrosine 3-monooxygenase": 143 of 294 records are "tyrosine 3-monooxygenase/tryptophan 5-monooxygenase
  activation protein", the 14-3-3 genes. This is TH's recommended name in UniProt, and on the raw phrase the split is
  near even (143 against 151); it goes to `shared_or_generic_name` on step 7's reading, since 143 of the 235 records
  the term adds are 14-3-3. The owner may weigh this one the other way.
- A phrase can be matched inside another gene's longer name. That is the mechanism in NSF, REL, TH, WAS and ATM, and
  it is not specific to these 54 symbols: any endpoint searched by a name that is a prefix of another gene's name
  has it.

## 7. Symbols left with no added term

If both groups are dropped, nine symbols keep no added term and return to the approved name alone:

- from group A alone (the owner's ruling): **ESPN, IDS, INS, NHS, SMS, WAS**;
- once group B is dropped as well: **DES** (one term in each group), **REL**, **TH**.

Two more keep added terms that return no record, so their counts return to the approved name's all the same once
group B is dropped: **NSF** ("N-ethylmaleimide-sensitive factor-like protein", 0) and **SI** ("sucrase-isomaltase
(alpha-glucosidase)", 0).

Of the 46 symbols, 25 lose at least one term and 21 lose none. The 24 terms of group A hold 27,700 records counted
term by term (8 of them hold none), and the 15 of group B hold 21,103 (1 holds none); these overlap within a symbol
and are not the change in any count.

## 8. Limits, and what was not finished

- Verdicts rest on counts over every record and on samples of the words around the phrase, not on reading papers.
  A term's verdict says what most records using the phrase mean; a kept term can still leak. Leaks measured in kept
  terms: ATM to ATR (244 of 3,797), "adenomatosis polyposis coli" to APCDD1 (8 of 92 sampled occurrences), "MAX
  protein" to soybean (9 of 108), "cystathionine-beta-synthase" to CBS domains (34 of 1,355), "steroidogenic acute
  regulator" to other START-domain genes (5 of 26).
- The context sample covers 42 terms. The other 39 terms with records were judged from 25 titles each and from HGNC
  and UniProt; the largest are the second spelling of the NSF term (1,797, the same records as the first),
  "ornithine transcarbamylase deficiency" (772), "Hunter syndrome" (693), "caeruloplasmin" (524, a spelling variant)
  and "multiple epiphyseal dysplasia" (443), each settled by SNOMED CT, UniProt or a sub-count.
- Three statements in the reasons come from general knowledge and not from a source read in this pass: that the
  activities of fumarase, cystathionine beta-synthase, ornithine carbamoyltransferase and UDP-glucose 4-epimerase are
  each carried by one human gene; that alpha-glucosidase activity is carried by several (GAA, MGAM and others); and
  the enzyme names of EC 1.6.2.4 and EC 3.2.1.10. A check against the EC list or UniProt's EC search would settle
  them; no verdict in group A depends on them.
- Not checked for terms outside this list: whether the approved names of the other 2,737 endpoints, or of these 54,
  are matched inside another gene's longer name in the same way.
- `undetermined`: none.
- Licences of UniProt, SNOMED CT and Europe PMC were not verified here (section 2).
- This file and its progress log are not yet in `configs/documentation_registry.json`; the session registers them
  when it commits.
- Nothing else was changed: no decision row, no registered rule, no file under `runs/`, no branch, no commit.

## Terms to drop

Group A, `disease_or_phenotype` (24 terms), which the owner's ruling of 25 December 2026 covers:

```
APP	Alzheimer disease
AR	testicular feminization
AR	Kennedy disease
AR	spinal and bulbar muscular atrophy
BLM	Bloom syndrome
COMP	multiple epiphyseal dysplasia
DES	cardiomyopathy, dilated 1I
ESPN	deafness, autosomal recessive 36
IDS	Hunter syndrome
INS	insulin-dependent diabetes mellitus 2
KIT	piebald trait
NDP	exudative vitreoretinopathy 2 (X-linked)
NHS	Nance-Horan syndrome (congenital cataracts and dental anomalies)
OTC	ornithine transcarbamylase deficiency
RET	multiple endocrine neoplasia and medullary thyroid carcinoma 1
RET	Hirschsprung disease 1
SMS	Snyder-Robinson X-linked mental retardation syndrome
WAS	eczema-thrombocytopenia
WAS	thrombocytopenia 1 (X-linked)
WAS	Wiskott-Aldrich syndrome (eczema-thrombocytopenia)
WAS	Wiskott-Aldrich syndrome
XK	McLeod syndrome
XK	neuroacanthocytosis
XK	neurocanthocytosis
```

Group B, `shared_or_generic_name` (15 terms), on which the owner has not ruled:

```
CP	ferroxidase
DES	intermediate filament protein
HELLS	Senescence Associated Long Non-coding RNA
KL	beta-glucuronidase
NSF	N-ethylmaleimide-sensitive factor
NSF	N-ethylmaleimide sensitive factor
REL	v-rel avian reticuloendotheliosis viral oncogene homolog
SET	protein phosphatase type 2A inhibitor
SET	chromatin remodelling factor
SI	Oligosaccharide alpha-1,6-glucosidase
SI	Oligo-1,6-glucosidase
SI	alpha-glucosidase
SI	Alpha-methylglucosidase
SON	NRE-binding protein
TH	tyrosine 3-monooxygenase
```
