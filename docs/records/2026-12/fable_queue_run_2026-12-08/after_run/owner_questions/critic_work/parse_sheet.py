"""Parse owner_questions_1208.md into entries (independent of the compiler's own scripts)."""
import re, json, sys, os
OQ = '/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions'
def parse():
    lines = open(os.path.join(OQ, 'owner_questions_1208.md'), encoding='utf-8').read().split('\n')
    entries = []; sec = sub = None; cur = None
    for i, l in enumerate(lines, 1):
        m = re.match(r'^## (\d)\.', l)
        if m: sec = m.group(1); sub = None
        m = re.match(r'^### (\d\.\d+)', l)
        if m: sub = m.group(1)
        m = re.match(r'^#### (\d+)\. (.*)$', l)
        if m:
            cur = {'no': int(m.group(1)), 'head': m.group(2), 'sec': sec, 'sub': sub, 'line': i, 'body': []}
            entries.append(cur); continue
        if l.startswith('### ') or l.startswith('## '):
            cur = None; continue
        if cur is not None: cur['body'].append(l)
    for e in entries:
        b = '\n'.join(e['body'])
        m = re.search(r'Record: `([^`]+)`\. Where: (.*)', b); e['record'] = m.group(1) if m else None; e['where'] = m.group(2) if m else ''
        q = [x[2:] if x.startswith('> ') else x[1:] for x in e['body'] if x.startswith('>')]
        e['quote'] = '\n'.join(q)
        def field(name):
            m = re.search(r'- \*\*' + re.escape(name) + r':\*\* (.*)', b)
            return m.group(1) if m else ''
        e['waits'] = field('What waits on it'); e['since'] = field('Since it was asked'); e['note'] = field('Note for this sheet')
        e['rec'] = field("The record's recommendation")
        e['text'] = b
    return entries
if __name__ == '__main__':
    es = parse()
    print(len(es))
    from collections import Counter
    print(Counter(e['sec'] for e in es)); print(Counter(e['record'] for e in es))
    json.dump(es, open(os.path.join(OQ, 'critic_work', 'sheet_entries.json'), 'w'), indent=1)
