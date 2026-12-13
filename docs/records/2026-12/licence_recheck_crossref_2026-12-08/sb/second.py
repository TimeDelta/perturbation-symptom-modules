import json,re
root = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
rows=json.load(open('rows0.json')); E=json.load(open('entries.json'))
ent={(e['file'],e['key']):e for e in E}
docs={'docs/label_source_review.md':open(root+'docs/label_source_review.md',encoding='utf-8').read().split('\n'),
      'docs/data_sources.md':open(root+'docs/data_sources.md',encoding='utf-8').read().split('\n')}
hits={}
seen=set()
for r in rows:
    e=ent[(r['file'],r['key'])]
    doi=e['fields'].get('doi','').strip().lower().replace('\\_','_')
    pmid=e['fields'].get('pmid','').strip()
    k=(doi,pmid,r['key'])
    if k in seen: continue
    seen.add(k)
    for d,lines in docs.items():
        for i,l in enumerate(lines,1):
            ll=l.lower()
            ok=False
            if doi and doi in ll: ok='doi'
            elif pmid and re.search(r'(?<![\d.\-/])'+re.escape(pmid)+r'(?![\d.\-])', l): ok='pmid'
            elif re.search(r'\b'+re.escape(r['key'])+r'\b', l): ok='key'
            if ok:
                hits.setdefault(r['key'],[]).append((d,i,ok,l[:300]))
json.dump(hits,open('second_hits.json','w'),indent=0)
print(len(hits))
for k,v in hits.items():
    print('##',k)
    for d,i,ok,l in v[:6]: print('   ',d.split('/')[-1],i,ok,'::',l[:220])
