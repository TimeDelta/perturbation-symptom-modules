"""Round 1 corrections (8 December 2026) to entries held in the g2 collator's JSON (g2_work/structured_output.json),
which is left as the collator wrote it. Each correction restores an emphasis mark the collected quotation dropped, so
that the quotation matches its record character for character (critic.md section 2, and No. 174 found by
fix_round1_work/tools/check_quotes.py). Each old text must occur exactly once in its field."""

QUOTE_FIXES = {
    'i21.scope': [('"One question the session must put, not this pass: whether',
                   '"**One question the session must put, not this pass:** whether')],
    'i21.L1': [('"Question L1 for the owner (a revision of the transmitter list is the owner\'s): should',
                '"**Question L1 for the owner (a revision of the transmitter list is the owner\'s):** should')],
    'i21.U1': [('"Question U1 for the owner (new): for the reactions',
                '"**Question U1 for the owner (new):** for the reactions')],
    'i21.R1_7': [('"Options, the same for each of MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314 and '
                  'MAR01396 (each',
                  '"**Options, the same for each of MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314 and '
                  'MAR01396** (each')],
    'i21.R9_10add': [('"A further option for R9 and R10 (section 12), put to the owner: (iv)',
                      '"**A further option for R9 and R10 (section 12), put to the owner:** (iv)')],
    'i21.R17': [('No ruling of the owner on main covers', 'No ruling of the owner on `main` covers')],
    'i21.reactome': [('"For the owner to open: `https://reactome.org/license`.',
                      '"**For the owner to open:** `https://reactome.org/license`.')],
    'i21.vgat': [('glycine rests on upstream alone;', 'glycine **rests on upstream alone**;')],
    'i21.wang': [('"Wang et al. 2016\'s full text is closed to the reader. `https',
                  '"**Wang et al. 2016\'s full text is closed to the reader.** `https')],
}


def apply(by_id):
    for i, fixes in QUOTE_FIXES.items():
        q = by_id[i]['question_verbatim']
        for old, new in fixes:
            assert q.count(old) == 1, (i, old, q.count(old))
            q = q.replace(old, new)
        by_id[i]['question_verbatim'] = q
