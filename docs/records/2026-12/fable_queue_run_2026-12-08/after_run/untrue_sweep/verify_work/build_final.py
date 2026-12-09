import json, sys
out = sys.argv[1]
R = [
 {"file":"docs/open_decisions.md","decision_id":"9.97","verdict":"corrected",
  "old":"Owed besides: the three edges on the branch, two Fable passes (GNB5 into ADCY5; the four cyclases), and bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998, which the 7 December rulings cite (Fable).",
  "new":"Owed besides: the three edges on the branch. Filed on 8 December 2026: the two Fable passes (GNB5 into ADCY5; the four cyclases), as the cyclase record `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md`, which rules nothing and puts its questions to the owner (its section 6), and the bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998 (`federman1992hormonal`, `bayewitch1998inhibition`)."},
 {"file":"docs/open_decisions.md","decision_id":"9.97 (working-tree sentence)","verdict":"missed_added",
  "old":"Open for the owner besides: B13 and the record's other questions, which a Fable pass answers first",
  "new":"Open for the owner besides: B13, the 7 December record's other questions, and the cyclase record's questions, which a Fable pass answers first"},
 {"file":"docs/open_decisions.md","decision_id":"9.135","verdict":"accepted",
  "old":"owed before the build: the curation pass on Fable (measured optima, localisations and pH-curve widths per protein);",
  "new":"owed before the build: the curation pass on Fable (measured optima, localisations and pH-curve widths per protein), whose first return (coverage, and a first tranche of 29 proteins from which the build cannot start yet) was filed on 8 December 2026 as `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md`, how far the curation goes being among its questions for the owner (its section 10);"},
 {"file":"docs/open_decisions.md","decision_id":"9.131","verdict":"accepted",
  "old":"Not established: the access terms of CAN-BIND, GENDEP, iSPOT-D, YODA and UK Biobank, several refused by robots files or a human check and respected.",
  "new":"Not established: the access terms of CAN-BIND, GENDEP, iSPOT-D, YODA and UK Biobank, several refused by robots files or a human check and respected (YODA's were read on 7 December 2026 by pass G2, `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`, section 5, filed 8 December 2026)."},
 {"file":"docs/open_decisions.md","decision_id":"9.162","verdict":"accepted",
  "old":"the build's reading on Fable owed;",
  "new":"the build read on Fable on 8 December 2026 (`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md`), which rules nothing and puts six questions to the owner (its section 8);"},
 {"file":"docs/open_decisions.md","decision_id":"9.162","verdict":"corrected",
  "old":"tests 2 and 3 being sourced |",
  "new":"tests 2 and 3 being sourced; the records of the treatment-data passes G1 to G3 filed on 8 December 2026 (`docs/records/2026-12/treatment_data_posted_item_results_2026-12-07.md`, `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`, `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md`, and the Fable recheck of the part of the G3 check that ran on Opus 5.5 under the owner's waiver, `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`), none of which rules anything, their questions to the owner gathered in section 11 of the G3 record |"},
 {"file":"docs/open_decisions.md","decision_id":"9.166","verdict":"accepted",
  "old":"the justification's counts reworded on 8 December 2026 (recounted on Opus) are owed a Fable check before they are relied on",
  "new":"the justification's counts reworded on 8 December 2026 (recounted on Opus) checked on Fable on 8 December 2026 (`docs/records/2026-12/decision_9166_recount_check_2026-12-08.md`), which reproduces every figure under the recount's matching rule, finds two points inexact (the parenthesis \"one gene matching differently\", and the 181 of the 232 the row leaves to be read as disagreements, of which 15 are and 166 are undetermined) and rules nothing; the owner's: which wording goes into the row, and what is done for gene nodes that GTEx holds under an older symbol (the record's questions 1 and 2)"},
]
json.dump(R, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
