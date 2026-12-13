import json,sys
j=json.load(open(sys.argv[1])); n=int(sys.argv[2]); want=set(sys.argv[3:])
for a in j['articles']:
    i=a['identifiers']
    if want and i.get('pmid') not in want: continue
    au=a.get('authors',[])
    print('## PMID',i.get('pmid'),'|',i.get('pmc'),'|',i.get('doi'),'|',', '.join(x.get('last_name','')+' '+x.get('initials','') for x in au[:4]),('et al.' if len(au)>4 else ''),'|',a['journal']['iso_abbreviation'],a['publication_date'].get('year'),a.get('citation'),'|',a.get('article_types'))
    print(a['title']); print((a.get('abstract') or '')[:n]); print()
