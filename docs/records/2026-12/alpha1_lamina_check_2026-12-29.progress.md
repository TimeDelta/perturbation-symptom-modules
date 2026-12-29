# Progress log: does the lamina have to match for the alpha-1 subtype at spinal inhibitory terminals?

Session's own reading on Fable 5.2 (`get_session`, 29 December 2026 20:22Z: model and last served model
`claude-fable-5-2`). A Fable subagent started for this fell back to Opus at its first step and read nothing; this log
replaces its stub. Saved pages are under `data/raw/public_pages/` of the repository (untracked), hash-named with a
sidecar, each fetched with `experiments/read_public_page.py`.

- Step 0. The recheck's saved-pages folder (`fable_2026-12-29_presynaptic_judgement_recheck/`) is not in this
  container, so every source is fetched afresh.
- Step 1. Europe PMC core records (abstracts) of PMID 30981866 (saved `778978152cee422f.txt`), 10691235, 10691236.
  Ohashi, Ohashi & Baba 2019, Neuroscience, doi 10.1016/j.neuroscience.2019.04.004, rat, lamina X, mIPSCs: "NE-induced
  enhancement of mIPSCs was blocked by α1A-receptor antagonists"; "These findings are similar to those obtained from SG
  neurons: NE may act at presynaptic terminals of GABAergic and glycinergic interneurons on lamina X to facilitate
  inhibitory-transmitter release through α1A-receptor activation". Not open access, no PMCID. Same senior author (Baba H)
  as the cited lamina II study. Baba 2000 part 1 (lamina II, mIPSCs): class-level compounds only, as the recheck said.
  Baba 2000 part 2: spontaneous GABAergic IPSCs, blocked by tetrodotoxin, "GABAergic interneurons possess somatodendritic
  alpha1 receptors". Next: searches for subtype-selective work in lamina II, lamina-resolved expression, and the
  interlaminar paper.
- Step 2. Europe PMC searches. Seibt & Schlichter 2015 exists: PMID 26370319, Eur J Neurosci, doi 10.1111/ejn.13077,
  rat, laminae III-IV, not open access; abstract: the facilitation "requires functional interlaminar connections between
  deep and more superficial laminae", a transection "strongly reduced the effects of α1-AR agonists". Abstracts also
  read: Uta 2021 (PMID 34502543; naftopidil in rat SG, spontaneous currents only), **Ishibashi 2022 (PMID 36552814,
  Cells, doi 10.3390/cells11244051, rat, PMC9777279): an SDH inhibitory subset "mostly depolarized by NA", the effect
  "suppressed by pharmacological blockade or genetic knockdown of α1B-adrenoceptors"**, Koga 2020 (PMID 33109226, mouse,
  PMC7590446: NA "facilitated inhibitory synaptic inputs onto" GRPR+ SDH neurons), Uchiyama 2022 (PMID 34980215, mouse:
  sIPSC increase in SG "suppressed by silodosin, an α1A-AR antagonist, and by conditional knockout"). Next: full texts
  of the four open-access papers for laminae, compounds, mIPSC against sIPSC and any second subtype.
- Step 3. Full texts (Europe PMC fullTextXML, open access): Ishibashi 2022, saved `ee4541adfdb79e77.txt`: "AAV-NpyP+
  neurons (tdT+ cells) were located in lamina IIo and immunolabeled with paired box 2 (PAX2) as a marker of inhibitory
  neurons"; "NA-induced depolarization in AAV-NpyP+ neurons was prevented by the α1B-AR antagonist L-765,314 (Figure 1C)
  but not by silodosin (α1A-AR) or A-315456 (α1D-AR)"; shRNA against Adra1b; and its own reconciliation: "the responsible
  α1-AR subtype for the effect of NA on inhibitory neurons in rats may be different from that in mice ... The reason for
  the difference in the α1-AR subtypes involved remains unclear, but some possibilities may be considered: the differences
  in the species (rat vs. mouse), population of inhibitory interneurons (AAV-NpyP+ neurons vs. Vgat-Cre+ neurons), and the
  measured responses (depolarization of cell body vs. inhibitory postsynaptic currents in SDH neurons received inputs from
  NA-responding neurons)". Uchiyama 2022, saved `1210810a1b66039d.txt`: no occurrence of miniature, mIPSC, tetrodotoxin,
  TTX, α1B, α1D, Adra1b or Adra1d; RNAscope "confirmed that Adra1a mRNA expression was almost absent in Vgat+ (Slc32a1) SDH
  neurons of Vgat-Cre;Adra1aflox/flox mice". Koga 2020, saved `1509904a1d08ba8e.txt`: spontaneous IPSCs in GRPR+ SDH
  neurons, "the α1A-AR agonist A61603", "presumably via α1A-ARs"; no miniature currents, no α1B or α1D test. Next: second
  search for subtype work on miniature currents in lamina II; lamina-resolved expression; Ohashi's full text.
- Step 4. Second searches and expression. Day, Campeau, Watson & Akil 1997 (PMID 9285356, rat, in situ hybridization,
  abstract): alpha-1a mRNA high in "regions of the brainstem and spinal cord, particularly in areas related to motor
  function"; no lamina-resolved dorsal horn statement. Smith et al. 1999 (PMID 9878769, human, abstract): "alpha1AR mRNA
  is present in ventral gray matter only (ventral>dorsal...)" and "alpha1d mRNA predominates overall". Neither resolves
  inhibitory neurons by lamina. Ohashi 2019 full text: the DOI resolved to linkinghub.elsevier.com, 2,636 bytes, a
  redirect shell with no Methods (no silodosin, WB-4101, prazosin or "substantia gelatinosa" in it), so Ohashi stays
  abstract-only and the identity of its "α1A-receptor antagonists" is not established. Searches for a rat lamina II
  miniature-current test with subtype-selective compounds returned none.
- Step 5. Verdict written in report.md and the record drafted. Nothing applied.
