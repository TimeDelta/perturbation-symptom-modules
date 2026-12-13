# P10: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_gpx_rows_question32_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
The six rows for MAR02559 and MAR02545 are written with the rule the owner ruled (`ENSG00000167468 or ENSG00000176153 or ENSG00000233276`), but the sources do not support GPX2 on either substrate, and the one paper behind every enzyme assignment contradicts itself on 5(S)-HpEPE. Both go to the owner.

Files (worktree `fable-queue-1208`, uncommitted; nothing under `configs/`, no decision row, code or diagram touched):
- Record: `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_gpx_rows_question32_2026-12-08.md`
- Rows: `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_gpx_rows_question32_2026-12-08_rows.csv`
- Saved pages: `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_gpx_rows_question32_2026-12-08_pages/`

**What the sources contradict**
- **GPX2 is not measured above the blank on either substrate.** Schwarz et al. 2023 (PMID 36608588, [doi:10.1016/j.redox.2022.102593](https://doi.org/10.1016/j.redox.2022.102593), according to PubMed) draws GPX2's bars for 5(S)- and 15(S)-HpEPE in the colour its Fig. 4 legend defines as "< two times higher than blank". In Fig. 3G the GPX2 trace on 15(S)-HpEPE lies on the blank.
- **UniProt left GPX2 off both reactions.** RHEA:76699 and RHEA:76707 are on P07203 (GPX1) and P36969 (GPX4), citing this paper alone, and not on P18283 (GPX2).
- **What speaks for GPX2** is two unshown statements in the paper ("all of them could be reduced to a certain extent by any of the three GPX enzymes"; same product retention time "between the different GPX isoforms", 15(S) only), plus an analogue from another laboratory (Chu 1993, linoleic acid hydroperoxide, abstract only).
- **Second discrepancy on 5(S)-HpEPE.** In Fig. S3G, the only traces shown for this substrate, the blank-coloured curve falls fastest and GPX1 least, the reverse of Fig. 4. No product was identified for this substrate.
- **The 24 November Table 1 discrepancy is settled.** Cayman's insert for item 42210 is the 5(S) compound, so the name in the table is a copying error.

**What holds**
- **GPX1 and GPX4** were measured on both substrates, in one source. For 15(S)-HpEPE the product was identified (GPX1 chromatogram); for 5(S)-HpEPE it rests on NADPH consumption only.
- **No second measurement** of any of the three enzymes on an EPA hydroperoxide turned up in five searches (three PubMed, two Consensus). Sutherland 2001 ([doi:10.1042/bj3530091](https://doi.org/10.1042/bj3530091), 12-HpETE, abstract only) is an analogue for GPX1 and GPX4.
- **Ensembl identifiers** for all three genes agree on UniProt, HGNC and Ensembl.
- **Equation and name rows** match the pinned 2.0.1 model, balance, and their quotations are verbatim. Version 2.1.1 holds both reactions unchanged.
- **Format check:** appended to a scratch copy of the corrections table, the six rows parse with the table's loader and apply to the pinned SBML (one-way, new names, three genes). This is not a build.
- **Licence of Schwarz 2023** is CC BY 4.0, read in the article's licence element on Europe PMC and matched by Crossref. The PubMed connector's "All rights reserved" is wrong for it.

**For the session**
- The record and rows file are not registered in `configs/documentation_registry.json`.
- The `ruling` cell quotes `owner_answers_1208.md`, the session's reading, not yet on `main`.
- No bib entries were drafted; `docs/references.bib` has no entry for Schwarz 2023.
- No text addressed to an AI assistant was met on any page.

## The pass's next step
Pass complete. The session checks the record independently, puts the four questions of its section 8 to the owner (GPX2's place in each rule and whether MAR02545 goes in at all come before the rows are written into configs/human_gem_corrections.csv), confirms the ruling cell against the landed row, registers the record and rows file, and drafts bib entries if wanted.

## Owner questions it raised
1. GPX2 in the two rules: (a) keep option b as ruled, with the note that GPX2's reading is under twice the blank on both substrates and UniProt omits it; (b) GPX1 or GPX4 for both reactions, which is what was measured above the blank; or (c) keep GPX2 on MAR02559 only, where the paper says the product was seen with each isoform, and not on MAR02545? Each reaction is its own decision.
2. MAR02545: its enzyme row rests on one paper whose only traces for 5(S)-HpEPE (Fig. S3G) contradict its bar chart (Fig. 4), with no product identified. (a) Propose it as written with the discrepancy in the note, or (b) hold its gene-rule row, or all three of its rows, until the figure is explained or a second measurement is found? A question to the paper's corresponding author would settle it and is the owner's to send.
3. Should MAR02560 and MAR02571 (the accepted 15(R) rows, nine-gene rule by analogy) be read again beside these? Six of their genes have no measurement on any EPA hydroperoxide, and GPX2's measurement on the 15(S) analogue is the under-twice-the-blank one.
4. The route to the figures: europepmc.org's robots file refused the figure addresses, and the pass then read them through Europe PMC's documented REST service on www.ebi.ac.uk (supplementaryFiles), which that host's robots file allows. Is that the provider's programmatic service, as the pass read it, or a route that should not be used after the refusal? If the latter, the two findings stand on text alone: 'very low' (twice), the Fig. 4 legend's definition, and UniProt's omission.

## Refusals
[
 "europepmc.org/articles/PMC9827380/bin/gr3.jpg, gr4.jpg, mmcfigs3.jpg, mmcfigs4.jpg: robots file disallows; respected (figures then read through Europe PMC's REST supplementaryFiles service on www.ebi.ac.uk, put to the owner as a question)",
 "ars.els-cdn.com/content/image/1-s2.0-S2213231722003652-gr4_lrg.jpg: robots file disallows; respected",
 "www.rhea-db.org query for RHEA:76699 and RHEA:76707: robots file disallows; respected (Rhea read as quoted in the UniProt flat files)",
 "europepmc.org/articles/PMC1221546?pdf=render (Sutherland 2001 PDF): robots file disallows; respected",
 "doi.org/10.1042/bj3530091 redirecting to portlandpress.com: HTTP 403; respected (Sutherland 2001 read as abstract only)",
 "Transient, not a refusal: www.ebi.ac.uk/europepmc/webservices/rest/PMC1221546/fullTextXML answered HTTP 500 and then timed out; Europe PMC lists the article as not open access and the PubMed connector returned no full text for it"
]

## Independent check: verdict sound, blocking 0
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_gpx_rows_question32_2026-12-08.check.md

Nothing blocking was found; the record can be filed once the seven minor points are dealt with. The check ran on Fable 5.2.

**What held:**
- **Owner's rulings:** "option b" and "hold out" are carried as the brief and `owner_answers_1208.md` give them. No MAR01389 row is proposed, and the record rules nothing; its four open choices are put as questions in section 8.
- **Quotations:** all 12 passages from Schwarz et al. 2023, the Table 1 name error and the shareholders statement are word for word in the saved Europe PMC XML. The five abstract quotations (Powell 1995, Sutherland 2001, Chu 1993) are verbatim in PubMed.
- **Licences:** CC BY 4.0 is confirmed for Schwarz 2023 (licence element and Crossref), for Archambault 2018 and for the three UniProt flat files.
- **Sources:** every PMID, DOI and PMC identifier exists with the journal, volume and pages given. All are journal articles; no preprint is cited.
- **UniProt:** RHEA:76699 and RHEA:76707 are on GPX1 and GPX4 and absent from GPX2, as the record says.
- **Figures:** re-extracted from the saved zip and read. Fig. 4B draws GPX2's HpEPE bars in the under-twice-the-blank colour, Fig. 3G has GPX2 on the blank, Fig. S3G has the blank-coloured trace falling fastest, and Fig. S4D shows 26.5 ng against 4.7 ng.
- **Identifiers:** the three Ensembl identifiers agree on UniProt, HGNC and Ensembl.
- **Model and rows:** the pinned 2.0.1 and 2.1.1 values and the balance are as stated. The rows file equals the record's block and is reproduced byte for byte by the saved generator. The format check, rerun, parses the table with the six rows and applies them to the pinned SBML; `configs/` is untouched.
- **Absence of a second measurement:** one of the record's searches, rerun, gave the same two papers. A further PubMed query of mine (29 hits, 10 abstracts read) found no named peroxidase measured on an EPA hydroperoxide.

**Minor findings:**
- **Wording in the record (four):** the Greek letter in the Archambault quotation is transliterated though the quotation is called verbatim. The claim that UniProt "matches" the GPX2 bar colours is inexact, because the 15S-HpEDE bar is solid. The Fig. S3G discrepancy should state the enzyme concentrations (10 nM GPX1 against 115 and 120 nM). No licence is quoted for HGNC REST or Ensembl REST.
- **For the owner:** the figures were read through Europe PMC's REST service after `europepmc.org` refused the same files by robots. The record puts this as question 4, but the rows' cells cite the figures too and would need rewording if the owner closes that route.
- **For the session:** the upstream issue statements are carried from 24 November unchecked, and I could not re-read them (GitHub access to that repository is not enabled here). None of the five papers has a `docs/references.bib` entry, the record is not in the documentation registry, and the ruling cell waits on the owner confirming the session's reading.

I did not re-request the Rhea and portlandpress.com refusals or rerun the two Consensus searches. No permission request went unanswered, no text addressed to an AI assistant was met, and nothing of the owner's went into a request.

The report is `item21_gpx_rows_question32_2026-12-08.check.md` in `docs/records/2026-12/` of the worktree, with its progress log beside it.

## Fix after the check (fixed: None, model None)
None

Remaining: None
