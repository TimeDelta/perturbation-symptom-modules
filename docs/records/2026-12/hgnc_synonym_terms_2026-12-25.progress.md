# Progress log: HGNC synonym terms of item 38(g), gene or disease (25 December 2026)

Pass on Fable 5.2 (claude-fable-5-2). Report: `docs/records/2026-12/hgnc_synonym_terms_2026-12-25.md`.

- Step 0. Read the task list `added_terms.tsv` (session scratchpad, 117 rows, 46 symbols). The working tree is on
  `main` (3b7f35a0); `runs/study_volume_38g/synonym_repair_2026-12-25/` is not in the working tree, so it is read from
  branch `claude/study-volume-synonyms-2026-12-25` with `git show`, without checking the branch out. Next: check the
  HGNC file's hash against the pin and pull each symbol's name, alias_name and prev_name.
- Step 1. `data/raw/hgnc/hgnc_complete_set.txt` sha256 is
  2b4224ea847df2fc6982f5b2a52804c5d92fbb8810b134afb636f6029452dc03, equal to the pin in `scripts/fetch_raw_sources.sh`
  line 305 (archive file of 2 October 2026). Pulled approved name, `alias_name`, `prev_name`, UniProt accession and
  OMIM number for the 46 symbols; every one of the 117 terms is found in one of the two fields (none unmatched).
  Saved: scratchpad `hgnc_terms/terms_fields.json`. Read the branch's `extension_summary.json`, `per_term_counts.json`
  and `build_extended_list.py` with `git show`; the per-term counts on the branch cover six symbols only (WAS, NSF,
  APC, BLM, ATM, APP).
- Step 2 (06:25 UTC, started). UniProt entries of the 46 accessions read with `experiments/read_public_page.py`
  from `rest.uniprot.org/uniprotkb/<accession>.json?fields=protein_name,gene_names,cc_disease`, one a second; saved
  pages in scratchpad `hgnc_terms/pages/`, log `hgnc_terms/uniprot_fetch.log`. Purpose: whether a term is among the
  protein's recommended or alternative names, and which diseases UniProt ties to the gene.
- Step 3 (started). Each of the 117 terms counted alone in Europe PMC in item 38(g)'s query form
  (TITLE_ABS, SRC MED or PPR, Journal Article, FIRST_PDATE to 2026-12-20), one request a second with backoff on 429,
  500 and 503, with the first 25 titles kept: scratchpad `hgnc_terms/count_terms.py`, output
  `hgnc_terms/term_counts.jsonl`. www.ebi.ac.uk robots file read first (sha256 7323e61e...; crawl delay 10 for `*`,
  no rule on `/europepmc/webservices/rest/`). Next: read both outputs, judge terms in batches.
- Step 2 done (06:27 UTC). All 46 UniProt entries read (status 200 each); names and disease comments extracted to
  scratchpad `hgnc_terms/uniprot_names.json`. Shown: UniProt lists as protein names "Ataxia telangiectasia mutated"
  (ATM), "Adenomatous polyposis coli protein" (APC), "Bloom syndrome protein" (BLM), "Wiskott-Aldrich syndrome
  protein" (WAS), "Norrie disease protein" (NDP), "Nance-Horan syndrome protein" (NHS), "Piebald trait protein" (KIT),
  "Kx antigen" (XK), "Dihydrotestosterone receptor" (AR): the protein name is the disease phrase plus "protein" in
  five of these, so the bare disease phrase is not itself the protein name. UniProt disease comments name: Bloom
  syndrome (MIM 210900), Wiskott-Aldrich syndrome (MIM 301000), Thrombocytopenia 1 (MIM 313900), Piebald trait (MIM
  172800), Norrie disease (MIM 310600), Vitreoretinopathy exudative 2 (MIM 305390), Hirschsprung disease 1 (MIM
  142623), McLeod syndrome (MIM 300842), Multiple epiphyseal dysplasia 1 (MIM 132400), Cardiomyopathy dilated 1I (MIM
  604765), Deafness autosomal recessive 36 (MIM 609006), Type 1 diabetes mellitus 2 (MIM 125852), Nance-Horan
  syndrome (MIM 302350), Giant axonal neuropathy 1 (MIM 256850), Ornithine carbamoyltransferase deficiency (MIM
  311250), Spinal and bulbar muscular atrophy X-linked 1 (MIM 313200), Snyder-Robinson type (MIM 309583), Alzheimer
  disease 1 (MIM 104300). Next: SNOMED CT lookups for the disease-shaped terms; read the Europe PMC counts.
- Brief amended by the session (during step 3). A fourth verdict is added: `shared_or_generic_name`, for a term that
  names another gene, or a generic enzyme activity or protein class, not this gene in particular; same test as for a
  disease name (which meaning a title or abstract using the phrase is more likely to carry), and where an activity is
  shared, say whose literature it mostly returns. The session's examples to check, not take on trust: KL
  "beta-glucuronidase" (GUSB), SI "alpha-glucosidase" (GAA), DES "intermediate filament protein" (a class); "fumarase"
  (FH), "cystathionine-beta-synthase" (CBS) as own names, "ferroxidase" (CP) as borderline. The session's own per-term
  counts are at scratchpad `synonym_repair_1225/term_counts_2026-12-20.json`; counts show what a verdict costs and do
  not decide it. The drop list keeps the two rejecting verdicts as separate groups, since the owner has ruled on
  disease names only.
- Step 4. SNOMED CT International (Snowstorm connector, branch MAIN), term search, 22 lookups. Disorder
  concepts found: Bloom syndrome 4434006; Wiskott-Aldrich syndrome 36070007; Alzheimer's disease 26929004 (synonym
  "Alzheimer disease"); "Adenomatous polyposis coli" is a synonym of Familial adenomatous polyposis 72900001
  (disorder) and the preferred term of 70921007 (morphologic abnormality); "Testicular feminization syndrome" is a
  synonym of Androgen resistance syndrome 12313004; "Kennedy syndrome" of Bulbospinal neuronopathy 230253001; Multiple
  epiphyseal dysplasia 59708000; "Hunter syndrome" of Mucopolysaccharidosis type II 70737009; Piebald trait with
  neurologic defects syndrome 773984007 (no concept for the bare trait); "Norrie's disease" of Atrophia bulborum
  hereditaria 15228007; "McLeod syndrome" of 234411007 and McLeod neuroacanthocytosis syndrome 724172004; Ornithine
  carbamoyltransferase deficiency 80908008 (synonym "Ornithine transcarbamylase deficiency"); Giant axonal neuropathy
  128207002; "Hirschsprung disease" of Congenital aganglionic megacolon 204739008; Nance-Horan syndrome 445257004;
  Snyder-Robinson syndrome 702416008; Insulin dependent diabetes mellitus type 1A/1B. No hit: "ataxia telangiectasia
  mutated" (0), "Kennedy disease" (0, found as "Kennedy syndrome"), "spinal and bulbar muscular atrophy" (0 for the
  exact string), "eczema-thrombocytopenia" (0). Next: read titles from the Europe PMC run for the borderline terms.
- Step 3 done (about 06:32 UTC). All 117 terms counted alone; every count equals the session's
  `term_counts_2026-12-20.json` (117 of 117, no error rows). 36 return zero. Europe PMC drops punctuation inside a
  phrase, so a bracketed HGNC name is searched as its bare word sequence ("ceruloplasmin (ferroxidase)" 66; "giant
  axonal neuropathy (gigaxonin)" 0; "Norrie disease (pseudoglioma)" 17). Titles kept per term in scratchpad
  `hgnc_terms/term_counts.jsonl`. Next: read the titles, then measure what word follows each borderline phrase.
- Step 5 (started 06:33 UTC, running). For each of the 81 terms with records, a sample of records is read with abstract
  (Europe PMC `resultType=core`) and the four words before and after each occurrence of the phrase are kept: all
  records when the term has 100 or fewer, otherwise up to 100 from each of the first-publication years 2000, 2012 and
  2023, so the sample is not ordered by relevance. Script scratchpad `hgnc_terms/contexts.py`, output
  `hgnc_terms/contexts.jsonl`. Purpose: the brief's test, which meaning a title or abstract using the phrase carries.
- Report sections 1 to 3 written (06:36 UTC): task, sources, method. Step 5 still running.
- Note (06:39 UTC): the clock times first written in this log were guesses and ran ahead; they are corrected above from file times. Each Europe PMC core request of 100 records takes about 11 s, so step 5 needs about 25 minutes.
- Step 5 restarted (06:42 UTC): the first run stalled on its fifth term (a request error retried silently with doubling waits). Killed my own process, page size cut from 100 to 50 records per window, errors now logged to scratchpad `hgnc_terms/contexts_errors.log`. The four terms already done are kept.
- Batch A judged from contexts (06:47 UTC), AGA to AR. Word after the phrase, sampled occurrences:
  "adenomatous polyposis coli" (APC, 3,504): 213 occurrences in 150 records; followed by "apc" 119, "gene" 28,
  "protein" 10, "tumor [suppressor]" 8; preceded by "familial" in 11. The gene reading dominates: gene_or_product.
  "adenomatosis polyposis coli" (80): followed by "apc" 45, "gene" 9, "protein(s)" 5; 8 are "down-regulated 1"
  (APCDD1, another gene): gene_or_product, with that leak noted.
  "Alzheimer disease" (APP, 20,406): 438 occurrences; followed by sentence end 86, "and" 35, "ad" 22, "patients" 12;
  none by "amyloid". disease_or_phenotype.
  "testicular feminization" (AR, 870): followed by "syndrome" 14 of 19. disease_or_phenotype.
  "Kennedy disease" (130), "spinal and bulbar muscular atrophy" (676): the disease throughout. disease_or_phenotype.
  "dihydrotestosterone receptor" (73): "[5 alpha-]dihydrotestosterone receptor complex(es)", the androgen receptor
  in the binding literature of the 1970s and 1980s. gene_or_product.
  "glycosylasparaginase" (AGA, 70): the enzyme, human and Flavobacterium. gene_or_product.
  "amyloid beta (A4) precursor protein" (34), "APC regulator of WNT signaling pathway" (14), "APC, WNT signaling
  pathway regulator" (3), "angiogenin, ribonuclease, RNase A family, 5" (2): gene lists naming this gene.
- Step 5 changed (06:50 UTC). The core requests hang or take 15 s for 25 records, so the context sample is cut to
  54 priority terms at 25 records per window (through curl with a 60 s limit), and a second, exact measure is added:
  step 6, counts of the phrase extended by the next word, or ANDed with a marker word, in item 38(g)'s frame
  (scratchpad `hgnc_terms/cnt.py`, `subqueries.tsv`, `subcounts.jsonl`; 122 queries, one a second).
- Step 6 first results (06:53 UTC), all in the 38(g) frame:
  ATM "ataxia telangiectasia mutated" 3,797: followed by "(ATM)" 2,384, "kinase" 232, "gene" 167, "protein" 153;
  "and Rad3-related" 244 (that is ATR, another gene, 6%). gene_or_product with a 6% leak to ATR.
  APC "adenomatous polyposis coli" 3,504: followed by "(APC)" 2,270, "gene" 420, "protein" 127, "tumor suppressor" 63;
  "familial adenomatous polyposis coli" 186 (5%). gene_or_product.
  BLM "Bloom syndrome" 734: "protein" 76, "helicase" 66, "gene" 22, "(BLM)" 25, so at most 189 (26%) carry the gene
  reading by the next word. disease_or_phenotype.
  WAS "Wiskott-Aldrich syndrome" 2,490: "Wiskott-Aldrich syndrome protein" 1,104 (44%), of which "neural ..." 181
  (N-WASP, gene WASL) and "... protein family" 109 (WAVE, genes WASF1-3). The bare phrase is the disease in the
  majority, and a quarter of its protein share is other genes. disease_or_phenotype.
  APP "Alzheimer disease" 20,406: 1,206 (6%) also name the amyloid precursor protein. disease_or_phenotype.
  NSF "N-ethylmaleimide-sensitive factor" 1,797: "... attachment protein" 1,241 (69%), of which "... attachment
  protein receptor(s)" 1,158: the written-out forms of SNAP and SNARE, which are other genes (NAPA, NAPB, NAPG; the
  SNARE proteins). Only 556 (31%) are not that expansion. NEW FINDING, against the commit message of a5be0f79, which
  calls the NSF terms sound: by the brief's test this phrase mostly returns the SNARE literature.
- Step 6 second results (06:56 UTC):
  NSF phrase AND (SNARE or SNAP as a word) 1,474 of 1,797 (82%).
  KL "beta-glucuronidase" 9,512: with "klotho" 12 (0.1%); with GUS, GUSB or "reporter" 2,252; with
  "mucopolysaccharidosis" or "lysosomal" 1,688; with "glucuronide(s)" 916. shared_or_generic_name; the literature is
  GUSB's (lysosomal enzyme, MPS VII), the bacterial GUS reporter and glucuronide hydrolysis. Session's example holds.
  SI "alpha-glucosidase" 4,540: with "sucrase" 144 (3%); "acid alpha-glucosidase" 847 and Pompe/GAA markers 743;
  "alpha-glucosidase inhibitor(s)/inhibitory/inhibition" 1,776 and diabetes markers 1,501. shared_or_generic_name;
  mostly the inhibitor (antidiabetic) literature, where the enzyme is usually yeast or rat intestinal, then GAA.
  The session named GAA as the main owner; measured, the inhibitor literature is larger than GAA's.
  DES "intermediate filament protein" 1,796: with "desmin" 282 (16%), vimentin 685, GFAP 311, nestin 284, keratin
  273. shared_or_generic_name (a protein class; vimentin's literature first). Session's example holds.
  CP "ferroxidase" 1,175: with ceruloplasmin 472 (40%), ferritin 456 (39%), hephaestin 78, Fet3/yeast/multicopper
  151; 121 name both ceruloplasmin and ferritin. A shared activity. The 703 records that carry "ferroxidase" without
  naming ceruloplasmin are the only ones the term adds to CP's count, and they are ferritin's, hephaestin's and
  yeast's. shared_or_generic_name.
- Step 6 finished (07:00 UTC), 122 sub-counts in scratchpad `hgnc_terms/subcounts.jsonl`. Further results:
  TH "tyrosine 3-monooxygenase" 294: 143 are "tyrosine 3-monooxygenase/tryptophan 5-monooxygenase activation
  protein", the written-out name of the 14-3-3 genes (YWHAZ, YWHAE and others); 59 name tyrosine hydroxylase. An even
  split between TH's own EC name and another gene family: contexts needed for the other half.
  SET "chromatin remodelling factor" 78: none names SET, TAF-I or I2PP2A. shared_or_generic_name (a class).
  MAX "MAX protein" 108: 82 also name Myc or Mad. gene_or_product.
  RET "rearranged during transfection" 841: 772 also carry RET. gene_or_product.
  CBS "cystathionine-beta-synthase" 1,355: "... (CBS)" 661; "... domain(s)" 34 (the CBS domain of other proteins,
  3%). gene_or_product.
  FH "fumarase" 997: the enzyme of EC 4.2.1.2, which one human gene encodes; 53 also say "fumarate hydratase", 151
  carry a human or clinical marker, the rest is the same enzyme in other species. gene_or_product.
  GALE "UDP-glucose 4-epimerase" 186: UniProt's recommended name for this protein; 61 carry a human marker.
  gene_or_product.
  OTC "ornithine carbamoyltransferase" 595 (58 followed by "deficiency"): gene_or_product. "ornithine
  transcarbamylase deficiency" 772: disease_or_phenotype.
  SI "Oligo-1,6-glucosidase" 63: 10 name sucrase or isomaltase, 36 a bacterial marker. Leaning
  shared_or_generic_name (the bacterial enzyme of the same EC number).
  STS "arylsulfatase C" 65: 37 name steroid sulfatase or ichthyosis. gene_or_product.
  COMP "multiple epiphyseal dysplasia" 443: 129 name COMP. AR "testicular feminization" 870: 142 name the androgen
  receptor; "spinal and bulbar muscular atrophy" 676: 402 do. XK "McLeod syndrome" 202: 95 carry XK. All four are
  disease names by SNOMED CT and UniProt's disease comments; disease_or_phenotype.
  A rule that came out of this step for activity names: is the activity (EC number) carried by one human gene
  (fumarase, ornithine carbamoyltransferase, UDP-glucose 4-epimerase, cystathionine beta-synthase) or by several
  (alpha-glucosidase: GAA, MGAM, SI, GANAB, GANC; ferroxidase: CP, HEPH, FTH1; beta-glucuronidase: GUSB first)?
  Next: read the remaining contexts, then write sections 4 to 7.
- Batch B judged from contexts and titles (07:08 UTC):
  "tyrosine 3-monooxygenase" (TH): 23 of 28 sampled occurrences continue "/tryptophan 5-monooxygenase activation
  protein" (YWHA genes); of the 235 records that do not also say "tyrosine hydroxylase", at least 143 are that.
  shared_or_generic_name, close to even on the raw phrase (143 of 294).
  "MAX protein" (108): gene, with a leak to soybean ("Glycine max protein concentrate", 2 of 10 sampled).
  "chromatin remodelling factor" (SET): BRG1, ATRX, PICKLE, RSF1; never SET. shared_or_generic_name.
  "ferroxidase": followed by "activity" 69, "center/site" 25 (the ferritin H-chain ferroxidase centre) of 176.
  "fumarase": "fumarase deficiency", "fumarase and aspartase", "fumarase gene": the enzyme. gene_or_product.
  "Oligo-1,6-glucosidase": Bacillus thermoglucosidasius, B. cereus, Bifidobacterium. shared_or_generic_name.
  "ornithine carbamoyltransferase": the enzyme (serum OCT, bacterial argF/argK, deficiency). gene_or_product.
  "Norrie disease (pseudoglioma)" (17), searched as "Norrie disease pseudoglioma": used as the gene's name ("Norrie
  disease pseudoglioma (NDP) gene"). gene_or_product.
  "Hirschsprung disease 1" (5): surgical papers on the disease, none on RET. disease_or_phenotype.
  "insulin-dependent diabetes mellitus 2" (15): diabetes papers; one on the IDDM2 locus. disease_or_phenotype.
  "piebald trait" (14), "eczema-thrombocytopenia" (31), "neuroacanthocytosis" (218), "neurocanthocytosis" (1):
  disease_or_phenotype.
  "Senescence Associated Long Non-coding RNA" (HELLS, 4): the lncRNA SALNR, and generic uses of the phrase.
  shared_or_generic_name.
  "protein phosphatase type 2A inhibitor" (SET, 3): chemical inhibitors (norcantharidin). shared_or_generic_name.
  "Alpha-methylglucosidase" (SI, 2): the yeast enzyme. shared_or_generic_name.
  "NRE-binding protein" (SON, 11): mixed, titles on other negative regulatory elements; to check.
  "steroidogenic acute regulator" (STAR, 26): titles on STARD4; to check.
  Gene by title reading: thrombospondin-5, ceruloplasmin (ferroxidase), Template-Activating Factor-I, steryl-sulfatase,
  Kx antigen, X-linked Kx blood group, SON DNA binding protein, SHH signaling molecule, P450 (cytochrome)
  oxidoreductase, the viral-oncogene-homolog names (KIT, LYN, REL, SKI), DNA polymerase epsilon catalytic subunit A,
  fumarase hydratase, Bloom syndrome RecQ like helicase, MUSK's and FAS's and POLE's former names.
- Step 7 (07:20 UTC). Context run stopped by me at 42 of 54 priority terms (slow service); the rest judged from
  step 3's titles and from sub-counts (scratchpad `hgnc_terms/sub2.tsv`, `sub3.tsv`). Results:
  REL "v-rel avian reticuloendotheliosis viral oncogene homolog" 31: all 31 continue "... homolog A", which is RELA
  ("... homolog B", RELB, 2). NEW FINDING: the term returns RELA's records and none of REL's own.
  shared_or_generic_name.
  TH: of 294, 143 are the 14-3-3 name, 59 also say "tyrosine hydroxylase" (no overlap between the two), 92 neither.
  NSF: "... attachment protein receptor" or "receptors" 1,151 together.
  CP: "ferroxidase" without ceruloplasmin or caeruloplasmin 703.
  STAR "steroidogenic acute regulator" 26: 18 with StAR or steroidogenesis markers, 5 with STARD4 or other START
  genes. gene_or_product.
  SON "NRE-binding protein" 11: 3 name SON, NREBP or hepatitis B. shared_or_generic_name.
  MAX: "glycine max protein" 9 of 108. MET "met proto-oncogene": 304 of 527 with HGF or c-Met markers.
  XK "neuroacanthocytosis" 218: 80 with XK or McLeod, 70 with VPS13A or chorea-acanthocytosis.
  IDS "Hunter syndrome": 314 of 693 also name the enzyme or IDS.
  All 117 verdicts drafted in scratchpad `hgnc_terms/verdicts.py`: next, write sections 4 to 8 of the report.
- Step 8 (07:30 UTC). Report sections 4 to 8 and "## Terms to drop" written. Totals: gene_or_product 78,
  disease_or_phenotype 24, shared_or_generic_name 15, undetermined 0. Symbols left with no added term: ESPN, IDS,
  INS, NHS, SMS, WAS (group A alone); DES, REL, TH more once group B is dropped; NSF and SI keep only terms with no
  record. Not done: licences (for the session, on Opus); registration of the two files; a check of the three
  general-knowledge statements listed in section 8. Next: verify the report's numbers against the saved outputs,
  then hand back.
- Step 9 (07:35 UTC). Report checked against the saved outputs and corrected: the APC continuations are given as
  four separate counts (a record can carry more than one), with a new sub-count that 4,515 of the 5,458 "familial
  adenomatous polyposis" records do not carry "adenomatous polyposis coli"; the WAS wording now says 56% of records
  lack the protein phrase. No process of this pass is still running. Pass complete; handed back to the session.
