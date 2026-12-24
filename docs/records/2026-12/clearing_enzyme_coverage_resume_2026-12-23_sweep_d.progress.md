# Sweep D progress log (24 December 2026)

Scope: remifentanil, rivastigmine, scopolamine, benztropine, butorphanol, in that order, of `epmc_wide_digest.txt`.
Files of this pass only: this log, `_sweep_d.md`, `_rows_d.csv`, `pages_index_d.tsv`. No commit, no push.

## D-step 0. Model check and context (24 December 2026)

- Model named by the system prompt: **Fable 5.2** (`claude-fable-5-2`). Research may proceed.
- Read: CLAUDE.md; sweep C's record and log tail; the rows files' header and form; the tools (digest_view.py,
  followup.py, fetch.py, rows_build.py, check_quotes.py).
- Next: verify the digest's SHA-256, view the five medications' digest parts.

## D-step 1. remifentanil (24 December 2026) — NO GENE: activity named, no member gene

Digest parts A (`33b8762197a2cdd8.txt`, 60 hits) and B (`07508f35aa78ddf5.txt`, 47 hits) read. Committed row
(proposed_clears_rows.csv): "nonspecific esterases, gene not named", role main, ">95%; not plasma cholinesterase",
from the FDA label. The brief flagged remifentanil as the esterase case where a source may name an activity and no
gene. That is exactly what the literature gives.

Follow-up Europe PMC searches through fetch.py -> pages_index_d.tsv (1 req/s, transient retried), all 200:
- `bb68d82903d9fd53.txt` (TITLE remifentanil + carboxylesterase/CES1/CES2/hCE/arylesterase/paraoxonase/AChE): 1 hit,
  an oxidative-stress paper, no clearing enzyme.
- `12c2d2c2058a7749.txt` (ABSTRACT remifentanil + hydrolysis + microsomes/erythrocytes/recombinant/S9): 9 hits.
- `e122eacb6ccafe74.txt` (ABSTRACT remifentanil + carboxylesterase/CES1/CES2/arylesterase): 5 hits, all remimazolam
  (a different medication, CES1) or oxidative stress — none names a carboxylesterase gene for remifentanil.

What the abstracts say (every one names the activity, none a gene):
- PMID 7902033 (Westmoreland 1993, 24 patients): "rapid hydrolysis by esterases in blood and tissues"; clearance
  3-4x hepatic blood flow (so not confined to liver); metabolite GI90291 much less potent.
- PMID 8875131 (Patel 1996, review): "rapidly hydrolysed by nonspecific plasma and tissue esterases".
- PMID 26758072 (Kamata 2016, review): "hydrolysis by non-specific plasma and tissue esterases".
- PMID 27370912 (Piazza 2016): "metabolized by serum and tissue esterases"; in vitro work used Rhizopus oryzae,
  equine and porcine liver esterases — non-human, and no human gene named.
- PMID 21258236 (Welzing 2011): "rapidly metabolized by nonspecific blood esterases".
- **PMID 12401616 (Davis 2002, in vitro human blood):** explicit NEGATIVE — "no differences in whole blood, red
  cells, or plasma half-life between normal and butyrylcholinesterase-deficient" patients; "a butyrylcholinesterase-
  deficient patient should not have altered remifentanil kinetics." So BChE (gene BCHE) is named and ruled out.
- PMID 9229981 (Nigrovic 1997, review): remifentanil (a "reverse ester") is "hydrolysed by nonspecific esterases in
  plasma (carboxyesterases)" — names the class carboxyesterases, no member gene. Note two review hits
  (PMID 12370680 Chillemi, 16114980/16332149 Scott) loosely say "plasma cholinesterase", contradicting Davis's
  measured negative; recorded, not a gene source.

Decision: NO GENE edge. The clearing activity is nonspecific blood/tissue (carboxyl)esterases; no abstract names a
specific carboxylesterase gene (CES1/CES2) for remifentanil, and the one named candidate enzyme, butyrylcholinesterase
(BCHE), is measured NOT to clear it (Davis 2002). This confirms and strengthens the committed family row; no member
goes on an edge (CLAUDE.md: no gene by analogy). Not a candidate for an owner question — the evidence is a clean
no-member. No row written (the existing family row stands; nothing new to add as a gene edge).

## STOP. Model fell back from Fable 5.2 to Opus 4.8 (24 December 2026, after remifentanil)

A system notice changed this session's model to Opus 4.8 (`claude-opus-4-8`) immediately after the remifentanil log
entry above was written. CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model." Reading sources, appraising them and turning them into a finding is
research, so the pass stops here.

- **Done on Fable 5.2:** remifentanil, fully read and judged (D-step 1 above). All its follow-up searches are in
  pages_index_d.tsv and the saved responses are in data/raw/public_pages/fable_2026-12-23_p5resume/.
- **Not done (not begun on Fable):** rivastigmine, scopolamine, benztropine, butorphanol. Their digest parts are in
  the digest (lines 1137, 1309, 1463, 1490) but were not read on Fable, so no reading is recorded for them and none
  is attempted on the fallback model.
- **Done after the switch, clerical only:** this stop note; the record `_sweep_d.md` as a transcription of what Fable
  read for remifentanil; the rows file `_rows_d.csv` created with its header alone. No source judged, no row written.
