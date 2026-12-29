# Every row that names a gene its own mechanism says was not resolved

Class: record. Recorded 29 December 2026. Append only.

**Why.** Decision 9.201 took GABRB2 off four rows of `docs/curated_presynaptic_receptors.csv` because a complete
grid of twelve rows named genes by convention rather than from a source. Checking a numbering correction afterwards
turned up a row outside that grid doing something similar, so the owner asked for the whole table to be swept. This
is that sweep. **Nothing is applied**: no row is edited, no gene added or removed. Read on `main` at 40cf499b, on
the table as it stands after 9.201, 91 rows.

## Method, and what it can and cannot find

Every one of the 91 rows' `mechanism` cells was read, not a guessed pattern matched, and any wording admitting that
the cited study did not pin the gene down was collected: "not resolved", "not determined", "not specified",
"presumed", "putative", "principal", "predominant", "subtype", "isoform", "composition", "homomeric".

**What this finds**: rows whose own text admits the gene is not resolved. **What it cannot find**: a row that names
a gene with no hedge at all and is unsourced anyway. That needs each cited study read against its row, which is
research and a much larger job than a text sweep. So this sweep's 12 rows are a floor, not a ceiling.

## The result: 12 rows, and 4 of them are outside the grid 9.201 ruled on

| rows | gene | wording | what is picked |
| --- | --- | --- | --- |
| 25, 54, 69, 74 | GABRA1 | "GABA-A; principal alpha subunit, composition not resolved in cited study" | one of six alpha subunits |
| 26, 55, 70, 75 | GABRG2 | "GABA-A; principal gamma subunit, composition not resolved in cited study" | one of three gamma subunits |
| **21, 82, 91** | **ADRA1A** | "Gq (alpha1; **subtype not resolved in cited study**)" | one of three alpha-1 adrenoceptors |
| **71** | **GLRA1** | "alpha-homomeric GlyR; **subunit not resolved in cited study**" | one of three alpha subunits |

The eight GABA-A rows are the grid 9.201 covers, now stripped of its four GABRB2 rows. The other four are new.

## The adrenoceptor rows are the same defect in another receptor family

Rows 21 (serotonergic, somatodendritic, PMID 25547714), 82 (GABAergic, presynaptic terminal, PMID 10691235) and 91
(glycinergic, presynaptic terminal, PMID 10691235) each name **ADRA1A** while saying the subtype was not resolved.
"Alpha1" in those mechanisms is the **receptor class**, alpha-1 adrenoceptors, of which there are three subtypes:
alpha-1A, alpha-1B and alpha-1D, that is ADRA1A, ADRA1B and ADRA1D.

Three things make this a stronger case than a single row:

1. **Neither sibling appears anywhere in the table.** ADRA1B and ADRA1D are absent from all 91 rows, so nothing
   suggests the curation weighed the three subtypes and chose.
2. **Two different cited studies.** 25547714 and 10691235 are separate papers, so this is not one study's wording
   carried through; it is a habit applied across sources.
3. **The other adrenoceptor rows carry no hedge.** Rows 6, 22, 32 and 33 name ADRA2A, and row 34 ADRB2, with
   mechanisms that state a transduction route and admit nothing unresolved. Whatever stands behind those rows, these
   three are marked by their own text as different.

## The glycine row

Row 71 (glutamatergic, presynaptic terminal, PMID 25339867) names **GLRA1** while saying the subunit was not
resolved. GLRA2 and GLRA3 appear nowhere in the table. Its wording is more careful than the GABA-A grid's, since
"alpha-homomeric" is a structural claim a study can support, but the gene in the gene column is still one alpha
subunit chosen from three.

## What this leaves for the owner

**Nothing here is applied, and these four rows are outside 9.201.** The questions, in the order a pass would take
them:

1. Do the three cited studies name an alpha-1 subtype anywhere in their full texts, or only the class? If only the
   class, the four rows fall under the same rule the twelve did.
2. Does PMID 25339867 name a glycine receptor alpha subunit, or only an alpha-homomeric receptor?
3. If none of them names a subtype, does the ruling that applied to GABRB2 apply here too, or does the owner want
   these weighed one at a time, as the standing rule for related decisions asks?

A pass on these four needs Fable and would read four full texts: 25547714, 10691235 (two rows), and 25339867.

## The four papers read (29 December 2026): row 71's gene is sourced, and this record had it backwards

A Fable pass, on Fable 5.2 throughout with no fallback, read what it could of the four cited studies. **One result
corrects this record.** Nothing is applied.

| row | gene | does the cited study name the subtype? | what was read |
| --- | --- | --- | --- |
| 71 | GLRA1 | **Yes**, alpha1, at the right terminal | full text |
| 21 | ADRA1A | **No, on what was read**: the class only | abstract, plus an index of the body |
| 82 | ADRA1A | **No, on what was read**: the class only | abstract |
| 91 | ADRA1A | **No**: the same sentences as row 82 | abstract |

### Row 71: the gene is supported and the row's own hedge is the error

**This record put row 71 with the convention cases. That was wrong.** Trojanova et al. 2014 (PMID 25339867,
doi 10.3389/fncir.2014.00120) names the alpha1 subunit throughout its body, at the population and site the row
gives. Four quotations, each checked word for word against the saved copy by this session:

- Introduction: "GlyRs on nerve terminals form homomers of α1 subunits which disperse onto the presynaptic plasma
  membrane"
- Methods: "We used polyclonal rabbit antibodies recognizing the second intracellular loop of the α1 subunit of
  GlyR (0.75 µg/ml)"
- Results: "plasma membrane-associated labeling with anti-GlyRα1-coupled IG particles in calyceal segments"
- Abstract, for the site: "we examined the distribution of GlyRs in the rat glutamatergic calyx of Held nerve
  terminal using high-resolution pre-embedding immunoelectron microscopy"

A check of the saved text found **no occurrence of alpha2, alpha3 or any GLRA string**: the paper writes "α1 subunit
of GlyR" and never a gene symbol. So **the defect on row 71 is its mechanism text, not its gene**: the cell reads
"subunit not resolved in cited study" when the cited study resolves it. Only the abstract leaves the number off,
with "α homomeric GlyRs", which is likely where the row's wording came from.

**Two limits on that, from the pass.** The paper's own evidence is one polyclonal anti-alpha1 antibody with no test
against alpha2 or alpha3 reported in it, and "homomeric" is carried from the earlier works it cites, which were not
read. So the gene is named for the step, which the rule asks, while the assembly claim rests on citation.

### Rows 21, 82 and 91: not settled, and both full texts were refused

Weber et al. 2015 (PMID 25547714) names only the class in its abstract, "α1-adrenoceptor-mediated excitation was
unchanged", with no subtype MeSH heading. Its body was not read. As a substitute the pass queried Europe PMC's
**search index of the body** term by term, which returned hits for phenylephrine, norepinephrine and "α1-adrenoceptor"
and **no hits for α1A, α1B, α1D, Adra1a/b/d, "subtype", prazosin, 5-methylurapidil, BMY, WB4101, cirazoline, A61603
or methoxamine**, against a nonsense control. That is suggestive and the pass says plainly what it is: "an index, not
the text", with no body quotation behind it.

Baba, Shimoji and Yoshimura 2000 (PMID 10691235), behind rows 82 and 91, names the class for both populations at the
terminal: "This augmentation was mimicked by an alpha1-receptor agonist, phenylephrine (10-60 microM), and inhibited
by alpha1-receptor antagonists prazosin (0.5 microM) and 2-(2,6-dimethoxyphenoxyethyl) amino-methyl-1,4-benzodioxane
(0.5 microM)." **Phenylephrine and prazosin do not separate the three subtypes.** The third compound is WB-4101 by
its chemical name, historically alpha-1A-preferring, which is the one open point: the body might say more than the
abstract, though WB-4101 also binds alpha-1D with high affinity and at 0.5 µM would likely block all three.

**For the owner to open**, both refused here: `https://pmc.ncbi.nlm.nih.gov/articles/PMC4397405/` (Weber), and for
Baba, which OpenAlex lists as free to read at the publisher,
`https://pubs.asahq.org/anesthesiology/article-pdf/92/2/473/405508/0000542-200002000-00030.pdf`. Routes already tried
and refused are listed in the pass's report; lww.com and asahq.org answered 403 or a robots rule, Europe PMC's
full-text service answered 500 or timed out eight times for Weber, and Consensus was not used because neither article
carries an open licence.

### So the sweep's four rows are now three

GLRA1 on row 71 leaves the list of genes picked by convention; its wording is what needs correcting, and that is a
separate and smaller matter. The three ADRA1A rows remain, unsettled rather than settled against: their abstracts
name the class, their compounds do not separate the subtypes, and neither body has been read.

## Row 71's wording corrected (29 December 2026)

On the owner's instruction, row 71's mechanism cell is corrected to state what the cited study supports, separating
the part it names from the part it carries:

- **was**: "ionotropic chloride, depolarizing in terminals (alpha-homomeric GlyR; subunit not resolved in cited study)"
- **now**: "ionotropic chloride, depolarizing in terminals (GlyR alpha1 subunit named in cited study; homomeric
  assembly carried from the works it cites)"

The subunit half is verified: four quotations from Trojanova 2014 naming alpha1, at the calyx of Held, checked word
for word against the saved copy, with no occurrence of alpha2, alpha3 or any GLRA string anywhere in the paper. The
assembly half is kept but marked, because the paper states "homomers of alpha1 subunits" with six citations behind
it and reports no assembly experiment of its own.

**The gene is unchanged.** GLRA1 stays, now with wording that matches its source. Eleven rows still carry "not
resolved in cited study": the eight of the GABA-A grid and the three ADRA1A rows, which remain unsettled.

## The three ADRA1A rows are ruled and removed (29 December 2026, later)

This record left the three ADRA1A rows "unsettled rather than settled against", having read abstracts only. They are
settled by decision 9.208: the Group D recheck of the same day read further, the owner ruled that a lamina X source
does not name the gene for a lamina II row ("No, the lamina has to match"), and all three rows are removed, the table
going from 91 rows to 88. The grounds are in `docs/records/2026-12/adra1a_lamina_ruling_2026-12-29.md`. Eight rows
now carry "not resolved in cited study", the four GABRA1 and four GABRG2 rows of the GABA-A grid, at rows 24, 25, 53,
54, 68, 69, 73 and 74 of the 88.
