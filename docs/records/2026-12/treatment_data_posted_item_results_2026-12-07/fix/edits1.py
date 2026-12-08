"""Corrections to the record after its recheck of 8 December 2026 (round 1), as (old text, new text) pairs.

Each old text must occur exactly once in the record; the script refuses otherwise and writes nothing. Run from the
worktree root: python3 -I docs/records/2026-12/treatment_data_posted_item_results_2026-12-07/fix/edits1.py
"""
import sys
from pathlib import Path

RECORD = Path("docs/records/2026-12/treatment_data_posted_item_results_2026-12-07.md")
R1 = "**[corrected after the recheck, R-1]**"

EDITS = [
    # ---- header -------------------------------------------------------------------------------------------------
    ("to quetiapine XR did separate from placebo (correction G1-13); it is flagged where it is used. This record, its\n"
     "section 9 and the licence reading: Fable 5.2, no fallback, 8 December 2026.",
     "to quetiapine XR did separate from placebo (correction G1-13); it is flagged where it is used. " + R1 + " What\n"
     "was confirmed is that the article says so: it is one article whose peer review is undetermined (section 9.4), and\n"
     "the only other source is the registry's own posted means. This record, its section 9 and the licence reading:\n"
     "Fable 5.2, no fallback, 8 December 2026. The recheck of the record (`...recheck.md`, round 1, verdict \"fix\") and\n"
     "the corrections that answer it (R-1 to R-8, listed in the closing section): Fable 5.2, no fallback, 8 December\n"
     "2026."),
    ("check]** marks text the pass did not have. Sections 9 to 11 are additions.",
     "check]** marks text the pass did not have. **[corrected after the recheck, R-n]** marks text changed by correction\n"
     "R-n of the closing section, \"Corrections after the check (8 December 2026)\". Sections 9 to 11 are additions."),
    # ---- 0.1 ----------------------------------------------------------------------------------------------------
    ("compound list by name, not yet admitted, and as an add-on contrast. The other three (bupropion, edivoxetine,\n"
     "eszopiclone) are usable only as nulls.",
     "compound list by name, not yet admitted, and as an add-on contrast. " + R1 + " For lithium, \"separated\" rests on\n"
     "one journal article whose peer review is undetermined (Bourin et al. 2014; section 9.4) beside the registry's\n"
     "posted means, which carry no analysis; under CLAUDE.md such a work is never cited alone, so until the owner answers\n"
     "question 5 of section 11 the count is three only if that article may carry it, and two otherwise, neither of the\n"
     "two in the compound list by name. The other three (bupropion, edivoxetine,\n"
     "eszopiclone) are usable only as nulls."),
    ("change that. Two rule questions stand with the owner: whether registry results tables fall under the rule on works\n"
     "with no peer review, and whether the run that fetched these values was within the robots exception (section 9).",
     "change that. Three rule questions stand with the owner: whether registry results tables fall under the rule on works\n"
     "with no peer review, whether the run that fetched these values was within the robots exception (section 9), and\n"
     "" + R1 + " whether an index's record settles the review status of the one article behind lithium's row (section\n"
     "9.4; question 13 of the G3 record)."),
    # ---- 0.2 row G1-13 ------------------------------------------------------------------------------------------
    ("| it separated: -2.69, p < 0.001 (Bourin et al. 2014) |",
     "| it separated: -2.69, p < 0.001 (Bourin et al. 2014). " + R1 + " One article, not a MEDLINE record, whose peer "
     "review was not read from the journal; kept and not cited alone, so the \"yes\" stands beside the registry's posted "
     "means only and waits on question 5 of section 11 |"),
    ("flagged); confirmed on Fable, 8 December 2026 | 10.1 |",
     "flagged); confirmed on Fable, 8 December 2026 | 10.1; 9.4 |"),
    ("### 0.3 What the check found missing and where it is added",
     "The recheck of 8 December 2026 (round 1) found one blocking and seven minor points in this record as first filed.\n"
     "Their corrections, R-1 to R-8, are marked in place and listed, with what was re-read for each, in the closing\n"
     "section.\n\n"
     "### 0.3 What the check found missing and where it is added"),
    # ---- the brief answer ---------------------------------------------------------------------------------------
    ("  from trials that did separate are brexanolone, zuranolone and lithium added to quetiapine XR (section 10.1). It does not touch",
     "  from trials that did separate are brexanolone, zuranolone and lithium added to quetiapine XR (section 10.1).\n"
     "  " + R1 + " Lithium's place in that list rests on one article of undetermined peer review beside the registry's\n"
     "  posted means (sections 9.4 and 10.1; question 5 of section 11), and one of zuranolone's three trials did not\n"
     "  separate (10.1). It does not touch"),
    # ---- section 4 (minor 1) ------------------------------------------------------------------------------------
    ("  0.2); Feelings of Guilt 0.0 (-0.2, 0.2).\n",
     "  0.2); Feelings of Guilt 0.0 (-0.2, 0.2). **[corrected after the recheck, R-2]** This trial did not separate from\n"
     "  placebo on the HAM-D total (posted p 0.6638 for 20 mg and 0.1158 for 30 mg; section 10.1), so the example shows\n"
     "  the form of the posted numbers and not a zuranolone profile.\n"),
    ("brexanolone and zuranolone sit on sleep, anxiety and genital items as much as on depressed mood. That is a reading of\n"
     "five examples, not an analysis.",
     "brexanolone and zuranolone sit on sleep, anxiety and genital items as much as on depressed mood. That is a reading of\n"
     "five examples, not an analysis. **[corrected after the recheck, R-2]** For zuranolone it is over-read in the same way\n"
     "as for edivoxetine below: its example is from NCT03672175, which did not meet its primary endpoint (section 10.1),\n"
     "so of the five examples only brexanolone's is from a trial with a posted analysis showing separation, and\n"
     "lithium's is from a trial reported to separate by one article (section 9.4)."),
    # ---- section 5 ----------------------------------------------------------------------------------------------
    ("| nothing; 816 item contrasts as posted |",
     "| nothing; 816 item contrasts as posted (442 + 221 + 68 + 85). **[corrected after the recheck, R-2]** 68 of them are "
     "from NCT03672175, which did not separate on the scale total; the three trials that did give 748 |"),
    ("4. **Dose arms.** Six trials post two active doses; a profile per compound needs a rule for which arm is taken.",
     "4. **Dose arms.** Five of the 20 whole-scale trials post two active arms (NCT02942004, NCT03672175, NCT01173601,\n"
     "   NCT01187407, NCT00616655), and the partial NCT01138007 is a sixth **[corrected after the recheck, R-5; the text\n"
     "   had \"Six trials post two active doses\"]**; a profile per compound needs a rule for which arm is taken."),
    # ---- section 6 (minor 5) ------------------------------------------------------------------------------------
    ("counts as such a work.** The project already uses the same module of the same records as grade-C evidence (decision\n"
     "  9.60), which suggests",
     "counts as such a work.** The project already uses the same module of the same records as grade-C evidence (the\n"
     "  source of decision 9.60; the grade is stated in the evidence module's docstring, section 9.2 **[corrected after\n"
     "  the recheck, R-6]**), which suggests"),
    # ---- section 7 (minor 4, minor 1, B1) -----------------------------------------------------------------------
    ("| Numbers in a table, public, read | 7 | **13** |",
     "| Numbers in a table, public, read | 7 | **13**; of the six added, three are nulls, and lithium's \"separated\" rests "
     "on one article of undetermined peer review (10.1) **[marked after the recheck, R-5 and R-1]** |"),
    ("| Plus figures to digitise | 13 | **19** |",
     "| Plus figures to digitise | 13 | **19**, with the same caveat on the same six **[R-5]** |"),
    ("| Plus abstract-only papers, if their full texts deliver | 20 to 25 | **about 19 to 29** |",
     "| Plus abstract-only papers, if their full texts deliver | 20 to 25 | **about 19 to 29**; the lower end is the 19 "
     "above and carries its caveat **[R-5]** |"),
    ("demonstrated effect is the two neuroactive steroids and lithium]**; and four trials come with per-item intervals already posted. They do not help with",
     "demonstrated effect is the two neuroactive steroids and lithium]** " + R1 + " (lithium on one article of\n"
     "undetermined peer review, section 9.4); and four trials come with per-item intervals already posted\n"
     "**[corrected after the recheck, R-2]** (one of the four is NCT03672175, which did not meet its primary endpoint;\n"
     "from trials that separated it is three trials and 748 of the 816 contrasts). They do not help with"),
    # ---- 9.1 (minor 2) ------------------------------------------------------------------------------------------
    ("for one trial (NCT00296517) the connector's trial-details tool, which returned protocol text and no values",
     "for one trial (NCT00296517) \"the connector's endpoint tool\", as the pass's log names it **[corrected after the "
     "recheck, R-3; the text had \"trial-details tool\"]**, which returned protocol text and no values"),
    # ---- 9.2 (minor 5) ------------------------------------------------------------------------------------------
    ("the same records as grade-C evidence, \"a soft prior, never a label\" (decision 9.60; confirmed by the check in\n"
     "`mechanistic_pathway_learning/evidence/clinical_trial_outcomes.py`); for test 3 the tables would carry a known answer.",
     "the same records as evidence under decision 9.60, graded in the module's own docstring\n"
     "(`mechanistic_pathway_learning/evidence/clinical_trial_outcomes.py` on `origin/main` `5a6cd996`): \"Class\n"
     "human_association, source ClinicalTrials-outcomes, grade C: a soft prior, never a label (9.49, 9.50).\"\n"
     "**[corrected after the recheck, R-6]** The quoted words are the docstring's, which cites decisions 9.49 and 9.50 for\n"
     "them; row 9.60 does not contain them, and the record had attributed them to it. For test 3 the tables would carry a\n"
     "known answer."),
    # ---- 9.3 (minor 6) ------------------------------------------------------------------------------------------
    ("  SHA-256 `b00565123b8c9ffe...`): the page is drawn by script and the saved file holds no terms text.\n",
     "  SHA-256 `b00565123b8c9ffe...`): the page is drawn by script and the saved file holds no terms text.\n"
     "- **[added after the recheck, R-7]** NLM's terms for downloaded data,\n"
     "  `https://www.nlm.nih.gov/databases/download/terms_and_conditions.html` (read by the recheck on 8 December 2026,\n"
     "  07:19 UTC, with `experiments/read_public_page.py`; robots allowed; copied into this record's `_pages`, SHA-256\n"
     "  `f1fb494447a54d21...`; read again from that copy for this correction): \"Downloading data from the National\n"
     "  Library of Medicine FTP servers indicates your acceptance of the following Terms and Conditions\", and \"NLM does\n"
     "  not provide legal advice regarding copyright, fair use, or other aspects of intellectual property rights.\" The\n"
     "  page is about data taken from NLM's FTP servers and does not name the registry's posted results.\n"
     "- **[added after the recheck, R-7]** The registry's classic terms page,\n"
     "  `https://classic.clinicaltrials.gov/ct2/about-site/terms-conditions` (a search result of the recheck): **refused\n"
     "  by the site's robots file**, to the recheck at 07:19:27 UTC and again to this correction at 07:49:31 UTC on 8\n"
     "  December 2026 (`experiments/read_public_page.py`: \"the site's robots file disallows this address for automated\n"
     "  readers\"). Respected: not read through the fetch tool, an archive or a mirror. The recheck notes that a search\n"
     "  engine's summary of the page speaks of third parties' copyright in some data; that is a summary and not a sentence\n"
     "  read on a page, and nothing is quoted from it.\n"),
    ("NLM policy page (read); the registry's terms page (a script shell, no text); `docs/data_sources.md` and the evidence\n"
     "module (which rest on the first). The address",
     "NLM policy page (read); the registry's terms page (a script shell, no text); `docs/data_sources.md` and the evidence\n"
     "module (which rest on the first); **[added after the recheck, R-7]** NLM's terms for downloaded data (read; silent\n"
     "on posted results) and the registry's classic terms page (robots refusal, respected). \"Not verified\" stands. The address"),
    # ---- 9.4 (B1, minor 7) --------------------------------------------------------------------------------------
    ("- **Second sources** (the owner, 8 November 2026): no per-item value has a second source. The totals and designs of\n"
     "  the edivoxetine and zuranolone trials have journal abstracts (section 10.2).\n"
     "- **Peer review:** the nine journal reports are articles in MEDLINE-indexed journals, taken as peer reviewed on that\n"
     "  basis; abstracts only.\n",
     "- **Second sources** (the owner, 8 November 2026): no per-item value has a second source. The totals and designs of\n"
     "  the edivoxetine and zuranolone trials have journal abstracts (section 10.2). " + R1 + " The lithium trial's total\n"
     "  has one journal report (Bourin et al. 2014) and no other: according to PubMed (the connector, 8 December 2026), a\n"
     "  search for lithium, quetiapine XR, add-on, acute mania, randomized returns that article alone, and Europe PMC's\n"
     "  search for the trial's two identifiers (\"NCT00931723\" OR \"D144AC00003\"; read 8 December 2026, 07:53 UTC, saved\n"
     "  in `_pages` as `c8df80f2355a3900.txt`) returns one record, the same article.\n"
     "- **Peer review** " + R1 + " **(this bullet spoke only of \"the nine journal reports\" and was silent on the\n"
     "  tenth):** ten journal reports are cited. Nine (PMIDs 27035159, 24995890, 25894953, 25815754, 27685842, 36811520,\n"
     "  34190962, 37491938, 37132201) are MEDLINE records, confirmed by a PubMed search of the ten with `medline[sb]`,\n"
     "  which returns those nine; they are taken as peer reviewed on that basis, with abstracts only read. That basis is\n"
     "  an assumption about the journals MEDLINE indexes, not a review statement read for each journal; whether it is\n"
     "  enough is part (c) of question 13 of the G3 record\n"
     "  (`treatment_data_precedent_and_sufficiency_2026-12-07.md`, section 11) **[added after the recheck, R-8]**.\n"
     "  The tenth, **Bourin et al. 2014** (International Journal of Bipolar Disorders, PMID 25505693,\n"
     "  [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9)), is in PubMed through PMC and is **not a\n"
     "  MEDLINE record**. Its peer review was **not read from the journal**: the G3 record (its section 10) reports that\n"
     "  the journal's and the publisher's pages are disallowed by the sites' robots files (respected), that DOAJ's record\n"
     "  of the journal reads \"Single anonymous peer review\", and that the article's XML at Europe PMC carries dates of\n"
     "  receipt and acceptance (9 June and 20 October 2014) and no statement of review; the saved DOAJ record and XML were\n"
     "  re-read for this correction and say so. Whether an index's record settles a work's review status is not said in\n"
     "  CLAUDE.md and is with the owner (question 13 of the G3 record; question 5 of section 11 here). Until it is\n"
     "  answered this record treats the work as the G3 record does, under \"A source whose peer review cannot be determined\n"
     "  is kept and never cited alone\": kept, its status stated in its bibliography note, and not cited alone. What stands\n"
     "  beside it is the registry's posted means for the same trial (-22.8 against -20.1, no analysis posted), which is not\n"
     "  \"an independent source of known peer review\": it is the sponsor's own entry, and its standing is question 2 of\n"
     "  section 11. So \"lithium added to quetiapine XR separated from placebo\" is not established under the rule by what\n"
     "  is held; it is what one article reports, and every place that uses it says so.\n"),
    # ---- 10.1 ---------------------------------------------------------------------------------------------------
    ("Read by the check from the posted primary outcomes in the pass's cache, and for edivoxetine and one zuranolone trial\n"
     "from the PubMed abstracts of their journal reports. According to PubMed for the abstracts.",
     "Read by the check from the posted primary outcomes in the pass's cache, and for edivoxetine and one zuranolone trial\n"
     "from the PubMed abstracts of their journal reports; for lithium from the abstract of the one article, whose status is\n"
     "in section 9.4. According to PubMed for the abstracts."),
    ("The abstract gives 183 randomised to add-on placebo against the registry's 176 analysed |",
     "The abstract gives 183 randomised to add-on placebo against the registry's 176 analysed. " + R1 + " This \"yes\" "
     "rests on that one article, which is not a MEDLINE record and whose peer review was not read from the journal "
     "(section 9.4), beside the registry's posted means; no other report of the trial is in PubMed or Europe PMC. It is "
     "what the article reports, not a result established under the rule on works of undetermined review, until the owner "
     "answers question 5 of section 11 |"),
    ("- New rows with a demonstrated effect to profile: three (brexanolone, zuranolone, lithium add-on), two of them outside\n"
     "  the compound list by name. For compounds in the list, the registry adds one profile with an effect (lithium, an\n"
     "  add-on, not yet admitted) and one null (bupropion).",
     "- New rows with a demonstrated effect to profile: three (brexanolone, zuranolone, lithium add-on), two of them outside\n"
     "  the compound list by name. For compounds in the list, the registry adds one profile with an effect (lithium, an\n"
     "  add-on, not yet admitted) and one null (bupropion). " + R1 + " Lithium's effect is reported by one article of\n"
     "  undetermined peer review beside the registry's posted means (section 9.4). If the owner's answer to question 5 of\n"
     "  section 11 leaves that article unable to carry the claim, the rows with a demonstrated effect are two, both outside\n"
     "  the compound list, and for compounds in the list the registry adds no profile with an established effect, one row\n"
     "  whose effect is reported but not established (lithium) and one null (bupropion)."),
    ("- From the G3 record (its section 8.2; the Opus counts check, a caution confirmed as such on Fable): two trials of\n"
     "  the same compound in these tables give item profiles that agree poorly (0.24 on average over 7 pairs, 12 mapped\n"
     "  HAM-D items), so a single registry trial is a weak known answer for a profile even when it separated.",
     "- From the G3 record (its section 8.2; the Opus counts check, a caution confirmed as such on Fable): two profiles of\n"
     "  the same compound give item profiles that agree poorly: 0.24 on average over 7 pairs, 12 mapped HAM-D items\n"
     "  **[corrected after the recheck, R-4; the text had \"two trials of the same compound in these tables\" and gave no\n"
     "  limits]**. Six of the seven pairs are two registry trials of one compound (brexanolone -0.37, 0.62, -0.20;\n"
     "  zuranolone 0.66, 0.42, 0.08); the seventh is duloxetine's pooled row of the earlier record against its registry\n"
     "  trial (0.50). The G3 record's limits, as it states them: \"seven pairs, no test; values rounded to one decimal,\n"
     "  which makes ties; time points of 60 hours and day 15 beside 6 weeks; standard errors approximated\". It calls this\n"
     "  \"a caution, not a finding\". As a caution: a single registry trial is a weak known answer for a profile even when\n"
     "  it separated. The figure is the G3 record's and was not recomputed here."),
    # ---- section 11 ---------------------------------------------------------------------------------------------
    ("   pass); how an add-on row (lithium, edivoxetine) is to be read.\n",
     "   pass); how an add-on row (lithium, edivoxetine) is to be read.\n"
     "5. " + R1 + " **Peer review of the one article behind lithium's row** (sections 9.4 and 10.1). This is question 13\n"
     "   of the G3 record, which holds its full wording and options; it is not a separate question, and one answer serves\n"
     "   both records. Bourin et al. 2014 is not a MEDLINE record; the journal's own statement of peer review was not\n"
     "   read (robots refusals, respected); DOAJ's record of the journal reads \"Single anonymous peer review\". The G3\n"
     "   record's options: (a) DOAJ's record is enough, and the article is peer reviewed; (b) it stays of undetermined\n"
     "   review, kept and never cited alone, until the journal's own statement is read (the owner can open\n"
     "   `journalbipolardisorders.springeropen.com/about`); (c) a general line for journal articles, which would also say\n"
     "   whether a MEDLINE record alone is enough for the other nine reports cited here (section 9.4). What follows here:\n"
     "   under (a), lithium's \"yes\" in 10.1 stands on a peer-reviewed article and the counts of sections 0.1 and 10.1\n"
     "   read three and one; under (b), the only source beside the article is the registry's posted means, so the \"yes\"\n"
     "   also waits on question 2, and until then the counts read two and none established. This record treats it as in\n"
     "   (b) until the owner answers.\n"),
    # ---- Files --------------------------------------------------------------------------------------------------
    ("- `treatment_data_posted_item_results_2026-12-07_bib_drafts.bib`: the journal reports cited.\n"
     "- `treatment_data_posted_item_results_2026-12-07_pages/`: the two pages read for section 9.3, each with its record of\n"
     "  address, time and SHA-256.\n",
     "- `treatment_data_posted_item_results_2026-12-07.recheck.md` and `.recheck.progress.md`: the recheck of 8 December\n"
     "  2026 (round 1) and its log. `treatment_data_posted_item_results_2026-12-07.fix.progress.md`: the log of the\n"
     "  corrections that answer it.\n"
     "- `treatment_data_posted_item_results_2026-12-07_bib_drafts.bib`: the journal reports cited. The key\n"
     "  `bourin2014lithium` is also in the G3 record's draft, with the same note; the session appends it once.\n"
     "- `treatment_data_posted_item_results_2026-12-07_pages/`: the two pages read for section 9.3, each with its record of\n"
     "  address, time and SHA-256; and, added after the recheck, NLM's terms for downloaded data\n"
     "  (`f1fb494447a54d21.html`, copied from the recheck's working folder with the reader's record, whose `saved_as`\n"
     "  field still names that folder) and Europe PMC's search answer for the lithium trial's identifiers\n"
     "  (`c8df80f2355a3900.txt`).\n"),
    ("`fetch_run.log`) and `check/` (the check's report, its scripts and outputs, the PubMed records it saved).",
     "`fetch_run.log`), `check/` (the check's report, its scripts and outputs, the PubMed records it saved) and `fix/`\n"
     "  (`edits1.py`, every change of the corrections after the recheck as a pair of old and new text)."),
]


def main() -> int:
    text = RECORD.read_text(encoding="utf-8")
    for old, new in EDITS:
        count = text.count(old)
        if count != 1:
            print(f"REFUSED: old text occurs {count} times: {old[:90]!r}")
            return 1
    for old, new in EDITS:
        text = text.replace(old, new)
    RECORD.write_text(text, encoding="utf-8")
    print(f"applied {len(EDITS)} edits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
