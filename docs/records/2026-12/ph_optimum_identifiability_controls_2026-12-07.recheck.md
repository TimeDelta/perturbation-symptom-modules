# Recheck of `ph_optimum_identifiability_controls_2026-12-07.md` after the check's corrections were applied

## Round 1, 8 December 2026

Independent Fable verification (Fable 5.2, `claude-fable-5-2`; no fallback), with no part in the pass, its check, the
writing and assembling steps, the check of the record or the step that applied that check's corrections. It read the
check (`.check.md`), the fix log (`.fix.progress.md`), the diff of the record and of the `.bib` draft against the
pre-fix copies in the session's scratch directory (`fable_queue_1208/S5-E_round2_prefix/`), the saved pages in
`ph_optimum_identifiability_controls_2026-12-07_pages/`, and the repository at `f79c98c4`, on the local branch
`ph-controls-1207` and on `origin/main` at `5a6cd996` (fetched today). **Nothing but this file and its progress log
was written; the record was not edited.** No number here is measured on a graph build.

Sources: one article was read again through Consensus's full-text tool (Brocklehurst and Dixon 1976,
[doi](https://doi.org/10.1042/bj1550061)); everything else was read in the saved copies. No source refused, no
permission request was made (so none went unanswered), and no page text addressed to an AI assistant was met.

### Verdict

**Sound: nothing blocking remains.** Each of E1 to E8 is resolved, and resolved correctly; every quotation, licence
sentence, identifier and file statement in the text added after the check was found where the record says it is; the
record rules nothing, quotes the owner as row 9.135 holds the words on `origin/main`, states no result of the run of
7 December 2026, and still holds every part its brief asks for. Four minor points follow (R1 to R4); none changes a
finding.

### 1. The check's findings, one by one

| | Resolved | What this recheck opened |
|---|---|---|
| E1 | Yes | `_pages/fix_step/fbd8caac2ec20b29.txt` (PMC2000971), `ded337e107cd32c2.txt` (PMC2447884), `dad14d83e67c77ec.txt` (PMC6879303): each file's SHA-256 is the one in its sidecar and equals the check's copy in `record_check/`; each `<license-p>` holds the sentence section 9 quotes, word for word; the Wilson and Collins sentence links `http://creativecommons.org/licenses/by/4.0/`; the Gutenkunst and Moreno-Sánchez sentences name no version. `693e2877ced46a2c.html` (`arxiv.org/abs/2102.05100v2`): `href="http://creativecommons.org/licenses/by/4.0/" title="Rights to this article"`. Section 8's sentence follows. |
| E2 | Yes | Li and Janson: the scratch PDF (`S5E_check_work/pages/0ee61fb02369dc97.pdf`, SHA-256 as its sidecar says), my own text extraction: stamped "arXiv:2409.09951v1 [cs.LG] 16 Sep 2024"; both sentences of section 5 are in the introduction word for word, with a typographic apostrophe in "component’s". Brocklehurst and Dixon: Consensus's full text by DOI, read again today (characters 0 to 39,948 of 41,431): the introduction has "Such profiles need not be symmetrical bell-shaped curves, and will in general provide apparent pKa values composed of free-reactant dissociation constants, ..."; under the heading the scan prints as "(3) The pH-dependence ofkcatIKm", paragraph "(a) General", the last sentence is "... eqn. (16) suggests that the pHdependence of kC,1./K, need not conform to a symmetrical bell-shaped curve (see below)." The saved passages file (`fix_step/consensus_brocklehurst1976_passages.txt`) is what the tool returns. Section 3.1's parenthesis, the two section 9 entries and "Renderings" (iii) say this and no more. |
| E3 | Yes | `ph-controls-1207` is a local branch only; `experiments/ph_optimum_planted_controls.py` is on it and not on `origin/main` at `5a6cd996`; `eb838355` (2026-12-07 15:25:18 UTC) is on that branch only. The 8 December paragraph names sections 0.1 (point 4), 6 and 8, and the four statements each carry a dated pointer with their own words kept. |
| E4 | Yes | Table 0.2, row K5, reads "second, fourth and sixth rows". |
| E5 | Yes | Row 9.135 at `5a6cd996`: "open: the learned width's start and bounds (after the curation pass), whether the weight is rescaled to 1 at rest, whether the deviation term is made live". No row of `docs/open_decisions.md` there holds question 3 (the restriction to two or more separated resting values) or question 4 (the curation-only comparison C5). The added sentence states that and rules nothing. |
| E6 | Yes | The three notes of the `.bib` draft each say "the journal's review policy was not read". Saved MDPI page `writing_step/pages_fulltext/d25a17de0d7a7a15.html`, note 3: "As a referee has pointed out, necessary and sufficient conditions for (local) identification require different assumptions." The paragraph leaves the reading of the 2 December 2026 rule to the owner as a question. |
| E7 | Yes | Encoder at `f79c98c4`, line 1012: "edge_weight (decision 4.11, built 14 October 2026) is a per-edge magnitude, item 13's conductances among them." Its `nn.Parameter`s (lines 505 to 976) are per node type, compartment, channel or relation; none is per edge. |
| E8 | Yes, with R1 and R2 | The folder holds 101 files, 7.6 MB. Each folder is byte-identical to its scratch source (`diff -rq`), the one file left out being the Li and Janson PDF; all 46 sidecars that carry a SHA-256 match their files. The abstract page `record_check/a53513693b3b7296.html` (`arxiv.org/abs/2409.09951`) shows "Submitted on 16 Sep 2024", version 1 only, and links `http://arxiv.org/licenses/nonexclusive-distrib/1.0/` under the title "Rights to this article"; `fix_step/1991765e20793707.html` holds "I grant arXiv.org a perpetual, non-exclusive license to distribute this article." |

No finding was disputed by the fixer, and the check report and the record's working log are byte-identical to the
pre-fix copies.

### 2. The text added or changed after the check

Found by diff against the pre-fix copy: 21 hunks in the record (the eight corrections, the three consequent edits,
and the new last section) and two notes in the `.bib` draft. Checked in full:

- **Quotations.** Every quotation in the added text is in its source: the four licence sentences and the arXiv
  licence line (section 1 above); Pacini's note 3; the encoder docstring; the check's verdict "**Sound: nothing is
  blocking.**" (line 20 of the `.check.md`); the row's open points; the Brocklehurst string. The record holds 272
  double quotation marks, paired.
- **Licences in the `.bib` draft.** The sentence added to `pacini2022identification` ("Licensee MDPI, Basel,
  Switzerland. This article is an open access article distributed under the terms and conditions of the Creative
  Commons Attribution (CC BY) license ( https://creativecommons.org/licenses/by/4.0/ ).") is on the saved MDPI page
  word for word; the one added to `wieland2021structural` says what the saved arXiv page shows. 20 entries, braces
  balanced.
- **Identifiers.** PMC2000971, PMC2447884 and PMC6879303 are, by the `article-id` and copyright line of each XML,
  Gutenkunst et al. 2007, Moreno-Sánchez et al. 2008 and Wilson and Collins 2019. arXiv 2102.05100v2 is Wieland et
  al. ("On structural and practical identifiability"), 2409.09951 Li and Janson ("Optimal ablation for
  interpretability"). File sizes stated (4,177,310 bytes; 4.4 MB) are right.
- **Peer review.** No new source is relied on. The authors' arXiv version of Li and Janson is a second reading of a
  NeurIPS paper's two sentences and is cited as that, with "The proceedings text was not read" beside it.
- **Counts.** The added text holds no new count. The Human-GEM count was not rerun here: its text is unchanged by
  the fix and the check reran it on 8 December 2026.
- **The excluded word** for a therapeutic compound is absent from the record and the `.bib` draft.

### 3. Rulings, the owner's words, the brief

- The record rules nothing. Section 7 is questions; the criteria of `eb838355` are said to "have not been ruled by
  the owner"; the question from E6 is put as a question.
- On `origin/main` at `5a6cd996`, row 9.135 holds "even i'm skeptical of it", "sourced localization is fine" (with
  the sentence that the compartments are the protein's sourced localisation, and Human-GEM's placements only where no
  source localises it) and "on 7 December 2026 approved two label-blind controls on planted worlds: an output Jacobian
  and mirror check, and planted recovery with a null world", as the record quotes them.
- The brief's parts are all there: the assembly of the three parts, section 9, the dated paragraph on the controls
  (branch, results file, `eb838355`, criteria not ruled, the reading left to the other record), and no result of the
  run anywhere in the record.

### 4. Minor points (none blocking)

**R1. The `_pages` folder also holds abstracts of works that are not open access, and the record's question to the
session names only the Wieland PDF.** Nine Europe PMC records in `writing_step/pages_epmc/` and nine of the fifteen
entries of `assembling_step/fd928a685d7af552.txt` carry the abstract of a work Europe PMC marks `isOpenAccess` "N";
and `record_check/a53513693b3b7296.html` carries Li and Janson's abstract, under the same non-exclusive licence for
which the PDF was left out. Section 9 says "The works held as abstracts were not checked" for licence. Proposed
addition to "Saved pages", after "is for the session that files the record.": "The folder also holds index records
that carry abstracts of works Europe PMC marks as not open access (`writing_step/pages_epmc/`, `assembling_step/`)
and the arXiv abstract page of Li and Janson, whose licences were not read; whether those are committed is for the
session too." This is the session's choice, or the owner's; it is not ruled here.

**R2. "each sidecar's `saved_as` field keeps the scratch path" is not true of the four sidecars written by the fix
step** (`fix_step/*.json`), which name the repository path. Proposed: "each copied sidecar's `saved_as` field keeps
the scratch path the file was first written to; those of `fix_step/` name this folder".

**R3. The correction table's row E8 says "The seven scratch folders".** The folders copied are eight by my count
(`saved/`, `saved_verify/`, the four `work_E/pages_*`, `S5_work/pages_E/`, `S5E_check_work/pages/`), or five as the
"Saved pages" paragraph groups them. Proposed: "The scratch folders".

**R4. The heading of Brocklehurst and Dixon is given inside quotation marks in a tidied form.** Sections 3.1 and 9
write "(3) The pH-dependence of kcat./Km"; the scan prints "(3) The pH-dependence ofkcatIKm". The record says the
text is a scan with faults of character recognition and the saved passages file keeps the heading as returned, so
this is a rendering; a line in "Renderings" (iii) saying the heading is normalised would close it.

Layout only: in the 8 December paragraph and in "Saved pages" a few lines break early after the edits ("**No" alone
at a line's end); no word is affected.

### 5. What stays unconfirmed

As the check and the record list it, unchanged by this round: the version-of-record wording of Wieland et al.'s two
sentences and the proceedings text of Li and Janson's two; item M1's trade, not traced through the pooling path; the
Consensus-only excerpts of Kholodenko 1988 and Luzia et al. 2022 beyond their abstracts; and whether the criteria of
`eb838355` preceded the first run, which rests on the commit's time against the earliest run log in scratch. The
last 1,483 characters of Consensus's text of Brocklehurst and Dixon (references) were not read.

### 6. For the owner, carried and not answered here

1. From E6: whether an unread review policy of an established journal (*Econometrica*, *Econometrics*, *Current
   Opinion in Systems Biology*) makes a work one of undetermined review under the rule of 2 December 2026; if so,
   Rothenberg's criterion with Pacini's restatement needs a third source or a written derivation.
2. Section 7's questions 3 and 4, which are in no decision row.
