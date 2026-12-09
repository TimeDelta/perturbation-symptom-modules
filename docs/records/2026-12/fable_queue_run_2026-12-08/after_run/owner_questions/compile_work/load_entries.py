"""Load the collected owner questions: 111 from the e_g*.txt files written by the compiler, 92 from the structured
JSON of groups g2 and g9 already on disk, and 7 from e_fix1.txt (added on 8 December 2026 after critic.md found them
not carried). Each entry gets a stable id. fixes_round1.py and fixes_round2.py correct some g2 quotations (emphasis
marks, a cut split into labelled parts, a line number), in that order."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixes_round1
import fixes_round2

HERE = os.path.dirname(os.path.abspath(__file__))
OQ = os.path.dirname(HERE)
KEYS = ['id', 'record', 'label', 'location', 'question_verbatim', 'context', 'record_recommendation',
        'options', 'blocks', 'blocks_v5_rebuild', 'superseded_or_answered']

def parse_txt(path):
    out = []
    for chunk in open(path, encoding='utf-8').read().split('@@ENTRY')[1:]:
        e = {'options': []}
        in_opts = False
        for line in chunk.strip('\n').split('\n'):
            if in_opts and line.startswith('- '):
                e['options'].append(line[2:]); continue
            key, sep, val = line.partition(':')
            if key in KEYS and sep:
                in_opts = (key == 'options')
                if key != 'options':
                    e[key] = val[1:] if val.startswith(' ') else val
            else:
                raise ValueError(f'{path}: unparsed line {line[:80]!r}')
        missing = [k for k in KEYS if k not in e]
        if missing: raise ValueError(f'{path}: {e.get("id")} missing {missing}')
        out.append(e)
    return out

G2_IDS = ['i21.L1', 'i21.balanine', 'i21.R1_7', 'i21.R8', 'i21.R9', 'i21.R10', 'i21.R9_10add', 'i21.R11_14',
          'i21.R15', 'i21.R16', 'i21.R17', 'i21.R18', 'i21.R19', 'i21.M1', 'i21.M2', 'i21.M3', 'i21.M4',
          'i21.C1', 'i21.C2_5', 'i21.C6', 'i21.C6b', 'i21.C7', 'i21.C8', 'i21.C9_10', 'i21.C11', 'i21.C12',
          'i21.C13_14'] + [f'i21.g23_{k}' for k in range(27, 48)] + [
          'i21.MAR03138', 'i21.U1', 'i21.scope', 'i21.reactome', 'i21.vgat', 'i21.wang']
G9_IDS = [f'g1.q{k}' for k in range(1, 6)] + [f'g2.q{k}' for k in range(1, 6)] + \
         [f'g3.q{k}' for k in range(1, 14)] + ['g3.grade', 'g3.options', 'g3.weight', 'g3.classrow',
         'g3.appendix', 'rc.waiver', 'rc.grade', 'rc.P10', 'rc.huhn', 'rc.lancet', 'rc.nih', 'rc.rowwording',
         'rc.modfree', 'rc.q13', 'rc.q5']

def load():
    entries = []
    for name in ['e_g1.txt', 'e_g3.txt', 'e_g4.txt', 'e_g5.txt', 'e_g6.txt', 'e_g7.txt', 'e_g8.txt', 'e_fix1.txt']:
        entries += parse_txt(os.path.join(HERE, name))
    for path, ids in [(os.path.join(OQ, 'g2_work', 'structured_output.json'), G2_IDS),
                      (os.path.join(OQ, 'g9_tools', 'structured_output.json'), G9_IDS)]:
        qs = json.load(open(path, encoding='utf-8'))['questions']
        assert len(qs) == len(ids), (path, len(qs), len(ids))
        for i, q in zip(ids, qs):
            e = dict(q); e['id'] = i; entries.append(e)
    by_id = {}
    for e in entries:
        assert e['id'] not in by_id, e['id']
        by_id[e['id']] = e
    fixes_round1.apply(by_id)
    fixes_round2.apply(by_id)
    return entries, by_id

if __name__ == '__main__':
    entries, by_id = load()
    from collections import Counter
    print(len(entries))
    for r, n in Counter(e['record'] for e in entries).items(): print(n, r)
