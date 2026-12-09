"""Render owner_questions_1208.md from the collected entries and the placement below.

Numbers are frozen: numbers_round0.json holds the number each of the first 203 entries was given when the sheet was
first rendered (8 December 2026), and NEW_IDS are numbered after them, so no number changes when an entry moves or
one is added."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_entries import load

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'owner_questions_1208.md')
entries, E = load()

G23 = [f'i21.g23_{k}' for k in range(27, 48)]

# ---------------------------------------------------------------------------------------------------------------
# Placement: (section number, section title, section intro, [(group title, group intro, [ids])])
# ---------------------------------------------------------------------------------------------------------------
S2_INTRO = (
    'The records tie 23 of these questions to the rebuild. The MAR11311 record says that Q-A blocks it ({mar.QA}) and '
    'that Q-B does if Q-A is answered (ii) or (iv) ({mar.QB}). {i21.scope} and {cyc.q8} ask what the rebuild waits '
    'for. Nos. 13, 15 to 23 and 28 to 35 are the group 1 removals and the changed reactions of the '
    'item 21 record, which both options of {i21.scope} include. {i21.R8} is MAR00052 with its twin MAR07634. MAR00052 '
    'is a group 2 removal, which the record reads with group 1 (its section 3.1) and calls "a finding the session needs '
    'before the rebuild" (line 183). The other 42 are placed here by row 9.151 of `docs/open_decisions.md` (line 261) '
    'or held only on a condition. On MAR11311 the row records "**MAR11311 is read before it is ruled, and the rebuild '
    'waits for it** (the owner, 7 December 2026: "option c")", which places {mar.QAi_reading} to {mar.q29rel}. On the '
    'transmitter and calcium changes of step (3) it records "the rebuild waits for the pass and for the owner\'s '
    'rulings on what it proposes (the owner, asked whether it waits for the pass alone or for their rulings too: "my '
    'rulings")", which places Nos. 10 to 12, 24 to 27 and 36. The row\'s status column lists the calcium-store '
    'reactions under "open" and not under "owed before the rebuild": "owed before the rebuild: a Fable pass on '
    'MAR11311\'s sources and the other transmitter and calcium changes, then the owner\'s rulings on what it proposes; '
    'open: the calcium-store reactions, the GitHub pages, how removed reactions are counted and the nine proposed '
    'rows". Nos. 24 to 27 are the record\'s questions on the three merged calcium-store steps (its section 5: '
    'MAR20212, MAR20214 and MAR20215, line 339) and are placed here on this sheet\'s reading that they are among what '
    'the pass proposes. {i21.g23_27} to {i21.g23_47} are held only if '
    '{i21.scope} is answered "all 155" and {cyc.q1} to {cyc.q9} only if {cyc.q8} is answered that the v5 rebuild '
    'waits. `docs/status.md` lists 9.151 among the 58 rows waiting on the owner and names no gate of the v5 rebuild '
    '(read at `a7c4d4f8`, where it was generated at `fee608e3`; at `df43906c` it is stamped `523e7cd9` and its lists '
    'of decisions are the same). The MAR11311 and item 21 records say "the rebuild"; the cyclase record and row 9.151 '
    'say "the v5 rebuild". Where a record states no block for a question by itself, the entry says why it is placed '
    'here.')

S3_INTRO = (
    'The answer to each of these decides a decision row, a build, a test or what a record may rest on. No record '
    'states that the v5 rebuild waits on them, and no decision row read for this sheet says so.')

S4_INTRO = (
    'The records name nothing that waits on these: pages or copies for the owner to open, licences left '
    'unverified, readings with no stated consequence, optional additions and what of a pass\'s saved pages is '
    'committed. Section 4.5 holds one notice that asks nothing and so has no number.')

S5_INTRO = (
    'Each of these is answered by a ruling already recorded in `docs/open_decisions.md` (read at `a7c4d4f8`). They '
    'are listed so that the owner can confirm nothing is left in them; where a part of the question was not '
    'answered, that part is put again as a later question of the same record, named in the entry. Three more '
    'questions are answered in part and stay above for their open part: {cmp.q2}, {iso.q2} and {cmp.q3}.')

NOTICE_M1 = (
    'The pH curation record passes this to the owner through the session. Section 13, minor finding M1 '
    '(`ph_optimum_curation_9135_2026-12-08.md`, lines 670-674): "**M1, the licence page read outside the reader.** '
    'Real, and already flagged in section 12. ... **For the session to tell the owner:** one page was read by a plain '
    'shell request and not through `experiments/read_public_page.py`; the UniProt licence does not rest on it." The '
    'record\'s check names the page (`ph_optimum_curation_9135_2026-12-08.check.md`, lines 95-98): '
    '"`rest.uniprot.org/help/license` was read by a plain shell request after five HTTP 500 answers to the reader. The '
    'standing rule names `experiments/read_public_page.py`. The UniProt licence does not depend on it: the flat-file '
    'footer, read through the reader, already carries the sentence." The check (line 180) and the recheck (line 90) say '
    'that M1 and M2 are for the session to pass to the owner; M2, the UniProt release that rests on unsaved headers, is '
    'the subject of {cur.q10}.')

SECTIONS = [
 ('2', 'Placed with the v5 rebuild: 23 by their records, 42 by row 9.151 or on a condition', S2_INTRO, [
  ('2.1 What the rebuild waits for',
   'Two records ask what the rebuild waits for. Their answers decide whether the groups at 2.4 and 2.5 hold the '
   'rebuild, so they come first.',
   ['i21.scope', 'cyc.q8']),
  ('2.2 Row 9.151: MAR11311 (sheet question 12)',
   'The record: "What blocks the rebuild / Q-A, and Q-B if Q-A is (ii) or (iv)" (record lines 534-536).',
   ['mar.QA', 'mar.QAi_reading', 'mar.repr', 'mar.QAi_open', 'mar.QAiii_mech', 'mar.q29rel', 'mar.QB']),
  ('2.3 Row 9.151 step (3): the transmitter and calcium changes read by the item 21 pass',
   'The record `item21_9151_transmitter_calcium_changes_2026-12-08` is the pass row 9.151 orders. Its entries '
   'mostly say "Not stated for this item alone" and point to question {i21.scope}, whose two options both include '
   'group 1 and the changed reactions. They are placed here on row 9.151\'s "my rulings". In order: which '
   'reactions step (3) reads ({i21.L1} to {i21.U1}); the group 1 removals and MAR00052 of group 2 at {i21.R8} '
   '({i21.R1_7} to {i21.R19}); the calcium-store steps ({i21.M1} to {i21.M4}); the changed and added reactions '
   '({i21.C1} to {i21.C13_14}).',
   ['i21.L1', 'i21.balanine', 'i21.U1',
    'i21.R1_7', 'i21.R8', 'i21.R9', 'i21.R10', 'i21.R9_10add', 'i21.R11_14', 'i21.R15', 'i21.R16', 'i21.R17',
    'i21.R18', 'i21.R19',
    'i21.M1', 'i21.M2', 'i21.M3', 'i21.M4',
    'i21.C1', 'i21.C2_5', 'i21.C6', 'i21.C7', 'i21.C8', 'i21.C9_10', 'i21.C11', 'i21.C12', 'i21.C13_14']),
  ('2.4 Held only if question {i21.scope} is answered "all 155": the group 2 and group 3 removals',
   'This sheet\'s entries for these note that each removal is in group 2 or group 3, not group 1. They hold the '
   'rebuild only under the "all 155" answer to question {i21.scope}. MAR00052 is the one group 2 removal placed in '
   'section 2.3, at {i21.R8}, because the record calls MAR00052 and its twin MAR07634 "a finding the session needs '
   'before the rebuild".',
   G23),
  ('2.5 Held only if question {cyc.q8} is answered that the v5 rebuild waits: the cyclase edges (row 9.97)',
   'Row 9.97 (line 217) records, ruled 7 December 2026, "edges into ADCY3, ADCY4, ADCY7 and ADCY8 only where '
   'sourced, transfected cells alone not counting", and that the three edges of "D24" changed "with GNB5 into ADCY5 '
   'left unruled". Its status says "The edge changes and the evidence family wait for the batched rebuild". The '
   'record states no block on the rebuild for these questions; they hold it only if question {cyc.q8} is answered '
   'that the v5 rebuild waits for this record\'s rulings.',
   ['cyc.q1', 'cyc.q2', 'cyc.q3', 'cyc.q4', 'cyc.q5', 'cyc.q6', 'cyc.q7', 'cyc.q9']),
 ]),
 ('3', 'Blocks a decision or a build, not the rebuild', S3_INTRO, [
  ('3.1 Item 37a and row 9.112: which channels and pores the graph carries',
   'The MAR11311 record says Q-C "does not" block the rebuild ("it changes removal rows and, later, the population '
   'list and a calcium share", record lines 536-537).',
   ['mar.QC', 'mar.glial', 'mar.D27', 'nax.b', 'nax.pdf', 'i21.C6b']),
  ('3.2 Row 9.151 step (3): the Golgi pair, the nine proposed rows of sheet question 32 and Reactome\'s licence',
   'Row 9.151\'s status lists as open "the calcium-store reactions" and "the nine proposed rows". The Golgi pair '
   '(MAR20213, MAR20216) is among the calcium-store reactions; question {i21.M2}\'s option (a) keeps the SPCA '
   'product on the currency sink "until the Golgi pair is ruled (P6)". Neither record states a block on the '
   'rebuild.',
   ['golgi.q29', 'golgi.Q1', 'golgi.Q2', 'golgi.Q3', 'golgi.singlepool', 'golgi.Q4', 'golgi.reading',
    'gpx.ruling', 'gpx.q1', 'gpx.q2', 'gpx.q4', 'i21.reactome']),
  ('3.3 Row 9.166: the brain-expression feature',
   'Row 9.166 (line 276), status: "the justification\'s counts reworded on 8 December 2026 (recounted on Opus) are '
   'owed a Fable check before they are relied on". The record `decision_9166_recount_check_2026-12-08` is that '
   'check.',
   ['d9166.q1', 'd9166.words', 'd9166.q2']),
  ('3.4 Row 9.135: pH optima',
   'Row 9.135 (line 256), status: "owed before the build: the curation pass on Fable (measured optima, '
   'localisations and pH-curve widths per protein); open: the learned width\'s start and bounds (after the curation '
   'pass), whether the weight is rescaled to 1 at rest, whether the deviation term is made live". The controls-'
   'reading record says "it does not gate the v5 rebuild" (its lines 7-8); the others state nothing on the rebuild. '
   'In order: the curation pass ({cur.q1} to {iso.q4}); the fallback for an enzyme with no measured optimum '
   '({iso.c2} to {idc.q4}, with {cmp.q3}); the width and the form of the weight ({cur.q5} to {ctl.Q10}); the planted controls '
   '({ctl.Q1} to {idc.q3}); what the pH records may cite ({cmp.q6} to {idc.review}).',
   ['cur.q1', 'cur.q2', 'iso.q5', 'cur.q3', 'iso.c1', 'cur.q4', 'cur.q6', 'cur.q7', 'cur.q8', 'cur.q9', 'iso.q4',
    'iso.c2', 'cmp.q2', 'cmp.q7', 'cmp.q3', 'pred.q1', 'pred.q2', 'pred.q3', 'pred.q4', 'pred.q5', 'cmp.q4', 'idc.q4',
    'cur.q5', 'cur.q5b', 'idc.q1', 'idc.q2', 'ctl.Q7', 'ctl.Q8', 'ctl.Q10',
    'ctl.Q1', 'ctl.Q2', 'ctl.Q3', 'ctl.Q4', 'ctl.Q5', 'ctl.Q6', 'ctl.Q9', 'idc.q3',
    'cmp.q6', 'pred.q6', 'idc.review']),
  ('3.5 Row 9.162: the treatment-differentiation tests',
   'Row 9.162 (line 272), status: "the construct weighting and the opposition unit the owner\'s; tests 2 and 3 '
   'being sourced". The planted-reading record says "None gates the rebuild" (its line 692). In order: test 1\'s '
   'design ({pl.q1} to {pl.q4}); the module-free control beside tests 2 and 3 ({pl.q3} to {rc.modfree}); the '
   'grades and the claim ({g3.grade} to {g3.options}); test 2 ({g3.q4}); test 3\'s sources and rows ({g3.q5} to '
   '{g3.q10}).',
   ['pl.q1', 'pl.q2', 'g3.weight', 'pl.q5', 'pl.q6', 'pl.q4',
    'pl.q3', 'g3.q9', 'rc.modfree',
    'g3.grade', 'rc.grade', 'g3.q3', 'g3.options',
    'g3.q4',
    'g3.q5', 'g1.q2', 'rc.q5', 'g3.q13', 'g1.q5', 'rc.q13', 'g1.q4', 'g3.q12', 'g3.classrow', 'g3.q6', 'g3.q7',
    'rc.huhn', 'rc.P10', 'g1.q1', 'g3.q10']),
  ('3.6 Row 9.131: participant-level data for the claim in patients',
   'Row 9.131 (line 251), status: "open: that separate experiment; STAR\\*D and CATIE access through a faculty lead '
   'recipient, the unestablished access terms".',
   ['g2.q1', 'g3.q8', 'g2.q2', 'g2.q4', 'g2.q3', 'g3.q11', 'rc.nih']),
  ('3.7 Row 9.165: choices made with the labels in view',
   'Row 9.165 (line 275), point (6): "(**closed 7 December 2026: none**; the owner: "i didn\'t think there were '
   'any such choices", and "for point (6) just close as none")". These questions put the audit\'s lists beside '
   'that closure; the record does not reopen it.',
   ['lv.q1', 'lv.q2', 'lv.q3', 'lv.q4']),
  ('3.8 CLAUDE.md, "Models": research done under a waiver',
   'CLAUDE.md: "**How a waiver works is the owner\'s to set and is not stated here**: whether a waived pass still '
   'needs a later Fable recheck before it is relied on, and whether a waiver covers one turn or a session, are '
   'both open."',
   ['g3.q1', 'g3.q2', 'rc.waiver']),
 ]),
 ('4', 'Blocks nothing named', S4_INTRO, [
  ('4.1 The calcium and pore records',
   '',
   ['mar.step2_reading', 'mar.recheck3', 'mar.licence', 'golgi.licence', 'i21.vgat', 'i21.wang', 'nax.fig3f',
    'nax.display', 'gpx.q3', 'nax.salgado', 'nax.hiyama', 'nax.grob', 'nax.tremblay']),
  ('4.2 The cyclase record: copies for the owner to supply', '',
   ['cyc.beaulieu', 'cyc.thomas', 'cyc.bayewitch']),
  ('4.3 The pH records', '',
   ['cur.q10', 'cmp.q5', 'cmp.q8', 'iso.q2', 'pred.venus', 'pred.b1', 'idc.criteria', 'cmp.files', 'pred.osti',
    'idc.pages', 'cmp.lu2008', 'iso.kornhuber', 'pred.gado']),
  ('4.4 The treatment and label records', '',
   ['pl.persuades', 'pl.seeds', 'lv.q5', 'g1.q3', 'g2.q5', 'rc.lancet', 'rc.rowwording', 'g3.appendix']),
  ('4.5 A notice, not a question: one page read outside the reader', NOTICE_M1, []),
 ]),
 ('5', 'Already answered by a recorded ruling', S5_INTRO, [
  ('', '', ['i21.MAR03138', 'cmp.q1', 'iso.q1', 'iso.q3']),
 ]),
]

# ---------------------------------------------------------------------------------------------------------------
# Notes this sheet adds to an entry (its placement, a ruling that bears on it, a question it repeats)
# ---------------------------------------------------------------------------------------------------------------
FILED = ('The filing commit `fee608e3` says: "The saved-page folders stay on disk and out of git '
         '(docs/records/2026-12/.gitignore), each pinned by a SHA-256 manifest beside its record and copied to '
         'data/raw/public_pages/fable_queue_2026-12-08/." That is the filing session\'s choice, not a ruling of the '
         'owner; whether the owner wants any of these files in git is still theirs to say.')
RULE_9135_FALLBACK = (
    'Row 9.135 (line 256): "**Ruled 7 December 2026, the fallback for an enzyme with no measured human optimum, '
    'which replaces the compartment\'s resting pH as its centre** (the owner: "i don\'t like the idea of using the '
    'resting pH of the compartment as the optimum. that implies multiple optimal pH if the enzyme is in multiple '
    'compartments"): first, the same protein measured in another species. Failing that, an optimum and a width '
    'learned per protein and shared across every compartment the protein acts in (the owner: "i prefer different '
    'species option as first fallback with jointly learned optimum and width across all compartments where that '
    'isn\'t available", and "i meant per protein")."')
NOTES = {
 'i21.scope': 'Row 9.151\'s status lists this as open: "how removed reactions are counted". The record\'s opening '
              '(its lines 15-17) cites the owner\'s answer to sheet question 33 (ii), "yes. All 155", which is held '
              'in scratch and is not in row 9.151. The answer decides whether questions {i21.g23_27} to '
              '{i21.g23_47} also hold the rebuild.',
 'cyc.q8': 'The answer decides whether {cyc.q1} to {cyc.q9} hold the rebuild.',
 'mar.QA': 'Row 9.151 records: "**MAR11311 is read before it is ruled, and the rebuild waits for it** (the owner, '
           '7 December 2026: "option c")". That ruling sets the order, read and then rule; it does not choose among '
           'Q-A\'s options.',
 'mar.QAi_reading': 'Placed with Q-A (question {mar.QA}): option (i) rests on it.',
 'mar.repr': 'The record states no block for this by itself; it underlies Q-A (question {mar.QA}), and the record '
             'calls it the same choice as question {mar.QAi_reading}.',
 'mar.QAi_open': 'The record states no block for this by itself; it chooses between Q-A\'s options (i) and (iii) '
                 '(question {mar.QA}).',
 'mar.QAiii_mech': 'Asked only if Q-A (question {mar.QA}) is answered (iii).',
 'mar.q29rel': 'The record states no block for this by itself; it maps onto Q-A (ii) (question {mar.QA}).',
 'mar.QB': 'Held only if Q-A (question {mar.QA}) is answered (ii) or (iv).',
 'i21.L1': 'Placed here because the answer decides which changed reactions step (3) reads, and row 9.151 makes the '
           'rebuild wait for the owner\'s rulings on them.',
 'i21.balanine': 'The record ties this to question {i21.L1} ("part of question L1\'s kind").',
 'i21.U1': 'The record states no block on the rebuild. Placed here because it decides what a ruling to adopt '
           'upstream\'s v2.1.1 form means for the reactions pull request 1177 changes again, among them MAR11311 '
           '(questions {mar.QA} and {mar.QB}) and MAR07634 (question {i21.R8}).',
 'i21.M1': 'Row 9.151 lists "the five calcium-store reactions MAR20212 to MAR20216" among the step (3) items not yet '
           'ruled. The record states no block on the rebuild for M1 to M4 (questions {i21.M1} to {i21.M4}); they are '
           'placed here because they are what the pass proposes for those reactions. They build on the owner\'s '
           'words of 8 December 2026, "one node based on the two sources", which are not yet in row 9.151 (question '
           '{golgi.reading}).',
 'i21.M2': 'See the note to question {i21.M1}. Option (a) waits on the Golgi pair (question {golgi.q29}).',
 'i21.M3': 'See the note to question {i21.M1}.',
 'i21.M4': 'See the note to question {i21.M1}. Option T2 is possible only under option B of question {i21.M3}.',
 'i21.C13_14': 'These are added reactions; the wording of question {i21.scope} names group 1 and the changed '
               'reactions and does not name added ones.',
 'cyc.q6': 'Row 9.97 records the owner\'s ruling of 7 December 2026: "**and an edge resting on transfected cells '
           'alone does not count as sourced for them** (the owner, asked what counts as sourced: "i lean toward '
           'transfected-only not counting as sourced here")". It does not say whether a cell-free reconstitution '
           'on membranes, or a purified-enzyme assay, counts.',
 'cyc.q9': 'A rule question, placed with the cyclase edges because question {cyc.q2}\'s evidence rests on it. '
           'CLAUDE.md ("Reading sources") permits the PubMed connector\'s full-text tool and has no line for '
           'Consensus\'s.',
 'mar.D27': 'The owner\'s D27 answer is in scratch only (record header, lines 18-25) and is in no decision row.',
 'nax.b': 'The recheck asks that this go to the owner before the item 37a (v) amendment wording goes into the '
          'preregistration.',
 'i21.C6b': 'Row 9.112\'s status: "open: switching the registered `membrane_potential_build` to '
            '`pores_and_clamped_pools` (an `Amends:` trailer), then the rebuild". The record says that switch "will '
            'meet" the 40 PXMP2 reactions.',
 'golgi.reading': 'Row 9.151 at `a7c4d4f8` still reads "The record\'s other step (3) items are not ruled: the five '
                  'calcium-store reactions MAR20212 to MAR20216".',
 'gpx.ruling': 'Row 9.151\'s status lists "the nine proposed rows" as open; the owner\'s "option b" and "hold out" '
               'of 8 December 2026 are not in the row.',
 'cur.q5': 'Row 9.135: "**The width\'s start and bounds wait for the curation pass** (the owner, 7 December 2026: '
           '"4 wait for the curation pass")".',
 'cmp.q2': 'Answered in part. ' + RULE_9135_FALLBACK + ' The row does not name a paralogue\'s or an EC class\'s '
           'optimum, nor a sequence-based prediction; that part is open.',
 'idc.q1': 'One of row 9.135\'s two open points ("whether the weight is rescaled to 1 at rest").',
 'idc.q2': 'Bears on row 9.135\'s second open point ("whether the deviation term is made live").',
 'ctl.Q7': 'These are row 9.135\'s two open points; questions {idc.q1} and {idc.q2} ask them too.',
 'ctl.Q1': 'The identifiability record also says these criteria "have not been ruled by the owner" (question '
           '{idc.criteria}).',
 'g3.weight': 'The same two choices as questions {pl.q1} and {pl.q2}.',
 'g3.q9': 'The same question as {pl.q3}.',
 'rc.modfree': 'The same question as {g3.q9} and {pl.q3}.',
 'rc.grade': 'The same grade as question {g3.grade}.',
 'g1.q2': 'The same question as {g3.q5}; the G1 record put it first (its section 8, point 4).',
 'rc.q5': 'The same question as {g3.q5} and {g1.q2}.',
 'g1.q5': 'The record says this is question 13 of the G3 record (question {g3.q13}): "one answer serves both '
          'records".',
 'rc.q13': 'The same question as {g3.q13} and {g1.q5}.',
 'g3.q12': 'Overlaps the last part of question {g1.q4} ("how an add-on row (lithium, edivoxetine) is to be read").',
 'rc.huhn': 'Part of question {g3.q7}.',
 'rc.P10': 'Option (c) of question {g3.q7}.',
 'g3.q10': 'The same question as {g1.q1}, which adds "If not, are the cache and the values kept?"',
 'g3.q8': 'The same question as {g2.q1}.',
 'g3.q11': 'Overlaps question {g2.q3}, whose wording was updated after its record\'s fix; this one was not.',
 'rc.nih': 'Overlaps questions {g2.q3} (its last part) and {g3.q11}.',
 'rc.waiver': 'The same two points as questions {g3.q1} and {g3.q2}.',
 'iso.q2': 'Answered in part. ' + RULE_9135_FALLBACK + ' The row says nothing of a flag; that part is open.',
 'idc.criteria': 'A statement, not put as a question by its record; the question itself is {ctl.Q1}.',
 'nax.salgado': '{nax.pdf} asks whether reading this paper from its author\'s site was within the refusal '
                'rule.',
 'nax.tremblay': 'Section 7.3 of the record is question {nax.b}.',
 'pred.gado': '{pred.b1} asks whether a quotation found only in the Consensus text may stay; '
              '{pred.osti} asks what of the saved accepted manuscript is committed.',
 'cmp.files': FILED, 'pred.osti': FILED, 'idc.pages': FILED,
 'g3.appendix': FILED,
 'rc.lancet': 'The G3 record\'s question 7 (see {g3.q7}) says the licence question is "open for the appendix".',
 'i21.MAR03138': 'Answered by row 9.151 (line 261): "**Step (3), methylcobalamin\'s label, ruled 7 December 2026** '
                 '(the owner: "option c with a flag for sourcing it separately (option b) eventually", on the options '
                 'of the record, section 4). ... Both are restored through `configs/human_gem_corrections.csv` as '
                 'v2.0.1 held them, against upstream\'s stated reason, and the label keeps its mapping to MAM03322 '
                 '(the owner, asked whether restoring the node also restores its reaction MAR03138: "yes")." Status '
                 'column: "ruled 7 December 2026: methylcobalamin\'s node and its reaction restored (option (b) '
                 'flagged for sourcing)". The record itself puts no question on it.',
 'cmp.q1': 'Answered by row 9.135. ' + RULE_9135_FALLBACK + ' That the ruling took none of options (a) to (d) is '
           'the record\'s reading, which it puts to the owner as question {cmp.q7}, so this question is answered only '
           'if the owner confirms that reading there.',
 'cmp.q3': 'Answered in part; moved here from section 5 on 8 December 2026, after the sheet\'s check. Row 9.135 (line 256): '
           'the fallback "replaces the compartment\'s resting pH as its centre", and "**The learned optimum starts at '
           'the mean resting pH of the compartments the protein appears in** (the owner, 7 December 2026: "starting '
           'value: mean pH across compartments in which it appears")". So no compartment centre is left to pool or '
           'separate. Whether that mean pools the near-neutral compartments is not in the row; that part is open. The '
           'record states it and does not put it as a question, so it is quoted above and then asked in this sheet\'s '
           'words, marked as such. The record\'s reading that pooling "now bears on the starting value and not '
           'on a centre" is put to the owner as question {cmp.q7}.',
 'iso.q1': 'Answered as to the key by row 9.135: "**Curation is per protein, not per EC number** (the owner, 7 '
           'December 2026: "curate per protein")". Whether there is one row per protein or one per (protein, '
           'reaction or substrate, direction) is not in the row; that part is put again as question {iso.c1}.',
 'iso.q3': 'Answered as to its first half by row 9.135: "first, the same protein measured in another species" (the '
           'owner: "i prefer different species option as first fallback with jointly learned optimum and width '
           'across all compartments where that isn\'t available"). Which species, and whether the species is '
           'recorded, are not in the row; that part is put again as question {iso.c2}.',
}

# The part of a question that a recorded ruling left open: (where, the record's words, the open part asked in this
# sheet's words). The record states the gap and does not ask it (fix_verify_round1.md, finding 2), so the question is
# the sheet's and is marked as such.
OPEN_PART = {
 'cmp.q3': ('section 7, line 774, the end of the dated note to question 3 at lines 771-774',
            'Whether that mean pools the near-neutral compartments is not in the row.',
            'does the mean resting pH at which the learned optimum starts pool the near-neutral compartments?'),
}

# ---------------------------------------------------------------------------------------------------------------
# Section 6: questions asked by more than one record (each group spans two or more records)
# ---------------------------------------------------------------------------------------------------------------
GROUPS6 = [
 ('Research done under a waiver', 'The same two questions, asked by two records.', ['g3.q1', 'g3.q2', 'rc.waiver']),
 ('Registry results tables and peer review', 'The same question, asked by three records.',
  ['g1.q2', 'g3.q5', 'rc.q5']),
 ('Peer review of journal articles outside MEDLINE (Bourin et al. 2014 and two others)',
  'The same question, asked by three records; the G1 record asks it for one article.',
  ['g3.q13', 'g1.q5', 'rc.q13']),
 ('What may rest on a work whose review is not settled (the rule of 2 December 2026)',
  'Overlapping: each asks how far the rule reaches, for different works.',
  ['g3.q13', 'pred.q6', 'idc.review']),
 ('The ClinicalTrials.gov route', 'The same question, asked by two records.', ['g1.q1', 'g3.q10']),
 ('A faculty lead recipient for the archive request', 'The same question, asked by two records.',
  ['g2.q1', 'g3.q8']),
 ('The NIH notice NOT-OD-25-081', 'Overlapping: the G2 record\'s question was widened after its fix; the others were '
  'not.', ['g2.q3', 'g3.q11', 'rc.nih']),
 ('Add-on rows in test 3', 'Overlapping.', ['g1.q4', 'g3.q12']),
 ('Huhn et al. 2019 and its appendix', 'Overlapping: whether it enters and as what; the appendix\'s licence and '
  'copy.', ['g3.q7', 'rc.huhn', 'rc.P10', 'rc.lancet', 'g3.appendix']),
 ('The module-free control beside tests 2 and 3', 'The same question, asked by three records.',
  ['pl.q3', 'g3.q9', 'rc.modfree']),
 ('Test 1\'s grade', 'The same question, asked by two records.', ['g3.grade', 'rc.grade']),
 ('The construct weighting and the opposition unit', 'Overlapping.', ['pl.q1', 'pl.q2', 'g3.weight']),
 ('The owner\'s words of 8 December 2026 on the shared calcium-store steps',
  'Overlapping: one record puts the reading of the words to the owner, one describes them as a ruling and one '
  'proposes to apply them to another step.',
  ['golgi.reading', 'mar.q29rel', 'i21.R9_10add', 'i21.M3']),
 ('The Golgi pair and where the SPCA step\'s product lands', 'Overlapping.', ['golgi.q29', 'i21.M2']),
 ('Upstream\'s later forms (pull request 1177 and the develop branch)',
  'Overlapping: question {i21.U1} asks whether such forms are put beside v2.1.1\'s; the others are reactions they '
  'touch.',
  ['i21.U1', 'i21.R8', 'mar.QB', 'gpx.q1']),
 ('Row 9.135\'s two open points: rescaling to 1 at rest and a live deviation term', 'The same questions, asked by '
  'two records.', ['idc.q1', 'idc.q2', 'ctl.Q7']),
 ('Keeping the learned pair only for proteins at several resting values', 'Overlapping.', ['ctl.Q6', 'idc.q3']),
 ('The learned width: start, bounds and floor', 'Overlapping.', ['cur.q5', 'pred.q3', 'cmp.q4']),
 ('The full BRENDA release and the 71 rows behind the width bounds', 'Overlapping.', ['cur.q2', 'iso.q5']),
 ('The key of the curated table: per protein or per reaction', 'Overlapping.', ['cur.q3', 'iso.c1']),
 ('The first fallback: species, paralogues, EC classes and predictions', 'Overlapping.',
  ['iso.c2', 'cmp.q2', 'pred.q1', 'idc.q4']),
 ('Do the records read row 9.135 as the owner means it?', 'Overlapping in form; each asks about its own record\'s '
  'notes.', ['cmp.q7', 'iso.c1']),
 ('The criteria of the planted pH controls', 'Overlapping.', ['ctl.Q1', 'idc.criteria']),
 ('Routes taken after a refusal or a failure', 'Overlapping in the rule they ask about; each concerns a different '
  'route.', ['nax.pdf', 'gpx.q4', 'cyc.q9', 'pred.b1', 'g2.q3', 'g3.q11']),
 ('What of a pass\'s saved pages is committed', 'Overlapping.', ['cmp.files', 'pred.osti', 'idc.pages',
  'g3.appendix']),
 ('What the rebuild waits for', 'Overlapping in kind, on different subjects.', ['i21.scope', 'cyc.q8']),
]

SHORT = {
 'mar11311_calcium_channels_2026-12-08': 'MAR11311 record',
 'golgi_calcium_pair_2026-12-08': 'Golgi pair record',
 'nax_scn7a_pore_class_2026-12-08': 'Nax record',
 'item21_gpx_rows_question32_2026-12-08': 'GPX rows record',
 'decision_9166_recount_check_2026-12-08': '9.166 recount record',
 'cyclase_gnb5_and_ac3478_2026-12-08': 'Cyclase record',
 'ph_optimum_curation_9135_2026-12-08': 'pH curation record',
 'ph_optimum_controls_reading_2026-12-08': 'pH controls reading',
 'ph_optimum_compartment_tracking_2026-12-07': 'pH compartment record',
 'ph_optimum_isozymes_and_brenda_2026-12-07': 'pH isozymes record',
 'ph_optimum_predictors_2026-12-07': 'pH predictors record',
 'ph_optimum_identifiability_controls_2026-12-07': 'pH identifiability record',
 'planted_treatment_differentiation_reading_2026-12-08': 'Planted treatment reading',
 'label_view_audit_9165_2026-12-07': 'Label-view audit',
 'item21_9151_transmitter_calcium_changes_2026-12-08': 'Item 21 transmitter and calcium record',
 'treatment_data_posted_item_results_2026-12-07': 'G1 record',
 'treatment_data_participant_level_access_2026-12-07': 'G2 record',
 'treatment_data_precedent_and_sufficiency_2026-12-07': 'G3 record',
 'treatment_data_g3_check_recheck_2026-12-08': 'G3 check-recheck record',
}
# ---------------------------------------------------------------------------------------------------------------
NEW_IDS = ['nax.salgado', 'nax.hiyama', 'nax.grob', 'nax.tremblay', 'cmp.lu2008', 'iso.kornhuber', 'pred.gado']
num = dict(json.load(open(os.path.join(HERE, 'numbers_round0.json'), encoding='utf-8')))
assert sorted(num.values()) == list(range(1, len(num) + 1))
for i in NEW_IDS:
    assert i not in num, i
    num[i] = len(num) + 1
placed = []
for _, _, _, groups in SECTIONS:
    for _, _, ids in groups:
        for i in ids:
            assert i in E, i
            assert i not in placed, ('placed twice', i)
            placed.append(i)
n = len(placed)
assert set(placed) == set(num) == set(E), ('placed, numbered and loaded differ',
                                           set(placed) ^ set(num), set(num) ^ set(E))
for _, _, ids in GROUPS6:
    for i in ids: assert i in E, i
    assert len({E[i]['record'] for i in ids}) >= 2, ids

S2_BY_RECORDS = (['i21.scope', 'cyc.q8', 'mar.QA', 'mar.QB'] +
                 ['i21.R1_7', 'i21.R8', 'i21.R9', 'i21.R10', 'i21.R9_10add', 'i21.R11_14', 'i21.R15', 'i21.R16',
                  'i21.R17', 'i21.R18', 'i21.R19'] +
                 ['i21.C1', 'i21.C2_5', 'i21.C6', 'i21.C7', 'i21.C8', 'i21.C9_10', 'i21.C11', 'i21.C12'])
S2_IDS = [i for _, _, ids in SECTIONS[0][3] for i in ids]
assert set(S2_BY_RECORDS) <= set(S2_IDS) and len(set(S2_BY_RECORDS)) == 23 and len(S2_IDS) == 65
assert '23 by their records, 42 by row 9.151' in SECTIONS[0][1] and 'tie 23 of these' in S2_INTRO
assert sorted(num[i] for i in S2_BY_RECORDS) == [1, 2, 3, 9] + list(range(13, 24)) + list(range(28, 36))
# the literal ranges written in S2_INTRO
assert [num[i] for i in ['i21.R1_7', 'i21.R19', 'i21.C1', 'i21.C12', 'i21.L1', 'i21.U1', 'i21.M1', 'i21.M4',
                         'i21.C13_14']] == [13, 23, 28, 35, 10, 12, 24, 27, 36]
# No. 14 (R8, MAR00052) is a group 2 removal read with group 1; S2_INTRO writes "Nos. 13, 15 to 23" literally
assert [num[i] for i in ['i21.R8', 'i21.R9']] == [14, 15] and 'Nos. 13, 15 to 23 and 28 to 35' in S2_INTRO

def refs(s):
    s = re.sub(r'questions? (?=\{)', '', s)
    s = re.sub(r'\{([A-Za-z0-9_.]+)\}, \{([A-Za-z0-9_.]+)\} and \{([A-Za-z0-9_.]+)\}',
               lambda m: f'Nos. {num[m.group(1)]}, {num[m.group(2)]} and {num[m.group(3)]}', s)
    s = re.sub(r'\{([A-Za-z0-9_.]+)\} (to|and) \{([A-Za-z0-9_.]+)\}',
               lambda m: f'Nos. {num[m.group(1)]} {m.group(2)} {num[m.group(3)]}', s)
    return re.sub(r'\{([A-Za-z0-9_.]+)\}', lambda m: f'No. {num[m.group(1)]}', s)

def oneline(s):
    return s.replace('\n', ' ').strip()

def render_entry(e):
    i = e['id']
    L = [f'#### {num[i]}. {SHORT[e["record"]]}: {e["label"]}', '',
         f'Record: `{e["record"]}`. Where: {oneline(e["location"])}.', '',
         'Question:', '']
    for para in e['question_verbatim'].split('\n'):
        L.append('> ' + para)
    L.append('')
    if i in OPEN_PART:
        where, words, asked = OPEN_PART[i]
        L += [f'Open part. The record states it and does not put it as a question ({where}):', '', '> ' + words, '',
              f'The open part as a question, in this sheet\'s words and not the record\'s: {asked}', '']
    L.append(f'- **Context:** {oneline(e["context"])}')
    rec = oneline(e['record_recommendation']) or 'None stated.'
    L.append(f'- **The record\'s recommendation:** {rec}')
    if e['options']:
        L.append('- **Options:**')
        for o in e['options']:
            L.append(f'  - {oneline(o)}')
    else:
        L.append('- **Options:** none listed by the record.')
    L.append(f'- **What waits on it:** {oneline(e["blocks"])} (The v5 rebuild, as collected: '
             f'{oneline(e["blocks_v5_rebuild"])}.)')
    st = oneline(e['superseded_or_answered'])
    if st:
        L.append(f'- **Since it was asked:** {st}')
    if i in NOTES:
        L.append(f'- **Note for this sheet:** {refs(NOTES[i])}')
    L.append('')
    return L

LABELLED = re.compile(r'^[^"]{1,160}?\((?:lines?|l\.)[^)]*\)[^"]{0,80}: "')
NOT_ENDS = ('al.', 'e.g.', 'i.e.', 'No.', 'Nos.', 'vs.', 'Fig.', 'cf.', 'l.', 'St.')

def short_quote(q, limit=420):
    """A section 6 line: the question as at its number, cut after the last sentence that ends by `limit` characters
    (or, if none ends past 120, after the first that ends later), never inside an open bold, italic or code span;
    a labelled text keeps its labels outside the quotation marks, so it takes no outer quotation marks."""
    q = oneline(q)
    labelled = bool(LABELLED.match(q))
    def wrap(t, cut):
        if labelled:
            return t + (' [...]"' if cut and t.count('"') % 2 else (' [...]' if cut else ''))
        return '"' + t + (' [...]' if cut else '') + '"'
    if len(q) <= limit:
        return wrap(q, False)
    ends = []
    for m in re.finditer(r'[.?!](?:\*\*|\*|`|"|\))*(?= )', q):
        t = q[:m.end()]
        if any(t.endswith(a) for a in NOT_ENDS): continue
        if t.count('**') % 2 or t.replace('**', '').count('*') % 2 or t.count('`') % 2: continue
        if not labelled and t.count('"') % 2: continue
        ends.append(m.end())
    before = [k for k in ends if 120 < k <= limit]
    after = [k for k in ends if k > limit]
    k = before[-1] if before else (after[0] if after else None)
    if k is None or k >= len(q) - 1:
        return wrap(q, False)
    return wrap(q[:k], True)

counts = {s: sum(len(ids) for _, _, ids in groups) for s, _, _, groups in SECTIONS}
recs = {}
for e in entries: recs[e['record']] = recs.get(e['record'], 0) + 1

out = []
out.append('# Questions for the owner from the Fable records of 7 and 8 December 2026')
out.append('')
out.append(
    f'Compiled on 8 December 2026 and corrected the same day after three checks of the sheet. This sheet holds the '
    f'{len(entries)} questions that the {len(recs)} Fable research records of 7 and 8 December 2026, filed on `main` '
    'in commit `fee608e3` under `docs/records/2026-12/`, put to the owner or leave to the owner. Each question is '
    'quoted as its record words it, emphasis marks included; nothing is reworded, merged or answered here. The one '
    f'question put in this sheet\'s own words, the open part of No. {num["cmp.q3"]}, is marked as such. Where the '
    'sheet names the section and lines of a quoted passage, that label stands outside the quotation marks. Numbers '
    f'run across the sheet, so an answer can name a number. Section 2 holds {counts["2"]} questions placed with the '
    f'v5 rebuild: the records tie {len(S2_BY_RECORDS)} to it and row 9.151 or an open condition places the other '
    f'{counts["2"] - len(S2_BY_RECORDS)}. Section 3 holds the {counts["3"]} that block a decision or a build, section '
    f'4 the {counts["4"]} that block nothing named (with one notice that asks nothing) and section 5 the '
    f'{counts["5"]} that a recorded ruling already answers. Section 6 lists, by number, the questions that more than '
    'one record asks. Placement rests on what each record says waits on its question and on the decision rows of '
    '`docs/open_decisions.md` read at `a7c4d4f8`; where this sheet adds a reason or a ruling, the entry carries it as '
    'a note.')
out.append('')
out.append(
    f'Nos. {num[NEW_IDS[0]]} to {num[NEW_IDS[-1]]} were added after the first check (at the end of sections 4.1 and '
    f'4.3) and No. {num["cmp.q3"]} moved from section 5 to section 3.4, being answered only in part. No number given '
    'before the first check has changed.')
out.append('')
out.append(
    'Line numbers are those of the records as filed in `fee608e3`. The item 21 record has since gained a dated note '
    'of 9 lines after its line 795 (commit `523e7cd9`; `main` is at `df43906c`), so a line of that record that the '
    'sheet gives after 795 is 9 lines further down in the current file: the sheet\'s line 891 is line 900 there.')
out.append('')
out.append(
    'In a question block, every "..." and "[...]" is the record\'s own: where this sheet leaves out words of a '
    'question, it quotes the parts separately, each with its lines. In the other fields, a "..." or "[...]" inside a '
    'quotation may be the record\'s own or may mark words this sheet left out, and the lines cited beside the '
    'quotation settle which.')
out.append('')
out.append('In this sheet\'s own text, "No. N" is the sheet\'s number N. A "question N" inside a quotation or a '
           'record\'s context is that record\'s own numbering, and "sheet question N" is the study sheet\'s. Each '
           'entry gives the record, its label for the question, the question quoted, the record\'s context with file '
           'and lines, the record\'s recommendation, the options, what waits on it and, where the record changed or '
           'answered it later, what happened since.')
out.append('')
out.append('The records, the short name each entry uses and how many questions each holds:')
out.append('')
for r, c in recs.items():
    out.append(f'- {SHORT[r]}: `{r}`, {c}')
out.append('')
for s, title, intro, groups in SECTIONS:
    out.append(f'## {s}. {title}')
    out.append('')
    out.append(refs(intro))
    out.append('')
    for gtitle, gintro, ids in groups:
        if gtitle:
            out.append(f'### {refs(gtitle)}')
            out.append('')
        if gintro:
            out.append(refs(gintro)); out.append('')
        for i in ids:
            out += render_entry(E[i])
out.append('## 6. Asked by more than one record')
out.append('')
out.append('Each group lists questions of two or more records that ask the same thing or overlap. Each is quoted '
           'as at its number, labels and all. A long one is cut at the end of a sentence, and the cut is marked [...] '
           'at the end of its line; the full text is at the number given. One answer may serve a group where the '
           'questions are the same; the wording of each is kept.')
out.append('')
for k, (title, rel, ids) in enumerate(GROUPS6, 1):
    out.append(f'### 6.{k} {title}')
    out.append('')
    out.append(refs(rel))
    out.append('')
    for i in ids:
        e = E[i]
        out.append(f'- **No. {num[i]}** ({SHORT[e["record"]]}, {e["label"]}): {short_quote(e["question_verbatim"])}')
    out.append('')

open(OUT, 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')
print('wrote', OUT, 'entries', n, 'sections', counts, 'groups6', len(GROUPS6))
