import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)

rep('"""Render owner_questions_1208.md from the 203 collected entries and the placement below."""\nimport os, re, sys',
    '"""Render owner_questions_1208.md from the collected entries and the placement below.\n\n'
    'Numbers are frozen: numbers_round0.json holds the number each of the first 203 entries was given when the sheet was\n'
    'first rendered (8 December 2026), and NEW_IDS are numbered after them, so no number changes when an entry moves or\n'
    'one is added."""\nimport json, os, re, sys')

old_s2 = s[s.index('S2_INTRO = ('):s.index('S3_INTRO = (')]
new_s2 = '''S2_INTRO = (
    'The records tie 23 of these questions to the rebuild. The MAR11311 record says that Q-A blocks it ({mar.QA}) and '
    'that Q-B does if Q-A is answered (ii) or (iv) ({mar.QB}). {i21.scope} and {cyc.q8} ask what the rebuild waits '
    'for. {i21.R1_7} to {i21.R19} and {i21.C1} to {i21.C12} are the group 1 removals and the changed reactions of the '
    'item 21 record, which both options of {i21.scope} include; the record calls {i21.R8} "a finding the session needs '
    'before the rebuild". The other 42 are placed here by row 9.151 of `docs/open_decisions.md` (line 261) or held only '
    'on a condition. On MAR11311 the row records "**MAR11311 is read before it is ruled, and the rebuild waits for it** '
    '(the owner, 7 December 2026: "option c")", which places {mar.QAi_reading} to {mar.q29rel}. On the transmitter and '
    'calcium changes of step (3) it records "the rebuild waits for the pass and for the owner\\'s rulings on what it '
    'proposes (the owner, asked whether it waits for the pass alone or for their rulings too: "my rulings")", which '
    'places {i21.L1} to {i21.U1}, {i21.M1} to {i21.M4} and {i21.C13_14}. {i21.g23_27} to {i21.g23_47} are held only if '
    '{i21.scope} is answered "all 155", and {cyc.q1} to {cyc.q9} only if {cyc.q8} is answered that the v5 rebuild '
    'waits. `docs/status.md` (generated at `fee608e3`) lists 9.151 among the 58 rows waiting on the owner and names no '
    'gate of the v5 rebuild. The records say "the rebuild"; row 9.151 calls it "the v5 rebuild". Where a record states '
    'no block for a question by itself, the entry says why it is placed here.')

'''
s = s.replace(old_s2, new_s2)

rep("""    'committed.')""",
    """    'committed. Section 4.5 holds one notice that asks nothing and so has no number.')""")
rep("""    'answered, that part is put again as a later question of the same record, named in the entry. Two more '
    'questions are answered in part and stay above for their open part: {cmp.q2} and {iso.q2}.')""",
    """    'answered, that part is put again as a later question of the same record, named in the entry. Three more '
    'questions are answered in part and stay above for their open part: {cmp.q2}, {iso.q2} and {cmp.q3}.')""")

rep(" ('2', 'Blocks the v5 rebuild', S2_INTRO, [",
    " ('2', 'Placed with the v5 rebuild: 23 by their records, 42 by row 9.151 or on a condition', S2_INTRO, [")

rep("""   '({iso.c2} to {idc.q4}); the width""", """   '({iso.c2} to {idc.q4}, with {cmp.q3}); the width""")
rep("""    'iso.c2', 'cmp.q2', 'cmp.q7', 'pred.q1',""", """    'iso.c2', 'cmp.q2', 'cmp.q7', 'cmp.q3', 'pred.q1',""")

rep("""    'nax.display', 'gpx.q3']),""", """    'nax.display', 'gpx.q3', 'nax.salgado', 'nax.hiyama', 'nax.grob', 'nax.tremblay']),""")
rep("""    'idc.pages']),""", """    'idc.pages', 'cmp.lu2008', 'iso.kornhuber', 'pred.gado']),""")
rep("""   ['pl.persuades', 'pl.seeds', 'lv.q5', 'g1.q3', 'g2.q5', 'rc.lancet', 'rc.rowwording', 'g3.appendix']),
 ]),""",
    """   ['pl.persuades', 'pl.seeds', 'lv.q5', 'g1.q3', 'g2.q5', 'rc.lancet', 'rc.rowwording', 'g3.appendix']),
  ('4.5 A notice, not a question: one page read outside the reader', NOTICE_M1, []),
 ]),""")

rep("""  ('', '', ['i21.MAR03138', 'cmp.q1', 'cmp.q3', 'iso.q1', 'iso.q3']),""",
    """  ('', '', ['i21.MAR03138', 'cmp.q1', 'iso.q1', 'iso.q3']),""")

rep("""SECTIONS = [""",
"""NOTICE_M1 = (
    'The pH curation record passes this to the owner through the session. Section 13, minor finding M1 '
    '(`ph_optimum_curation_9135_2026-12-08.md`, lines 670-674): "**M1, the licence page read outside the reader.** '
    'Real, and already flagged in section 12. ... **For the session to tell the owner:** one page was read by a plain '
    'shell request and not through `experiments/read_public_page.py`; the UniProt licence does not rest on it." The '
    'record\\'s check names the page (`ph_optimum_curation_9135_2026-12-08.check.md`, lines 95-98): '
    '"`rest.uniprot.org/help/license` was read by a plain shell request after five HTTP 500 answers to the reader. The '
    'standing rule names `experiments/read_public_page.py`. The UniProt licence does not depend on it: the flat-file '
    'footer, read through the reader, already carries the sentence." The check (line 180) and the recheck (line 90) say '
    'that M1 and M2 are for the session to pass to the owner; M2, the UniProt release that rests on unsaved headers, is '
    'the subject of {cur.q10}.')

SECTIONS = [""")

rep("""           'the record\\'s reading, which it puts to the owner as question {cmp.q7}.',""",
    """           'the record\\'s reading, which it puts to the owner as question {cmp.q7}, so this question is answered only '
           'if the owner confirms that reading there.',""")
old_cmpq3 = s[s.index(" 'cmp.q3': 'Overtaken by row 9.135:"):s.index(" 'iso.q1': 'Answered as to the key")]
new_cmpq3 = ''' 'cmp.q3': 'Answered in part; moved here from section 5 on 8 December 2026, after the sheet\\'s check. Row 9.135: '
           'the fallback "replaces the compartment\\'s resting pH as its centre", and "**The learned optimum starts at '
           'the mean resting pH of the compartments the protein appears in** (the owner, 7 December 2026: "starting '
           'value: mean pH across compartments in which it appears")". So no compartment centre is left to pool or '
           'separate. Whether that mean pools the near-neutral compartments is not in the row; that part is open and '
           'is put above as the open part. The record\\'s reading that pooling "now bears on the starting value and not '
           'on a centre" is put to the owner as question {cmp.q7}.',
'''
s = s.replace(old_cmpq3, new_cmpq3)
rep(""" 'idc.criteria': 'A statement, not put as a question by its record; the question itself is {ctl.Q1}.',""",
    """ 'idc.criteria': 'A statement, not put as a question by its record; the question itself is {ctl.Q1}.',
 'nax.salgado': 'Question {nax.pdf} asks whether reading this paper from its author\\'s site was within the refusal '
                'rule.',
 'nax.tremblay': 'Section 7.3 of the record is question {nax.b}.',
 'pred.gado': 'Question {pred.b1} asks whether a quotation found only in the Consensus text may stay; question '
              '{pred.osti} asks what of the saved accepted manuscript is committed.',""")

rep("""# ---------------------------------------------------------------------------------------------------------------
# Section 6: questions asked by more than one record""",
"""# The part of a question that a recorded ruling left open, quoted from the record: (where, the record's words)
OPEN_PART = {
 'cmp.q3': ('the record\\'s dated note to its question 3, ph_optimum_compartment_tracking_2026-12-07.md, section 7, '
            'lines 771-774',
            'Whether that mean pools the near-neutral compartments is not in the row.'),
}

# ---------------------------------------------------------------------------------------------------------------
# Section 6: questions asked by more than one record""")

rep("""num = {}
n = 0
for _, _, _, groups in SECTIONS:
    for _, _, ids in groups:
        for i in ids:
            assert i in E, i
            assert i not in num, ('placed twice', i)
            n += 1; num[i] = n
missing = [e['id'] for e in entries if e['id'] not in num]
assert not missing, ('not placed', missing)""",
"""NEW_IDS = ['nax.salgado', 'nax.hiyama', 'nax.grob', 'nax.tremblay', 'cmp.lu2008', 'iso.kornhuber', 'pred.gado']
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
                                           set(placed) ^ set(num), set(num) ^ set(E))""")

rep("""def refs(s):
    s = re.sub(r'questions? (?=\\{)', '', s)
""",
"""def refs(s):
    s = re.sub(r'questions? (?=\\{)', '', s)
    s = re.sub(r'\\{([A-Za-z0-9_.]+)\\}, \\{([A-Za-z0-9_.]+)\\} and \\{([A-Za-z0-9_.]+)\\}',
               lambda m: f'Nos. {num[m.group(1)]}, {num[m.group(2)]} and {num[m.group(3)]}', s)
""")

rep("""    for para in e['question_verbatim'].split('\\n'):
        L.append('> ' + para)
    L.append('')
""",
"""    for para in e['question_verbatim'].split('\\n'):
        L.append('> ' + para)
    L.append('')
    if i in OPEN_PART:
        where, words = OPEN_PART[i]
        L += [f'Open part, put again as a question in the record\\'s words ({where}):', '', '> ' + words, '']
""")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
