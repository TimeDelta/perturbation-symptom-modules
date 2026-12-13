import json, re
E=json.load(open('entries.json')); C=json.load(open('comments.json'))
pat = re.compile(r"licen[cs]|copyright|rights reserved|\btdm\b|text[- ]and[- ]data[- ]mining|text[- ]mining|creative commons|\bcc[ -]by|\bcc0\b|isopenaccess|open[- ]access|\bterms\b|redistribut|permission|reuse|re-use|quotation only|short quotation|unverified|not verified|not yet verified|owed|all rights", re.I)
hits=[]; nohit=0
for e in E:
    found=False
    for fname,val in e['fields'].items():
        if fname in ('doi','pmid','author','title','journal','year','volume','pages','number','url','eprint','publisher','booktitle','isbn','issn','month','pmcid','address','editor','series','edition','institution','type','howpublished','organization','school','chapter','archiveprefix','primaryclass','urldate','keywords'):
            if fname=='title' or fname=='journal': continue
            continue
        if pat.search(val):
            found=True
            hits.append(dict(file=e['file'],key=e['key'],field=fname,line=e['fieldlines'][fname]))
    if not found: nohit+=1
print(len(hits),"field hits;", nohit,"entries without licence wording in non-bibliographic fields")
from collections import Counter
print(Counter(h['field'] for h in hits))
print(Counter(h['file'] for h in hits))
ch=[c for c in C if pat.search(c['text'])]
print(len(ch),"comment hits")
for c in ch: print(c['file'].split('/')[-1], c['line'], c['text'][:200])
# fields present overall
fc=Counter(f for e in E for f in e['fields'])
print(fc)
json.dump(hits,open('hits.json','w'))
