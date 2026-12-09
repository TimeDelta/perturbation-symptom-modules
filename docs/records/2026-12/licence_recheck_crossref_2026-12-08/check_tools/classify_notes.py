import json,re,collections
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208'
E=json.load(open(D+'/check_tools/all_bib_entries.json'))
cov=json.load(open(D+'/check_tools/covered.json'))
dd=set(json.load(open(D+'/check_tools/draft_dois.json')))
# entry spans
byfile=collections.defaultdict(list)
for e in E: byfile[e['file']].append(e)
for f,es in byfile.items():
    es.sort(key=lambda e:e['line'])
    n=len(open(f,encoding='utf-8',errors='replace').read().split('\n'))
    for i,e in enumerate(es):
        e['end']=(es[i+1]['line']-1) if i+1<len(es) else n
R={
 'tdm':r'\btdm\b|text[- ]?(and[- ]data[- ])?mining (licen|only)|text-mining licen',
 'no_crossref':r'Crossref[^.;]{0,80}(no licen|gives? none|has no licen|carr(y|ies) no|registers no|holds no)|no licen[cs]e field|neither[^.;]{0,40}Crossref',
 'epmc_field':r'Europe \{?PMC\}?(\'s)? licen[cs]e field|license:? cc|licen[cs]e field:? cc|per Europe \{?PMC|Europe \{?PMC\}? gives license|licence cc by',
 'oa_flag':r'isOpenAccess:? ?\{?N\b|not open access|isOpenAccess \{N\}',
 'copyright_only':r'copyright tool|copyright record|copyright statement|[Aa]ll rights reserved|Copyright ©|\(c\) \d{4}',
 'unverified':r'unverified|not verified|not yet verified|not read as prose|not established|no open licen|no licen[cs]e (found|stated|given)|states? no (reuse )?licen|licen[cs]e (was )?not (read|verified|checked)|not a (licen[cs]e )?sentence|Crossref.s record only|metadata and not a licen',
 'verified':r'licen[cs]e sentence|licen[cs]e,? read|licen[cs]e element|licensed under a Creative|distributed under the terms|is licensed under|open access article under|licen[cs]e:? \*\*?CC|LICENCE:? CC|verified',
}
RX={k:re.compile(v,re.I) for k,v in R.items()}
lic=re.compile(r'licen[cs]|rights reserved|copyright|open access|isOpenAccess|CC[- ]BY|creative commons|\btdm\b',re.I)
out=[]
for e in E:
    s=set(cov.get(e['file'],[]))
    covered=any(e['line']<=x<=e['end'] for x in s)
    note=e['note']
    tags=[k for k,r in RX.items() if r.search(note)]
    haslic=bool(lic.search(note))
    out.append(dict(e,covered=covered,tags=tags,haslic=haslic,in_draft=(e['doi'] in dd) if e['doi'] else None))
json.dump(out,open(D+'/check_tools/notes_classified.json','w'))
c=collections.Counter()
for o in out:
    st='covered' if o['covered'] else 'uncovered'
    kind='nolic' if not o['haslic'] else ('neg' if set(o['tags'])-{'verified'} else ('verified' if 'verified' in o['tags'] else 'other'))
    c[(st,kind)]+=1
for k,v in sorted(c.items()): print(k,v)
