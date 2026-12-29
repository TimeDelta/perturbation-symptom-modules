# The unresolved-subunit rows: two Fable passes, both stopped by the same model fallback

Class: draft. Written 28 December 2026, extended 29 December 2026.

**What this is.** A research pass on the thirteen rows of `docs/curated_presynaptic_receptors.csv` whose mechanism
cell says the cited study does not resolve the subunit, asking of each whether any source names that subunit for
that step, under the owner's rule of 8 December 2026 that a gene goes on a step only where a source names it there.

**Why it is still partial, twice over.** The first pass began on Fable, was told mid-run it had fallen back to Opus,
and stopped itself as `CLAUDE.md` requires: "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model." The owner asked for a restart; **the restart fell back the same way,
at roughly the same depth of work, and stopped for the same reason.** Neither was finished on the fallback model and
this session did not finish the research either. Six of the thirteen rows still have no verdict.

**Two consecutive passes cut short the same way is itself a finding for the owner**, who may want to weigh that
before a third is spent.

**Nothing is applied.** No CSV row is edited, no gene added or removed, no licence verified. The findings below that
read as corrections the table needs are recorded as findings, not made: the ruling is the owner's.

**What has not been done:** the quotations have had no independent check; the licences are unverified; six rows have
no verdict; and several primaries behind the key statements were never read, which the work list at the end names.

**The saved pages are not committed**, as third-party pages always stay out of git; `manifest.tsv` beside this file
records their addresses and SHA-256. They are also copied into `data/raw/public_pages/`, where this project keeps
saved pages, which is likewise outside git.

---

# Which sources name the subunit: thirteen "not resolved" rows of docs/curated_presynaptic_receptors.csv

Fable 5.2 research pass started 2026-12-28 (UTC), repository at d2b0846a. **Stopped mid-pass when the model fell
back from Fable 5.2 to Opus 5**; see the end. No CSV row was edited, nothing was committed, no licence was verified
(that runs on Opus), nothing was measured on any graph. Row numbers are 1-based data rows.

How it was read. Bibliographic fields and abstracts: the PubMed connector. Full texts: Europe PMC's REST
`fullTextXML`, read with `experiments/read_public_page.py` (saved copies, with address, time and SHA-256, under
`/tmp/claude-0/s/913315976081/scratchpad/presynaptic_subunits/pages/`). Europe PMC answered HTTP 500 three times for
PMC5057237, which is transient and not a refusal; it has not yet been read.

## What the four cited studies resolve

- **PMID 11071365** (Bagdy, Kiraly, Harsing 2000, Neurochem Res 25:1465-73, doi 10.1023/a:1007672008297; rows 25-27
  and 77-79). Rat midbrain raphe slices, [3H]serotonin and [3H]GABA efflux. The only GABA-A agents are muscimol and
  bicuculline, neither subtype-selective: "The GABA(A) receptor agonist muscimol (3 to 30 microM) and the GABA(B)
  receptor agonist baclofen (30 and 100 microM) inhibited [3H]serotonin and [3H]GABA release. These effects of
  muscimol were reversed by the GABA(A) antagonists bicuculline (100 microM)." It resolves nothing about subunit
  composition. Its own conclusion is "the presence of postsynaptic GABA(A) and GABA(B) receptors located on
  serotonergic neurons" - a statement about serotonergic neurons only, so rows 77-79 (GABAergic autoreceptor) rest on
  the bare fact that muscimol also inhibited [3H]GABA release. No PMC copy; abstract only so far.
- **PMID 27498778** (Sun et al. 2016, Acta Pharmacol Sin 37:1325-36, doi 10.1038/aps.2016.66; rows 55-57). Mouse TMN
  slices, ethanol, bicuculline (20 micromol/L) and baclofen. No subtype-selective agent; no subunit in the abstract.
  Full text not yet read (three HTTP 500s).
- **PMID 26463733** (Betelli, MacDermott, Bardoni 2015, Mol Pain 11:64, doi 10.1186/s12990-015-0067-5; rows 71-73).
  Rat spinal lamina III/IV, low-threshold A-fibre terminals, gabazine and muscimol. Full text read: it names no
  subunit of its own and points elsewhere for that - "Furthermore, GABAA receptor subunits are expressed on the
  Abeta and Adelta fiber terminals in this region", citing Paul, Zeilhofer and Fritschy 2012.
- **PMID 25339867** (Trojanova et al. 2014, Front Neural Circuits 8:120, doi 10.3389/fncir.2014.00120; row 74). Full
  text read. **The row's mechanism cell is wrong about this study**: the study labels the terminal with an alpha1
  antibody. Methods: "We used polyclonal rabbit antibodies recognizing the second intracellular loop of the alpha1
  subunit of GlyR (0.75 microg/ml)". Results: "we performed a quantitative analysis of their plasma
  membrane-associated labeling with anti-GlyRalpha1-coupled IG particles in calyceal segments". Discussion:
  "indicating relatively mobile presynaptic alpha1 homomeric GlyRs". (The saved copy writes the Greek letters as
  single characters; the quotations above spell them out.)

## Row 74 - GLRA1, glycine on glutamatergic terminals (calyx of Held)

The cited study names alpha1 at the terminal itself, by immunogold against the alpha1 subunit on vGluT1-labelled
calyceal membrane. A second source, the same laboratory's earlier paper, names it by subunit composition: PMID
23175852 (Hruskova et al. 2012, J Neurosci 32:17012-24, doi 10.1523/JNEUROSCI.1547-12.2012), "In contrast,
presynaptic receptors on glutamatergic calyx of Held terminals were composed of dispersed, homomeric alpha1
receptors." Turecek is an author of both, so these are not independent groups; a second independent source was not
yet searched for.

**Verdict: row 74 keeps GLRA1**, cites PMID 25339867 for the alpha1 immunogold at the terminal and PMID 23175852
beside it, and **its mechanism cell must stop saying the subunit is not resolved in the cited study**. Not a GABA-A
row, so the obligatory-vs-subtype question does not arise; alpha1 here is a named subtype, not an obligatory one.

## Rows 25-27 - serotonergic raphe, PMID 11071365

A source names a subunit for the serotonergic raphe neuron, and it contradicts row 25. PMID 8393540 (Gao, Fritschy,
Benke, Mohler 1993, Neuroscience 54:881-92, doi 10.1016/0306-4522(93)90582-z), rat raphe, subunit-selective antisera
with double and triple immunofluorescence: "The vast majority of serotonergic neurons express strong alpha
3-subunit-immunoreactivity, but are devoid of alpha 1-subunit staining."

So for row 25 the finding is not absence of evidence but evidence against: alpha-1 is reported absent from
serotonergic raphe neurons, and alpha-3 (GABRA3) is the subunit named for them. No source naming a beta or a gamma
subtype for serotonergic raphe neurons had been searched for when the pass stopped, so rows 26 and 27 stand
unresolved.

Which claim each row makes: GABRA1 on row 25 is **a choice among subtypes** (six alpha genes), and the choice is
contradicted. GABRB2 (row 26) is likewise a choice among three betas. GABRG2 (row 27) is a choice among three gammas;
that a gamma is present is obligatory for a benzodiazepine-sensitive receptor, that it is gamma2 is not.

## Rows 55-57 - histaminergic TMN, PMID 27498778

Two sources name gamma2 in histaminergic TMN neurons, from independent groups:

1. PMID 12405960 (Sergeeva, Eriksson, Sharonova, Vorobjev, Haas 2002, Eur J Neurosci 16:1472-82, doi
   10.1046/j.1460-9568.2002.02221.x), rat, single-cell RT-PCR of 12 GABA-A subunits plus immunocytochemistry in
   acutely isolated tuberomamillary neurons: "Immunocytochemistry and pharmacological analysis of whole-cell
   GABA-currents in these neurons revealed that all carry the gamma2-subunit protein and that all receptors contain
   at least one gamma-subunit."
2. PMID 27807161 (Uygun et al. 2016, J Neurosci 36:11171-84, doi 10.1523/JNEUROSCI.3714-15.2016), mouse, genetic swap
   of the zolpidem-insensitive gamma2I77 subunit for gamma2F77 in histaminergic neurons: "GABA_A_ receptors in the
   frontal motor neocortex and hypothalamic (tuberomammillary nucleus) histaminergic-neurons of gamma2I77 mice were
   made selectively sensitive to zolpidem by genetically swapping the gamma2I77 subunits with gamma2F77 subunits."
   This is a conditional genetic manipulation of the named gene in the named population, which is the standard Group D
   met for row 86. Its full text was not yet read.

Row 57 (GABRG2) therefore has sources that name it for this population, pending the full-text checks. Rows 55 and 56
(alpha1, beta2) do not, from anything read: Sergeeva 2002's single-cell RT-PCR covers 12 subunits and its abstract
reports no alpha or beta subtype; the full text was not yet read, and that paper is the obvious place where an alpha
and a beta subtype for these neurons may be named. **That full-text read is the first thing a restart should do.**

Which claim each row makes: GABRG2 (row 57) is on the boundary - a gamma subunit is obligatory in the
zolpidem-sensitive receptors these papers study, and gamma2 is also named as the particular gamma ("all carry the
gamma2-subunit protein"), so here the subtype itself is named rather than inferred. GABRA1 (55) and GABRB2 (56) are
choices among subtypes.

## Rows 71-73 - glutamatergic low-threshold afferent terminals, PMID 26463733

The source the cited study points to names alpha subunits in those terminals, alpha1 among them but not selectively:
PMID 22522945 (Paul, Zeilhofer, Fritschy 2012, J Comp Neurol 520:3895-911, doi 10.1002/cne.23129), mouse, subunit-
specific antibodies with afferent markers: "Finally, all four subunits could be detected within primary afferent
terminals. C-fibers predominantly contained either alpha2 or alpha3 subunit immunoreactivity; terminals from
myelinated (Abeta/Adelta) fibers were colabeled in roughly equal proportion with each subunit." The four subunits are
alpha1, alpha2, alpha3 and alpha5 ("a distinct, partially overlapping laminar distribution of alpha1-3 and alpha5
subunit immunoreactivity"). Betelli et al. recorded from low-threshold A-fibre inputs, so these are the terminals in
question.

That is a source naming alpha1 in this terminal population, but naming it as one of four found in roughly equal
proportion, not as the subunit of the receptor. Whether that meets the standard set by row 86 is for the owner: it is
immunolabelling of the terminal that names the gene, which the brief lists as a qualifying kind of evidence, but it
names three other alpha genes in the same terminals with the same weight. Rows 72 and 73 (beta2, gamma2) have no
source from anything read: Paul 2012 names no beta or gamma subtype. The full text of Paul 2012 was not read, and a
second, independent source for alpha1 in these terminals was not yet searched.

Which claim each row makes: all three are choices among subtypes.

## Rows 77-79 - GABAergic raphe neurons, autoreceptor, PMID 11071365

A source names alpha1 for this population: PMID 8393540 (Gao et al. 1993), same paper as above: "In contrast, both
the alpha 1- and alpha 3-subunit-immunoreactivities are present in glutamate decarboxylase-positive neurons." That is
subunit-specific immunolabelling of GAD-positive raphe neurons, naming alpha1 - and alpha3 with it. So row 77's gene
is named for the population, though not to the exclusion of alpha3; a second independent source was not yet searched.
Rows 78 and 79 (beta2, gamma2) have no source from anything read.

A separate defect of rows 77-79, noted while reading: the cited paper's own conclusion places the GABA-A receptor on
serotonergic neurons ("the presence of postsynaptic GABA(A) and GABA(B) receptors located on serotonergic neurons");
for GABAergic neurons it reports only that muscimol inhibited [3H]GABA release, which in a slice does not by itself
place the receptor on the GABAergic neuron rather than upstream of it. The autoreceptor reading of these rows may
need its own source quite apart from the subunit question.

Which claim each row makes: choices among subtypes, all three.

## What a restart should do first

1. Europe PMC `fullTextXML` for **PMC5057237** (Sun 2016) - three HTTP 500s, transient, retry the same address.
2. Full text of **PMID 12405960** (Sergeeva 2002, PMC not checked) - the single-cell RT-PCR table of 12 subunits is
   the place an alpha and a beta subtype for histaminergic neurons would be named, and it decides rows 55 and 56.
3. Full text of **PMID 27807161** (PMC5148237) for the gamma2 swap's wording in histaminergic neurons, and of **PMID
   22993424** (PMC3466043, Zecharia 2012) to see which GABA-A gene was deleted in HDC-expressing neurons.
4. Full text of **PMID 22522945** (Paul 2012) for whether alpha1 is named in myelinated-afferent terminals more
   specifically than the abstract does, and a second independent source for it.
5. A second independent source for alpha1 on GAD-positive raphe neurons (rows 77), and any source naming a beta or
   gamma subtype in raphe serotonergic or GABAergic neurons (rows 26, 27, 78, 79) - single-cell transcript data for
   dorsal raphe GAD and TPH neurons would be the route.
6. A second independent group for alpha1 at the calyx of Held (row 74), Turecek being an author of both sources held.

---

# Restart of 2026-12-29 (Fable 5.2, repository at b744186f)

Also stopped by a fallback to Opus 5, after reading three of the four full texts owed. Rows 25, 57, 71 and 74 were
not redone. Nothing was committed and no row edited.

How the three were read. Europe PMC's `fullTextXML` answered HTTP 500 again for all three (transient, not a refusal;
two further attempts each). `www.jneurosci.org` answered 403 (a refusal) for the two J Neurosci papers, and
`www.nature.com`'s robots file answered 503 twice, so that page was not read. A failed source is not a finished
search: the second source tried, PMC's own article pages, served all three, read with
`experiments/read_public_page.py` (saved copies with address, time and SHA-256 under `pages/`). The PubMed
connector's full-text tool returned abstract only for two of them.

## Rows 55-56, second pass - histaminergic TMN alpha and beta subunits

Three statements were found, and they disagree about the beta subtype.

1. **The cited study itself, Sun et al. 2016** (PMID 27498778, doi 10.1038/aps.2016.66), discussion: "The GABAergic
   synapses formed on histaminergic TMN neurons express at least nine different GABAA receptor subunits: alpha1,
   alpha2, alpha5, beta1, beta2, beta3, gamma1, gamma2, and epsilon". (The saved page writes the Greek letters as
   single characters.) This is a review sentence carrying one superscript citation, whose identity was not confirmed
   before the stop - the reference list was printed but not counted, so it must not be reported as a particular
   paper. Sun's own conclusion on subtype is: "Hence, the specific GABAA receptor subtype responsible for the effect
   of ethanol in the TMN remains to be examined in further studies."
2. **Zecharia et al. 2012** (PMID 22993424, doi 10.1523/JNEUROSCI.2931-12.2012), introduction: "Because histaminergic
   neurons express the GABAA receptor alpha1, alpha2, alpha5, beta1, beta3, and gamma2 subunit genes (Sergeeva et
   al., 2002, 2010; Zecharia et al., 2009; Yanovsky et al., 2012)". **No beta2.**
3. **Uygun et al. 2016** (PMID 27807161, doi 10.1523/JNEUROSCI.3714-15.2016), twice: "Histaminergic neurons express
   alpha1beta3gamma2 and alpha2beta3gamma2 GABAA receptors (Fritschy and Mohler, 1995; Sergeeva et al., 2002;
   Zecharia et al., 2009, 2012; May et al., 2013)" and, in the discussion, "Histaminergic neurons principally express
   alpha1beta3gamma2 and alpha2beta3gamma2 GABAA receptors". **beta3, not beta2.**

So **row 55 (GABRA1, histaminergic) now has sources that name alpha1 for this population** - two of them, Zecharia
2012 and Uygun 2016, from the same laboratory group (Wisden/Franks), both citing Sergeeva 2002 and Fritschy & Mohler
1995 as the primary evidence; those primaries were not themselves read, and Sergeeva 2002's single-cell RT-PCR table
remains the first thing a restart should read. Which of the two kinds this is: alpha1 is **named as the particular
alpha**, not inferred from obligatory composition - but named alongside alpha2 in the same breath, so it is one of
two named alphas rather than the alpha.

**Row 56 (GABRB2, histaminergic) is contradicted by the better evidence.** Two sources name beta1 and beta3 for these
neurons and omit beta2, one of them stating the composition as alpha1beta3gamma2/alpha2beta3gamma2; the single
sentence that does list beta2 is a review sentence in the cited study whose own citation was not resolved, and that
same paper says the subtype is unresolved. A Fable pass should read Sergeeva 2002 and Yanovsky 2012 (Pflugers Arch
463:187-199, doi 10.1007/s00424-011-0988-4, "GABAA receptors involved in sleep and anaesthesia: beta1- versus
beta3-containing assemblies") before this is final, but on what is read the row's gene looks wrong, with GABRB3 the
candidate the sources name.

## Row 57 confirmation found while reading (not redone, recorded because it is now verbatim)

Zecharia 2012 is a second conditional deletion of the named gene in the named population, independent of Uygun:
"crossing HDC-Cre mice with a line containing a conditional gabrg2 allele (gamma2I77lox) (Wulff et al., 2007), where
exon 4 is flanked by loxP sites, to produce HDC-Delta-gamma2 mice", and "immunocytochemistry with a gamma2
subunit-specific antibody showed loss of signal in HDC-positive neurons (Fig. 5B), but not other brain regions".

## Still owed when the pass stopped a second time

Rows 26, 27, 72, 73, 78 and 79 have no verdict and nothing read this restart bears on them. The work list is the
predecessor's, less what is above: Sergeeva 2002 (PMID 12405960) full text and its RT-PCR table; Paul 2012 (PMID
22522945) full text and a second independent source for alpha1 in myelinated-afferent terminals; a beta or gamma
subtype for raphe serotonergic or GABAergic neurons (single-cell transcript data for dorsal raphe TPH and GAD
neurons); a second independent source for alpha1 on GAD-positive raphe neurons (row 77); a second independent group
for alpha1 at the calyx of Held (row 74); and Yanovsky 2012 for the TMN beta subtype.
