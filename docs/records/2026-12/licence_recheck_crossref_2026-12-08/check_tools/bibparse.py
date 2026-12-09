import re,json,sys
def parse(path):
    txt=open(path,encoding='utf-8').read()
    lines=txt.split('\n')
    entries=[];cur=None
    for i,l in enumerate(lines,1):
        m=re.match(r'\s*@(\w+)\s*\{\s*([^,\s]+)\s*,',l)
        if m:
            cur={'key':m.group(2),'type':m.group(1),'start':i,'fields':{},'field_lines':{}}
            entries.append(cur); continue
        if cur is None: continue
        m=re.match(r'\s*(\w+)\s*=\s*',l)
        if m:
            f=m.group(1).lower(); cur['fields'][f]=l[m.end():]; cur['field_lines'][f]=i; cur['_last']=f
        elif '_last' in cur:
            cur['fields'][cur['_last']]+=' '+l.strip()
    for e in entries:
        e.pop('_last',None)
        for k in list(e['fields']):
            e['fields'][k]=e['fields'][k].strip().rstrip(',').strip()
    return entries
if __name__=='__main__':
    for p in sys.argv[1:]:
        for e in parse(p): print(p,e['start'],e['key'],e['fields'].get('doi','-'))
