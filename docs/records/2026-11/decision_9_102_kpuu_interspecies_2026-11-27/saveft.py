import json,sys
j=json.load(open(sys.argv[1])); 
for a in j['articles']:
    pmc=a['identifiers']['pmcid']; out=sys.argv[2]+'/fulltext_'+pmc+'.txt'
    open(out,'w').write('# '+a.get('title','')+'\n# '+json.dumps(a['identifiers'])+'\n# read via PubMed connector full-text tool, 27 Nov 2026 (restarted Fable pass)\n# licence fields: '+json.dumps({k:v for k,v in a.items() if 'licen' in k.lower() or 'copyright' in k.lower()})+'\n\n'+a.get('full_text',''))
    print(out,len(a.get('full_text','')), [k for k in a.keys()])
