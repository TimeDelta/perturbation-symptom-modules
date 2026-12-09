import json, re
E=json.load(open('entries.json'))
lic = re.compile(r"licen[cs]|copyright|rights reserved|\btdm\b|text[- ]and[- ]data[- ]mining|text[- ]mining|creative commons|\bcc[ -]by|\bcc0\b|isopenaccess|open[- ]access|\bterms\b|redistribut|permission|reuse|re-use|quotation only|short quotation|all rights", re.I)
neg = re.compile(r"unverified|not verified|not yet verified|not been verified|not established|unknown|owed|not read|no licen|holds no|\btdm\b|text[- ]and[- ]data|text[- ]mining|not stated|states no|no creative commons|not open|isopenaccess n|rights reserved|not_available|not checked|could not|cannot|undetermined|unconfirmed|pending|later|recheck|re-check|to be verified|verif|no licence|none|not given|gives no|no statement|not found|not available|refus|403|not requested|subscription|paywall|unread|not confirmed|open question|until", re.I)
out=[]
for e in E:
    n=e['fields'].get('note','')
    flat=re.sub(r'\s+',' ',n)
    if not lic.search(flat): continue
    ss=re.split(r'(?<=[.;])\s+(?=[A-Z("])', flat)
    ls=[s for s in ss if lic.search(s)]
    negs=[s for s in ls if neg.search(s)]
    out.append(dict(file=e['file'].split('/')[-1],key=e['key'],line=e['line'],noteline=e['fieldlines']['note'],doi=e['fields'].get('doi','').strip().lower(),pmid=e['fields'].get('pmid','').strip(),pmcid=e['fields'].get('pmcid','').strip(),lic=ls,neg=bool(negs)))
json.dump(out,open('licsents.json','w'),indent=0)
print(len(out), sum(o['neg'] for o in out))
import collections
print(collections.Counter(o['file'] for o in out if not o['neg']))
