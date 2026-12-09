import sys,re,html
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t2=re.sub(r'<[^>]+>','',t); t2=html.unescape(t2); t2=re.sub(r'\s+',' ',t2)
for q in sys.argv[2:]:
    qn=re.sub(r'\s+',' ',q)
    i=t2.find(qn)
    print('FOUND' if i>=0 else 'MISSING', '|', q[:70], '|', (t2[max(0,i-250):i+len(qn)+250] if i>=0 else ''))
    print()
