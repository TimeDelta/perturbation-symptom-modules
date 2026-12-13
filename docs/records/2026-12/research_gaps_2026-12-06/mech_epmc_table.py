import json,glob,sys
O=sys.argv[1]
for f in sorted(glob.glob(O+'/*.txt')):
    if f.endswith('log.txt'): continue
    try: j=json.load(open(f))
    except Exception as e: print(f,'unparsed'); continue
    q=j['request']['queryString']
    rs=j.get('resultList',{}).get('result',[])
    if not rs: print(q,'| NO HIT'); continue
    for r in rs:
        ji=r.get('journalInfo',{})
        print(q.replace('DOI:','').strip('"'),'|',r.get('source'),r.get('pmid','-'),r.get('pmcid','-'),'|OA',r.get('isOpenAccess'),'|',ji.get('journal',{}).get('medlineAbbreviation','-'),r.get('pubYear'),'|',r.get('title','')[:90],'|',r.get('pubTypeList',{}).get('pubType'))
