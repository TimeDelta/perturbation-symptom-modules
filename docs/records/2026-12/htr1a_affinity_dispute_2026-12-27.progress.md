# Progress log: HTR1A affinity dispute, Fable pass for decision 9.191 (27 December 2026)

Appended to after every source read or measurement. Report beside it:
`htr1a_affinity_dispute_2026-12-27.md`. Saved pages: `data/raw/public_pages/fable_2026-12-27/htr1a/pages/` (kept out of git, as
every third-party page is). Repository read at commit 3eb2d8f4.

## Step 0. No predecessor

`ls docs/records/2026-12/ | grep -i htr1a` returned nothing before this file was written, so this is a first pass, not
a restart.

## Step 1. Repository reading (no fetching)

- `CLAUDE.md` lines 1-303 read ("Modelling", "Reading sources", "Models", "Research passes keep their work on disk").
- `docs/open_decisions.md:301`, row 9.191: HTR1A is one of three blocks "Not placed": "HTR1A, whose clamp item 37g
  widened to 0.2 to 9 nM "to span the dispute", so that fixing it would fix a point inside a contradicted interval".
- `docs/preregistration.md:3255-3291`, item 37g: "HTR1A's clamp runs from 0.2 nM to the null bound's 9 nM"; "the one
  receptor the bound bites on, HTR1A, takes a soft bound and not a hard one, because the human depletions are partial
  and the near-complete ones are rodent".
- `docs/item37_rulings_draft_2026-11-13.md:594-598` (the hard-constraint ruling: "K at or above about 9 nM at 1.4 nM
  ambient serotonin, so headroom at or above 6.4") and `:636-654` (the widening; "GtoPdb's range for 5-HT1A (0.2 to
  0.794 nM) lies wholly inside the region the depletion nulls contradict").
- `docs/records/2026-11/item37g_pass_check_2026-11-28.md` sections 1-8. What it already established:
  - `:125-130`: the 9 nM is arithmetic with no source: "With binding rising by 1 + C/K on full depletion and C = 1.4
    nM: 1 + 1.4/0.794 = 2.76 and 1 + 1.4/0.2 = 8.0 [...] K = 9 nM then means a rise of 15.6% (occupancy 13.5%)"; "A
    threshold of 16%, the top of Rabiner 2002's test-retest range [...] gives K at or above 8.75 nM".
  - `:79-87`: ChEMBL's 18 human recombinant [3H]8-OH-DPAT values for 5-HT are "0.62-9.5 nM, median 1.55; one inside
    GtoPdb's 0.2-0.794 nM".
  - `:165-166`: "Newman-Tancredi et al. 1997 (PMID 9205951 [...]), 5-HT Ki 18.7 nM at recombinant human 5-HT1A", a
    paper GtoPdb itself cites for the range.
  - `:168-170`: the null is not unanimous (Zimmer 2003, rat hippocampus, [18F]MPPF rises).
  - `:190`: left open: "Primaries: none of GtoPdb's other five abstracts states a 5-HT Ki; PMC1132885
    (Newman-Tancredi 1992) returns no full text through the connector." Depletion sizes in Maeda 2001 and Rice 2001
    unread. Every depletion paper held as abstract only.
- `docs/records/2026-12/r8_choice_2026-12-03.md:19-26`: ambient serotonin 1.4 nM, evidence range 0.7 to 2.8 nM
  (zero-net-flux microdialysis, rat and mouse). `:167-204`: a two-site derivation already in the record: an antagonist
  tracer binds all receptors, serotonin competes only at a high-affinity fraction R; at R about 0.3 both the nulls and
  Hume 2001's 10-20% fall are reproduced for Kh 2 to 18.7 nM; and the side finding "the single-site model, not the
  ambient value, is the weak link in that bound".
- `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md:100-103`: why HTR1A is unplaced: "Fixed at a point it
  would have to be fixed inside a disputed interval; the alternative item 37j already allows is to carry the spread
  and propagate it."

What the repository does NOT hold, and so what this pass must read: (a) any depletion paper's full text (numbers of
subjects, size of the depletion, the authors' own reading of the null); (b) the primaries behind GtoPdb's pKi 9.1 and
9.7; (c) any source on what fraction of 5-HT1A receptors is in the agonist high-affinity state, in vitro or in vivo;
(d) agonist-tracer PET evidence; (e) temperature and GTP dependence of the agonist affinity.

Next step: GtoPdb's `interactions.csv` under `/DATA/` (no key needed, `CLAUDE.md:199-200`) for the six references
behind the range; then the primaries.

## Step 2. GtoPdb flat file: REFUSED (login), 27 December 2026 20:37 UTC

`PYTHONPATH=. python experiments/read_public_page.py https://www.guidetopharmacology.org/DATA/interactions.csv`
answered: "the address redirected to https://www.guidetopharmacology.org/login.jsp, a login form, and a login is a
refusal (this reader does not log in)". Robots file: "none served". Nothing saved. **This is new**: `CLAUDE.md:199-200`
says "The data downloads under `/DATA/` need no key and are fetched by `scripts/fetch_raw_sources.sh` as before"; today
the flat file is behind the login too. For the session to tell the owner; `scripts/fetch_raw_sources.sh:346` will fail
the same way. Not routed around. The REST API needs the owner's key, which this pass does not have.

Second source, as the brief says: the curators' own publications (the IUPHAR 5-HT receptor reviews) and the primary
papers. Of GtoPdb's six references for the range the repository names only two by PMID (9205951 Newman-Tancredi 1997,
10431754), so the other four are identified by search, and the primaries behind the 0.2 nM (pKi 9.7) and 0.794 nM
(pKi 9.1) ends are "needs further sourcing" until read.

Next step: PubMed search for the depletion papers' full texts and for the binding primaries.

## Step 3. PubMed searches and abstracts (PubMed connector, 27 December 2026, about 20:37 UTC)

A PMID of mine recalled from memory for Praschak-Rieder 2004 (15050866) was WRONG (it is an fMRI paper on
schizophrenia); nothing was taken from it. Lesson held for the rest of the pass: identifiers come from a search or
from the repository, never from recall.

Searches: (i) `Paterson[Author] AND "endogenous 5-HT release" AND emission tomography` -> PMID 20664611;
(ii) `Newman-Tancredi[Author] AND 5-HT1A AND (8-OH-DPAT OR WAY100635) AND (high affinity OR G-protein) AND
recombinant human AND 1992:2002[dp]` -> 1386736, 9225269, 9205951, 9550290, 7791116, 9765337; (iii) agonist tracers
-> 22577236, 29730825. Abstracts read through `get_article_metadata` (connector output; a saved copy is taken in a
later step with the save flag):

- **PMID 9550290**, Newman-Tancredi, Verriele, Chaput, Millan 1998, Naunyn-Schmiedeberg's Arch Pharmacol 357:205-17,
  doi 10.1007/pl00005159. ABSTRACT ONLY. This is the key in vitro paper for question 3. Recombinant human 5-HT1A in
  CHO membranes, 22 degrees C. The antagonist-like radioligand [3H]-S 15535 labels more sites than the agonist
  [3H]-8-OH-DPAT (Bmax 1630 against 1023 fmol/mg; the abstract prints the second as "pmol/mg", an evident misprint;
  mine: 1023/1630 = 63% of sites in the agonist high-affinity state in this overexpressing line). GppNHp removes 79% of
  [3H]-8-OH-DPAT binding and 25% of [3H]-S 15535 binding. Serotonin's competition curve is BIPHASIC against
  [3H]-S 15535 and monophasic against [3H]-8-OH-DPAT, and moves to the right with GppNHp. The authors' conclusions:
  the antagonist-type ligand labels both G-protein-coupled and uncoupled receptors, and WAY 100,635 is insensitive to
  the coupling state. The abstract gives no Ki for serotonin at either site: "needs further sourcing" (full text).
- **PMID 1386736**, Newman-Tancredi, Wootton, Strange 1992, Biochem J 285:933-8, doi 10.1042/bj2850933, PMC1132885.
  Abstract: human 5-HT1A in CHO at 2.8 pmol/mg; [3H]8-OH-DPAT sees a single class of high-affinity sites; that binding
  is inhibited by GTP. No Ki for serotonin in the abstract.
- **PMID 9225269**, Newman-Tancredi et al. 1997, Neuropharmacology 36:451-9, doi 10.1016/s0028-3908(97)00022-1.
  Abstract: in CHO-h5-HT1A membranes the receptor:G-protein ratio was about 1.4:1 or 4:1, and serotonin's potency
  shifted two-fold with it. So even the functional potency in this preparation depends on the expression level.
- **PMID 22577236** (Lemoine 2012, J Nucl Med, doi 10.2967/jnumed.111.101212) and **PMID 29730825** (Vidal 2018,
  Brain Struct Funct, doi 10.1007/s00429-018-1672-7), abstracts: both state that 5-HT1A receptors exist in high- and
  low-affinity states depending on G-protein coupling and that agonists bind preferentially to the high-affinity
  state; Vidal 2018 reports that the agonist tracer's distribution differs markedly from the antagonist tracers' in
  three species and that preliminary data suggest high sensitivity to endogenous serotonin release.
- **PMID 20664611**, Paterson, Tyacke, Nutt, Knudsen 2010, J Cereb Blood Flow Metab 30:1682-706, doi
  10.1038/jcbfm.2010.104, PMC3023404. The review of this whole question. Abstract: tracers for 5-HT1A, 5-HT2A, 5-HT4
  and the transporter "cannot reliably image endogenous 5-HT in humans".

## Step 4. Full texts: four routes closed for Paterson 2010 and Newman-Tancredi 1992

| Route | Paterson 2010 (PMC3023404) | Newman-Tancredi 1992 (PMC1132885) |
|---|---|---|
| PubMed connector `get_full_text_article` | "PMC sent no full text" | "PMC sent no full text" |
| Europe PMC REST `/{id}/fullTextXML` (reader) | HTTP 500 at 20:38:13 and 20:38:56 (transient; to retry) | HTTP 500 at 20:38:20 and 20:39:17 (transient; to retry) |
| `pmc.ncbi.nlm.nih.gov/articles/{id}/` (reader) | refusal, a check that the visitor is human (20:39:36) | not tried (same host) |
| `europepmc.org/articles/{id}?pdf=render` (reader) | robots file disallows | robots file disallows |

Europe PMC core record for Paterson 2010 saved: `pages/bc3802f7aa2bf283.txt`, SHA-256
bc3802f7aa2bf28326e0f34c61a3a8678ce039276156049a98adaac2d460a70e: `isOpenAccess` "N", `license` null. So the
Consensus full-text route is NOT open to it (`CLAUDE.md`: only where the article's own licence is an open one).

Next step: Europe PMC search restricted to open access for papers that carry the same content (agonist against
antagonist states in vivo; sensitivity of 5-HT1A tracers to endogenous serotonin); retry the two 500s later.

## Step 5. Europe PMC open-access search and six full texts (20:40-20:45 UTC)

Search helper `/tmp/h1a/epmc.py` (scratch, not in the repository) calls `experiments/read_public_page.py` on Europe
PMC's REST search. Saved result pages: `pages/3b1bfb44da46b090.txt` (query: OPEN_ACCESS:y, 5-HT1A, WAY-100635 or MPPF
or CUMI-101, endogenous serotonin, PET; 37 hits) and `pages/3ff55e4acc854f2f.txt` (TITLE 5-HT1A, high-affinity state,
agonist; 2 hits).

Full texts read through the PubMed connector's full-text tool and saved under `pages/` (file SHA-256 beside each):

| File | Work | SHA-256 |
|---|---|---|
| `pubmed_connector_fulltext_PMC4600473.txt` | Finnema et al. 2015, Psychopharmacology, doi 10.1007/s00213-015-3938-6, PMID 25921033 (review) | c0d46e953b358330a47d8e769d52ade4c4ae0a1d94d5c44f25c0fc4738652153 |
| `pubmed_connector_fulltext_PMC7791062.txt` | Razakarivony, Newman-Tancredi, Zimmer 2021, Transl Psychiatry, doi 10.1038/s41398-020-01119-3, PMID 33414418 (review) | 6f83fec097cc79cac98c731f6f847e47b0ba2fee970e400c3c2297539b8ee67b |
| `pubmed_connector_fulltext_PMC7982540.txt` | Colom et al. 2021, Front Neurosci, doi 10.3389/fnins.2021.622423, PMID 33762906 (primary, cat) | b9af053f05fb9e6246761f48ef7a0029e291229965967df8926e79978a23617c |
| `pubmed_connector_fulltext_PMC6587759.txt` | Shalgunov et al. 2019, Med Res Rev, doi 10.1002/med.21552, PMID 30450619 (review, theory) | 2bb9a45eb207fa7156b9910bc0b52d1e2bd7e1867fece30c1d635a94d89d6805 |
| `pubmed_connector_fulltext_PMC6813225.txt` | Colom, Vidal, Zimmer 2019, Front Mol Neurosci, doi 10.3389/fnmol.2019.00255, PMID 31680859 (review) | 9e81a3d63727e40f5e8679217a5001b4e6fd39132b8ed6d27f0e1b3cc0b90294 |
| `pubmed_connector_fulltext_PMC5203761.txt` | Yokoyama et al. 2016, Int J Neuropsychopharmacol, doi 10.1093/ijnp/pyw079, PMID 27608810 (primary, marmoset) | 7627073db3a3a38779de7c30d7b67ab3729748cf18f0d31a0bb04fd779c1ca88 |

Licences: all six are flagged `isOpenAccess` Y in the saved Europe PMC result pages; the exact licence of each is NOT
yet verified (owed; licence verification runs on Opus, `CLAUDE.md` "Models").

**A limit this pass works under, for the session to tell the owner.** The harness this pass runs in limits verbatim
reproduction from works it fetched itself (one short quotation a reply). So findings from the newly fetched papers are
given below as paraphrase with a locator (section and the opening words of the paragraph) and the saved copy's
SHA-256, and the word-for-word check the brief asks for is owed to an Opus step against the saved files. Quotations
already in the repository are quoted as repository readings.

What they showed:

- **Finnema 2015** (section on the serotonin system, the paragraph opening "The 5-HT1A receptor distribution has been
  extensively characterized", and its "In summary" paragraph). The reviewers' reading of the same nulls this dispute
  rests on: with antagonist tracers, serotonin-dependent falls in 5-HT1A binding are seen mainly in the raphe and are
  small or absent in projection regions; Hume 2001's hippocampal fall "was not reported by others" (Maeda 2001);
  Rabiner 2002 and both MPPF tryptophan studies are nulls; the conclusion drawn is LIMITED SENSITIVITY OF THE TRACER to
  serotonin, not a statement about serotonin's affinity. Table 2: [11C]CUMI-101 fell 15% and 30% after citalopram 2
  and 4 mg/kg and 24% after fenfluramine in monkeys (Milak 2011), while two human citalopram studies gave +14% and no
  change. The text also records that CUMI-101 behaved as an antagonist in native rat, primate and human brain tissue
  (Hendry 2011; Shrestha 2014), so it is not clean evidence about agonist-state binding.
- **Razakarivony 2021** (section "PET studies and their shortcomings", last paragraph; section "Principle: antagonist
  versus agonist"). States as established pharmacology that the 5-HT1A receptor exists in a G-protein-coupled
  high-affinity state and an uncoupled low-affinity state for agonists; that [3H]-8-OH-DPAT binds with high affinity
  only to the high-affinity state; and that [11C]-WAY100635 and [18F]-MPPF bind both states with comparable affinity,
  so antagonist PET images the total pool. It adds that the coupled share may be much lower in vivo than in vitro
  (offered as the probable explanation of the different in vivo maps of the agonist and antagonist tracers).
- **Colom 2021** (Discussion, paragraph opening "Measuring endogenous levels of serotonin by competition"). The
  authors give the explanation of the antagonist nulls in so many words: the in vivo density of 5-HT1A receptors in
  the high-affinity state is considered low, so serotonin competes with only a small portion of an antagonist tracer's
  binding pool (citing Nenonene 1994 and Udo de Haes 2005), and agonists occupy only 10-20% of antagonist-labelled
  sites in vivo (citing Bantick 2004). Their own result (Abstract, Results): in four cats, 1 mg/kg d-fenfluramine
  given before the agonist tracer [18F]F13640 massively inhibited its binding (Discussion: 58%, 60% and 55% in
  hippocampus, anterior cingulate and dorsal raphe), and given during the scan changed occupancy by 10 to 31%. The
  same Discussion (paragraph "The choice of d-fenfluramine") collects basal serotonin by microdialysis: 0.32 to 0.8 nM
  cat dorsal raphe, 0.24-0.25 nM rat ventral hippocampus, 0.11 nM rat striatum, 1.2 nM rat frontal cortex, which sits
  around the repository's 1.4 nM (0.7 to 2.8).

Leads to read next (primary): Nenonene 1994; Udo de Haes 2005; Bantick 2004; Udo de Haes 2006; Hume 2001; Maeda 2001;
Zimmer 2003; the human depletion papers' full texts; Khawaja 1995 or any human-brain comparison of agonist and
antagonist Bmax; temperature dependence of serotonin's affinity.

## Step 6. Primary abstracts, both sides (PubMed connector, 20:41-20:46 UTC)

Saved connector outputs (JSON, abstracts in full):
`pages/pubmed_connector_metadata_batch0.json` (SHA-256 in step 9), `..._batch1.json`
(a192bbae86004752b42cb6636c883a2c2d03a27a6ef10fe5f667e73bc0f3e34d), `..._batch2.json`
(ab53f32c23edfd145d74939c0198cde40631748f287c6aa6258b9d702384584f), `..._batch3.json`
(b10fe736927018df7b3f986c5897beda74de9225ac7357302fa69a7d3f73340a). All ABSTRACT ONLY. Paraphrased; the word-for-word
text is in the saved files.

In vitro side (what an agonist-radioligand Ki is):
- **Gozlan 1995** (PMID 7720779, doi 10.1016/0922-4106(95)90192-2; rat brain membranes): the antagonist radioligand
  [3H]WAY 100635 labels 50-60% more sites than [3H]8-OH-DPAT in the same membranes; guanine nucleotides inhibit the
  agonist's binding and enhance the antagonist's; conclusion: the agonist radioligand binds only G-protein-coupled
  receptors, the antagonist binds coupled and free ones.
- **Khawaja 1995** (PMID 7760052, doi 10.1046/j.1471-4159.1995.64062716.x; rat hippocampal membranes): antagonist
  Bmax about 36% above the agonist's; agonists' competition curves against the antagonist are two-component (high and
  low affinity) and move to the right with GTP-gamma-S; antagonists' do not.
- **Khawaja 1997** (PMID 9048968, doi 10.1016/s0024-3205(96)00701-1; RECOMBINANT HUMAN 5-HT1A in CHO): the agonist
  radioligand labels about 53-61% of the sites the antagonist labels; agonist competition curves against the
  antagonist resolve into high- and low-affinity states.
- **Burnet 1997** (PMID 9152998, doi 10.1016/s0197-0186(96)00124-6; POST-MORTEM HUMAN BRAIN, autoradiography):
  antagonist sites 60-70% more numerous than agonist sites in hippocampus, raphe and cortex, 165% more in cingulate.
  Mine: the agonist-labelled share is 1/1.6 to 1/1.7 = 59-63%, and 1/2.65 = 38% in cingulate.
- **Watson 2000** (PMID 10882396, doi 10.1038/sj.bjp.0703394, PMC1572157; human 5-HT1A in HEK293 and rat cortex):
  in the recombinant cells the antagonist [3H]-MPPF labels 3-4 times as many sites as the agonist (so 25-33% coupled),
  and agonists displace it biphasically; in rat cortex only the high-affinity state was detectable. So the coupled
  share is a property of the preparation: 25-33% (HEK), 53-63% (CHO), 59-74% (rat membranes), 38-63% (human tissue).
- **Newman-Tancredi 1998** (PMID 9550290): see step 3.
- **Dalpiaz 1996** (PMID 8891585, doi 10.1016/0014-2999(96)00429-3; rat cortex, 0 to 35 degrees C, against
  [3H]8-OH-DPAT): serotonin's affinity is temperature-dependent (its van't Hoff plot is linear with a positive slope,
  which on the usual axes means the affinity falls as temperature rises). The abstract gives no magnitude: "needs
  further sourcing" (full text closed).
- **Nenonene 1994** (PMID 8158133, doi 10.1046/j.1471-4159.1994.62051822.x; rat cortex and hippocampus):
  [3H]8-OH-DPAT sees a high-affinity site (0.7-0.8 nM for the radioligand itself) that GppNHp removes by 80%, and a
  low-affinity site insensitive to it at which serotonin's affinity is micromolar.

In vivo side:
- **Udo de Haes 2006** (PMID 16237679, doi 10.1002/syn.20209; CONSCIOUS MONKEYS, [18F]MPPF bolus-infusion PET, with
  microdialysis): fenfluramine raised prefrontal extracellular serotonin 20-fold and 35-fold and the binding potential
  did not change; the authors' reading is that most 5-HT1A receptors are in the low-affinity state in the living brain.
  THIS IS THE DECISIVE DATUM FOR QUESTION 1 (step 7).
- **Udo de Haes 2005** (PMID 15827572, doi 10.1038/sj.npp.1300721; conscious rats, ex vivo autoradiography with
  microdialysis): a 30-fold rise (fenfluramine) lowered [18F]MPPF binding; a 10-fold rise (citalopram + ketanserin) did
  not; same reading by the authors.
- **Bantick 2004** (PMID 14985704, doi 10.1038/sj.npp.1300390; 14 healthy volunteers, [11C]WAY-100635): flesinoxan and
  ziprasidone at doses with central serotonergic effects gave cortical occupancies of 8.7% (SD 13) and 4.6% (SD 17),
  not significant; the authors' reading: antagonists bind both states equally, agonists prefer the high-affinity one.
- **Udo de Haes 2002** (PMID 12211089; six men): the abstract's own reading of its null is that the change in
  serotonin needed to move [18F]MPPF is larger than tryptophan manipulation can give. The human null is read by its
  authors as a statement about the tracer and the size of the challenge, not about serotonin's affinity.
- **Carpenter 1998** (PMID 9608574, doi 10.1016/S0893-133X(97)00198-X; five healthy subjects, continuous lumbar CSF):
  tryptophan depletion lowered CSF tryptophan 92% and plasma tryptophan 85%, but CSF 5-HIAA only 24-40% (mean 31%). A
  metabolite in lumbar CSF, not extracellular serotonin in brain; it is the only human central measure found, and it
  says the depletion behind the human nulls is far from complete.
- **Pinborg 2012** (PMID 22730164, doi 10.1002/syn.21579; six humans, [11C]CUMI-101, citalopram infusion): no change.
- **Maeda 2001, Rice 2001, Zimmer 2003, Hume 2001, Rabiner 2002, Praschak-Rieder 2004**: re-read; as the repository
  already quotes them (`docs/references.bib:15651-15716`, `r8_choice_2026-12-03.md:158-163`).

Full texts tried and closed: Watson 2000 (PMC1572157) and Barnes et al. 2021, the IUPHAR 5-HT receptor review by
GtoPdb's curators (PMID 33370241, doi 10.1124/pr.118.015552, PMC7770494): PubMed connector "PMC sent no full text";
Europe PMC REST fullTextXML HTTP 500 at 20:42:45 and 20:42:54. Paterson 2010 and Newman-Tancredi 1992: 500 a third
time at 20:43:00 and 20:43:07. So the curators' own publication was reached as an abstract only, and its abstract
carries no affinity.

## Step 7. Measurement (Claude Science run run_rkft2dy27gdwewns8zt6db0abv, 27 December 2026; no graph involved)

Pure arithmetic on a competition model, not a measurement on any graph release. F(C) = 1 - R*C/(C + K) is the share
of an antagonist tracer's sites free of serotonin; R is the share of receptors serotonin competes at (R = 1 is the
single-site model behind 37g's 9 nM); change = F(fold*C0)/F(C0) - 1; C0 = 1.4 nM.

Single site (R = 1):

| K (nM) | complete depletion | x10 | x15 | x20 | x30 | x35 |
|---|---|---|---|---|---|---|
| 0.2 | +700.0% | -88.7% | -92.5% | -94.3% | -96.2% | -96.7% |
| 0.794 | +176.3% | -85.2% | -89.9% | -92.4% | -94.9% | -95.6% |
| 1.55 | +90.3% | -81.0% | -86.9% | -90.0% | -93.2% | -94.2% |
| 9 | +15.6% | -54.8% | -65.3% | -71.9% | -79.6% | -82.1% |
| 18.7 | +7.5% | -38.5% | -49.4% | -57.0% | -66.9% | -70.3% |
| 100 | +1.4% | -11.1% | -16.2% | -20.8% | -28.6% | -31.9% |
| 250 | +0.6% | -4.8% | -7.2% | -9.6% | -13.9% | -15.9% |

Single-site K needed to keep a fall under 16%: 64.8 nM at x10, 138.2 nM at x20, 248.5 nM at x35 (under 12%: 91.0,
193.7, 347.7 nM). To keep the rise on complete depletion under 16%: 8.75 nM (12%: 11.67 nM). At C0 = 0.7 and 2.8 nM
the depletion figure is 4.38 and 17.50 nM and the x35 figure 124 and 497 nM.

Two states (serotonin competes at share R with Kh): rise on complete depletion / fall at x35.

| R | Kh 0.2 | Kh 0.4 | Kh 0.794 | Kh 1.55 |
|---|---|---|---|---|
| 0.10 | +9.6% / -1.3% | +8.4% / -2.3% | +6.8% / -3.7% | +5.0% / -5.2% |
| 0.20 | +21.2% / -2.9% | +18.4% / -5.1% | +14.6% / -7.9% | +10.5% / -10.9% |
| 0.30 | +35.6% / -4.9% | +30.4% / -8.4% | +23.7% / -12.8% | +16.6% / -17.3% |
| 0.45 | +64.9% / -9.0% | +53.8% / -14.8% | +40.3% / -21.8% | +27.2% / -28.3% |
| 0.60 | +110.5% / -15.3% | +87.5% / -24.1% | +62.0% / -33.6% | +39.8% / -41.5% |

Largest R compatible with a rise under 16% on COMPLETE depletion: 0.158 (Kh 0.2), 0.177 (0.4), 0.216 (0.794), 0.291
(1.55). Baseline occupancy of the coupled receptors C0/(C0+Kh): 0.88, 0.78, 0.64, 0.47; headroom Kh/C0: 0.14, 0.29,
0.57, 1.11. Partial depletion, two-state R = 0.3, Kh = 0.4: a 30% fall in serotonin gives +2.6%, 50% gives +5.5%, 90%
gives +20.3%. Midpoints of 0.2 and 0.794 nM: geometric 0.398 (pKi 9.4), arithmetic 0.497.

What it shows. (1) The single-site model that produced "K at or above about 9 nM" predicts a 72-82% fall in tracer
binding after the 20- and 35-fold rises of Udo de Haes 2006, where none was seen; applied consistently to that
experiment it would put K at or above about 140 to 250 nM, a value no binding study supports and which contradicts
the 9 nM itself. So the single-site reading is refuted by the in vivo literature it was drawn from, not only by the in
vitro range. (2) With a competing share R, sub-nanomolar Kh is compatible with small tracer changes in both
directions. So what a null bounds is the product (share of tracer-visible receptors serotonin competes at) x (their
baseline occupancy), under a completeness the human studies do not reach. It is not a bound on K.

## Step 8. Licences read (Crossref REST via the reader, 20:47 UTC); a Fable pass records what it reads, the licence cells are Opus's to write

| Work | Crossref licence entry | Saved record, SHA-256 |
|---|---|---|
| Razakarivony 2021, 10.1038/s41398-020-01119-3 | vor, https://creativecommons.org/licenses/by/4.0, start 2021-01-07 | `pages/dc2a5fdf3a639e09.txt`, dc2a5fdf3a639e09ffc9c6f29d34922ec6f62fbb64b5b864656fa91226c40d71 |
| Colom 2021, 10.3389/fnins.2021.622423 | vor, https://creativecommons.org/licenses/by/4.0/, start 2021-03-08 | `pages/384fe62677d68836.txt`, 384fe62677d68836ebefda8ed8ee68812b8a91a0c0511ad6cc7f9d317c2819f5 |
| Shalgunov 2019, 10.1002/med.21552 | vor, http://creativecommons.org/licenses/by/4.0/, start 2018-11-18 | `pages/aa9d65f25a97cd2d.txt`, aa9d65f25a97cd2d4ac47e301ee300325a39585776dd5ea3c57b66c8138d4d71 |
| Finnema 2015, 10.1007/s00213-015-3938-6 | no licence entry in the record | `pages/f9707d1e864998b1.txt`, f9707d1e864998b1928c018d14697350937c7184d300e6586e46d84ede7e35d5 |
| Yokoyama 2016, 10.1093/ijnp/pyw079 | no licence entry in the record | `pages/bf029787b6bec7c7.txt`, bf029787b6bec7c715e99182ffb2fa650dac62a88bf4ad9d34260af2d156441d |
| Colom 2019, 10.3389/fnmol.2019.00255 | see step 9 | |

Finnema 2015 and Yokoyama 2016: licence UNVERIFIED. Routes tried: Crossref (no entry). Routes closed today: the PMC
page (a check that the visitor is human, step 4). Route left: the article's own PDF or the publisher's page, for the
owner or an Opus step: https://doi.org/10.1007/s00213-015-3938-6 and https://doi.org/10.1093/ijnp/pyw079. Both are
flagged open access by Europe PMC (`pages/3b1bfb44da46b090.txt`), which is a flag, not a licence.
The closed-access works (all the abstracts of step 6) were read as PubMed abstracts only; nothing of theirs is stored
beyond the connector's output.

## Step 9. Close

- `pages/pubmed_connector_metadata_batch0.json` saved (the six abstracts of step 3), SHA-256
  e256b2bab2491dd9449c1738350398e9eacf330c456080037eb62e64ff9f1465.
- Colom, Vidal, Zimmer 2019, 10.3389/fnmol.2019.00255: Crossref robots answered 429 once, then the record was read at
  20:46:22: vor, https://creativecommons.org/licenses/by/4.0/, start 2019-10-18; `pages/b09033b31d77bbaa.txt`,
  b09033b31d77bbaa99da37ad9c6f2acb5e576a940b16b75355d1d5d2e97d8a06. Saved, not relied on in the report.
- Line references in the report checked against the repository files with `sed -n`; seven were corrected
  (the rulings draft's widening bullet starts at :641, not :636).
- The report is written in full: `htr1a_affinity_dispute_2026-12-27.md`, state FINISHED with gaps (its section 8).
- Not done, for whoever continues: (1) GtoPdb's six references through the REST API with the owner's key; (2) retry
  Europe PMC fullTextXML for PMC3023404, PMC1132885, PMC1572157, PMC7770494 (HTTP 500 today); (3) the depletion
  papers' full texts; (4) licences of Finnema 2015 and Yokoyama 2016; (5) the word-for-word check of this record's
  paraphrases against the saved copies (Opus); (6) bib entries (Opus); (7) the same question for the 5-HT2A null.
- For the session to tell the owner: GtoPdb's `/DATA/` flat files now sit behind the login (step 2), which
  `CLAUDE.md:199-200` and `scripts/fetch_raw_sources.sh:346` do not yet reflect.
