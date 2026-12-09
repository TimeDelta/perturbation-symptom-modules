import json,sys,glob,os
D=os.path.dirname(os.path.abspath(__file__))+'/pages'
want=set(sys.argv[2:]); n=int(sys.argv[1])
for f in sorted(glob.glob(D+'/*.txt')):
    try: j=json.load(open(f))
    except Exception: continue
    for r in j.get('resultList',{}).get('result',[]):
        if want and r.get('pmid') not in want: continue
        print(f"## PMID {r.get('pmid')} | {r.get('authorString','')[:90]} | {r.get('journalInfo',{}).get('journal',{}).get('isoabbreviation')} {r.get('journalInfo',{}).get('yearOfPublication')};{r.get('journalInfo',{}).get('volume')}({r.get('journalInfo',{}).get('issue')}):{r.get('pageInfo')} | doi {r.get('doi')} | {r.get('pmcid')} OA={r.get('isOpenAccess')} | types {r.get('pubTypeList',{}).get('pubType')} | file {os.path.basename(f)}")
        print(r.get('title')); print((r.get('abstractText') or '')[:n]); print()
