import json,re,sys,glob,os,unicodedata
D,P=sys.argv[1],sys.argv[2]
s=open(D+'/p2_bib_settled.bib').read()
ents={}
for e in re.split(r'\n(?=@)',s)[1:]:
    k=re.match(r'@\w+\{([^,]+)',e).group(1)
    f=dict((m.group(1),m.group(2)) for m in re.finditer(r'^\s+(\w+)\s*=\s*\{(.*)\},?$',e,re.M))
    ents[f['pmid']]=(k,f)
files=dict(l.split() for l in open(D+'/pmid_files.txt'))
def detex(x):
    x=re.sub(r"\{\\'e\}",'é',x); x=re.sub(r'\{\\"a\}','ä',x); x=re.sub(r'\{\\"o\}','ö',x); x=re.sub(r'\{\\"u\}','ü',x)
    x=x.replace('\\&','&'); return re.sub(r'[{}]','',x)
def norm(t): return re.sub(r'<[^>]+>','',t).rstrip('.').strip()
for pmid,(k,f) in ents.items():
    fn=P+'/europepmc/'+files[pmid]
    j=json.load(open(fn)); rs=[r for r in j['resultList']['result'] if r.get('pmid')==pmid]
    if len(rs)!=1: print(k,'RECORDS',len(rs)); continue
    r=rs[0]; out=[]
    q=j['request']['queryString']
    au=[(a.get('lastName'),a.get('firstName') or a.get('initials')) for a in r['authorList']['author']]
    bau=[tuple(x.strip() for x in a.split(',',1)) for a in detex(f['author']).split(' and ')]
    if [tuple(a) for a in au]!=bau: out.append(('AUTH',len(au),len(bau),[ (a,b) for a,b in zip(au,bau) if tuple(a)!=b][:4]))
    if norm(r['title'])!=detex(f['title']): out.append(('TITLE',norm(r['title']),detex(f['title'])))
    ji=r.get('journalInfo',{})
    if ji.get('journal',{}).get('title','').lower()!=detex(f['journal']).lower(): out.append(('JOURNAL',ji.get('journal',{}).get('title'),f['journal']))
    if str(ji.get('yearOfPublication'))!=f['year'] or r.get('pubYear')!=f['year']: out.append(('YEAR',ji.get('yearOfPublication'),r.get('pubYear')))
    if ji.get('volume')!=f.get('volume'): out.append(('VOL',ji.get('volume')))
    if ji.get('issue')!=f.get('number'): out.append(('ISSUE',ji.get('issue'),f.get('number')))
    if r.get('pageInfo','').replace('-','--')!=f.get('pages'): out.append(('PAGES',r.get('pageInfo'),f.get('pages')))
    if r.get('doi')!=f['doi']: out.append(('DOI',r.get('doi'),f['doi']))
    if r.get('pmcid')!=f.get('pmcid'): out.append(('PMCID',r.get('pmcid'),f.get('pmcid')))
    lic=r.get('license'); oa=r.get('isOpenAccess'); n=f['note']
    m=re.search(r'Europe PMC licence field: (.*?); isOpenAccess (\w)',n)
    if not m or (m.group(1)!=(lic or 'none given')) or m.group(2)!=oa: out.append(('LIC',lic,oa,m and m.groups()))
    fnm=re.search(r'pages/europepmc/(\w+\.txt)',n)
    if fnm and fnm.group(1)!=files[pmid]: out.append(('FILE',fnm.group(1),files[pmid]))
    extra={x:r.get(x) for x in ('hasTextMinedTerms',) if 0}
    pt=r.get('pubTypeList',{}).get('pubType'); cc=r.get('commentCorrectionList')
    print(k,pmid,'q=',q,'| inPMC',r.get('inPMC'),'inEPMC',r.get('inEPMC'),'| pubTypes',pt,'| corr',[(c.get('type'),c.get('reference')) for c in cc['commentCorrection']] if cc else None)
    for o in out: print('    DIFF',o)
