# Progress log: presynaptic row corrections (condition 1 of decision 9.122's ruling of 15 December 2026)

Fable pass, 21 December 2026. Report: `presynaptic_row_corrections_2026-12-21.md`. Saved sources:
`data/raw/public_pages/fable_2026-12-21_presynaptic_row_corrections/` (connector texts) and `data/raw/public_pages/` (pages
read with `experiments/read_public_page.py`; out of git). No CSV is edited and no commit is made by this pass.

## Step 0 (start)

- Read `CLAUDE.md` whole, and row 9.122 of `docs/open_decisions.md` (the paragraphs on the presynaptic rows).
- Read the seven named rows (ten data rows: 8, 9, 10, 11, 18, 21, 28, 86, 89, 95) of
  `docs/curated_presynaptic_receptors.csv` (95 data rows) as they stand on `main`.
- Neighbouring rows noted for context: row 7 (CHRNB2, same PMID 22396410, different quote); row 70 (HRH3
  glutamatergic, PMID 21195747, whose quote holds the "no effect on [3H]-GABA release in globus pallidus" statement);
  row 84 (HTR1A on GABAergic); rows 37, 48 (HRH3, PMID 17327487).
- Next: Group A, read PMID 11821026 and search for a source stating a sign for somatodendritic 5-HT1A on 5-HT release.

## Step 1 (cited papers' PubMed records)

- Read the PubMed records (abstract level) of the six PMIDs the rows cite plus row 70's: 11821026, 35447544, 22396410,
  25547714, 10691235, 21195747. Saved: `presynaptic_row_corrections_2026-12-21/pubmed_metadata_cited_pmids.json`
  (sha256 d0b3c6f9...). Every `supporting_quote` in the ten rows is in its abstract (Greek letters in PubMed, spelled
  out in the CSV). PMC copies exist for 22396410 (PMC3742968) and 25547714 (PMC4397405); none for the other four.

## Step 2 (Group A, row 18: sources found)

- PubMed search route; records saved in `pubmed_metadata_group_a.json` (sha256 a6df836a...) and
  `pubmed_metadata_group_a_knockouts.json`.
- PMID 9863668 (Adell and Artigas 1998, Br J Pharmacol; PMC1565710): local 8-OH-DPAT perfused in the median raphe
  "decreased the efflux of 5-HT", reversed by WAY-100635; no tonic control at baseline. Supports -1, phasic.
- PMID 15009637 (Bortolozzi et al. 2004, J Neurochem): 8-OH-DPAT reduced dorsal raphe 5-HT to 30% of basal in
  wild-type mice "but not in 5-HT1A-/- mice"; baseline equal. Genetic proof the reduction is through HTR1A.
- PMID 2466516 (Sharp et al. 1989): systemic 8-OH-DPAT reduces hippocampal 5-HT. Supports -1 (systemic route).
- PMID 11071365 (Bagdy et al. 2000; already cited by row 84): 8-OH-DPAT inhibited electrically stimulated
  [3H]serotonin release in raphe slices, reversed by WAY-100135. Supports -1.
- Disagreements to record: PMID 7682600 (Adell et al. 1993), local 8-OH-DPAT at 1 or 10 microM "did not change" raphe
  5-HT output; PMID 11299323 (Parsons et al. 2001) baseline 5-HT elevated in knockouts, against PMID 15009637 and the
  row's own PMID 11821026 (no difference).
- Finding outside the seven rows: PMID 11071365's abstract says 8-OH-DPAT's effect on [3H]GABA release was blocked by
  tetrodotoxin and absent after serotonin depletion, so row 84 (HTR1A on GABAergic neurons) is not what that paper
  concludes. To report.
- Next: read the two Knobelman papers' abstracts; write Group A in the report; then Group B.

## Step 3 (Group A written)

- Read abstracts of PMID 11504806 and 11504805 (Knobelman et al. 2001, independent of the Artigas group): 5-HT1A
  knockouts "failed to demonstrate reduction of extracellular 5-HT" to systemic R-8-OH-DPAT. Saved in
  `pubmed_metadata_group_a_knockouts.json` (sha256 fb427e59...).
- Read the loader docstring: a somatodendritic row's sign is the effect on release by way of firing; every row needs a
  gene (so "no gene" = row removed unless the loader changes).
- Group A is written in the report. Proposal: keep -1, replace citation with PMID 15009637, second source 11504806.
- Quotes not yet machine-checked; the check script is the next thing to write, then Group B (HRH3 on serotonin and on
  GABA release).

## Step 4 (Group B: sources read and section written)

- PubMed searches: H3 and serotonin release; H3 and GABA release. 18 records read at abstract level, saved in
  `pubmed_metadata_group_b.json` (sha256 dfb0f02a...).
- Serotonin, sign stated (-1): PMID 1965326 (Fink et al. 1990, cortex slices and synaptosomes), PMID 3412497
  (Schlicker et al. 1988, same laboratory), PMID 15470136 (Threlfell et al. 2004, independent, substantia nigra pars
  reticulata; PMC6729965). Absence: PMID 22115898 (olfactory bulb).
- GABA, sign stated (-1): PMID 11483709 (Jang et al. 2001, ventromedial hypothalamus, P/Q-type channels; PMC2278729),
  PMID 29170631 (Takei et al. 2017, insular cortex; PMC5684127), PMID 11325806 and 9252235 (Arias-Montano group,
  striatum and substantia nigra, D1-dependent component). Absence: globus pallidus (PMID 21195747, 24884070),
  thalamus (17027043), olfactory bulb (22115898), all one laboratory; anterior hypothalamus in vivo (9379777).
- PMID 24884070 is the "second source" of row 9.122: no effect alone, but inhibits A2A-stimulated GABA release, so the
  pallidal absence is conditional. PMID 30565027: no change in calcium entry at pallidal terminals; cAMP-level.
- Proposal: both rows keep -1, new citations (1965326; 11483709), species `rodent`, restrictions recorded.
- `check_quotes.py` written; it pairs the report's double quotes and checks each quotation against the saved copies.
  All Group A and B quotations pass.
- Full texts not read for Group B (abstract-level only); said so in the report.
- Next: Group C, full text of PMID 22396410 (PMC3742968) through the PubMed connector.

## Step 5 (Group C: the full text of PMID 22396410)

- The PubMed connector's full-text tool returned nothing for PMC3742968 ("PMC sent no full text for PMC3742968").
  Second route, Europe PMC's REST full text: HTTP 500 three times (23:53, 23:54, 23:54 UTC), transient, not a refusal.
  Third route, the PMC article page read with `experiments/read_public_page.py`: read, saved as
  `data/raw/public_pages/f156392bf884120f.html` (sha256 f156392bf884120f...). The text extracted from it is
  `presynaptic_row_corrections_2026-12-21/exley2012_fulltext_from_pmc_page.txt`; `pages_read.txt` lists the page so
  the quote checker reads it. www.jneurosci.org answered 403, a refusal, and was not read through any other route.
- Licence seen while reading (recorded, not verified; licence verification runs on Opus): the saved PMC page carries
  only NLM's standard "PMC Copyright Notice" and "PMC Disclaimer" links, no per-article licence statement.
- What the full text shows, per gene: alpha4 and alpha6 and beta3 are necessary in NAc core; alpha5 is not ("In alpha5
  nulls by contrast, the frequency sensitivity of DA release in drug-free conditions followed a bell-shaped curve
  unlike the other null mice"); in CPu no single subunit is necessary, alpha4's dominant control "critically requires
  alpha5", and alpha6 function "requires beta3".
- The sign is frequency-dependent, which bears on all five rows 7 to 11: antagonists lower evoked dopamine at low
  frequency and raise it at 100 Hz ("bidirectional effects on evoked [DA]o").
- Next: write Group C, then Group D (whether any source names ADRA1A itself).

## Step 6 (STOPPED: the model changed from Fable to Opus mid-pass)

- Immediately after step 5 was logged, the session's model changed from Fable 5.2 to Opus 5. CLAUDE.md, "Models":
  research is done on Fable, and "A research step whose model falls back from Fable is stopped and reported, not
  finished on the fallback model." So this pass stops here and reports; it writes no further findings.
- Done on Fable and safe to rely on: Group A (row 18) and Group B (rows 28, 89), written in the report with every
  quotation machine-checked (`check_quotes.py`, 58 quotations, 0 failures); the sources for Group C read and
  summarised in step 5 above.
- Not done: the Group C section of the report (rows 8 to 11), and all of Group D (rows 21, 86, 95), for which no
  source was searched or read at all.
- For the pass that continues this (on Fable): start from step 5's notes and
  `presynaptic_row_corrections_2026-12-21/exley2012_fulltext_from_pmc_page.txt` (the full text of PMID 22396410, from
  the saved PMC page), which is read and needs only to be written up per gene with its restriction and with the
  frequency-dependence of the sign; then Group D from nothing. Run `python -I
  data/raw/public_pages/fable_2026-12-21_presynaptic_row_corrections/check_quotes.py` after each section, and add any page
  read with `experiments/read_public_page.py` to `pages_read.txt` so the checker sees it.

## Step 7 (restart on Fable: predecessor's work read)

- Second Fable pass, 21 December 2026, continuing from step 6. Read first, as CLAUDE.md asks: `CLAUDE.md` whole, this
  progress log, the report `presynaptic_row_corrections_2026-12-21.md`, the saved sources directory, and
  `check_quotes.py` (re-run from the root: 60 quotations against 10 texts, 0 pieces not found).
- Re-read the saved full text `exley2012_fulltext_from_pmc_page.txt` whole, to check step 5's per-gene summary rather
  than take it on trust. It holds. The sentences that carry it, verbatim:
  - NAc core, alpha4/alpha6/beta3 necessary: "These data suggest that the beta2* nAChRs regulating DA release in NAc
    core depend strongly on alpha6, alpha4, and beta3 subunits, but less so on alpha5 subunits" (Greek letters in the
    saved copy).
  - alpha5 not necessary in NAc core: "In alpha5 nulls by contrast, the frequency sensitivity of DA release in
    drug-free conditions followed a bell-shaped curve unlike the other null mice."
  - CPu: "no single type of subunit (of alpha4-alpha6, beta3) is necessary to support nAChR regulation of DA release
    by ACh/nicotine"; "that alpha6 function requires beta3, and that alpha4 function critically requires alpha5".
  - Frequency dependence of the sign: in wild-type NAc core "alpha-CtxMII (30 n m ) reduced [DA] o evoked by low
    frequencies (<=10 Hz) but promoted frequency sensitivity, which increased [DA] o evoked by high frequency (100
    Hz)", and in alpha5 nulls the antagonist acted "with bidirectional effects on evoked [DA] o"; nicotine, which
    desensitises, "reduced 1p release".
  - Preparation: striatal slices from knockout mice, fast-scan cyclic voltammetry; release "was not modulated by
    glutamate or GABA antagonists".
  - The paper states nothing about ion permeation, so the rows' mechanism cell "ionotropic cation" rests on no
    sentence of it.
- Next: per-gene second sources for rows 8 to 11 (PubMed searches for each subunit's knockout and striatal dopamine
  release), then write Group C, then Group D from nothing.

## Step 8 (STOPPED again: the model changed from Fable to Opus, as in step 6)

- Immediately after step 7 was logged, this pass's model changed from Fable 5.2 to Opus 5, the same fallback that
  stopped the predecessor at step 6. CLAUDE.md, "Models": research is done on Fable, and "A research step whose model
  falls back from Fable is stopped and reported, not finished on the fallback model." Turning what a source says into
  a curated row is research by that section's own definition, so this pass stops here and writes no finding of its
  own beyond step 7.
- Done on Fable in this pass and safe to rely on: step 7, which is a check of the predecessor's step 5 against the
  saved full text (it holds) plus the verbatim sentences that carry it and the frequency-dependence sentences. No
  new source was read; no row was written.
- Still owed, both needing a pass on Fable: the Group C section of the report (rows 8 to 11, with per-gene second
  sources still to be searched) and the whole of Group D (rows 21, 86, 95), for which nothing has been read.
- Nothing was committed, no CSV was touched, `check_quotes.py` is unchanged (60 quotations, 0 failures), and the
  report itself is unchanged by this pass, so its closing section still says Groups C and D are owed, which is still
  true.

## Step 9 (third Fable pass, Group D only: predecessors' work read)

- Third Fable pass, 21 December 2026 (model Fable 5.2 at the start), scope Group D alone (rows 21, 86, 95); Group C
  stays owed and is not touched. Read first: `CLAUDE.md` whole, this log (steps 0 to 8), the report, the saved
  sources directory and `check_quotes.py`.
- The three rows as they stand in the CSV on `main` (95 data rows), read from the file:
  - row 21: `ADRA1A, noradrenaline, serotonergic, heteroreceptor, somatodendritic, 1, mechanism as written (alpha1,
    subtype not resolved), rodent, PMID 25547714, doi 10.1038/npp.2014.332`; the quote is the abstract's sentence on
    alpha1-adrenoceptor-mediated excitation being unchanged in the Gria1 knockouts.
  - rows 86 and 95: `ADRA1A, noradrenaline, GABAergic` (86) and `glycinergic` (95), `heteroreceptor,
    presynaptic_terminal, 1`, same mechanism text, `rodent, PMID 10691235, doi 10.1097/00000542-200002000-00030`; one
    quote for both, the abstract's closing sentence on presynaptic alpha1 receptors in the substantia gelatinosa.
- No other row of the table carries an alpha1 gene (ADRA1B, ADRA1D absent); the other adrenoceptor rows are ADRA2A
  (rows 6, 22, 33, 34).
- Abstracts of both cited PMIDs are already saved in `pubmed_metadata_cited_pmids.json` (step 1).
- Next: read the full text of PMID 25547714 (PMC4397405) and of PMID 10691235; then search for subtype-resolved
  sources (alpha1A/alpha1B/alpha1D, knockouts, selective antagonists) for dorsal raphe 5-HT neurons and for
  substantia gelatinosa inhibitory terminals.

## Step 10 (Group D: first searches; abstracts read)

- PubMed connector full text of PMC4397405 (PMID 25547714): refused in the same way as step 5 ("PMC sent no full text
  for PMC4397405"); saved as `pubmed_fulltext_attempt_PMC4397405.json` (sha256 674f8782...). Second route still to
  try: the PMC article page with `experiments/read_public_page.py`.
- PubMed search 1, `(alpha1A OR alpha1B OR alpha1D OR "alpha-1A" OR "alpha-1B" OR "alpha-1D") AND dorsal raphe AND
  (serotonin OR serotonergic)`: 12 records, all read at abstract level, saved in `pubmed_metadata_group_d_raphe.json`
  (sha256 7339989c...).
- PubMed search 2, `(alpha1 OR alpha-1 OR alpha1A OR phenylephrine) AND substantia gelatinosa AND (GABA OR glycine OR
  inhibitory)`: 13 records (one is the rows' own PMID 10691235), 12 read at abstract level, saved in
  `pubmed_metadata_group_d_gelatinosa.json` (sha256 53fc6dec...).
- **Row 21 (raphe), what the abstracts show.** No abstract names alpha-1A for the excitation of 5-HT neurons. The
  subtype that sources name in dorsal raphe serotonergic neurons is alpha-1B:
  - PMID 15174080 (Day et al. 2004, J Comp Neurol; PMC2430888), rat, dual in situ hybridisation: "Both 5HT-1A and
    alpha(1b) ADR mRNA were highly expressed throughout the DR, and the vast majority of serotonergic neurons
    expressed both receptors." Expression, not function.
  - PMID 29108742 (Savy et al. 2018): "the α_1b_-adrenoceptor, the major driver of serotoninergic (5-HT) neuronal
    activity" (stated in passing, in a gene-expression paper).
  - PMID 12814371 (Gartside et al. 2003): functional "sensitivity of alpha1-adrenoceptors on 5-hydroxytryptamine
    neurons" (class only) beside in situ hybridisation for "alpha1B receptors" in the dorsal raphe.
  - PMID 28993250 (Lopez-Alvarez et al. 2018): alpha-1A immunoreactivity reported in the dorsal raphe region after
    exercise; not tied to 5-HT neurons or to firing in the abstract.
  So on the abstracts, ADRA1A on row 21 is not named by a source and the named sibling is ADRA1B, by expression.
  Whether any source ties the *excitation* to a subtype (a knockout or a selective antagonist) is the next search.
- **Rows 86 and 95 (spinal inhibitory terminals), what the abstracts show.** Two sources name alpha-1A itself:
  - PMID 34980215 (Uchiyama, Yoshihara, Kawanabe, Hatada, Koga and Tsuda 2022, Mol Brain 15:6, doi
    10.1186/s13041-021-00895-3; PMC8721982), mouse: "NA-induced increase in the frequency of spontaneous inhibitory
    postsynaptic currents in the substantia gelatinosa neurons was suppressed by silodosin, an α_1A_-AR antagonist,
    and by conditional knockout of α_1A_-ARs in inhibitory neurons" (Vgat-Cre;Adra1a flox). This names the gene by
    deleting it, in the rows' own region. Open points for the full text: spontaneous (not miniature) currents, so the
    site (terminal against soma) and the split between GABA and glycine have to be read there.
  - PMID 30981866 (Ohashi, Ohashi and Baba 2019, Neuroscience 408:214-225, doi 10.1016/j.neuroscience.2019.04.004; no
    PMC copy), rat lamina X, the laboratory of the rows' cited paper: norepinephrine "enhances GABAergic and
    glycinergic miniature inhibitory postsynaptic currents (mIPSCs)"; "NE-induced enhancement of mIPSCs was blocked by
    α1A-receptor antagonists"; "NE may act at presynaptic terminals of GABAergic and glycinergic interneurons on
    lamina X to facilitate inhibitory-transmitter release through α1A-receptor activation". Names the subtype, the
    site (terminal, miniature currents), both transmitters and the sign; the lamina is X, not II.
  - Companion of the cited paper, PMID 10691236 (Baba et al. 2000, part 2): the somatodendritic counterpart on
    GABAergic interneurons, "inhibited by the alpha1-receptor-antagonist WB-4101"; class named only in the abstract.
  - PMID 28870570 and 32615674 (Uta, Yoshimura et al.): naftopidil acts in the substantia gelatinosa "via a receptor
    other than an alpha-1 adrenoceptor"; bears on how selective-antagonist evidence is read, not on the gene.
- Next: full text of PMC8721982 (connector), of PMID 10691235 (publisher's page) and of PMC4397405 (PMC page); then a
  search for subtype-resolved excitation of raphe 5-HT neurons (alpha-1B knockout, selective antagonists).

## Step 11 (Group D: what the sources read on Fable establish)

Everything in this step was read while the pass was on Fable 5.2, before the fallback recorded in step 12. Saved
copies (all in `data/raw/public_pages/fable_2026-12-21_presynaptic_row_corrections/`):
`pubmed_metadata_group_d_raphe.json` (7339989c...), `pubmed_metadata_group_d_gelatinosa.json` (53fc6dec...),
`pubmed_metadata_group_d_raphe_subtype.json` (81607880...), `pubmed_metadata_group_d_raphe_alpha1_a.json`
(3e119c51...), `_b.json` (c889df8d...), `_c.json` (bde1e140...),
`pubmed_fulltext_PMC8721982_uchiyama2022.json` (2564553f...), `pubmed_fulltext_attempt_PMC4397405.json`
(674f8782...).

### Rows 86 and 95 (ADRA1A, GABAergic and glycinergic, presynaptic terminal, +1): a source names the gene

- The cited paper, PMID 10691235 (Baba, Shimoji and Yoshimura 2000, Anesthesiology 92:473-84, doi
  10.1097/00000542-200002000-00030; abstract only, no PMC copy), names the class and no subtype. Verbatim: rat,
  "Adult male Sprague-Dawley rats (9-10 weeks of age, 250-300 g) were used in this study. Transverse spinal cord
  slices were cut from the isolated lumbar cord. The blind whole-cell patch-clamp technique was used to record from
  neurons."; the result, "norepinephrine (10-100 microM) dose-dependently increased the frequency of
  gamma-aminobutyric acid (GABA)ergic and glycinergic miniature inhibitory postsynaptic currents; miniature
  excitatory postsynaptic currents were unaffected"; the pharmacology, "This augmentation was mimicked by an
  alpha1-receptor agonist, phenylephrine (10-60 microM), and inhibited by alpha1-receptor antagonists prazosin (0.5
  microM) and 2-(2,6-dimethoxyphenoxyethyl) amino-methyl-1,4-benzodioxane (0.5 microM)." Prazosin and WB-4101 do not
  separate alpha-1A from alpha-1B or alpha-1D, so the row's own mechanism cell is right that the subtype is
  unresolved there. Miniature currents in TTX put the site at the terminal, which is what rows 86 and 95 say, and
  both transmitters are named, which is what splits the two rows.
- **A source that names alpha-1A for this step**: PMID 34980215 (Uchiyama, Yoshihara, Kawanabe, Hatada, Koga and
  Tsuda 2022, Mol Brain 15:6, doi 10.1186/s13041-021-00895-3; PMC8721982; full text read through the PubMed
  connector). Mouse, conditional knockout of the gene itself: "we utilized the recently developed mouse line
  Adra1a^flox/flox^ mice [6] and generated mice with conditional knockout (cKO) of α_1A_-ARs in inhibitory
  interneurons by crossing Vgat-Cre mice (Cre expression under the control of vesicular γ-aminobutyric acid [GABA]
  transporters)"; "RNAscope in situ hybridization confirmed that Adra1a mRNA expression was almost absent in Vgat^+^
  (Slc32a1) SDH neurons of Vgat-Cre;Adra1a^flox/flox^ mice"; the release result, "the application of NA to spinal
  slices from Adra1a^flox/flox^ mice increased the frequency, but not amplitude, of sIPSCs in SG neurons (Fig. 1c).
  The sIPSC frequency was not increased (even slightly decreased) in the Vgat-Cre;Adra1a^flox/flox^ mice. Similarly,
  acute blockade of α_1A_-ARs by silodosin, an α_1A_-AR-specific antagonist, inhibited the NA-induced increase in
  sIPSC frequency (Fig. 1d). These results indicate that NA activates Vgat^+^ inhibitory neurons in the SDH via
  α_1A_-ARs." Same region (substantia gelatinosa), same sign (frequency of inhibitory currents up), gene named by
  deletion and by a subtype-specific antagonist. **Two limits to record**: the currents are spontaneous (sIPSCs), not
  miniature, so this paper alone does not separate terminal from somatodendritic, and the authors read their own
  result as activation of the inhibitory neurons; and the knockout is in Vgat-expressing (GABAergic) cells, which is
  row 86's population and not necessarily row 95's glycinergic one (in the dorsal horn many inhibitory neurons
  release both, which is a statement that would itself need a source).
- **A second source naming alpha-1A, with miniature currents and both transmitters**: PMID 30981866 (Ohashi, Ohashi
  and Baba 2019, Neuroscience 408:214-225, doi 10.1016/j.neuroscience.2019.04.004; abstract only, no PMC copy), rat,
  the laboratory of the cited paper: "we found that the bath-application of NE to lamina X does not affect the
  excitatory interneurons but enhances GABAergic and glycinergic miniature inhibitory postsynaptic currents (mIPSCs)
  and induces an outward current. NE-induced enhancement of mIPSCs was blocked by α1A-receptor antagonists"; and
  "NE may act at presynaptic terminals of GABAergic and glycinergic interneurons on lamina X to facilitate
  inhibitory-transmitter release through α1A-receptor activation and directly induce inhibitory interneuron membrane
  hyperpolarization through α2-receptors activation." The same abstract states the substantia gelatinosa background
  in the authors' own words: "NE enhances inhibitory synaptic transmission in SG neurons by activating presynaptic
  α1-receptors and hyperpolarizes the membranes of SG neurons by acting on α2-receptors". **Limit**: the region
  measured is lamina X, not lamina II; the authors call their lamina X findings "similar to those obtained from SG
  neurons".
- Companion paper of the cited one, PMID 10691236 (Baba, Goldstein, Okamoto, Kohno, Ataka, Yoshimura and Shimoji
  2000, Anesthesiology 92:485-92, doi 10.1097/00000542-200002000-00031): the somatodendritic counterpart, "The
  observations suggest that GABAergic interneurons possess somatodendritic alpha1 receptors, and activation of these
  receptors excites inhibitory interneurons." Class only, GABA only; relevant because it shows the same laboratory
  separating the terminal (part 1, the rows' citation) from the soma (part 2).
- A caution on reading selective-antagonist evidence in this preparation, from a third laboratory: PMID 28870570
  (Uta, Xie, Hattori, Kasahara and Yoshimura 2017, J Neurol Sci 380:205-211, doi 10.1016/j.jns.2017.07.030):
  "The present results suggested that naftopidil enhances the release of GABA and glycine by activating inhibitory
  interneuron terminals in the spinal dorsal horn via a receptor other than an alpha-1 adrenoceptor, thereby
  modulating sensory transmission in the substantia gelatinosa." So an alpha-1 ligand's effect in the substantia
  gelatinosa is not by itself an alpha-1 effect; the knockout of PMID 34980215 is what carries the gene.
- A regional disagreement about the sign of the class in inhibitory transmission, in another nucleus: PMID 7658366
  (Grudt, Williams and Travagli 1995, J Physiol 485:113-20, doi 10.1113/jphysiol.1995.sp020716; PMC1157976),
  guinea-pig spinal trigeminal nucleus: "NA also evoked repetitive GABAA-mediated inhibitory postsynaptic potentials
  in about 20% of recordings. The increase in synaptic activity was mimicked by phenylephrine and blocked by
  prazosin." Agrees in sign, class only, and the authors read it as interneuron excitation.
- **Where rows 86 and 95 stand, on what has been read**: a source does name ADRA1A (its protein, alpha-1A) for
  spinal dorsal horn inhibitory transmission with this sign, in two papers, one by gene deletion. What is not yet
  settled is whether either names it for *the terminal* in lamina II specifically (PMID 34980215: spontaneous
  currents, lamina II; PMID 30981866: miniature currents, terminal, but lamina X), and whether any source names it
  for the *glycinergic* population by gene rather than by class (row 95). Those two points decide whether the rows
  stand with a new citation or whether row 95 in particular takes no gene.

### Row 21 (ADRA1A, serotonergic, somatodendritic, +1): no source read names the gene; the sibling named is ADRA1B

- The cited paper, PMID 25547714 (Weber, Vogt, Gartside, Berger, Lujan, Lau, Herrmann, Sprengel, Bartsch and Gass
  2015, Neuropsychopharmacology 40:1471-84, doi 10.1038/npp.2014.332; PMC4397405), is about a glutamate receptor
  subunit knockout, not about an adrenoceptor. Its sentence on alpha-1 is the row's quote, and what it states is
  that the alpha-1 response was *unchanged*: "Extracellular electrophysiological recordings of 5-HT neurons revealed
  that, while α1-adrenoceptor-mediated excitation was unchanged, excitatory responses to AMPA were enhanced and the
  5-HT1A autoreceptor-mediated inhibitory response to 5-HT was attenuated in Gria1(5-HT-/-) mice." Mouse,
  "the Cre-ERT2/loxP-system for the conditional inactivation of the GLUA1-encoding Gria1 gene selectively in 5-HT
  neurons of adult mice". So the row rests on a control observation in a paper about another gene, at the class
  level, and the full text could not be read (the connector answered "PMC sent no full text for PMC4397405";
  Europe PMC's REST full text answered HTTP 500, transient; www.nature.com is disallowed by its robots file, so it
  was not read; the PMC article page answered with a check that the visitor is human, a refusal, unlike PMC3742968
  in step 5).
- Three PubMed searches for a subtype-resolved source (12 + 3 + 44 records, all read at abstract level and saved):
  no abstract read ties the excitation of raphe 5-HT neurons, or raphe 5-HT release, to alpha-1A. What the sources
  name for this step is **alpha-1B**:
  - PMID 9285356 (Day, Campeau, Watson and Akil 1997, J Chem Neuroanat 13:115-39, doi
    10.1016/s0891-0618(97)00042-2), rat, in situ hybridisation for all three subtypes: "High expression of alpha
    1b-AR mRNA was noted in the pineal gland, most thalamic nuclei, lateral nucleus of the amygdala and dorsal and
    median raphe nuclei." The companion survey of alpha-1A, PMID 9303423 (Domyancic and Morilak 1997, J Comp Neurol
    386:358-78), names only raphe magnus among the raphe nuclei: "Prominent alpha1A hybridization signal was also
    seen in the neocortex, claustrum, lateral amygdala, ventral cochlear nucleus, raphe magnus, and in the ventral
    horn of thoracic spinal cord." Raphe magnus is a medullary nucleus, not the dorsal or median raphe that row 21's
    population and site refer to.
  - PMID 15174080 (Day, Greenwood, Hammack, Watkins, Fleshner, Maier and Campeau 2004, J Comp Neurol 474:364-78, doi
    10.1002/cne.20138; PMC2430888), rat, dual in situ hybridisation, cell-type resolved: "Both 5HT-1A and alpha(1b)
    ADR mRNA were highly expressed throughout the DR, and the vast majority of serotonergic neurons expressed both
    receptors. A smaller percentage of GABAergic neurons also expressed 5HT-1A or alpha(1b) ADR mRNA." This is the
    one source read that names a subtype *in the serotonergic neurons themselves*, and the subtype is alpha-1B, not
    alpha-1A. It is expression, not function.
  - PMID 29108742 (Savy et al. 2018, Toxicology 393:90-101) calls it "the α_1b_-adrenoceptor, the major driver of
    serotoninergic (5-HT) neuronal activity", in passing, in a gene-expression study. PMID 10559417 (Day, Campeau,
    Watson and Akil 1999, J Neurosci 19:10098-106; PMC6782978) states the class's sign generally: "Because
    activation of the alpha(1B) adrenoceptor is predominantly excitatory within the brain".
- The functional sources for the sign on row 21 are all at the class level (alpha-1), with prazosin, phenylephrine or
  cirazoline, none of which separates the subtypes:
  - PMID 12629522 (Bortolozzi and Artigas 2003, Neuropsychopharmacology 28:421-34, doi 10.1038/sj.npp.1300061), rat
    dorsal raphe microdialysis: "The local and systemic administration of the alpha(1)-adrenoceptor antagonist
    prazosin reduced the DR 5-HT output but not that of NA." and the conclusion, "These data support the view that
    alpha(1)-adrenoceptors in the DR tonically stimulate 5-HT release, possibly at nearly maximal tone."
  - PMID 12872296 (Pudovkina, Cremers and Westerink 2003, Synapse 50:77-82, doi 10.1002/syn.10245), rat, dual-probe
    microdialysis in the dorsal raphe: "Infusion of the alpha(1) adrenoceptor agonist cirazoline into the DRN (100
    microM) produced an increase in the release of serotonin in the DRN to 200% of the basal levels, but no effect
    was seen in the PFC." and "The present study demonstrates that alpha(1) as well as alpha(2) adrenoceptors in the
    DRN modulate the release of serotonin in the DRN, and that alpha(1) adrenoceptors in the DRN are maximally
    stimulated during resting conditions."
  - PMID 10383619 (Adell and Artigas 1999, Eur J Neurosci 11:2305-11, doi 10.1046/j.1460-9568.1999.00642.x), median
    raphe: "The alpha1-adrenoceptor agonist phenylephrine did not modify the release of serotonin in this nucleus,
    although an increased release was observed when the more potent alpha1-adrenoceptor agonist cirazoline was used.
    In contrast, the alpha1-adrenoceptor antagonist prazosin reduced the release of 5-hydroxytryptamine (5-HT) in a
    concentration-dependent manner."
  - Firing, which is the route row 21's site implies: PMID 16256247 (Judge and Gartside 2006, Neurochem Int
    48:100-7, doi 10.1016/j.neuint.2005.09.003), rat slices, report "smaller excitatory responses to higher
    concentrations of phenylephrine (3-10microM)" in median than in dorsal raphe, and PMID 2582271 (Aghajanian 1985,
    Nature 315:501-3, doi 10.1038/315501a0) gives the mechanism at class level: "The present single-electrode
    voltage-clamp study demonstrates an early transient outward current (IA) in serotonergic neurones which is
    suppressed by noradrenaline and the alpha 1-agonist phenylephrine; a suppression of IA may account in part for
    the acceleration of pacemaker activity induced by alpha 1-agonists in serotonergic neurones."
  - A disagreement on the sign at the raphe itself, to record: PMID 11543763 (Hopwood and Stamford 2001,
    Neuropharmacology 41:433-42, doi 10.1016/s0028-3908(01)00087-9), rat raphe slices, voltammetry: "The
    alpha(1)-adrenoceptor agonist phenylephrine (5 microM) significantly decreased 5-HT release (to 49+/-7 and
    41+/-4% of pre-drug values in DRN and MRN, respectively). The response was blocked by prazosin (P<0.001) and BRL
    44408 (P<0.01) in DRN and by prazosin, BRL 44408 and WAY 100635 (all P<0.05) in MRN, suggesting that the effect
    of phenylephrine is, under these conditions, only partly mediated via alpha(1)-adrenoceptors." This is the
    opposite sign to the microdialysis studies, on stimulated release in slices, and is itself partly attributed to
    alpha-2A.
- **Where row 21 stands, on what has been read**: no source read names ADRA1A (or alpha-1A) for dorsal or median
  raphe serotonergic neurons at all; the subtype sources name there, by expression in the serotonergic cells
  themselves, is ADRA1B. On the owner's rule of 8 December 2026 the gene cell as it stands is a gene chosen by
  analogy from the family, and ADRA1B may not be substituted for it on this evidence either, because what names
  ADRA1B is expression and not a source tying the firing or release effect to that subtype. The correction that
  follows from the rule is therefore that row 21 takes no gene, which (by the loader's need for a gene on every row,
  step 3) means the row is removed unless the loader changes; the remaining question a successor should settle
  before proposing that is whether any functional source ties the excitation to alpha-1B (an Adra1b knockout
  measured in the raphe), which these three searches did not find and which a fourth search should test directly.

### Next steps for the pass that continues Group D

1. Row 21: one more search for a functional subtype source in the raphe (Adra1b knockout with raphe firing or 5-HT
   release; the alpha-1b knockout line of Cotecchia used in PMID 15579162 exists, but the papers read measure
   behaviour and striatal dopamine, not raphe 5-HT). Then write the row 21 section with the proposal (no gene, hence
   row removed, unless such a source is found).
2. Rows 86 and 95: read the full text of PMID 30981866 if a route can be found (no PMC copy; the publisher is
   Elsevier), to see whether it states anything about lamina II; and search for alpha-1A or Adra1a with glycinergic
   terminals specifically, for row 95. Then write both sections.
3. Add the new quotations to `check_quotes.py`'s corpus by keeping the saved JSON files in this directory (the
   script already reads every `.json` here), and run it from the root after each section.

## Step 12 (STOPPED a third time: the model changed from Fable to Opus, as in steps 6 and 8)

- Immediately after the Group D sources of step 11 were read, this pass's model changed from Fable 5.2 to Opus 5 -
  the same fallback that stopped the two earlier passes. CLAUDE.md, "Models": research is done on Fable, and "A
  research step whose model falls back from Fable is stopped and reported, not finished on the fallback model."
  Turning what these sources say into the corrected rows is research, so this pass stops here and writes no Group D
  section in the report.
- Done on Fable in this pass and safe to rely on: steps 9, 10 and 11, that is every source read for Group D and what
  each states, quoted verbatim in step 11 with its saved copy and SHA-256.
- Done on Opus after the fallback, and only the mechanical steps that CLAUDE.md's "Models" section allows there: the
  check that each quotation of step 11 is word for word in the saved source it is cited from (29 quotations, 0 not
  found), and the extension of `check_quotes.py` to read the Group D part of this log as a second document, so that
  the check runs for a successor too. The run now reports 89 quotations from 2 documents against 18 texts, 0 pieces
  not found; the report itself is unchanged and still contributes its 60.
- Still owed, needing a pass on Fable: the Group C section of the report (rows 8 to 11, per-gene second sources still
  to be searched) and the Group D section (rows 21, 86, 95), whose sources are now read and whose remaining searches
  are listed at the end of step 11.
- Nothing was committed, no CSV was touched, and the report's closing section still says Groups C and D are owed,
  which remains true.

## Step 13 (fourth Fable pass, Group C only: read)

- Fourth Fable pass, 21 December 2026, deliberately narrow: write the Group C section of the report (rows 8 to 11) and
  stop. No new search, no second source, no other group, as the session asked after three passes fell back from Fable.
- Read, and nothing else: steps 5 and 7 of this log; rows 8 to 11 of `docs/curated_presynaptic_receptors.csv`; and the
  saved full text `exley2012_fulltext_from_pmc_page.txt` for the sentences the log does not already quote.
- Re-ran `check_quotes.py` from the checkout's root before writing anything: 90 quotations from 2 documents against 18
  texts, 0 pieces not found, as the session said it stands.
- Checked step 5's per-gene summary against step 7's verbatim sentences and against the saved text itself: it holds.
  Rows 8 to 11 all carry `effect_on_release` = 1, mechanism "ionotropic cation", PMID 22396410 and one shared quote,
  which is the abstract's alpha5 sentence; for CHRNA4, CHRNA6 and CHRNB3 that quote says nothing about the row's own
  gene, and for CHRNA5 it states a negative in NAc core and a requirement only in dorsal CPu.
- Sentences taken from the saved text for the write-up, beyond those step 7 already quotes (Greek letters, the spacing
  of units and the subscript of [DA]o as the saved copy writes them):
  - "In dorsal CPu, we show that, in contrast to NAc core, no single type of subunit (of α4-α6, β3) is necessary to support nAChR regulation of DA release by ACh/nicotine."
  - "We reveal that α5 subunits are essential to α4* nAChR function in CPu but not in NAc core, regions respectively associated with instrumental and habitual behaviors versus pavlovian associations."
  (Both are quoted into the report with the Greek letters of the saved copy, which is what the checker reads.)
- Nothing on permeation in the saved text: no sentence states the current carried by these receptors, so the mechanism
  cell "ionotropic cation" rests on nothing in this source for any of the four rows.

## Step 14 (STOPPED a fourth time: the model changed from Fable to Opus, as in steps 6, 8 and 12)

- Immediately after step 13 was written to this log, this pass's model changed from Fable 5.2 to Opus 5, the same
  fallback that stopped the three earlier passes. CLAUDE.md, Models: research is done on Fable, and a research step
  whose model falls back from Fable is stopped and reported, not finished on the fallback model. Turning what the
  source says into the corrected rows is research, so this pass writes no Group C section in the report, and the
  report's closing section is left as it stands (it still says Groups C and D are owed, which remains true).
- Done on Fable in this pass and safe to rely on: step 13, that is the reading of steps 5 and 7, of rows 8 to 11 of
  the curated table, and of the saved full text, with the two further sentences quoted verbatim there.
- Done on Opus after the fallback, and only what CLAUDE.md's Models section allows there: re-running the quotation
  check, and correcting step 13's two quotations, which had been written with the Greek letters spelled out, to the
  saved copy's own characters. The check now reports 94 quotations from 2 documents against 18 texts, 0 pieces not
  found (90 before this pass, 4 added by step 13). `check_quotes.py` itself needed no change: the Group C quotations
  stay in this log for now, which the checker already reads from step 11 onwards, and the saved full text is already
  in its corpus.
- Flushed here at the session's request, established on Fable in step 13 and written into this log after the fallback
  rather than into the report, so that the next Fable pass starts from it instead of re-reading. Per row, what the
  source supports and what the correction would have to say:
  - Row 8, CHRNA4: supported, but only with a subregion and a frequency restriction. In NAc core the alpha4 subunit is
    one of the three the regulation depends strongly on; in dorsal CPu no single subunit is necessary and the
    normally dominant alpha4-mediated control requires alpha5. The quote the row should carry is the NAc core
    dependence sentence of step 7, not the shared alpha5 abstract sentence, which says nothing about this gene.
  - Row 9, CHRNA5: the paper does not support this row as it stands. For NAc core it states a negative, and the
    requirement it does establish is confined to dorsal CPu. Either the row is restricted to CPu with the sentence
    that alpha4 function critically requires alpha5 (step 7) or with the essential-to-alpha4-in-CPu-but-not-NAc-core
    sentence (step 13), or it goes; it cannot be a general striatal `+1`.
  - Row 10, CHRNA6: supported in NAc core, and this is the subunit whose selective antagonist carries the frequency
    reversal: the alpha6-selective antagonist lowered evoked dopamine at low frequencies and raised it at 100 Hz
    (step 7), so an unrestricted `+1` misstates the paper. In CPu alpha6 function requires beta3.
  - Row 11, CHRNB3: supported in NAc core by the same dependence sentence; in CPu its support is indirect, through
    alpha6 function requiring beta3.
  - All four rows: the shared quote is the abstract's alpha5 sentence and has to be replaced on rows 8, 10 and 11,
    which it does not speak to at all. `effect_on_release` = `1` needs two restrictions on every row, a subregion (NAc
    core versus dorsal CPu) and a stimulation frequency (the sign at 100 Hz is the opposite of the sign at 10 Hz and
    below); the table has no column for either, so this is the same missing-column problem as Group B's restriction.
    The mechanism cell `ionotropic cation` rests on no sentence of this source, which states nothing about
    permeation, so it is unsourced on all four rows and should either be emptied or carried from a second source.
    `species_evidence` = `rodent` is right: striatal slices from knockout mice, read by fast-scan cyclic voltammetry.
- Still owed, needing a pass on Fable: the Group C section of the report (rows 8 to 11), now a write-up from the
  findings above and in steps 5, 7 and 13, plus the per-row second source Group C still lacks; and the Group D
  section (rows 21, 86, 95), whose sources are read and quoted in step 11.
- What Group C is not doing in this pass, and still owes: a second, independent source per row, under the owner's rule
  that manual curation takes more than one source where possible. The candidates already noted and still unread are
  Exley et al. 2008 and 2011, Cui et al. 2003, Salas et al. 2003, Grady et al. 2010 and Champtiaux et al. 2003.
- Nothing was committed, no CSV was touched, nothing was measured on the graph and no licence was verified.

## Step 15 (fifth Fable pass, 23 December 2026: Group C written up)

- Fifth pass, started on Fable 5.2 by a session on another model, which is the route CLAUDE.md's "Models" section
  names for a research step. Scope: write the Group C section of the report (rows 8 to 11) and nothing else. No new
  search, no new source, no second source, no other group, no CSV edit, no decision row, no commit.
- Read first, as CLAUDE.md asks: `CLAUDE.md` whole; the report whole; this log, steps 5, 7, 13 and 14 in particular;
  rows 8 to 11 of `docs/curated_presynaptic_receptors.csv` as they stand on `main` (`667c3ca9`), which read
  dopaminergic, heteroreceptor, presynaptic_terminal, `effect_on_release` 1, mechanism "ionotropic cation",
  `species_evidence` rodent, PMID 22396410, doi 10.1523/JNEUROSCI.4985-11.2012 and one shared quote, the abstract's
  alpha5 sentence; and the paragraph of row 9.122 of `docs/open_decisions.md` that names these rows under condition
  (1) ("rows 8 to 11 (one quote carrying four mutually exclusive subregional restrictions)").
- **The saved corpus is not reachable in this checkout.** `data/raw/` is the first line of `.gitignore` and this
  checkout holds no `data/raw` directory at all, so neither
  `exley2012_fulltext_from_pmc_page.txt` nor the Group C `check_quotes.py` is here; both live only on the machine of
  the pass that saved them. So this pass re-read no source and quoted nothing from one. Every quotation in the Group C
  section is copied character for character out of this log (steps 7, 13 and 14), where the pass that held the saved
  copy left them, Greek letters, unit spacing and subscripts as written there. The quotation check could not be
  re-run here; step 14 records its last run as 94 quotations, 2 documents, 18 texts, 0 pieces not found. The section
  says all of this in its own words.
- Checked step 14's per-row paragraphs against the four rows as they stand: they hold, and the defect they name is in
  the rows as read here. Nothing in steps 5, 7, 13 or 14 was found wrong. One thinness noted and carried into the
  section rather than resolved: step 7's CPu sentences establish that alpha6 function requires beta3 and alpha4
  function critically requires alpha5, but no sentence quoted anywhere in this log states a *sign* for release in CPu
  for any of the four subunits, so the CPu half of each row rests on a necessity statement and not on a measured
  direction; and no quoted sentence separates NAc core from CPu for beta3 other than the shared dependence sentence.
- Also recorded in the section, as step 5 found: row 7 (CHRNB2) cites the same paper with a different quote and is not
  one of the rows condition (1) names, yet the frequency-dependence of the sign "bears on all five rows 7 to 11", so
  row 7 carries the same unrestricted `+1` defect while falling outside the ruling. It is named and nothing is
  proposed for it, being outside this pass's scope.
- **Not written.** This bullet was appended before the section was written and said it had been; the model fell back
  to Opus 5 in the same moment, before a word of the section reached the report, so the claim was untrue and is
  corrected here. The section that was to be written, and that is still owed, is `## Group C. Rows 8 to 11: CHRNA4,
  CHRNA5, CHRNA6, CHRNB3, acetylcholine on dopaminergic terminals`, in the report, between Group B's closing material
  and the "Groups C and D: not completed" section, in the shape of Groups A and B (what the row asserts now, what the
  source supports, a proposed correction table, the limits, what was not settled). The report is unchanged by this
  pass: Groups A and B, the "Groups C and D" section and the closing section all stand as they were.
- Still owed for Group C: a second, independent source per row, under the owner's rule that manual curation takes
  more than one source where possible. The candidates named in step 14 and still unread: Exley et al. 2008 and 2011,
  Cui et al. 2003, Salas et al. 2003, Grady et al. 2010, Champtiaux et al. 2003. Group D (rows 21, 86, 95) is still
  owed its section too, from the sources read and quoted in step 11.
- Nothing was committed, no CSV was touched, nothing was measured on any graph and no licence was verified.

## Step 16 (STOPPED a fifth time: the model changed from Fable to Opus, as in steps 6, 8, 12 and 14)

- Immediately after step 15 was appended to this log, and before any part of the Group C section was written into the
  report, this pass's model changed from Fable 5.2 to Opus 5 - the same fallback that stopped the four earlier passes.
  CLAUDE.md, "Models": research is done on Fable, and "A research step whose model falls back from Fable is stopped
  and reported, not finished on the fallback model." Writing what the source supports into the corrected rows is
  research by that section's own definition, so this pass stops here. Step 15's claim that the section had been
  written was premature and is corrected in that step.
- Done on Fable in this pass and safe to rely on: the reading recorded in step 15 - `CLAUDE.md`, the report, steps 5,
  7, 13 and 14 of this log, rows 8 to 11 of the curated table on `667c3ca9`, and row 9.122's condition (1) - together
  with the three findings of step 15 that came out of it: that the saved Group C corpus (`data/raw/`, first line of
  `.gitignore`) is absent from this checkout so no quotation could be re-checked here and every quotation must be
  copied out of this log; that step 14's per-row paragraphs hold against the rows as they stand, with nothing in
  steps 5, 7, 13 or 14 found wrong; and the one thinness, that no sentence quoted anywhere in this log states a sign
  for release in dorsal CPu for any of the four subunits, so the CPu half of each row rests on a necessity statement
  and not on a measured direction.
- Done on Opus after the fallback, and only what CLAUDE.md's "Models" section allows there: correcting step 15's
  untrue "Written" bullet and appending this step.
- Still owed, needing a pass on Fable: the Group C section of the report (rows 8 to 11), still a write-up and not a
  search, from steps 5, 7, 13, 14 and 15 of this log; the per-row second source Group C lacks (Exley et al. 2008 and
  2011, Cui et al. 2003, Salas et al. 2003, Grady et al. 2010, Champtiaux et al. 2003, all unread); and the Group D
  section (rows 21, 86, 95), whose sources are read and quoted in step 11.
- Nothing was committed, no CSV was touched, the report is unchanged, nothing was measured on any graph and no
  licence was verified.

## Step 17 (sixth Fable pass, 23 December 2026: Group C written)

- Sixth pass, on Fable 5.2, started by a session on another model. Scope: the Group C section of the report (rows 8 to
  11) and nothing else. Writing has begun; this note is completed below when the pass ends.
- The model held on Fable 5.2 from the first read to this line; no fallback occurred in this pass.
- Read, and nothing else: lines 1 to 70 of the report for its shape; steps 7, 13, 14 and 15 of this log; rows 7 to 11
  of `docs/curated_presynaptic_receptors.csv`. No source was re-read, no search was run, no model code was opened.
- Written, after the fact: `## Group C. Rows 8 to 11: CHRNA4, CHRNA5, CHRNA6, CHRNB3, acetylcholine on dopaminergic
  terminals`, 114 lines, in the report immediately before `## Groups C and D: not completed`, which is left as it
  stood, as is everything after it and Groups A and B. The section holds: how it was made; what the four rows assert
  now; rows 8, 9, 10 and 11 each as what the paper supports, the proposed correction and the limits; what holds for
  all four (quote, sign, mechanism cell, species cell, the CPu thinness of step 15); row 7 named with nothing
  proposed; and what is owed.
- Quotations carried, all copied from this log: from step 7, the NAc core dependence sentence, the alpha5-nulls
  bell-shaped-curve sentence, "that alpha6 function requires beta3", "that alpha4 function critically requires
  alpha5", the alpha-CtxMII frequency sentence, "with bidirectional effects on evoked [DA] o", "reduced 1p release"
  and "was not modulated by glutamate or GABA antagonists"; from step 13, the "In dorsal CPu, we show that" sentence
  and the "We reveal that α5 subunits are essential" sentence; from step 5 as step 15 quotes it, "bears on all five
  rows 7 to 11". The rows' shared cell is quoted once from the CSV itself and marked as not checked against the saved
  copy. A whitespace-normalised substring check of every quoted fragment in the section against this log, the CSV and
  `docs/open_decisions.md` found all of them; that is a check against the log, not against the source.
- Could not do: re-run `check_quotes.py` or open the saved full text, `data/raw/` being absent from this checkout.
  The section says so and gives step 14's last run (94 quotations, 2 documents, 18 texts, 0 pieces not found).
- One thing the section states that step 14 does not spell out, and which is a reading of step 7's alpha-CtxMII
  sentence rather than a new finding: the antagonist lowering evoked dopamine at 10 Hz and below agrees with the rows'
  `1` there, and its raising it at 100 Hz is the opposite sign.
- Still owed for Group C: a second, independent source per row (Exley et al. 2008 and 2011, Cui et al. 2003, Salas et
  al. 2003, Grady et al. 2010, Champtiaux et al. 2003, all unread); a repeat of the quotation check where the saved
  copy is, with the section's quotations in the checker's reach; a source for the mechanism cell if it is kept. The
  "Groups C and D: not completed" section now misdescribes Group C and is the session's to correct. Group D (rows 21,
  86, 95) is still owed its section.
- Nothing was committed, no CSV was touched, no decision row was touched, nothing was measured on any graph and no
  licence was verified.

## Step 18 (the session, on Opus, 23 December 2026: check and bookkeeping)

- Done by the session that started the sixth pass, on Opus, and only what CLAUDE.md's "Models" section allows there:
  the mechanical quotation check, and the correction of two sections of the report that described the state of the
  work rather than what a source says.
- **The check.** Every quoted string of the new Group C section was compared against the texts reachable in this
  checkout: 26 quoted strings, 0 not found. 25 trace to this progress log, where the passes that held the saved copy
  left them, and one, the rows' shared supporting-quote cell, traces to `docs/curated_presynaptic_receptors.csv`; the
  phrase from condition (1) traces to row 9.122 of `docs/open_decisions.md` as well. The Greek letters, the `30 n m`
  spacing and the `[DA] o` subscript match the log character for character. **This is a check against the log and not
  against the saved source**: `data/raw/` is the first line of `.gitignore` and this checkout holds no `data/raw`, so
  `exley2012_fulltext_from_pmc_page.txt` and the Group C `check_quotes.py` are out of reach here. The check against
  the saved copy stands where step 14 left it (94 quotations, 2 documents, 18 texts, 0 pieces not found), and a repeat
  of it with the new section's quotations in the checker's reach is owed on the machine that holds the copy.
- **The bookkeeping.** The report's "Groups C and D: not completed" section said Group C was not written up and that
  Group D "was not started, and no source for it was read". The first is no longer true and the second was overtaken
  by steps 9 to 11 of this log, which read and quoted Group D's sources on Fable on 21 December, after that section
  was written. The section is marked as history with a dated correction rather than rewritten, and a closing section
  of 23 December 2026 now says where each of the named groups stands.
- Nothing was committed, no CSV row was edited, no decision row was touched, no model code was read, nothing was
  measured on any graph and no licence was verified. Both modified files are in the working tree only.

## Step 19 (Fable check of the row 9 reading, 23 December 2026)

- Fifth Fable pass, narrow by brief: check the Opus reading of row 9 (CHRNA5) and judge whether the paper supports
  dropping over restricting-to-CPu. Read only steps 5, 7, 13, 14 of this log and the Group C section of the report.
  No CSV touched, no decision row, no commit, no model code.
- Full text tried, bounded as instructed and no further:
  - PubMed connector `get_full_text_article` for PMC3742968: returned title and abstract only, `full_text` empty
    ("PMC sent no full text ... some publishers do not let PMC give out their full text as XML"). So the disputed
    CPu sentence's own characters (range vs list) are still not in hand from this route.
  - Europe PMC REST fullTextXML for PMC3742968: HTTP 500 on two attempts (spaced), the transient failure steps 5 and
    7 also hit. No sentence obtained.
  - Did not touch www.jneurosci.org (403 on record) or any mirror/cache/archive. Stopped after the two routes.
  - The abstract WAS obtained (PubMed connector) and is new signal not in steps 5/7/13: title "Striatal alpha5
    Nicotinic Receptor Subunit Regulates Dopamine Transmission in Dorsal Striatum"; "the nAChR subtypes that
    dominantly regulate dopamine transmission depend critically upon alpha5 subunits in the dorsal CPu in
    alpha4alpha5(non-alpha6)beta2-nAChRs but not in NAc core"; "alpha5 subunits are critical to the regulation of DA
    transmission by alpha4beta2* nAChRs in regions ... (dorsal CPu) rather than pavlovian associations (NAc)".
    According to PubMed; DOI https://doi.org/10.1523/JNEUROSCI.4985-11.2012 .
- The typography uncertainty (alpha4-alpha6 = range {alpha4,alpha5,alpha6} vs list {alpha4,alpha6}), undetermined
  from the text itself here, I judge is the RANGE (alpha5 included), on substance not characters: the study's
  knockouts are alpha4, alpha5, alpha6, beta3 (steps 5/7 and abstract), and a parenthetical enumerating "no single
  subunit necessary" that omitted the paper's own titular subunit alpha5 would be incoherent. Confidence high but not
  from the glyphs; flagged as inference.
- Verdict on the four points:
  1. HOLDS, but overstated as written. If alpha5 is in the range (my judgement), the CPu "no single ... subunit
     necessary to support nAChR regulation of DA release" sentence does cut against a strong necessity/direction
     claim for alpha5 in CPu. It is NOT "close to what the paper denies" flatly, though: the title and abstract
     affirmatively credit alpha5 with regulating DA transmission in dorsal CPu. The tension is real but is the
     necessary-vs-carries-a-subtype distinction of point 2, not a contradiction. Net: a CPu-restricted row cannot
     claim alpha5 is necessary/drives release in CPu; that much of point 1 is sound.
  2. HOLDS cleanly. The abstract confirms alpha5's CPu role is compositional: the dominant subtype
     (alpha4alpha5(non-alpha6)beta2) "depend[s] critically upon alpha5", and alpha5 is "critical to ... alpha4beta2*
     function". That is which-subtype-carries-it, not a direction of release for alpha5.
  3. HOLDS. NAc core: alpha5 is the subunit the beta2* regulation depends on "less so", alpha5 nulls keep frequency
     sensitivity -> no positive direction attributable to alpha5 (effectively null/negative). CPu: subtype-
     composition requirement. The paper assigns alpha5 no own direction of release in either region.
  4. HOLDS, and is reinforced by the frequency dependence (bidirectional sign, +1 at 100 Hz vs reduction at <=10 Hz)
     that steps 5/7 record for these rows. effect_on_release = 1 is not a claim the paper supports for alpha5
     anywhere; and the table has no column for alpha5's actual CPu role (subtype composition), as with the Group B
     missing-column problem.
- Do the two readings (range vs list) converge, or does one rescue a CPu-restricted row? They CONVERGE on the row's
  fate. Range reading: alpha5 not necessary to aggregate CPu regulation, yet essential to the alpha4* subtype -> both
  true via point 2, row's +1 unsupported. List reading (alpha5 excluded, so alpha5 the one necessary subunit in CPu):
  even then "necessary for alpha4* function" is still a composition fact, not a +1 direction of release, so the row's
  effect_on_release = 1 is still unsupported and the missing-column problem still stands. Neither reading rescues a
  CPu-restricted +1 row.
- Conclusion: I AGREE that dropping is better supported than restricting. A CPu-restricted row would still have to
  record a +1 direction the paper never assigns to alpha5, in a schema with no cell for the subtype-composition fact
  that is alpha5's real CPu role.
- Undetermined / caveats for the owner:
  - The exact glyphs of "(of alpha4-alpha6, beta3)" remain unread here; my range judgement is an inference from the
    knockout set and the title, not from the sentence's characters. Both routes left open were tried and gave
    nothing new.
  - Dropping the row is right for THIS table, but the paper DOES affirmatively credit alpha5 with regulating DA in
    dorsal CPu (title/abstract). The fact is genuine; it is only unrepresentable as an effect_on_release sign. If a
    subtype-composition field ever exists, alpha5-in-CPu belongs there rather than lost entirely.
- CORRECTED by step 20 below: the "held on Fable" claim once written here is WITHDRAWN. The model read as Opus 4.8
  by the time this pass could be confirmed, so step 19's verdict cannot be certified as reached on Fable and must be
  re-checked on a genuine Fable pass before it is relied on. Nothing committed, no CSV edited, no decision row, no
  graph measured, no licence verified. This log file is the only change, working tree only.

## Step 20 (STOPPED a fifth time: model read as Opus, as in steps 6, 8, 12, 14, 16)

- The model changed from Fable 5.2 to Opus 4.8 during this pass, the same fallback that stopped the earlier passes.
  CLAUDE.md, Models: a research step whose model falls back from Fable is stopped and reported, not finished on the
  fallback model. Turning the source into a verdict is research, so step 19's judgement is not certified on Fable.
- What is safe to rely on regardless of model: the two full-text routes were tried and are exhausted (PubMed
  connector gave abstract only, no full text; Europe PMC HTTP 500 twice), and the PubMed abstract text quoted in
  step 19 is a verbatim connector return, not a judgement. The disputed CPu-sentence glyphs (alpha4-alpha6 range vs
  list) were NOT obtained and remain undetermined.
- Owed to a genuine Fable pass: re-check the four-point verdict and the range-vs-list inference in step 19, since
  that reasoning may have been produced on the fallback model. The inputs are all in steps 5, 7, 13, 14 and the
  step-19 abstract; no new reading is needed, only the judgement re-made on Fable.
- Nothing committed, no CSV edited, no decision row, no graph measured, no licence verified. Working tree only.

## Step 21 (the session, on Opus, 23 December 2026: mechanical check of the abstract, which corrects step 19's point 1)

- Done by the session, on Opus, as the mechanical part of a recheck round after a Fable pass, which CLAUDE.md's
  "Models" section allows there: confirming that the paper says what step 19 reports it says. The critique of
  substance is not mine and stays on Fable.
- Fetched the bibliographic record of PMID 22396410 from PubMed through the PubMed connector (according to PubMed;
  doi 10.1523/JNEUROSCI.4985-11.2012). Step 19's new signal is confirmed, and it is stronger than step 19 puts it:
  - The paper's **title** is "Striatal α5 nicotinic receptor subunit regulates dopamine transmission in dorsal
    striatum."
  - The abstract's closing sentence: "Furthermore, they indicate that α5 subunits are critical to the regulation of
    DA transmission by α4β2* nAChRs in regions of striatum associated with habitual and instrumental responses
    (dorsal CPu) rather than pavlovian associations (NAc)."
- **This withdraws point 1 of the reading the session put to the owner at 22:50Z.** That reading said restricting row
  9 to dorsal CPu "asserts close to what the paper denies there". The title and the closing sentence affirm that α5
  regulates dopamine transmission in dorsal CPu, so the paper does not deny it; a CPu-restricted row is near the
  paper's own headline claim. The owner was told at 22:50Z on the withdrawn reason and was told of the correction
  immediately after this check.
- What is unaffected, from the sentences the earlier passes quoted: α5 is not necessary to support the regulation of
  release in CPu taken as a whole ("no single type of subunit ... is necessary"), the regulation the abstract credits
  it with is by way of the α4β2* subtype, and the sign reverses with stimulation frequency, so a CPu row still needs
  the subregion and frequency restrictions that all four rows need.
- **Nothing here is certified on Fable.** Step 19's verdict fell back mid-pass (step 20) and this step is a
  mechanical check, not a judgement. Whether row 9 is restricted or dropped is the owner's, and the reading behind
  either answer still owes a Fable pass or the owner's waiver, which CLAUDE.md records as a thing he sets.
- Nothing was committed, no CSV row was edited, no decision row was touched, no model code was read, nothing was
  measured on any graph and no licence was verified.

## Step 22 (the owner's ruling on row 9, 23 December 2026)

- The owner, 23 December 2026 at 22:58Z, asked whether row 9 is restricted to dorsal CPu or dropped: **"Restrict row
  9 to CPu"**. Recorded in the row 9 part of the Group C section. The row stays, restricted to CPu, and is not
  removed.
- He ruled after being told that the reason first put to him at 22:50Z was withdrawn (step 21): the paper's title and
  abstract affirm α5's role in dorsal CPu rather than denying it, so restricting the row is nearer the paper's own
  claim than dropping it.
- Two things the ruling does not settle, both recorded in the section: which CPu sentence the row carries, which is a
  research step for a Fable pass, with step 13's sentence standing meanwhile as the one a Fable pass established; and
  that the table has no subregion column, so the restriction lives in this record and in row 9.122 as Group B's does.
- Condition (1) of 9.122 now has Groups A, B and C written and ruled where a ruling was needed, and owes Group D's
  section, whose sources were read on 21 December, plus the second source per row that Group C still lacks.
- Nothing was committed or pushed, no CSV row was edited, no decision row was touched, no model code was read,
  nothing was measured on any graph and no licence was verified.

## Step 23 (the session itself, on Fable, 24 December 2026: Group D's last searches and its section)

- The owner set the session's model to Fable on 24 December 2026, having been offered that as one of three ways past
  six subagent passes that each fell back from Fable (steps 6, 8, 12, 14, 16, 20). So this step was done by the
  session and not by a subagent, which is what the owner chose.
- Row 21, the fourth search that step 11 left as the next step: whether any functional source ties the excitation of
  raphe serotonergic neurons to a subtype, by way of an alpha-1b knockout measured in the raphe. Four records, all
  read at abstract level and saved as `pubmed_metadata_group_d_fourth_search.json` (8416ea20...). The knockout line
  exists and is used, but what it is used for is behaviour and cortical transmitter levels: Salomon et al. 2006
  (PMC1464364) measure cortical serotonin after a releasing agent, Tassin 2008 is a review of the same programme,
  and Salomon et al. 2007 measures locomotion. None measures raphe firing or raphe release. So the search is
  answered in the negative and row 21's gene has no functional subtype source.
- Full-text routes tried for the two papers that could still have changed the reading, and now exhausted:
  - PMC1464364 (Salomon 2006): the PubMed connector returned no full text ("PMC sent no full text for PMC1464364");
    the PubMed Central article page answered with a check that the visitor is human, which is a refusal; Europe PMC's
    `fullTextXML` answered HTTP 500 on two attempts spaced apart, which the owner's ruling treats as transient and
    not a refusal, so it may be retried later.
  - PMID 30981866 (Ohashi 2019, the lamina X paper): `https://doi.org/10.1016/j.neuroscience.2019.04.004` redirects
    to Elsevier's linking hub, which served a 2,636-byte stub (saved as `pages/4620c8fdd4ce91aa.html`), and
    www.sciencedirect.com answered HTTP 403, a refusal, which was not worked around. No PubMed Central copy exists.
    So this row rests on its abstract, and is marked as such in the report.
- Rows 86 and 95: the saved full text of PMID 34980215 was read again for any statement about miniature currents,
  tetrodotoxin, glycine or the terminal. It makes none; its only terminal statements concern alpha-2 receptors on
  primary afferents and glutamate release. That fixes the division of labour the report now states: the 2000 paper
  carries the site and both transmitters, the 2022 paper carries the gene, and row 95's glycinergic population is
  named by subtype only in lamina X.
- Group C's second sources, which the owner's multi-source rule of 8 November 2026 leaves owed: three independent
  groups' knockout studies found and saved as `pubmed_metadata_group_c_second_sources.json` (723ff678...), covering
  alpha4 and alpha5 (Salminen et al. 2004, the Boulder group), alpha6 and the terminal site (Champtiaux et al. 2003)
  and beta3 (Cui et al. 2003). None changes a sign or a restriction the Group C section proposes.
- The Group D section and the Group C second-source section were written into the report in this step.

## Step 24 (the model fell back from Fable to Opus, as in steps 6, 8, 12, 14, 16 and 20)

- The model changed from Fable 5.2 to Opus 5 immediately after the report sections of step 23 were appended. Whether
  the fallback happened during the writing or after it cannot be told from here, so, as step 20 did for step 19,
  **the Group D section and the Group C second-source section are not certified as written on Fable** and are
  flagged for a Fable recheck before they are relied on, which is what CLAUDE.md's "Research done on another model"
  bullet asks of research whose model is in doubt. The searches and the reading of step 23 were made while the
  session was on Fable.
- What does not depend on the model, and stands either way: every quotation in the two new sections was checked
  against the saved sources on Opus, which CLAUDE.md allows there as a mechanical step. 19 quotations, 0 not found.
  The saved records and pages named in step 23 are on disk with their digests.
- What a Fable recheck owes: the judgement in each section, not the reading. In particular whether row 95's lamina X
  source names the gene for a lamina II row, which the section puts to the owner rather than settling, and whether
  row 21's negative search result supports the proposal that the row takes no gene.
- The checker reports 35 other pieces not found, none of them from the sections written on 24 December. They are of
  two kinds, both pre-existing: the earlier steps of this log spell Greek letters out where their sources write them
  as Greek, which the checker's own docstring records; and the report puts the session's own phrases and the owner's
  ruling in straight double quotes ("Restrict row 9 to CPu", "Groups C and D: not completed"), which the checker then
  reads as source quotations. Neither is a wrong quotation. Rewording another session's committed text to satisfy
  the checker was not done here.
- Nothing was measured on any graph, no CSV row was edited and no licence was verified.
