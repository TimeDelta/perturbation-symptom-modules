# Sweep G progress log (clearing-enzyme coverage resume, 23 December 2026 line)

Pass G, started 24 December 2026 UTC. Scope: chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine.
Model named by the system prompt: Fable 5.2 (claude-fable-5-2). Research may proceed.
Files written: this log, `_sweep_g.md`, `_rows_g.csv`, `clearing_enzyme_coverage_resume_2026-12-23/pages_index_g.tsv`. Nothing shared or sibling is edited; no commit, no push.

## Step 0, context reading (24 December 2026)
- Digest SHA-256 checked: 8bede966...7207 matches. Sections: chlordiazepoxide lines 1517/1527, disulfiram 1553/1614, droperidol 1672/1676, dyclonine 1678/1684, fluphenazine 1686/1706.
- Read: resume record and log (status and stop blocks), sweep E record (form), rows_e.csv header, digest_view.py, followup.py, fetch.py, 8 December record lines 510-530 and 738-790 (all five: "A US label was read and is silent on the enzyme"; chlordiazepoxide and dyclonine had hit count 0 in the first sweep; disulfiram "its metabolite and its inhibition of CYP2E1"; fluphenazine "hydrolysis of its ester form"; droperidol "a case report").
- Tooling: fetch.py appends to the shared pages_index.tsv, so sweep G calls it through a scratch wrapper (/tmp/fu_g.py, followup.py's logic) with the index pointed at pages_index_g.tsv. No shared file is written.

## G-step 1. chlordiazepoxide (CID per shared files; not looked up here) - NOTHING, no row
- Digest A (`57332b299ca52129.txt`, 4 hits) and B (`03b8f43037e34a03.txt`, 16 hits): no sentence names an enzyme clearing chlordiazepoxide. A: a docking study (PMID 38630325), rat brain amines (PMID 12528), kinetics in alcoholic hepatitis with no enzyme (PMID 7286030). B: enzyme words belong to other things (pseudocholinesterase inhibition in vitro PMID 16040293; ALDH activity PMID 8519435; codeine and CYP2D6 PMID 9118585, 1425809).
- Follow-up, Europe PMC, three searches (all 200): (1) chlordiazepoxide AND (CYP3A4 OR CYP2C19 OR CYP3A OR "cytochrome P450") AND (metabolism OR demethylation OR microsomes), 252 hits, first 12 all reviews or unrelated, saved `c598d388c70260a5.txt`; (2) TITLE:chlordiazepoxide AND (microsomes OR "N-demethylation" OR "reaction phenotyping" OR recombinant), 10 hits, all rodent induction studies or pre-1990 work with no named member, saved `59b0f4f292a4bb95.txt`; (3) ABSTRACT:chlordiazepoxide AND ABSTRACT:(CYP3A4 OR CYP2C19 OR CYP3A OR "P450 3A"), 2 hits, saved `d2e377d6e14fe4bc.txt`: PMID 20080160 (it does not induce CYP1A2/CYP3A4 in human hepatocytes: induction, not clearance) and PMID 9118585 (no attribution).
- Finding: no primary paper indexed in Europe PMC names a member enzyme for chlordiazepoxide's N-demethylation or its other steps. Reviews in search (1) may assert CYP3A4 by class; not followed, since a review's class statement for benzodiazepines would be a gene by analogy unless it cites a phenotyping study. Owed: a second-agency document (not the UK eMC, out of scope) if the session wants the route closed.
- Next: disulfiram.

## G-step 2. disulfiram - findings (what clears it, kept apart from what it inhibits)
Searches (all Europe PMC, 200, one a second): saved `2831aaedc2a6e385.txt`/`fd6c2d60f22707a6.txt` (digest A/B, 284 and 289 hits, 25 kept each), plus follow-ups `61687da8771b3f34.txt` (PMID 37728645, PharmGKB summary: disulfiram pathway, abstract is one line only), `9f627f7a82d565ac.txt` (title search, 9 hits), `b9f49de765789f39.txt` (16 hits), `f480ca447fddae88.txt` (PMID 36703576).
- Inhibition, not clearance (kept apart): nearly every digest hit is disulfiram as an inhibitor of ALDH/ALDH2/ALDH1A1, CYP2E1, MGML/MGMT, FROUNT, DHODH. None of these is a row.
- Clearance of the parent: PMID 1646921 (Nagendra 1991, Life Sci) reports glutathione reductase itself does not reduce disulfiram; the reduction to diethyldithiocarbamate is by GSH produced by the GR system. So the first step has no enzyme acting on the medication - a non-enzymatic thiol reduction. No edge for GSR.
- Downstream steps, each with a member gene, in human preparations:
  - S-methylation of DDC: PMID 8392551 (Glauser 1993, JPET) - human liver microsomal thiol methyltransferase (TMT, gene not named in the abstract) and cytosolic thiopurine methyltransferase (TPMT), both correlated with DDC S-methylation across 19 and 20 livers (rs 0.956, 0.963).
  - Sulfoxidation/thiono-oxidation of the methyl ester (DDTC-Me/MeDDC): PMID 9756035 (Madan 1998, Alcohol Clin Exp Res) - cDNA-expressed human enzymes; "CYP3A4/5 enzymes are the major contributors to the sulfoxidation", with CYP1A2, CYP2B6, CYP2E1 and CYP3A4/5 contributing to thiono-oxidation. PMID 10443982 (Pike 1999) - human liver microsomes: metabolised primarily by CYP450, "with a 10% contribution from FMO" (recombinant FMO3 an efficient catalyst; stated fraction 10%). PMID 11159801 (Pike 2001, Drug Metab Dispos) - human renal microsomes and recombinant FMO1: FMO inhibition cut sulfine formation 75-89%, CYP oxidation negligible; a role for the kidney and FMO1.
- These enzymes act on metabolites (DDC, its methyl ester), not on disulfiram itself, and the parent's own conversion is non-enzymatic. Whether a metabolite-step enzyme gives a clearing edge for the medication is not settled in the 8 December record, so **disulfiram is recorded as a candidate with the owner question named, not as a row** (question: does an enzyme acting on a downstream metabolite, where the parent's first step is non-enzymatic, give a clearing edge for the parent perturbation?). Genes available if it does: CYP3A4, CYP3A5, CYP1A2, CYP2B6, CYP2E1, FMO3, FMO1, TPMT (TMT's gene is not named by the source, so no gene for it - no analogy).
- US label: silent on the enzyme (8 December record). Next: droperidol.

## STOP. The model fell back from Fable 5.2 to Opus 5 (24 December 2026, after G-step 2)
A system notice in this session changed the model to **Opus 5** (`claude-opus-5`) immediately after the disulfiram
findings were logged, while the metabolite convention of the 8 December record was being checked. CLAUDE.md, "Models":
research is done on Fable and "A research step whose model falls back from Fable is stopped and reported, not finished
on the fallback model." So droperidol, dyclonine and fluphenazine were **not read**, and nothing in the disulfiram or
chlordiazepoxide findings was judged further. Everything after this line is clerical: the stop note, the record and the
empty rows file. No row was written or changed on the fallback model, and the fluphenazine pointer the brief left
(Attia 2012/2014, saved copy `4d7d406e37da0f97.txt`) was not judged.
A safety classifier also stopped one reply mid-way (the one printing the disulfiram abstracts' enzyme sentences); its
content was not reproduced and the findings above were written from the saved copies.
