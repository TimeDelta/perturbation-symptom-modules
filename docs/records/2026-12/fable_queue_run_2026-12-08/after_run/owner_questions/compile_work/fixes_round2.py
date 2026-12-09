"""Round 2 corrections (8 December 2026) to entries held in the g2 collator's JSON (g2_work/structured_output.json),
applied after fixes_round1.py; the JSON stays as the collator wrote it. Line numbers are those of the item 21 record
as filed in `fee608e3`. Each old text must occur exactly once in its field.

- i21.M3, i21.M4, i21.C12: restore the record's emphasis marks (fix_verify_round1.md, finding 1). C12's quotation
  runs over lines 1042-1043 and ends with the colon and the closing italic mark.
- i21.wang: the sheet's cut ("...") is replaced by two quotations, each with its lines, so that no question block
  holds a cut of this sheet (fix_verify_round1.md, minor point on elision marks).
- i21.R17: the quoted sentence is on line 291 (fix_verify_round1.md, line details)."""

QUOTE_FIXES = {
    'i21.M3': [('line 444: "Question M3 for the owner."', 'line 444: "**Question M3 for the owner.**"')],
    'i21.M4': [('line 489: "Question M4 for the owner (options, not chosen)."',
                'line 489: "**Question M4 for the owner (options, not chosen).**"')],
    'i21.C12': [('Section 13.9 (line 1042): "Options (C12, one answer for the five unless the owner splits them)"',
                 'Section 13.9 (lines 1042-1043): "*Options (C12, one answer for the five unless the owner splits '
                 'them):*"')],
    'i21.wang': [('Section 18 (lines 1767-1771): "**Wang et al. 2016\'s full text is closed to the reader.** '
                  '`https://www.cell.com/cell/fulltext/S0092-8674(16)30496-2` was requested on 8 December 2026 (03:31 '
                  'UTC) and refused by the site\'s robots file; the refusal is respected. ... If the owner wants the '
                  'full text read, the address above is the one to open."',
                  'Section 18 (lines 1767-1768): "**Wang et al. 2016\'s full text is closed to the reader.** '
                  '`https://www.cell.com/cell/fulltext/S0092-8674(16)30496-2` was requested on 8 December 2026 (03:31 '
                  'UTC) and refused by the site\'s robots file; the refusal is respected." Line 1771: "If the owner '
                  'wants the full text read, the address above is the one to open."')],
    'i21.R17': [('Section 3.6 (lines 290-291): "No ruling', 'Section 3.6 (line 291): "No ruling')],
}


def apply(by_id):
    for i, fixes in QUOTE_FIXES.items():
        q = by_id[i]['question_verbatim']
        for old, new in fixes:
            assert q.count(old) == 1, (i, old, q.count(old))
            q = q.replace(old, new)
        by_id[i]['question_verbatim'] = q
