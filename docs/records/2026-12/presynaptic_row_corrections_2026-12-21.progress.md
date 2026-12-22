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
