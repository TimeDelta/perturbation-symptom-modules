import json,re
B='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/'
d=json.load(open(B+'g9_tools/parsed.json'))
labels={
'R1-Q1':'question 1 (section 11, "The route")',
'R1-Q2':'question 2 (section 11, "Peer review"); first put as section 8, point 4',
'R1-Q3':'question 3 (section 11, "Licence")',
'R1-Q4':'question 4 (section 11)',
'R1-Q5':'question 5 (section 11); the record says it is question 13 of the G3 record',
'R2-Q1':'question 1 (section 14)','R2-Q2':'question 2 (section 14)','R2-Q3':'question 3 (section 14)',
'R2-Q4':'question 4 (section 14)','R2-Q5':'question 5 (section 14)',
'R4-X1':'question 13 of the G3 record (cited as "its question 13")',
'R4-X2':'question 5 of the G3 record (cited as "its question 5")',
}
for i in range(1,14): labels['R3-Q%d'%i]='question %d (section 11)'%i
opts={
'R1-Q1':['(a) any run of an unmodified named script is within the exception','(b) only the rebuild\'s runs are, in which case these 237 requests were outside the rule and the owner says whether the cache and the values taken from it are kept','(c) the exception is extended, by a new ruling, to census runs of this kind'],
'R1-Q4':['rows from trials with no effect enter as a separate null reading (the check\'s reading)','rows from trials with no effect do not enter at all'],
'R1-Q5':['(a) DOAJ\'s record is enough, and the article is peer reviewed','(b) it stays of undetermined review, kept and never cited alone, until the journal\'s own statement is read (the owner can open `journalbipolardisorders.springeropen.com/about`)','(c) a general line for journal articles, which would also say whether a MEDLINE record alone is enough for the other nine reports cited here (section 9.4)'],
'R3-Q1':['(a) always rechecked before it is relied on','(b) flagged where recorded and rechecked only if something is built or claimed from it','(c) no recheck.'],
'R3-Q2':['one turn','a session'],
'R3-Q3':['reworded to consistency','held for the patient route'],
'R3-Q4':['silence: `missing` (1 informative contrast)','silence: `below_every_listed` (90 on 7 pairs)','silence: a middle reading, at most one silence-filled cell (27, 26 of them the bipolar pair; not a harness option today)','the nine contrasts: leave them out','the nine contrasts: score each against its own guideline'],
'R3-Q7':['(a) not entered','(b) a separate check that ranks compounds within a domain (0.37 needed at 21 compounds), which largely re-ranks overall efficacy by the authors\' own account','(c) three-domain rows inside test 3, which the harness\'s `min_items` of 3 admits but which are not what row 9.162 describes for test 3 ("published trial analyses that report effects per symptom item") nor what the harness\'s input calls an analysis'],
'R3-Q12':['assume relief adds','leave them out'],
'R3-Q13':['(a) DOAJ\'s record is enough, and the three are peer reviewed','(b) they stay of undetermined review, kept and never cited alone, until the journal\'s own statement is read (the owner can open `journalbipolardisorders.springeropen.com/about`, `www.sciencedirect.com/journal/eclinicalmedicine/publish/guide-for-authors` and `www.sciencedirect.com/journal/biomarkers-in-neuropsychiatry/publish/guide-for-authors`)','(c) a general line for journal articles: which of a MEDLINE record, a DOAJ record and the journal\'s own statement is needed'],
'R3-U1':['Confirmatory','Supporting','Descriptive'],
'R3-U2':['A. Report tests 2 and 3 as descriptive known-answer checks, with no further data.','B. Make test 2 a supporting test by widening its known answers.','C. Make test 3 a supporting test by adding single-compound rows on shared scales.','D. Add a domain-level, many-compound check from a public network meta-analysis.','E. Pursue participant-level data for the claim in patients (not exclusive of the others)'],
'R3-U4':['a class row is scored against the class\'s mean relief','only the 5 single-compound rows are scored'],
'R3-U5':['commit the appendix copy','keep it untracked (a script can fetch the archive again)'],
}
out=[]
for e in d:
    key=e['head'].split(' ')[0]
    loc=e['location']
    if not loc.startswith('treatment_data'):
        loc=e['record']+'.md, '+loc
    sup=e['superseded_or_answered']
    if sup.strip()=='(empty)': sup=''
    rec=e['record_recommendation']
    if rec.strip()=='none': rec=''
    out.append({'record':e['record'],'label':labels.get(key,'unlabelled'),'location':loc,
      'question_verbatim':e['question_verbatim'],'context':e['context'],'record_recommendation':rec,
      'options':opts.get(key,[]),'blocks':e['blocks'],'blocks_v5_rebuild':'not stated',
      'superseded_or_answered':sup})
counts=[
{'record':'treatment_data_posted_item_results_2026-12-07','count':5,'sections_read':'the whole record (693 lines: sections 0 to 11, Files, Corrections after the check); its recheck (rounds 1 and 2, 227 lines); its fix log (.fix.progress.md, 92 lines); the check embedded as treatment_data_posted_item_results_2026-12-07/check/G1_posted_item_results.verify.md (no .check.md beside the record); progress logs searched for owner questions. All five questions are in section 11 (lines 605 to 630); none added by the check or recheck'},
{'record':'treatment_data_participant_level_access_2026-12-07','count':5,'sections_read':'the whole record (739 lines: sections 0 to 14, Files, Corrections after the check); its recheck (rounds 1 and 2, 260 lines); its fix log (.fix.progress.md, 50 lines); the check embedded as treatment_data_participant_level_access_2026-12-07/check/G2_participant_level_access.verify.md (no .check.md beside the record). All five questions are in section 14 (lines 682 to 702); question 3 widened and question 5 narrowed by the fix of 8 December; none added'},
{'record':'treatment_data_precedent_and_sufficiency_2026-12-07','count':18,'sections_read':'the whole record (1,179 lines: header, sections 0 to 11, Files); its check (.check.md, 206 lines, with the fix pass section 8); its recheck (round 1, 155 lines; its eight minor points not applied to the record); the recheck log; the fix pass log copied into .progress.md (lines 377 to 515). 13 numbered questions in section 11 (question 13 added after the check, C-3) and 5 unlabelled choices given to the owner elsewhere (header lines 5 to 6; section 4 line 586 twice; section 3.3 line 525; section 10 lines 1018 to 1019)'},
{'record':'treatment_data_g3_check_recheck_2026-12-08','count':10,'sections_read':'the whole record (557 lines: header, sections 0 to 10, Files, Corrections after the check); its check (.check.md, 108 lines); its recheck (round 1, 76 lines); its fix log (.fix.progress.md, 18 lines); its progress log searched. No section of questions; 8 unlabelled sentences giving a choice to the owner and 2 cross-references to the G3 record questions 13 and 5 (rows C8, K6, lines 555 to 557); every one matches a question of the G2 or G3 record except R4-U7 (row 9.162 wording), which the G3 record gives to the session'},
]
res={'questions':out,'per_record_counts':counts,'progress_log':B+'g9.progress.md'}
json.dump(res,open(B+'g9_tools/structured_output.json','w'),indent=1,ensure_ascii=False)
print(len(out)); 
from collections import Counter; print(Counter(q['record'] for q in out))
# sanity: options for entries that had options in g9.md but no manual list
for e in d:
    key=e['head'].split(' ')[0]
    if key not in opts and not e['options'].startswith('none'):
        print('CHECK OPTIONS', key, e['options'][:150])
