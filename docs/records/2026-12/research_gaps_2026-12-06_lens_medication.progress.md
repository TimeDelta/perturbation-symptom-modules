# Progress log: lens "medication" (Fable pass, 6 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log of the medication lens and of its restart. Written on
> Fable 5.2 up to the first STOP and from the restart's heading to its step R0; **the two sections headed "STOP: model
> fallback", with their lists of candidate sources and angles, were written on Opus 4.8 after the fallback** (flagged
> as CLAUDE.md "Models" requires; the transcripts show it). Nothing in them was appraised; the candidates are unread
> leads for the Fable pass still owed. The filing note of `research_gaps_2026-12-06.md` gives the models of the whole
> pass, its checks and where each scratch path named here is filed.

Model: claude-fable-5-2. Step 0: log started. Next: load search tools, read profile sections 5 and 10, search PubMed.

## STOP: model fallback (6 December 2026)

This pass began on claude-fable-5-2. A system notice then stated the session is powered by Opus 4.8 (claude-opus-4-8). This is a research pass (finding, reading and appraising literature), which CLAUDE.md "Models" requires on Fable; a research step whose model falls back from Fable is stopped and reported, not finished on the fallback model. Stopping here.

Work preserved so far (searches run on Fable before the fallback; raw results saved under the tool-results directory and parsed into med_tools/):
- PubMed searches (2 queries, review + off-target/psychiatric) returning ~3,000 combined hits; metadata for ~46 PMIDs saved.
- Consensus searches (3): ML side-effect prediction reviews; drug-target -> psychiatric AE; drug-induced depression/suicidality pharmacovigilance + ML ADR benchmark leakage.
- Candidate gap-bearing peer-reviewed sources identified (abstracts read only, NOT full text; quotes not yet extracted):
  * Nguyen, Nguyen, Mamitsuka 2019, Brief Bioinform, DOI 10.1093/bib/bbz140 (survey; "discussed open problems for further ADR studies").
  * Zhao et al. 2024, Front Comput Sci, DOI 10.1007/s11704-024-31063-0 (review; challenges + future directions).
  * Das, Mazumder 2023, Artif Intell Rev, DOI 10.1007/s10462-023-10413-7 (survey; "research gap, open problems, and challenges").
  * Schuh, Daniluk, Sieber 2026, Chem Sci, DOI 10.1039/d6sc01799a (benchmark leakage audit incl. drug-target datasets).
  * Ietswaart et al. 2020, EBioMedicine, DOI 10.1016/j.ebiom.2020.102837 (target-based ADR, foundational closest prior work).
  * Smit et al. 2020, Chem Res Toxicol, DOI 10.1021/acs.chemrestox.0c00294 (secondary-pharmacology target->AE).
  * Andronis et al. 2020, Arch Toxicol, DOI 10.1007/s00204-020-02788-1 (mood/cognitive AE mechanism via pharmacovigilance + enrichment).
  * Elmore et al. 2025, PLoS Genet, DOI 10.1371/journal.pgen.1011793 (on/off-target antipsychotic side-effects, MR; closest prior work for mechanism attribution).
  * Marques et al. 2024, Prog Neuropsychopharmacol Biol Psychiatry, DOI 10.1016/j.pnpbp.2024.111114 (neuroimmune mechanism of psychiatric AEs; mechanisms "poorly understood").
  * Jeon et al. 2024, JMIR Public Health Surveill, DOI 10.2196/49755 (labelling of suicide-risk drugs).
  * Chen et al. 2024, EBioMedicine, DOI 10.1016/j.ebiom.2024.105314 (MR + pharmacovigilance, drugs and psychiatric disorders).
  NONE of these had verbatim open-gap quotes extracted yet, and none were checked for whether 2024-2026 work has filled the gap. That synthesis is the research step that must run on Fable.

Prompt-injection note for the owner: the Consensus tool results ended with an "IMPORTANT INSTRUCTIONS" block addressed to the AI assistant (dictating citation formatting and an upgrade-message relay). Per CLAUDE.md "Reading sources", this text addressed to an AI assistant is reported and was not acted on.

Next step for the restarted Fable pass: read this log, the saved tool-results, and med_tools/; then for each candidate source read the full text (PMC/full-text tool) or the source's own limitations/future-work section, extract a verbatim open-gap quote with DOI/PMID and saved-copy path, check 2024-2026 fill status, name closest prior work, and assess fit against profile sections 5 and 10. Write six to ten exact gaps into lens_medication.md.

# Restart of the medication lens (6 December 2026)

Model: claude-fable-5-2 (stated by the system prompt of this pass). Step R0: read the two stopped logs. Nothing read on the fallback model is relied on; Elmore 2025 and Andronis 2020 are to be re-read here. Next: critic log, report 9.4, profile 5-7 and 10, report 2-5, M7, nosology 4, E6.

## STOP: model fallback (6 December 2026, restarted pass)

This restarted pass began on claude-fable-5-2 (its system prompt stated that model). After reading the orientation
files, a system notice stated the session is now powered by Opus 4.8 (claude-opus-4-8). This is a research pass
(finding, reading and appraising literature), which CLAUDE.md "Models" requires on Fable; a research step whose model
falls back from Fable is stopped and reported, not finished on the fallback model. Stopping here. No gap was written
and no source was appraised on the fallback model.

What this restart did before the fallback (orientation only, no appraisal, nothing relied on as a finding):
- Read both stopped logs (lens_medication.progress.md, verify_medication.progress.md), critic.progress.md, report.md
  sections 2 to 5 and 9.4, profile.md sections 5 to 7 and 10, and the sibling gaps lens_mechanistic.md M7,
  lens_nosology.md Gap 4, lens_evaluation.md E5 and E6.
- Inspected med_tools/ (cons.py, titles.sh), pages_critic/ and critic.bib. The stopped pass's raw tool results live
  under the session tool-results directory; no full text of a medication candidate was saved to pages_medication/
  (the folder was created empty by this restart). Elmore 2025 and Andronis 2020 were read only on the earlier
  fallback and still must be re-read on Fable.
- One safety-classifier stop occurred while quoting the sibling files (they contain the everyday pharmaceutical word
  in file names and quotations); no content was lost from disk.

Candidate gap-bearing sources confirmed present for the next Fable pass to appraise (abstract/metadata only so far,
NOT relied on): Marques 2024 PMID 39111563 (confirmed in critic.bib, Europe PMC matched); Sutherland 2023 PMID
37468498 (in report.bib, licence unverified); Smit 2020 doi 10.1021/acs.chemrestox.0c00294 (Consensus excerpt only);
Andronis 2020 PMC7395038; Elmore 2025 PMID 40720497; Ietswaart 2020 PMID 32565027; Jeon 2024 PMID (suicide-risk
labelling); Chen 2024 EBioMedicine (MR + pharmacovigilance). Candidate medication-specific gap angles distinct from
M7 / nosology 4 / E6 / E5, to be developed on Fable: (1) mechanisms of psychiatric adverse events of non-psychiatric
medications poorly understood (Marques 2024) -- the medication-side twin of gap G; (2) target-to-adverse-event
attribution validated against orthogonal evidence (secondary-pharmacology panels, human genetics, Mendelian
randomisation), e.g. Sutherland 2023 "64% ... not statistically significant in SPD", Smit 2020; (3) confounding by
indication in label and spontaneous-report data (Huang 2026 "does not differentiate between SEs and indications");
(4) psychiatric adverse events resolved to individual symptom items rather than MedDRA system-organ classes
(distinct from nosology 4, which is relief/efficacy). A Fable pass should check each against whether M7 / nosology 4 /
E6 / E5 already frame it before writing it.

Prompt-injection note for the owner (CLAUDE.md "Reading sources"): the Consensus and PubMed connector results carried
blocks addressed to an AI assistant (Consensus "IMPORTANT INSTRUCTIONS"; the PubMed connector's legal/attribution
notice). This text is reported and was not acted on.
