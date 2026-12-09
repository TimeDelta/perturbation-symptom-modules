import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)
rep("""out.append(
    f'Compiled on 8 December 2026. This sheet holds the {len(entries)} questions that the {len(recs)} Fable research '
    'records of 7 and 8 December 2026, filed on `main` in commit `fee608e3` under `docs/records/2026-12/`, put to '
    'the owner or leave to the owner. Each question is quoted as its record words it (some quotations drop the '
    'record\\'s bold marks); nothing is reworded, merged or answered here. Numbers run across the sheet, so an answer '
    f'can name a number. Section 2 holds the {counts["2"]} questions the v5 rebuild waits on or may wait on, section '
    f'3 the {counts["3"]} that block a decision or a build, section 4 the {counts["4"]} that block nothing named '
    f'and section 5 the {counts["5"]} that a recorded ruling already answers. Section 6 lists, by number, the '
    'questions that more than one record asks. Placement rests on what each record says waits on its question and '
    'on the decision rows of `docs/open_decisions.md` read at `a7c4d4f8`; where this sheet adds a reason or a '
    'ruling, the entry carries it as a note.')
out.append('')""",
"""out.append(
    f'Compiled on 8 December 2026 and corrected the same day after a check of the sheet. This sheet holds the '
    f'{len(entries)} questions that the {len(recs)} Fable research records of 7 and 8 December 2026, filed on `main` '
    'in commit `fee608e3` under `docs/records/2026-12/`, put to the owner or leave to the owner. Each question is '
    'quoted as its record words it, emphasis marks included; nothing is reworded, merged or answered here. Where the '
    'sheet names the section and lines of a quoted passage, that label stands outside the quotation marks. Numbers '
    f'run across the sheet, so an answer can name a number. Section 2 holds {counts["2"]} questions placed with the '
    f'v5 rebuild: the records tie {len(S2_BY_RECORDS)} to it, and row 9.151 or an open condition places the other '
    f'{counts["2"] - len(S2_BY_RECORDS)}. Section 3 holds the {counts["3"]} that block a decision or a build, section '
    f'4 the {counts["4"]} that block nothing named (with one notice that asks nothing) and section 5 the '
    f'{counts["5"]} that a recorded ruling already answers. Section 6 lists, by number, the questions that more than '
    'one record asks. Placement rests on what each record says waits on its question and on the decision rows of '
    '`docs/open_decisions.md` read at `a7c4d4f8`; where this sheet adds a reason or a ruling, the entry carries it as '
    'a note.')
out.append('')
out.append(
    f'Nos. {num[NEW_IDS[0]]} to {num[NEW_IDS[-1]]} were added after that check, at the end of sections 4.1 and 4.3, '
    f'and No. {num["cmp.q3"]} moved from section 5 to section 3.4, being answered only in part. No number given '
    'before the check has changed.')
out.append('')
out.append(
    'Line numbers are those of the records as filed in `fee608e3`. The item 21 record has since gained a dated note '
    'of 9 lines after its line 795 (commit `523e7cd9`; `main` is at `df43906c`), so a line of that record that the '
    'sheet gives after 795 is 9 lines further down in the current file: the sheet\\'s line 891 is line 900 there.')
out.append('')""")

# the 23 section 2 questions the records tie to the rebuild, checked against the title and opening
rep("""def refs(s):""",
"""S2_BY_RECORDS = (['i21.scope', 'cyc.q8', 'mar.QA', 'mar.QB'] +
                 ['i21.R1_7', 'i21.R8', 'i21.R9', 'i21.R10', 'i21.R9_10add', 'i21.R11_14', 'i21.R15', 'i21.R16',
                  'i21.R17', 'i21.R18', 'i21.R19'] +
                 ['i21.C1', 'i21.C2_5', 'i21.C6', 'i21.C7', 'i21.C8', 'i21.C9_10', 'i21.C11', 'i21.C12'])
S2_IDS = [i for _, _, ids in SECTIONS[0][3] for i in ids]
assert set(S2_BY_RECORDS) <= set(S2_IDS) and len(set(S2_BY_RECORDS)) == 23 and len(S2_IDS) == 65
assert '23 by their records, 42 by row 9.151' in SECTIONS[0][1] and 'tie 23 of these' in S2_INTRO
assert sorted(num[i] for i in S2_BY_RECORDS) == [1, 2, 3, 9] + list(range(13, 24)) + list(range(28, 36))

def refs(s):""")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
