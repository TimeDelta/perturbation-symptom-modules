import json,sys,os
P=sys.argv[1]
m={}
for line in open(sys.argv[2]):
    p,f=line.split()
    m[p]=f
out={}
for p,f in m.items():
    j=json.load(open(os.path.join(P,f)))
    meta=json.load(open(os.path.join(P,f+'.json')))
    rs=[r for r in j['resultList']['result'] if r.get('pmid')==p]
    r=rs[0]
    ji=r.get('journalInfo',{})
    au=[(a.get('lastName'),a.get('firstName'),a.get('initials'),a.get('collectiveName')) for a in r.get('authorList',{}).get('author',[])]
    out[p]=dict(file=f,address=meta['address'],hits=j['hitCount'],title=r.get('title'),authors=au,journal=ji.get('journal',{}).get('title'),iso=ji.get('journal',{}).get('isoabbreviation'),year=ji.get('yearOfPublication'),pubdate=ji.get('printPublicationDate'),epub=r.get('electronicPublicationDate'),first=r.get('firstPublicationDate'),volume=ji.get('volume'),issue=ji.get('issue'),pages=r.get('pageInfo'),doi=r.get('doi'),pmcid=r.get('pmcid'),lic=r.get('license'),oa=r.get('isOpenAccess'),pubtype=r.get('pubTypeList',{}).get('pubType'),comments=[ (c.get('type'),c.get('reference')) for c in r.get('commentCorrectionList',{}).get('commentCorrection',[]) if 'rrat' in c.get('type','') or 'etract' in c.get('type','') or 'orrect' in c.get('type','')])
json.dump(out,open(sys.argv[3],'w'),indent=1,ensure_ascii=False)
for p,o in out.items():
    print(p,o['file'],o['hits'],'|',o['title'],'|',o['journal'],'|',o['year'],o['volume'],o['issue'],o['pages'],o['doi'],o['pmcid'],o['lic'],o['oa'],o['pubtype'],o['comments'])
    print('   ','; '.join(f"{a[0]}, {a[1]} [{a[2]}]" if a[0] else f"COLLECTIVE {a[3]}" for a in o['authors']))
