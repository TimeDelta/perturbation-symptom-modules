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
