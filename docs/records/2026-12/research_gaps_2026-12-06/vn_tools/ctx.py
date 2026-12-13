import sys,re,unicodedata,html
def norm(s):
    s=html.unescape(unicodedata.normalize('NFKC',s)); s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'[‘’“”"\'`]','',s); s=re.sub(r'[‐-―-]','-',s)
    return re.sub(r'\s+',' ',s)
t=norm(open(sys.argv[1],errors='replace').read()); w=int(sys.argv[2])
for q in sys.argv[3:]:
    i=t.lower().find(norm(q).lower())
    print('##',q[:50],'->', 'MISS' if i<0 else t[max(0,i-w):i+len(q)+w],'\n')
