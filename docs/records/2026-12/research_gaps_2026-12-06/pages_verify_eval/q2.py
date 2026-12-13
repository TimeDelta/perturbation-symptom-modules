import re,unicodedata,sys,glob,html
def norm(s):
    s=html.unescape(re.sub(r'<[^>]+>','',s))
    s=unicodedata.normalize('NFKC',s)
    for a,b in [('’',"'"),('‘',"'"),('“','"'),('”','"'),('–','-'),('—','-'),('−','-')]: s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).lower()
qs=open(sys.argv[1]).read().strip().split('\n')
t=' '.join(norm(open(f,errors='replace').read()) for f in sys.argv[2:])
for q in qs:
    i=t.find(norm(q)); print('OK  ' if i>=0 else 'MISS', q[:90])
    if i>=0 and len(q)<60: print('   CTX:',t[max(0,i-250):i+250])
