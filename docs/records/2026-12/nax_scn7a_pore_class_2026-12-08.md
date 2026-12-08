# Nax (SCN7A): permeability, gating at resting extracellular sodium, and the conductance its split node takes

Record of the Fable research pass P3 of 8 December 2026 (model stated by the session: Fable 5.2, `claude-fable-5-2`,
in both rounds of the pass). Written section by section as the sources were read; the progress log is
`P3_nax_scn7a_pore_class.progress.md` beside the brief in the session's scratch folder, and the saved pages are in
`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/`. The pass changed no code, config, decision row,
preregistration text or study-sheet content.

**The question** (amendment item 37a (v); sheet question 28, ruled by the owner on 7 December 2026 "option d.
physiology first not continuity"; answer 7, "built"): what conductance into the membrane potential does the split
node `MAR_NAX_SODIUM` take: a pore class with a permeability ratio, a sodium-only pore, or no conductance edge?

No measurement on a graph is reported here; the record is a reading of sources. The one set of figures tied to a data
file (section 5) carries the file's SHA-256 and date.

## 1. Noland et al. 2022 (the source 37a (v)'s option (d) names), read in full

Noland CL, Chua HC, Kschonsak M, Heusser SA, Braun N, Chang T, Tam C, Tang J, Arthur CP, Ciferri C, Pless SA,
Payandeh J. Structure-guided unlocking of NaX reveals a non-selective tetrodotoxin-sensitive cation channel. Nat
Commun 2022;13(1):1416. doi 10.1038/s41467-022-28984-4, PMID 35301303, PMC8931054. Peer reviewed (Nature
Communications).

- **Where read.** The full text through the PubMed connector's full-text tool (first round, 8 December 2026), and
  again in Europe PMC's full-text XML, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8931054/fullTextXML`,
  read with `experiments/read_public_page.py` at 2026-12-08T02:06:48Z, saved as
  `nax_scn7a_pore_class_2026-12-08_pages/b0789f1605c116e4.txt`, SHA-256
  `b0789f1605c116e4fc4c2eb3f73f2c5cae93a53f98147dbc1faa88456fd48f12`. Every quotation below was checked against the
  saved XML in the second round.
- **Licence, verified on the article itself** (the licence paragraph of the saved XML): "This article is licensed
  under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation,
  distribution and reproduction in any medium or format, as long as you give appropriate credit to the original
  author(s) and the source, provide a link to the Creative Commons license, and indicate if changes were made." The
  PubMed connector's copyright tool returned no licence for this PMID, so the article's own statement is the
  verification.

### 1.1 What the paper measured: wild-type human Nax gave no current

- Construct and cells: human Nax, in HEK293T cells, Xenopus oocytes and murine Neuro-2a cells.
- Sodium steps: "When human NaX was expressed in Neuro-2a cells, small and flickery inward currents were observed
  upon changes in [Na+]e from 140 to 190 mM, but cells expressing the human NaV1.7 channel showed similar behavior
  (Fig. 1e, g, Supplementary Fig. 1e)." And in the Discussion: "We only observed qualitatively similar recordings
  with low seal resistance, and failed to reconstitute Na+-activated currents in cells expressing human NaX (Fig. 1d,
  Supplementary Fig. 1f)."
- Voltage: "Conditions under which human NaX channel might produce voltage-activated currents have not been
  identified (Fig. 1a-f)".
- Partners tried without effect: "Co-expression with NaV or voltage-gated calcium (CaV) channel auxiliary-subunits
  also failed to produce dependable currents (Fig. 1c, d, Supplementary Fig. 1i, j)"; the oocyte panel also
  co-expressed "Na+/K+-ATPase subunits and synapse-associated protein 97 (SAP97)" (legend of Fig. 1c; Methods list
  "human NaVβ1, NaVβ3, CaVβ1, CaVγ2, CaVα2δ1, ATP1A1, ATP1B1, ATP1G1, and SAP97").
- Structure (cryo-EM, in 200 mM Na+, above the reported activation threshold): "Despite the high Na+ concentration
  in our sample, no distinguishing extracellular Na+ binding site was observed (Supplementary Fig. 5f), and residues
  lining the narrow S6-gate form a hydrophobic barrier to the passage of hydrated ions, defining a nonconductive
  state (Fig. 2b, Supplementary Fig. 5c)". Abstract: "We do not identify an extracellular Na+-sensor or any evidence
  for a Na+-based activation mechanism in NaX." Discussion: "We conclude that NaX lacks an intrinsic Na+-sensor, and
  speculate that the described Na+-sensing mechanism must be contributed by an exogenous factor or pathway, such as
  the Na+/K+ ATPase, the endothelin receptor, a yet to be identified system, auxiliary protein(s), or
  post-translational modification".

### 1.2 The permeability reading is of an engineered mutant, not of the wild-type channel

`main`'s only quotation of this paper (the comment at `membrane_potential.py` lines 448 to 453, "the Nax construct
'non-selective among monovalent cations'") is accurate as a quotation but is about **Nax-QTT**, a triple mutant
("NaX-QTT (F724Q-I1189T-I1492T)", Results) in which three hydrophobic S6-gate
residues are replaced by polar ones so that the pore conducts at all:

- Abstract: "We use protein engineering to identify three pore-wetting mutations targeting the hydrophobic S6-gate
  that unlock a robust voltage-insensitive leak conductance. This constitutively active NaX-QTT channel construct is
  non-selective among monovalent cations, inhibited by extracellular calcium, and sensitive to classical NaV channel
  blockers, including tetrodotoxin."
- Results: "Using a ramp protocol with a simple Na+ intracellular solution (150 mM), the reversal potential was
  close to 0 mV under symmetrical NaCl conditions, and only slight changes in the reversal potentials were measured
  upon exposure to different extracellular monovalent cations (150 mM; Fig. 3f). These results demonstrate that the
  NaX-QTT selectivity filter does not effectively discriminate between Na+, K+, Cs+, or Li+ ions."
- **The ratios themselves are not in the text.** Fig. 3f's legend says "Right, summary of reversal potentials and
  permeability ratios measured from three independent experiments", and the Methods give the equation ("Relative ion
  permeabilities (PNa/PX) were calculated using the equation PX/PNa = [Na+]IC exp(ErevF/RT)/[X+]EC (X = Na, K, Li,
  or Cs)"), but the numbers are drawn in the figure and are in neither the body text nor the XML. So this pass holds
  **no numeric P_K/P_Na for Nax-QTT**; the text supports only "close to 1".
- Calcium: "Ca2+ does not permeate through NaX-QTT, but 1 mM extracellular Ca2+ inhibited ~70% of the Na+ current
  (Fig. 4a)"; "Extracellular Ca2+ block of NaX-QTT produces outward-rectifying currents with only a small inward
  leak component at negative membrane potentials (Fig. 4a)." This pass's own statement, with no source read for it
  and nothing resting on it: physiological extracellular calcium is above 1 mM (the recording solutions quoted in
  sections 2.1 and 3.1 hold 2.5 and 2 mM CaCl2, which shows what the experimenters used and is not a measurement of
  the physiological value), so even the unlocked mutant would pass little inward current at resting potentials in
  physiological solution.
- The authors' own limit on the inference: "NaX-QTT currents were non-inactivating and not modulated by voltage, and
  while NaX has been proposed to function as a leak channel in vivo, future studies are required to define the
  biophysical properties of wild-type channels." And the closing sentence: "although the steps, factors, or pathways
  required for endogenous channel activation still need to be precisely defined, our study reveals that the NaX
  channel may operate as a Ca2+-modulated Na+ leak channel".
- The authors set the mutant's result against the earlier selectivity claim in their own words (Discussion): "In the
  absence of extracellular Ca2+ ions, NaX-QTT gives rise to a near-Ohmic leak current that does not discriminate
  between the tested monovalent cations (Fig. 3f). This finding challenges prior suggestions that NaX is
  Na+-selective". The reference they attach to "Na+-selective" is their number 18, which the saved XML's reference
  list gives as Matsumoto et al. 2015, the paper of section 2.

### 1.3 Subunit composition as Noland et al. state it

- The structure is of "the human NaX channel in complex with the auxiliary β3-subunit" (SCN3B), co-expressed for
  cryo-EM; coordinates PDB 7TJ8 (nanodiscs) and 7TJ9 (detergent).
- The β subunit is not needed for, and does not change, the mutant's current: "Current amplitudes or kinetics were
  not impacted when NaX-QTT was co-expressed with the β1- or β3-subunits (Fig. 2g, Supplementary Fig. 8e)."
- Whether a native partner gates the wild-type channel is left open: "binding of one or more putative auxiliary
  proteins may impart voltage sensitivity as described for the NALCN and TMEM16A channels".
- The selectivity-filter locus is DENA in place of the Nav channels' DEKA: "Instead of the characteristic
  ion-selectivity filter DEKA-locus found in NaV channels, NaX contains a unique DENA-locus".

### 1.4 What Noland et al. report of the earlier (mouse) literature

"Murine NaX is reportedly activated by extracellular Na+ concentrations above 150 mM, where Na+-sensitivity can be
shifted into the physiological range (135-145 mM) through a mechanism involving the endothelin receptor." They did not
reproduce the first with the human channel (1.1).

## 2. Second source: Matsumoto et al. 2015 (the Noda laboratory's line, mouse Nax)

Matsumoto M, Hiyama TY, Kuboyama K, Suzuki R, Fujikawa A, Noda M. Channel properties of Nax expressed in neurons.
PLoS One 2015;10(5):e0126109. doi 10.1371/journal.pone.0126109, PMID 25961826, PMC4427406. Peer reviewed. An
independent laboratory (National Institute for Basic Biology, Okazaki) and an independent preparation (mouse Nax,
expressed in Neuro-2a and C6 cells) from Noland et al.

- **Where read.** The PubMed connector's full-text tool (first round), and Europe PMC's full-text XML,
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4427406/fullTextXML`, read with
  `experiments/read_public_page.py` at 2026-12-08T02:06:35Z, saved as `51afbe5f26349de8.txt`, SHA-256
  `51afbe5f26349de8e73b62fdd2c4b54ac7798b22855587bbc543c2f8bc190f85`. Quotations checked against the saved XML.
- **Licence, verified on the article** (saved XML): "This is an open-access article distributed under the terms of
  the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any
  medium, provided the original author and source are properly credited", with the link
  `https://creativecommons.org/licenses/by/4.0/`. The PubMed connector's copyright tool also reports CC BY 4.0.
- **Its published Correction** (PLoS One 2015;10(6):e0130107, PMID 26042603, PMC4456422, read through the connector):
  "S4 Fig is incorrect. Please view the correct S4 Fig below." It replaces a supplementary immunostaining figure and
  changes none of the channel data below. **The replaced figure is the one section 4's dispute cites** ("We did not
  detect any Nax signals in the MnPO in the rat or mouse brain (S4 Fig)"), and the Correction's legend, as the
  connector returns it (re-read 8 December 2026), says: "Neither rat nor mouse MnPO was negative for Na_x_ (A). On the
  other hand, the median eminence was clearly stained with both antibodies (B)." Taken literally the first sentence
  says both were positive, the opposite of the main text. This pass reads it as a slip for "both were negative",
  because the sentence that follows sets the stained median eminence against it ("On the other hand") and the main
  text of the paper, which the Correction does not change, says no signal was detected. That is this pass's reading of
  a legend and not something the publisher states; the corrected figure itself (an image) was not examined. It is
  recorded so that a later reader of the legend does not take it for a retraction of the dispute.

### 2.1 Gating: no response to a step from 140 down to 130 mM, an opening the authors put above about 150 mM

- Conditions: "The basal recording solution contained (in mM): 140 NaCl, 5 KCl, 2.5 CaCl2, 1 MgCl2, 5 HEPES, and 20
  glucose"; cells held at -60 mV.
- "No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to 130 mM (Fig 3A,
  N2a-Mf1, left column)." At 160 and 190 mM an inward current appeared that "was not inactivated under the high Na+
  solution conditions, but disappeared rapidly when [Na+]o was returned to the basal level ([Na+]o = 140 mM)."
- **What that does and does not measure.** The current at the basal 140 mM is the zero from which the evoked
  currents are measured. So the paper shows no response to the step down to 130 mM and a return to baseline at 140
  mM; it does not isolate a standing Nax current at 140 mM (the words "holding current" and "outward" do not occur in
  the saved XML). That the channel is
  closed at 140 mM is the authors' framing (the threshold sentence below), which this record follows; it is not a
  separate measurement.
- Half-maximal activation: "the half maximums of the curves for N2a-Mf1, C6Mf4, and C6M16 were 159.8, 161.4, and
  160.4, respectively" (mM).
- The paper's framing sentence: "Nax is a Na+ concentration ([Na+])-sensitive, but not a voltage-sensitive Na channel
  with a threshold of ~150 mM for extracellular [Na+] ([Na+]o) in vitro".
- On resting conditions in neurons: "it is unlikely that [Na+]o around synapses increased in the amygdala under
  normal conditions. A certain level of endothelins (ETs) has been shown to activate Nax under physiological [Na+]o
  conditions".

### 2.2 Permeability: a selectivity sequence by current size, no ratios, potassium not tested

- "We herein showed that the cation selectivity sequence of Nax was Na+ ≈ Li+ > Rb+ > Cs+ (Fig 4)." The measure is
  current density when "extracellular Na+ at 160 mM was completely replaced with lithium ions (Li+), rubidium ions
  (Rb+), or cesium ions (Cs+)". Potassium was not among the ions tested.
- "This sequence was similar to those of voltage-gated sodium channels (Nav) in myelinated nerves in a previous study
  ... Nax passed certain amounts of Rb+ and Cs+ (Fig 4B), while the permeability of Nav for Rb+ and Cs+ was nearly
  negligible".
- The authors state the limit themselves: "The best way to estimate the ion selectivity of channel permeability is
  to determine the permeability ratios for each ion. Measurements of precise reversal potentials for each condition
  are required to calculate permeability ratios; however, we could not measure precise reversal potentials because
  the currents were very small."

### 2.3 Partners and localisation as this paper states them

- Scaffolds, not pore subunits: Nax "bound to postsynaptic density protein 95 (PSD95) through its PSD95/Disc-large/
  ZO-1 (PDZ)-binding motif at the C-terminus in neurons"; in glia "SAP97 contributed to the stabilization of Nax at
  the plasma membrane". Both act on surface expression.
- Localisation (mouse, by lacZ knock-in and a knockout-validated antibody): "The dense signals of lacZ were shown to
  be limited to glial cells in some brain regions, including the subfornical organs (SFO) and organum vasculosum of
  the lamina terminalis (OVLT), and median eminence"; "the relatively weak expression of lacZ was observed in the
  neurons of some brain regions, including the cerebral cortex in layer IV of the lateral area and the amygdala";
  "In the peripheral nervous system (PNS), Nax is expressed in non-myelinating Schwann cells and neurons in the
  dorsal root ganglia".
- The selectivity-filter rings it gives for (mouse) Nax are "EEID and DENS"; Noland et al. give the human inner ring
  as DENA. The two papers are of different species; this pass did not check the sequences and records the difference
  only.

### 2.4 The same laboratory's later statements (not independent of 2; recorded as its own summary)

- Hiyama TY. Brain sodium sensing for regulation of thirst, salt appetite, and blood pressure. Physiol Rep
  2024;12(5):e15970. doi 10.14814/phy2.15970, PMID 38479999, PMC10937250. Review. Europe PMC full-text XML read
  2026-12-08T02:17:22Z, saved as `26829bb4aaaca831.txt`, SHA-256
  `26829bb4aaaca8316a9d3ffdfcdf2769ad9bd02cf28363406e56fa93c99fe28c`. Licence on the article: "This is an open
  access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License, which permits use,
  distribution and reproduction in any medium, provided the original work is properly cited." It restates: "The
  threshold value of Nax for [Na+]o was approximately 150 mM"; "When [Na+]o surpasses a threshold, Nax channels open,
  triggering Na+/K+-ATPase activation"; "When tested with cells isolated from the SFO, Nax-positive glia are
  sensitive to increases in [Na+]o, whereas SFO neurons are nonresponsive (Hiyama et al., 2002; Watanabe et al.,
  2006)". It does not discuss Noland et al.'s failure to reproduce the sodium-activated current: the name "Noland"
  does not occur anywhere in the saved XML, reference list included.
- Hiyama TY, Yoshida M, Matsumoto M, Suzuki R, Matsuda T, Watanabe E, Noda M. Cell Metab 2013;17(4):507-519. doi
  10.1016/j.cmet.2013.02.018, PMID 23541371. **Abstract only** (PubMed record, through the connector): "Na(x)
  channels began to open when [Na+]o exceeded ~150 mM without ET-3, but opened fully at a physiological [Na+]o
  (135-145 mM) with 1 nM ET-3. Importantly, ET-3 was expressed in the subfornical organ (SFO) along with Nax, and the
  level was robustly increased by dehydration." So in this line the channel conducts at physiological sodium only
  under endothelin-3 signalling, which the abstract ties to dehydration in the subfornical organ.
- Hiyama et al. 2002 (Nat Neurosci 5(6):511-512, doi 10.1038/nn0602-856, PMID 11992118), the first report of the
  threshold, has no abstract in PubMed and was **not read**; what is said of it here is what the 2015 paper and the
  2024 review say of it. Routes (section 12): PubMed gives no abstract and no PMCID; Europe PMC's core record gives
  neither, and one full-text link, "Subscription required", at the DOI.

## 3. Third source, found by this pass: the only measurement in native neurons with a knockdown of Scn7a

Salgado-Mozo S, Thirouin ZS, Wyrosdic JC, García-Hernández U, Bourque CW. NaX channel is a physiological [Na+]
detector in oxytocin- and vasopressin-releasing magnocellular neurosecretory cells of the rat supraoptic nucleus. J
Neurosci 2023;43(49):8306-8316. doi 10.1523/JNEUROSCI.1203-23.2023, PMID 37783507, PMC10711705. Peer reviewed. A third
laboratory (McGill), independent of both above; rat, native neurons in slices and acutely isolated.

- **How it was found.** PubMed search through the connector, "(Nax[Title/Abstract] OR SCN7A[Title/Abstract] OR
  "Na(x)"[Title/Abstract]) AND sodium channel", newest first, 110 hits, the first 60 screened by title, 8 December
  2026.
- **Where read, and the routes that refused.** The PubMed connector's full-text tool returned no text ("PMC sent no
  full text for PMC10711705 ... Some publishers do not let PMC give out their full text as XML"). Europe PMC's
  full-text XML answered HTTP 500 at 02:16:58Z and timed out at 02:18:44Z and 02:20:07Z (transient, retried on the
  same host; the Europe PMC core record, saved as `69aa8fa3f595fe29.txt`, gives `isOpenAccess` N, so the XML is
  likely not served for it at all). Three addresses were refused to `experiments/read_public_page.py` and the
  refusals were respected: `europepmc.org/articles/PMC10711705?pdf=render` (the robots file disallows it,
  02:21:37Z), `pmc.ncbi.nlm.nih.gov/articles/PMC10711705/` (a refusal or check that the visitor is human, 02:21:39Z)
  and `www.jneurosci.org/content/43/49/8306` (HTTP 403, 02:21:43Z). The Consensus full-text tool held no text. A web
  search then returned the corresponding author's own laboratory site, and the article PDF there was read with
  `experiments/read_public_page.py` (robots file read first): `https://www.bourquelab.mcgill.ca/Salgado%202023.pdf`,
  2026-12-08T02:22:14Z, saved as `44df0f63523f6263.pdf`, SHA-256
  `44df0f63523f6263e8d66cae4daefff421d8a20ee9d7afbf7698d4e86b30df34` (the journal's typeset article, 11 pages).
  **For the session to judge:** this is the author's posting of the paper and not a cache or mirror of a refusing
  site, which is why it was read; if the session reads the refusal rule more strictly, section 3 falls back to the
  abstract (PubMed record), which carries the main claims but not the reversal potential or the solutions.
  **Everything in this record that rests on the PDF alone**, so that the answer can be weighed: the reversal
  potential (17.5 ± 2.5 mV against E_Na 19.9 mV) and the whole of section 3.2's arithmetic; the words "Na+ selective
  ion channels"; the solutions and the 147 mM baseline; the +3 to +15 mM steps, the per-step currents and the slope of
  1.86 pA/mM; the "driving force" passage; the 36% and 76.6% figures and the per-group currents of the knockdown; the
  tetrodotoxin concentration; the sentence on Noland et al.; "in the SON the NaX channel is expressed in MNCs but not
  astrocytes"; this paper's column in the table of section 6; item 2 of section 7.1 and short answer 1 in so far as
  they cite the reversal at E_Na; the last paragraph of section 7.3 in so far as it cites the graded response and the
  driving-force reading; and three quotations in the bib note of section 11. The abstract still carries "a
  cell-autonomous increase in Na+ conductance", the knockdown and "in the low millimolar range". **The conductance
  choice of section 7.2 rests on Noland et al. and Matsumoto et al. and does not change either way.**
- **Licence.** The PDF prints only "Copyright © 2023 the authors". Europe PMC's core record gives `license` "cc
  by-nc-sa" and `isOpenAccess` N. The journal's own licence page was not read (the journal's site refused). So the
  licence is **recorded from Europe PMC's metadata and not verified on a licence sentence**; routes tried are those
  listed above. A second metadata source, found by the independent check and re-read by the fix pass: Crossref's
  record for the DOI (`https://api.crossref.org/works/10.1523/JNEUROSCI.1203-23.2023`, read with
  `experiments/read_public_page.py` at 2026-12-08T03:27:53Z after one HTTP 429, saved as `c5a8fe3673543275.txt`,
  SHA-256 `c5a8fe3673543275d9a229771954350deff63a2cee5d71cd879e9a16684f4ee9`) lists one licence, for the version of
  record, starting 6 June 2024 (`delay-in-days` 248): `https://creativecommons.org/licenses/by-nc-sa/4.0/`. That
  agrees with Europe PMC's "cc by-nc-sa" and dates it. It is still metadata and not a licence sentence on the article,
  so "not verified on a licence sentence" stays. Quotation only; the PDF is saved as provenance and is not for redistribution. The address for the
  owner to open: `https://www.jneurosci.org/content/43/49/8306`.

### 3.1 What it measured

- Baseline solution in slices: "The ACSF contained the following (in mM): 120 NaCl, 3 KCl, 1.23 NaH2PO4, 1.48 MgCl2,
  2 CaCl2, 26 NaHCO3, and 10 glucose" (147.2 mM sodium in all, this pass's sum). Isosmotic ramps then raised sodium
  by 3, 4, 9 and 15 mM ("Peak concentrations achieved during these tests were +3, +4, +9, and +15 mM [Na+]o
  determined by electrolyte analysis"; the PDF's plus signs extract as "1").
- **No threshold above that baseline**: at -50 mV, vasopressin neurons "displayed a statistically significant and
  dose-dependent peak inward current response to all stimuli (+3 mM, 1.07 ± 0.30 pA; n = 7 from 5 rats, p = 0.0113;
  +4 mM, 2.02 ± 0.63 pA ...; +9 mM, 6.37 ± 1.29 pA ...)", and "there was a linear relationship between the peak
  amplitude of the membrane current and the peak size of the Na+ stimulus ... (slope, 1.86 pA/mM; r2 = 0.72 ...)".
- **Reversal at the sodium equilibrium potential** (acutely isolated neurons; sodium raised from 60 to 132 mM
  outside, 60 mM inside, with caesium and potassium on both sides): "Na+ stimulation caused a significant increase
  in slope conductance (from 0.39 ± 0.07 nS to 0.83 ± 0.10 nS; p = 0.003, paired t test) and an ERev of 17.5 ± 2.5 mV
  (n = 9 from 4 rats; Fig. 4F,G), a value equivalent to ENa under our conditions (19.9 mV; p = 0.3534, one-sample t
  test). Together these results indicate that MNCs respond to an increase in [Na+] by the activation of Na+
  selective ion channels."
- **Dependence on Scn7a**: "The Na+-evoked current was unaffected by blockers of other Na+-permeable ion channels
  but was significantly reduced by shRNA-mediated knockdown of Scn7A expression" (abstract); "the peak current
  induced by a +15 mM Na+ ramp was significantly smaller in cells infected with shRNANaX (4.30 ± 1.92 pA, n = 12
  from 3 rats) compared with cells infected with scRNA (18.38 ± 2.70 pA, n = 13 from 4 rats)"; "the shRNA approach
  only reduced NaX expression by 36% compared with scRNA, we observed a 76.6% reduction in peak Na+-induced
  current". Tetrodotoxin at 0.5 µM did not block it.
- **What it did not measure**: the Nax current at the baseline itself. "Because there are no selective blockers of
  NaX channels", the paper reports only the change evoked by added sodium, and it reports no comparison of holding
  current or resting potential between knockdown and control cells (the words "holding current" do not occur in the
  saved PDF, and "resting" is used of the neurons only in a passage on Nav1.9). So the paper gives no evidence either
  way on a Nax current at baseline. Its own reading of the mechanism is open: "In
  principle, the inward current induced by increased extracellular [Na+] could simply reflect the associated
  increase in driving force. Indeed, I-V curves recorded in the presence and absence of high Na+ were parallel to
  each other at negative voltages (Fig. 4E) ... However, we also observed that a high Na+ stimulus caused an increase
  in membrane Na+ conductance at positive voltages ... This result suggests that the inward current induced in MNCs
  involves an increase in the activity of NaX channels."
- **On Noland et al.**: "Interestingly, NaX channels expressed alone in recombinant systems fail to conduct ions
  (Noland et al., 2022), suggesting that interactions with accessory subunits and proteins such as the NaK-ATPase
  are required to form functional Na+ sensor channels in situ (Berret et al., 2013; Noda and Hiyama, 2015).
  Additional experiments are required to establish the molecular mechanism underlying NaX activation in MNCs".
- Localisation in this nucleus: "in the SON the NaX channel is expressed in MNCs but not astrocytes."

### 3.2 A check by this pass on how sharply that reversal potential tells sodium-selective from non-selective

This is the pass's own arithmetic, written out so it can be checked, and is not a statement of the paper. The
isolated-cell solutions were: outside, after the step, 132 mM Na+ (60 NaCl plus 24 Na3-citrate), 8.9 CsCl, 2 KCl;
inside, 60 NaCl, 25 CsCl, 2 KCl. The paper's E_Na of 19.9 mV for 132 against 60 mM implies RT/F = 19.9 / ln(132/60) =
25.2 mV. A pore equally permeable to Na+, K+ and Cs+ (what Noland et al. report of the mutant) would then reverse at
25.2 × ln((132 + 8.9 + 2) / (60 + 25 + 2)) = 25.2 × ln(142.9 / 87) = **12.5 mV**. The measured 17.5 ± 2.5 mV (SEM, n =
9) lies 0.96 SEM below E_Na and 2.0 SEM above the non-selective value (two-sided p about 0.08 on 8 degrees of
freedom). So the native measurement **favours sodium selectivity and does not exclude a non-selective pore at the
0.05 level**; the paper tested it only against E_Na.

## 4. A fourth line, recorded as contested: the Mouginot laboratory's sodium leak in rat median preoptic neurons

**Abstracts only** (PubMed records, through the connector); neither full text was read.

- Grob M, Drolet G, Mouginot D. J Neurosci 2004;24(16):3974-3984. doi 10.1523/JNEUROSCI.3720-03.2004, PMID 15102913,
  PMC6729411: "The specific Na+ response was voltage insensitive and depended on the driving force for Na+ ions,
  indicating that a sustained background Na+ permeability controlled the membrane potential of the MnPO neurons";
  "the Na(X) channel might represent the molecular basis for the extracellular sodium level sensing in these
  neurons."
- Tremblay C, Berret E, Henry M, Nehmé B, Nadeau L, Mouginot D. J Neurophysiol 2011;105(2):650-660. doi
  10.1152/jn.00417.2010, PMID 21084682: "The reversal potential of the current matched the equilibrium potential of
  Na+ ... The conductance of the Na+ current was not affected by either the membrane potential or the [Na+]out.
  Moreover, the channel was highly selective for lithium over guanidinium. Together, these data identified the
  channel as a Na+ leak channel. A high correlation between the electrophysiological recordings and immunofluorescent
  labeling for the Na(X) channel in dissociated MnPO neurons strongly supports this channel as a candidate"; and "The
  absence of Na(X) labeling and of a specific current ... in mouse MnPO neurons suggests species specificity".
- **Why it is contested.** The attribution to Nax rests on co-labelling, with no knockdown or knockout, and Matsumoto
  et al. 2015 dispute it: "We did not detect any Nax signals in the MnPO in the rat or mouse brain (S4 Fig)" (S4 Fig
  is the figure their Correction replaced; the corrected legend's wording and how it is read are in section 2), and of
  the leak, "they claimed that the Na+ leak currents observed in rat MnPO neurons have [Na+]-independent
  conductance". This line is the only one that describes a standing sodium conductance at ordinary sodium, and it is
  the one whose identification with Nax is weakest.

A note on the quotations of section 3: the PDF's text layer renders "+" as "1", "±" as "6", "=" as "¼" and "µ" as
"m" (so "+3 mM" extracts as "13 mM" and tetrodotoxin's 0.5 µM as "0.5 mM"); the quotations and figures given here
restore those four signs and change nothing else. In the two Europe PMC XMLs (sections 1 and 2) the reference
superscripts and bracketed reference numbers that fall inside a quoted passage are dropped without a mark: the XML
has, for example, "above 150 mM5,17,18, where" and "a leak channel in vivo13, future studies", which sections 1.4 and
1.2 quote without the numbers; no word is changed. A letters-only comparison of every quotation in sections 1 to 3
against the saved copies was run by this pass on 8 December 2026 and found each one present.

## 5. Localisation, beside the functional read (it does not decide the conductance)

- **Human, mRNA, one source.** Human Protein Atlas single-nucleus cluster types, the file
  `scripts/fetch_raw_sources.sh` pins (`rna_single_nuclei_cluster_type.tsv.zip`, SHA-256
  `b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf`, hash checked by this pass on 8 December 2026 on
  the copy in the main checkout, `/home/user/perturbation-symptom-modules/data/raw/hpa/rna_single_nuclei_cluster_type/`
  (`data/raw/` is not present in the worktree `fable-queue-1208` the pass ran from), file dated 23 November 2026). SCN7A (ENSG00000136546),
  48 cluster types, nCPM, re-read by this pass and agreeing with the 7 December reading: Schwann cells 930.4;
  brainstem vglut2+ excitatory 215.7; serotonergic 209.7; lamp5+ glycinergic inhibitory 168.6; noradrenergic 167.9;
  subcortical vglut2+ excitatory 161.3; vglut3 neuron 157.8; orexinergic 152.8; dopaminergic 151.6; then falling
  through fibroblasts 110.3 and neurosecretory 66.9 to forebrain excitatory 15.0, astrocytes 4.9 and ependymal cells
  3.6. This is transcript abundance in nuclei, not protein at the membrane and not a current. Two things it adds to
  the rodent picture, neither of which this pass can confirm from a second source: the human signal is in
  brainstem and subcortical neuron types and not in astrocytes or ependymal cells, where the mouse work places the
  dense expression (the atlas's sampling of the circumventricular organs is not known to this pass); and the
  neurosecretory type, the nearest to the rat neurons of section 3, is at 66.9. The licence row for this atlas file
  is in `docs/data_sources.md`; the README lists the per-cluster file's licence row as still owed a Fable
  verification, and this pass did not verify either, since nothing in the conductance choice rests on these figures.
- **Rat, mRNA** (abstract only): Gautron S, Gruszczynski C, Koulakoff A, Poiraud E, Lopez S, Cambier H, Dos Santos G,
  Berwald-Netter Y. Glia 2001;33(3):230-240, PMID 11241741 (the channel under its earlier name Na-G): "the
  corresponding transcripts are widely expressed in peripheral nervous system neurons and glia, but only in selected
  subpopulations of neuronal and glia-like cells of the central nervous system."
- **Mouse** (section 2.3): dense in glia of the subfornical organ, the organum vasculosum of the lamina terminalis and
  the median eminence; weak in neurons of lateral cortex layer IV and the amygdala; non-myelinating Schwann cells and
  dorsal root ganglion neurons.
- **Rat supraoptic nucleus** (section 3): in the magnocellular neurons and not in astrocytes.

## 6. Where the sources agree and where they disagree

| | Noland et al. 2022 | Matsumoto et al. 2015 (Noda laboratory) | Salgado-Mozo et al. 2023 | Mouginot laboratory (abstracts) |
|---|---|---|---|---|
| Channel and preparation | human, wild type and mutant, in HEK293T, oocytes, Neuro-2a | mouse, wild type, in Neuro-2a and C6 | rat, native supraoptic neurons, Scn7a knockdown | rat, native median preoptic neurons, co-labelling only |
| Current at resting sodium | none found for wild type under any condition tried | no response to a step from 140 down to 130 mM; evoked current returns to baseline at 140 mM; a standing current at 140 mM not isolated | not measured (only the change on adding sodium) | "a sustained background Na+ permeability" |
| Response to raised sodium | not reproduced (140 to 190 mM) | opens above about 150 mM, half-maximal at 160 mM | graded from +3 mM over 147 mM, linear, 1.86 pA/mM | conductance "not affected by ... the [Na+]out" |
| Permeability | mutant Nax-QTT does not discriminate Na+, K+, Cs+, Li+; Ca2+ does not permeate and blocks | Na+ ≈ Li+ > Rb+ > Cs+ by current size; K+ not tested; no ratios | reversal 17.5 ± 2.5 mV against E_Na 19.9 mV, "Na+ selective" | reversal "matched the equilibrium potential of Na+" |
| Tetrodotoxin | blocks the mutant | not mentioned in the paper | 0.5 µM does not block | not in the abstracts |

- **Agreed by all that measured it:** Nax is not gated by voltage, and its current does not inactivate.
- **Disagreement 1, whether raised sodium opens it.** Matsumoto et al. (mouse) and Salgado-Mozo et al. (rat) each
  measure a sodium-evoked current; Noland et al. could not reproduce one with the human channel and found no sodium
  sensor in the structure. Noland et al. and Salgado-Mozo et al. both suggest a partner missing from the expression
  systems; no source read identifies it. The two that do measure it disagree on where it starts (about 150 mM
  against no threshold seen from 150 mM upward, the lowest step tested being 147 to 150 mM).
- **Disagreement 2, selectivity.** The only permeability ratios are of an engineered mutant and say non-selective;
  the only wild-type reversal potentials (rat neurons) sit at the sodium equilibrium potential; the mouse work gives a
  sequence without potassium. Noland et al. say of their mutant's result that it "challenges prior suggestions that
  NaX is Na+-selective", citing Matsumoto et al. 2015 (section 1.2). Section 3.2 shows the rat measurement does not exclude the mutant's non-selectivity at
  the 0.05 level. **No source read gives a permeability ratio for a wild-type Nax channel.**
- **Disagreement 3, tetrodotoxin.** Noland et al.: "Contrasting long-standing reports, tetrodotoxin showed
  inhibitory effects on NaX-QTT" (10 µM in their Methods); Salgado-Mozo et al. see no block at 0.5 µM. Different
  concentrations and a mutant against a native channel; recorded, not resolved.
- **Disagreement 4, a standing leak.** Only the Mouginot laboratory's line describes one, and Matsumoto et al. dispute
  that those neurons carry Nax at all (section 4).

## 7. What follows for `MAR_NAX_SODIUM`

### 7.1 The finding

1. **The NALCN class has no source for Nax.** Its one support on `main` was Noland et al.'s "non-selective among
   monovalent cations", which this pass found to be said of the engineered mutant Nax-QTT and not of the wild-type
   channel, whose properties the same paper says "future studies are required to define". NALCN's ratio (Lu et al.
   2007, P_K/P_Na 0.92) is a measurement of NALCN. No numeric permeability ratio for Nax is held from any source (the
   mutant's are drawn in Noland et al.'s Fig. 3f and are not in the text).
2. **Where a wild-type Nax current has been measured, the sources call it a sodium current**: "the activation of Na+
   selective ion channels" with a reversal at E_Na (Salgado-Mozo et al. 2023, native rat neurons); the sequence Na+ ≈
   Li+ > Rb+ > Cs+ by current size (Matsumoto et al. 2015, mouse), which the same laboratory's review sums up as "Nax
   itself functions as an Na channel" (Hiyama 2024; the words are the review's and are not in the 2015 paper, and
   section 2.4 holds the review as that laboratory's summary and not as an independent source). So if the node carried
   a conductance, the form two independent laboratories support is the **sodium-only pore** of sheet option (b), which
   is also how the curated reaction is written, and not a mixed-cation class. Against this stands the mutant's
   non-selectivity, in Noland et al.'s own words: "This finding challenges prior suggestions that NaX is Na+-selective"
   (section 1.2; disagreement 2).
3. **No source read shows Nax conducting at resting extracellular sodium**, and in two independent sources no Nax
   current appears there: the human wild-type channel gave no current under any condition Noland et al. tried and its
   structure is "a nonconductive state"; the mouse channel's evoked current "disappeared rapidly when [Na+]o was
   returned to the basal level", a step from 140 down to 130 mM gave "No inward currents", and the authors put the
   threshold at "~150 mM". The third source measured only the response to added sodium. The one line that reports a
   standing leak is abstract-only here, rests on co-labelling, and is disputed.
   **This is an absence of a measured current, not a measurement that the channel is closed at rest**, for three
   reasons the record holds: (i) Noland et al.'s wild-type channel gave no current at any sodium concentration, which
   they and Salgado-Mozo et al. both read as a missing partner or pathway and not as a channel closed at rest
   (sections 1.1 and 3.1); (ii) Matsumoto et al. measure their currents from the 140 mM baseline and do not isolate a
   standing current at it (section 2.1), and the same laboratory's 2013 abstract has the channel open "fully at a
   physiological [Na+]o (135-145 mM) with 1 nM ET-3" (section 2.4); (iii) Salgado-Mozo et al. see a graded response
   with no threshold from a 147 mM baseline and themselves raise the reading that the inward current "could simply
   reflect the associated increase in driving force", which, if it held, would mean the conductance was already open
   at baseline (they then argue for an increase in channel activity from the conductance change at positive voltages;
   section 3.1).

### 7.2 The single conductance choice the sources support: no conductance edge (sheet option (c))

By the test the brief sets ("If the sources show Nax does not carry a standing conductance at resting sodium (it is a
sensor that opens above a threshold), no conductance edge (sheet (c)) is the physiological reading, and the node
carries no weight"), finding 3 gives: **`MAR_NAX_SODIUM` takes no conductance edge into the membrane potential. The
node stays as its own population (item 37a (v)'s split is untouched), with no `pore_class` and no weight, flagged as
sourced, with no current at resting sodium shown in any source read.** (The flag says what finding 3 says and no
more: "found closed" would overstate it, for the three reasons under finding 3.) The quotations it rests on:

- Noland et al. 2022: "failed to reconstitute Na+-activated currents in cells expressing human NaX"; "residues lining
  the narrow S6-gate form a hydrophobic barrier to the passage of hydrated ions, defining a nonconductive state";
  "future studies are required to define the biophysical properties of wild-type channels."
- Matsumoto et al. 2015: "No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM
  to 130 mM"; the high-sodium current "disappeared rapidly when [Na+]o was returned to the basal level ([Na+]o = 140
  mM)"; "a threshold of ~150 mM for extracellular [Na+]".

This is also the reading the brief's stop rule names as the conservative one where the sources are weak, so the
choice does not turn on how the disagreements of section 6 are later resolved in the one direction this pass could
not close (a partner-dependent opening): it turns only on the absence of any measured Nax current at resting sodium.

**If an edge is ever built for Nax** (a later ruling, or the question of 7.3), the form the sources support is the
sodium-only pore, not the NALCN class. For orientation only, and as history from an earlier list: on the 6 December
2026 pore list (`docs/records/2026-12/item37a_pore_reactions_2026-12-06.md`, a scratch build on the 4 December
Reactome v98 exports, as the Part C report of 7 December quotes it) the single-ion sodium unit was +24.560 mV and the
NALCN class +19.194 mV. Neither number was measured by this pass or on a current graph.

### 7.3 One thing the brief's test does not cover, brought to the owner as a question and not decided here

The build's convention for other gated pores is not "closed at rest, so no edge". Every single-ion pore takes its
ion's leak conductance whatever gates it (`single_ion_pore_conductance_microsiemens_per_square_centimetre`: "what
distinguishes two sodium channels in the graph is which reactions they catalyse and what gates them, not their
conductance"), and the Nav, NMDA and nicotinic classes carry edges although those pores are closed at rest. Read by
that convention, Nax would be a sodium pore gated by extracellular sodium (and, in the Noda laboratory's line, by
endothelin-3), carrying the sodium-only unit. The brief's test gives option (c) and that is what this record states
for the build; whether the owner wants Nax treated as the other gated pores are, option (b), is the owner's. What
bears on it from the sources: in rat neurosecretory neurons the Scn7a-dependent current is graded from +3 mM over a
147 mM baseline, that is, within the range of ordinary hypernatraemia; in the mouse line it needs more than about 150
mM or endothelin-3; for the human channel no opening condition is known. The strongest thing the sources say for
option (b) is in the rat paper itself: "In principle, the inward current induced by increased extracellular [Na+]
could simply reflect the associated increase in driving force. Indeed, I-V curves recorded in the presence and
absence of high Na+ were parallel to each other at negative voltages (Fig. 4E)". On that reading the Scn7a-dependent
conductance would be open already at the 147 mM baseline, that is, a standing sodium conductance. The authors do not
settle on it (they go on to argue for an increase in channel activity from the conductance change at positive
voltages), the paper compares no baseline current between knockdown and control cells, and the passage is held from
the author-site PDF alone (section 3).

### 7.4 What would settle what stays open

- A measurement of a Nax-dependent standing current at 135 to 145 mM sodium in a native central neuron or glial
  cell, by knockout or knockdown (holding current or resting potential compared at baseline); none was found.
- Permeability ratios of a wild-type channel from reversal potentials under bi-ionic conditions, with potassium
  among the ions; none exists in the sources read. The numbers of Noland et al.'s Fig. 3f (the mutant) could be read
  from the figure or its source-data file if the owner wants them recorded.
- The full texts not read here: Hiyama et al. 2002 (Nat Neurosci), Hiyama et al. 2013 (Cell Metab), Tremblay et al.
  2011 (J Neurophysiol), Grob et al. 2004 (J Neurosci, in PMC), Berret et al. 2013 (the Na+/K+-ATPase partner that
  Salgado-Mozo et al. cite; not searched for by this pass beyond that citation).
- The partner that lets the wild-type channel open, which Noland et al. and Salgado-Mozo et al. both posit and
  neither identifies.

## 8. Subunit composition, in one place

- Pore-forming subunit: SCN7A alone; four homologous domains; inner selectivity ring DENA in the human channel
  (Noland et al.) where the Nav channels have DEKA.
- Auxiliary β subunit: the human channel was solved "in complex with the auxiliary β3-subunit" (SCN3B), co-expressed
  for the structure. β1 or β3 did not change the mutant's current, and no auxiliary subunit tried (β1, β3, CaV β1, γ2,
  α2δ1) produced a wild-type current. So the sources show that β3 **can bind**; they do not show that the native
  channel contains it or needs it.
- Scaffolds acting on surface expression, not on the pore: SAP97 in glia, PSD95 in neurons (Matsumoto et al. 2015,
  through the C-terminal PDZ-binding motif).
- Proposed functional partners, none established as a subunit: the Na+/K+-ATPase and the endothelin B receptor
  pathway (named as candidates by Noland et al. and by Salgado-Mozo et al.; the ATPase co-expressed by Noland et al.
  without effect).
- This agrees with, and adds a second source to, the one-source row of
  `docs/records/2026-11/item37a_pass_check_2026-11-28.md` ("| Nax's own subunit composition | UniProt Q01118 | none
  (Guide has no entry; Noland 2022 not read) | **one source** |", line 273):
  no obligatory partner subunit is established, and Noland et al. 2022 is now a second source for that.

## 9. The texts the build corrects when it takes this finding (the comment rule)

Named for the building session; none was edited by this pass. Line numbers are on the held branch
`worktree-agent-abd4b2171043eaba3` at `b78a239d`, read 8 December 2026, unless `main` is named.

1. `experiments/build_neuronal_graph_variant.py`, `POPULATION_SPLITS`, the `MAR_NAX_SODIUM` `PopulationNode` (lines
   202 to 206): `pore_class="NALCN"` goes, and its note ("no class of its own is sourced, so it keeps the NALCN class
   it carried inside MAR_SODIUM_LEAK and its weight is unchanged, flagged, and waiting on [P 1]") becomes untrue. The
   node then needs a way to carry **no** conductance edge: by the test's own docstring, a node without a stated class
   "would take the single-ion sodium weight", so removing the class alone builds option (b), not (c). That is an
   engineering point for the build, stated here so that (c) is not built as (b) by omission.
2. The same file, the comment above `POPULATION_SPLITS` (lines 193 to 194): "these splits add a unit at VM_c for Nax
   (MAR_SODIUM_LEAK's one becomes two)" is untrue once Nax carries no edge.
3. The same file, the node's `display_name`, "sodium leak into the cytosol through Nax (SCN7A)", and the comment at
   line 322, "NALCN and the atypical SCN7A are a leak": the sources read do not show Nax to be a leak open at rest
   (section 7.1, finding 3); Noland et al. offer it only as "may operate as a Ca2+-modulated Na+ leak channel", of
   the mutant. Whether a display name is reworded is the session's and the owner's; it is listed because the comment
   rule asks that a comment not state what a closed decision no longer holds.
4. `mechanistic_pathway_learning/graph/membrane_potential.py`, the Nax comment (branch lines 444 to 452; on `main`,
   lines 448 to 453): "which is consistent with Noland et al. 2022 (PMC8931054) finding the Nax construct
   'non-selective among monovalent cations'" needs the correction that the construct is the engineered mutant
   Nax-QTT and that the paper reports no current from the wild-type channel; and the branch's "is GIVEN the NALCN
   class by the split's row, the weight it carried inside MAR_SODIUM_LEAK, flagged in the edge's evidence and waiting
   on [P 1]" becomes untrue. `main`'s copy of the first sentence is stale already and is independent of branch C
   landing.
5. `docs/membrane_potential_constants.md`, the branch's Nax paragraph (lines 601 to 605; on `main`, line 603): "SCN7A
   catalyses its own node, `MAR_NAX_SODIUM`, which the split's row gives the NALCN class, so that node too takes
   these values, flagged as not sourced for Nax and waiting on `[P 1]`."
6. `tests/test_item37a_structure.py::test_nax_keeps_the_nalcn_weight_it_carried_flagged_and_waiting_on_p1` (lines 112
   to 121): its name, its docstring and the assertions `pores_.loc["MAR_NAX_SODIUM", "weight"] ==
   pytest.approx(NALCN_WEIGHT)`, `"[P 1]" in pores_.loc["MAR_NAX_SODIUM", "evidence_source"]` and
   `summary["conductance_edges"]["NALCN"] == 2` all assert the NALCN class.
7. Searches the comment rule asks for in the same turn, not run by this pass on the branch: `git grep -n -i
   "nax\|SCN7A\|MAR_NAX_SODIUM"` over the code, `docs/preregistration.md` (item 37a (v) and lines near 3118 to 3137),
   `docs/item37_rulings_draft_2026-11-13.md` section 11 and 12, the study-sheet registry
   (`configs/study_sheet_diagrams.json`) for any diagram or passage that shows Nax with a conductance, and the
   6 December pore list's row count (the Part C report says the NALCN-class edges would go "from two ... to three" on
   the branch; with no edge for Nax they stay at two).

## 10. For the amendment text of item 37a (v) (the draft in the Part D pores draft, section 1)

What the sources show, in the form the draft leaves to this pass. It is offered as wording for the session to place
and show the owner; this pass did not edit the preregistration.

> Read on Fable on 8 December 2026 (`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`). Noland et al. 2022
> (PMC8931054, read in full) report no current from the wild-type human channel under any condition tried and a
> closed pore in the structure; their "non-selective among monovalent cations" is said of an engineered triple
> mutant, Nax-QTT. Matsumoto et al. 2015 (PMC4427406, read in full; mouse) find no response to a step from 140 down
> to 130 mM extracellular sodium and put the opening above about 150 mM, half-maximal at 160 mM, with the sequence
> Na+ ≈ Li+ > Rb+ > Cs+ and no permeability ratios; they do not isolate a standing current at 140 mM. A third source, Salgado-Mozo et al. 2023 (rat supraoptic neurons, Scn7a
> knockdown), measures a sodium-evoked current that reverses at the sodium equilibrium potential and does not measure
> a current at baseline. No source read gives a permeability ratio for the wild-type channel, and none shows it
> conducting at resting extracellular sodium. So `MAR_NAX_SODIUM` takes **no conductance edge** (sheet option (c)),
> and the NALCN class is not used; if an edge is later built, the form the sources support is a sodium-only pore.
> Built directly (the owner, 7 December 2026, answer 7: "built").

## 11. Bibliography entries owed (for `docs/references.bib`; not added by this pass)

Fields were read from each paper's PubMed record through the PubMed connector and confirmed against the Europe PMC
core record (`www.ebi.ac.uk/europepmc/webservices/rest/search`, `EXT_ID:<pmid> AND SRC:MED`, read with
`experiments/read_public_page.py` on 8 December 2026 and saved in the pages folder). The two indexes agree on every
field below except where a note says otherwise. No field is completed from inference. The keys are proposals.

```bibtex
@article{noland2022structure,
  author  = {Noland, Cameron L and Chua, Han Chow and Kschonsak, Marc and Heusser, Stephanie Andrea and Braun, Nina and Chang, Timothy and Tam, Christine and Tang, Jia and Arthur, Christopher P and Ciferri, Claudio and Pless, Stephan Alexander and Payandeh, Jian},
  title   = {Structure-guided unlocking of {NaX} reveals a non-selective tetrodotoxin-sensitive cation channel},
  journal = {Nature Communications},
  year    = {2022},
  volume  = {13},
  number  = {1},
  pages   = {1416},
  doi     = {10.1038/s41467-022-28984-4},
  pmid    = {35301303},
  pmcid   = {PMC8931054},
  note    = {The source amendment item 37a (v) names for Nax (SCN7A). FULL TEXT read on Fable 8 December 2026: the PubMed connector's full-text tool, and Europe PMC's full-text XML saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/b0789f1605c116e4.txt (SHA-256 b0789f1605c116e4fc4c2eb3f73f2c5cae93a53f98147dbc1faa88456fd48f12). Fields from the PubMed record, confirmed against the Europe PMC core record (saved b4a63b2e7883fcb5.txt). Wild-type human Nax gave no current: "failed to reconstitute Na+-activated currents in cells expressing human NaX"; the structure is "a nonconductive state". "non-selective among monovalent cations" is said of the engineered mutant NaX-QTT (F724Q-I1189T-I1492T), whose "selectivity filter does not effectively discriminate between Na+, K+, Cs+, or Li+ ions"; "Ca2+ does not permeate through NaX-QTT, but 1 mM extracellular Ca2+ inhibited ~70% of the Na+ current"; "future studies are required to define the biophysical properties of wild-type channels". The permeability ratios are in Fig. 3f only and are NOT held. Licence, on the article: "This article is licensed under a Creative Commons Attribution 4.0 International License". Record: docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md}
}

@article{matsumoto2015channel,
  author  = {Matsumoto, Masahito and Hiyama, Takeshi Y and Kuboyama, Kazuya and Suzuki, Ryoko and Fujikawa, Akihiro and Noda, Masaharu},
  title   = {Channel properties of {Nax} expressed in neurons},
  journal = {PLoS One},
  year    = {2015},
  volume  = {10},
  number  = {5},
  pages   = {e0126109},
  doi     = {10.1371/journal.pone.0126109},
  pmid    = {25961826},
  pmcid   = {PMC4427406},
  note    = {Second source on Nax for amendment item 37a (v); mouse Nax in Neuro-2a and C6 cells. FULL TEXT read on Fable 8 December 2026: the PubMed connector's full-text tool, and Europe PMC's full-text XML saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/51afbe5f26349de8.txt (SHA-256 51afbe5f26349de8e73b62fdd2c4b54ac7798b22855587bbc543c2f8bc190f85). Fields from the PubMed record, confirmed against the Europe PMC core record (saved 013b57b22a8306cc.txt). "No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to 130 mM"; half-maximal activation "159.8, 161.4, and 160.4" mM; "the cation selectivity sequence of Nax was Na+ ≈ Li+ > Rb+ > Cs+" (by current density, potassium not tested); "we could not measure precise reversal potentials because the currents were very small". A Correction (PLoS One 10(6):e0130107, PMID 26042603) replaces S4 Fig only; S4 Fig is the figure behind the paper's sentence that no Nax signal was detected in the MnPO, and the corrected legend's "Neither rat nor mouse MnPO was negative for Na_x_ (A)" is read in the record (section 2) as a slip for "both were negative". Licence, on the article: "This is an open-access article distributed under the terms of the Creative Commons Attribution License" (CC BY 4.0)}
}

@article{salgadomozo2023nax,
  author  = {Salgado-Mozo, Sandra and Thirouin, Zahra S and Wyrosdic, Joshua C and Garc{\'i}a-Hern{\'a}ndez, Ubaldo and Bourque, Charles W},
  title   = {{NaX} channel is a physiological [{Na}+] detector in oxytocin- and vasopressin-releasing magnocellular neurosecretory cells of the rat supraoptic nucleus},
  journal = {The Journal of Neuroscience},
  year    = {2023},
  volume  = {43},
  number  = {49},
  pages   = {8306--8316},
  doi     = {10.1523/JNEUROSCI.1203-23.2023},
  pmid    = {37783507},
  pmcid   = {PMC10711705},
  note    = {Third source on Nax for amendment item 37a (v); native rat supraoptic neurons with shRNA knockdown of Scn7a. FULL TEXT read on Fable 8 December 2026 in the corresponding author's posting of the article PDF, https://www.bourquelab.mcgill.ca/Salgado%202023.pdf, saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/44df0f63523f6263.pdf (SHA-256 44df0f63523f6263e8d66cae4daefff421d8a20ee9d7afbf7698d4e86b30df34), after PMC, Europe PMC's PDF address and the journal's site each refused the reader (the record lists them). Fields from the PubMed record, confirmed against the Europe PMC core record (saved 69aa8fa3f595fe29.txt). "an ERev of 17.5 ± 2.5 mV (n = 9 from 4 rats; Fig. 4F,G), a value equivalent to ENa under our conditions (19.9 mV; p = 0.3534, one-sample t test)"; "slope, 1.86 pA/mM"; "NaX channels expressed alone in recombinant systems fail to conduct ions (Noland et al., 2022)". LICENCE NOT VERIFIED on a licence sentence: the PDF prints "Copyright (c) 2023 the authors"; Europe PMC's record gives license "cc by-nc-sa" and isOpenAccess N, and Crossref's record gives one licence for the version of record from 6 June 2024, https://creativecommons.org/licenses/by-nc-sa/4.0/ (saved c5a8fe3673543275.txt); both are metadata. Quotation only}
}

@article{hiyama2024brain,
  author  = {Hiyama, Takeshi Y},
  title   = {Brain sodium sensing for regulation of thirst, salt appetite, and blood pressure},
  journal = {Physiological Reports},
  year    = {2024},
  volume  = {12},
  number  = {5},
  pages   = {e15970},
  doi     = {10.14814/phy2.15970},
  pmid    = {38479999},
  pmcid   = {PMC10937250},
  note    = {Review from the laboratory of matsumoto2015channel, so not an independent source on Nax; cited only as that laboratory's summary. FULL TEXT read on Fable 8 December 2026 in Europe PMC's full-text XML, saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/26829bb4aaaca831.txt (SHA-256 26829bb4aaaca8316a9d3ffdfcdf2769ad9bd02cf28363406e56fa93c99fe28c). Fields from the PubMed record, confirmed against the Europe PMC core record (saved cbad81a1a433200e.txt), which agrees on all but the PMCID: the PubMed record gives PMC10937250 and Europe PMC's core record gives none, although Europe PMC serves the full text under that PMCID. "The threshold value of Nax for [Na+]o was approximately 150 mM". Licence, on the article: "This is an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License"}
}

@article{tremblay2011neuronal,
  author  = {Tremblay, Christina and Berret, Emmanuelle and Henry, M{\'e}laine and Nehm{\'e}, Benjamin and Nadeau, Louis and Mouginot, Didier},
  title   = {Neuronal sodium leak channel is responsible for the detection of sodium in the rat median preoptic nucleus},
  journal = {Journal of Neurophysiology},
  year    = {2011},
  volume  = {105},
  number  = {2},
  pages   = {650--660},
  doi     = {10.1152/jn.00417.2010},
  pmid    = {21084682},
  note    = {ABSTRACT ONLY is held (PubMed record, read on Fable 8 December 2026; Europe PMC core record saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/97acd1be6472e7e9.txt, isOpenAccess N). The contested line on Nax as a standing sodium leak: "The conductance of the Na+ current was not affected by either the membrane potential or the [Na+]out ... these data identified the channel as a Na+ leak channel"; the attribution to Nax is by co-labelling only, and matsumoto2015channel disputes it. Nothing is asserted from it alone}
}

@article{grob2004specific,
  author  = {Grob, Magali and Drolet, Guy and Mouginot, Didier},
  title   = {Specific {Na+} sensors are functionally expressed in a neuronal population of the median preoptic nucleus of the rat},
  journal = {The Journal of Neuroscience},
  year    = {2004},
  volume  = {24},
  number  = {16},
  pages   = {3974--3984},
  doi     = {10.1523/JNEUROSCI.3720-03.2004},
  pmid    = {15102913},
  pmcid   = {PMC6729411},
  note    = {ABSTRACT ONLY is held (PubMed record, read on Fable 8 December 2026; Europe PMC core record saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/d10b1df509b2df5f.txt, license "cc by-nc-sa", isOpenAccess N; the paper has a PMCID, but the PubMed connector's full-text tool returned no text for it and Europe PMC's full-text XML answered HTTP 500 twice on 8 December 2026, so the full text was not read). "a sustained background Na+ permeability controlled the membrane potential of the MnPO neurons"; "the Na(X) channel might represent the molecular basis". Same line and same caution as tremblay2011neuronal}
}

@article{hiyama2013endothelin,
  author  = {Hiyama, Takeshi Y and Yoshida, Masahide and Matsumoto, Masahito and Suzuki, Ryoko and Matsuda, Takashi and Watanabe, Eiji and Noda, Masaharu},
  title   = {Endothelin-3 expression in the subfornical organ enhances the sensitivity of {Na(x)}, the brain sodium-level sensor, to suppress salt intake},
  journal = {Cell Metabolism},
  year    = {2013},
  volume  = {17},
  number  = {4},
  pages   = {507--519},
  doi     = {10.1016/j.cmet.2013.02.018},
  pmid    = {23541371},
  note    = {ABSTRACT ONLY is held (PubMed record, read on Fable 8 December 2026; Europe PMC core record saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/54e000722651e6c6.txt, isOpenAccess N). Same laboratory as matsumoto2015channel. "Na(x) channels began to open when [Na+]o exceeded ~150 mM without ET-3, but opened fully at a physiological [Na+]o (135-145 mM) with 1 nM ET-3"}
}

@article{gautron2001genetic,
  author  = {Gautron, S and Gruszczynski, C and Koulakoff, A and Poiraud, E and Lopez, S and Cambier, H and Dos Santos, G and Berwald-Netter, Y},
  title   = {Genetic and epigenetic control of the {Na-G} ion channel expression in glia},
  journal = {Glia},
  year    = {2001},
  volume  = {33},
  number  = {3},
  pages   = {230--240},
  doi     = {10.1002/1098-1136(200103)33:3<230::aid-glia1022>3.0.co;2-8},
  pmid    = {11241741},
  note    = {ABSTRACT ONLY is held (PubMed record, read on Fable 8 December 2026; Europe PMC core record saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/3fac7570b5131875.txt, isOpenAccess N; both records give initials only for the authors). Localisation of Nax under its earlier name Na-G, rat: transcripts "widely expressed in peripheral nervous system neurons and glia, but only in selected subpopulations of neuronal and glia-like cells of the central nervous system". The Part C report of 7 December 2026 quoted this sentence; whether an entry for this paper already exists under another key was checked on the worktree's docs/references.bib (no match for "gautron")}
}
```

None of the eight is a preprint. All are journal articles in journals with peer review; the review (Hiyama 2024) is a
journal review article.

## 12. Routes, refusals and what was not read

- **Refusals respected** (`experiments/read_public_page.py`, 8 December 2026): `europepmc.org/articles/PMC10711705
  ?pdf=render` (robots), `pmc.ncbi.nlm.nih.gov/articles/PMC10711705/` (refusal or human check),
  `www.jneurosci.org/content/43/49/8306` (HTTP 403). None was read through a cache or mirror.
- **Transient answers retried on the same host**: Europe PMC full-text XML for PMC10711705 (500, then two timeouts;
  the record is not open access, so no further retries were made); Europe PMC core record for PMID 25961826 (one
  timeout, read on the second request).
- **No permission request went unanswered**: the fetch tool was not used; every page was read through a connector, a
  search result or the shell reader.
- **Not read**: Hiyama et al. 2002; the full texts of Hiyama et al. 2013, Tremblay et al. 2011, Grob et al. 2004 and
  Gautron et al. 2001 (abstracts only, marked so wherever quoted); Berret et al. 2013; the supplementary files of
  Noland et al. 2022 and the numbers in its Fig. 3f; the corrected S4 Fig of Matsumoto et al.'s Correction (its
  legend was read, the image was not); the journal's licence page for Salgado-Mozo et al. 2023.
- **Routes tried for each work not read in full** (the first pass listed none for the first two; the routes below for
  them were tried by the independent check and the fix pass on 8 December 2026):
  - *Hiyama et al. 2002*: PubMed's record through the connector (no abstract, no PMCID); Europe PMC's core record,
    read with `experiments/read_public_page.py` at 2026-12-08T06:45:25Z, saved as `39b67b94f3a47097.txt`, SHA-256
    `39b67b94f3a470972913a4d9069c16fdf2a27731fa6d3479f4f8fc29d83a28c7` (no abstract, no PMCID, `inEPMC` N, `inPMC` N,
    `isOpenAccess` N, one full-text link marked "Subscription required" at the DOI). Two indexes agree that no open
    full text exists; the publisher's subscription page was not requested. For the owner to open:
    `https://doi.org/10.1038/nn0602-856`.
  - *Grob et al. 2004*: the PubMed connector's full-text tool for PMC6729411 returned no text ("PMC sent no full text
    for PMC6729411 ... Some publishers do not let PMC give out their full text as XML"; tried by the check and again
    by the fix pass); Europe PMC's full-text XML for PMC6729411 answered HTTP 500 at 06:45:46Z and 06:47:05Z
    (transient, not a refusal; the same answer as for the 2023 paper of the same journal, whose core record is also
    `isOpenAccess` N). The PMC page and the journal's site were not requested for this paper: both hosts refused the
    reader for the 2023 paper the same day. A later retry of the Europe PMC address is open. For the owner to open:
    `https://doi.org/10.1523/JNEUROSCI.3720-03.2004`.
  - *Hiyama et al. 2013, Tremblay et al. 2011, Gautron et al. 2001*: no full-text route was tried by any pass; each
    has no PMCID in its PubMed record and `isOpenAccess` N in its saved Europe PMC core record.
  - *Berret et al. 2013*: not searched for (section 7.4).
  Nothing in this record is asserted from any of these alone.
- **Text addressed to an AI assistant**: none was met on any page read. (The PubMed connector's tool output carries a
  standing notice asking that PubMed be named and DOIs given; this record names PubMed and gives every DOI.)
- **Europe PMC pacing**: requests to `www.ebi.ac.uk` were single and spaced by more than a second; another pass of
  the same queue was reading the same host during this one.

## 13. Short answers

1. **Permeability.** No permeability ratio exists for a wild-type Nax channel in the sources read. Where a
   wild-type current was measured it is described as a sodium current (reversal at E_Na in rat neurons; Na+ ≈ Li+ >
   Rb+ > Cs+ in the mouse line). "Non-selective among monovalent cations" is a property of an engineered mutant.
2. **Gating at resting extracellular sodium.** Not shown to conduct, and not measured closed either (section 7.1,
   finding 3). Human wild type: no current at all. Mouse: no response to a step from 140 down to 130 mM, an opening
   the authors put above about 150 mM (or at physiological sodium with endothelin-3). Rat neurons: a graded
   response to added sodium, baseline current not measured. A standing leak is claimed by one disputed line only.
3. **Subunits.** SCN7A alone forms the pore; β3 can bind and is not shown to be needed; no partner is established.
4. **The conductance choice.** **No conductance edge** for `MAR_NAX_SODIUM` (sheet option (c)); the NALCN class is
   not supported by any source; a sodium-only pore is the supported form if an edge is ever built.
5. **For the owner.** Whether Nax should instead be treated as the build treats other gated pores that are closed at
   rest (section 7.3, which also carries the rat paper's driving-force reading, the strongest thing the sources say
   for option (b)); and whether reading the 2023 paper from its author's site after three refusals elsewhere is
   within the refusal rule (section 3, which lists everything that rests on that copy alone).

## Corrections after the check (8 December 2026)

Applied by a fix pass on Fable (model stated by the system prompt: Fable 5.2, `claude-fable-5-2`) on 8 December 2026,
answering the nine minor findings of `nax_scn7a_pore_class_2026-12-08.check.md` (nothing blocking was found). Each
finding was re-checked against its source before the record was changed; none is disputed. The record as it stood
before these corrections is in the session's scratch folder under `fable_queue_1208/P3_round2_prefix/`; the fix pass's
log is `nax_scn7a_pore_class_2026-12-08.fix.progress.md` beside this file. The conductance choice (section 7.2, no
conductance edge) is unchanged; what changed is how strongly its ground is worded, and what the question of 7.3
carries.

| Finding | What was re-read | Correction, and where |
|---|---|---|
| 3.1 | The saved PDF of Salgado-Mozo et al. 2023 (`44df0f63523f6263.pdf`, own `pdftotext`): "holding current" occurs nowhere; "resting" is used of the neurons only of Nav1.9 | Section 3.1, "What it did not measure": "reports no difference in holding current or resting potential" became "reports no comparison of ...", with the sentence that the paper gives no evidence either way on a current at baseline |
| 3.2 | Sections 1.1, 2.4 and 3.1 of this record against their saved sources: the "driving force" passage in the PDF; Hiyama et al. 2013's abstract in the saved core record `54e000722651e6c6.txt` | Section 7.2: the flag "sourced-and-found-closed at resting sodium" became "sourced, with no current at resting sodium shown in any source read". Section 7.1 item 3 now says it is an absence of a measured current and gives the three reasons. Section 7.3 now carries the rat paper's driving-force reading as the strongest thing the sources say for option (b). Short answers 2 and 5 follow |
| 3.3 | The saved XML of Matsumoto et al. 2015 (`51afbe5f26349de8.txt`): the 140 to 130 mM sentence and its neighbours; "outward" and "holding current" occur nowhere | "No current at 130 to 140 mM" replaced by what was measured (no response to a step from 140 down to 130 mM, return to baseline at 140 mM, a threshold the authors put at about 150 mM, a standing current at 140 mM not isolated) in: the heading of 2.1 and a new bullet under it, the table of section 6, section 7.1 item 3, the amendment wording of section 10, short answer 2 |
| 3.4 | The three saved XMLs: "functions as an Na channel" is in Hiyama 2024 (`26829bb4aaaca831.txt`) only; "This finding challenges prior suggestions that NaX is Na+-selective" is in Noland et al.'s Discussion (`b0789f1605c116e4.txt`), with reference 18, which the XML's reference list gives as Matsumoto et al. 2015 | Section 7.1 item 2 names the review as the source of the words and says it is not independent; Noland et al.'s sentence is quoted in a new bullet of section 1.2 and cited in disagreement 2 and in 7.1 item 2 |
| 3.5 | The Correction (PMID 26042603, PMC4456422) through the PubMed connector's full-text tool, 8 December 2026: the legend reads as the check quotes it | Section 2, the Correction's bullet: the replaced figure is named as the one section 4's dispute cites, the legend's sentence is quoted, and the pass's reading of it as a slip is stated as a reading; a pointer in section 4; the bib note of `matsumoto2015channel`; the corrected image is listed as not examined in section 12 |
| 3.6 | The Crossref record the check saved (`c5a8fe3673543275.txt`, hash recomputed and matching), now copied into this record's pages folder with its sidecar (the sidecar's `saved_as` names the scratch path it was first saved to) | Section 3, the licence bullet, and the bib note of `salgadomozo2023nax`: the Crossref route and what it showed; "not verified on a licence sentence" stays |
| 3.7 | This record's own uses of the PDF; the abstract in the saved core record `69aa8fa3f595fe29.txt` | Section 3, "For the session to judge": the list of everything that rests on the PDF alone, what the abstract still carries, and that the choice of 7.2 does not change either way |
| 3.8 | The file's place and hash: it is in the main checkout and not in the worktree; SHA-256 recomputed and matching | Section 5: the path |
| 3.9, routes | Grob et al. 2004: the connector's full-text tool (no text) and Europe PMC's full-text XML (HTTP 500 twice, transient). Hiyama et al. 2002: PubMed's record and Europe PMC's core record, newly saved as `39b67b94f3a47097.txt` | Section 12: routes tried for each work not read in full; section 2.4 (Hiyama et al. 2002, with its DOI); the bib note of `grob2004specific`, whose "the full text is in PMC and was not read" is replaced |
| 3.9, Hiyama 2024 | The saved XML: "Noland" occurs nowhere | Section 2.4: "In the passages read it does not discuss" became exact |
| 3.9, section 8 | Line 273 of `docs/records/2026-11/item37a_pass_check_2026-11-28.md` | Section 8: the row quoted whole |
| 3.9, calcium | No source was read for the physiological calcium level | Section 1.2: the statement marked as the pass's own, unsourced, with nothing resting on it |
| 3.9, superscripts | The two XMLs: "above 150 mM5,17,18, where"; "in vivo13, future" | The note after section 4: dropped reference numbers inside quotations are now declared |

Two saved pages were added to the pages folder by this fix: `c5a8fe3673543275.txt` (Crossref, read by the check at
2026-12-08T03:27:53Z) and `39b67b94f3a47097.txt` (Europe PMC core record for PMID 11992118, read at
2026-12-08T06:45:25Z). No permission request went unanswered in the fix pass (the fetch tool was not used), and no
text addressed to an AI assistant was met beyond the PubMed connector's standing notice named in section 12.

## Added 8 December 2026: the recheck's points and the owner's answer to section 7.3

The recheck (`nax_scn7a_pore_class_2026-12-08.recheck.md`) raised points 3.1 to 3.8 after the corrections above. They
are not applied to the text above; where the recheck corrects it, the recheck's reading holds. The owner answered
section 7.3 on 8 December 2026 (sheet No. 69 of `owner_question_sheet_2026-12-08.md`: "69 accepted suggestion of
option c"), so section 10's offered wording is not used: item 37a of `docs/preregistration.md` records what the two
sources show and the owner's answer ("Amended 8 December 2026: Nax takes no conductance edge").

## Added 8 December 2026, later: the owner reverses the answer to section 7.3

The owner reversed the answer recorded in the addition above the same day ("that's insane. can't have a sodium channel
with no membrane potential conductance") and chose option (b) of section 7.3: the node of Nax is treated as the build
treats its other gated pores closed at rest, carrying the sodium-only unit. Item 37a of `docs/preregistration.md`
records it ("Amended 8 December 2026, later: Nax takes the sodium-only conductance unit, option (b), reversing the
amendment above"), with the flags that rest on this record. Section 7.2's option (c), which the record states under the
brief's test, is not what is built.
