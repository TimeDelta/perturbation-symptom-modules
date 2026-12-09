import sys, json, re, glob, os
T='/root/.claude/projects/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/tool-results/'
def load(f):
    s=open(f).read()
    if f.endswith('.json'):
        try: s='\n'.join(x.get('text','') for x in json.load(open(f)))
        except Exception: pass
    return s
files=sorted([f for f in glob.glob(T+'*') if 'Consensus' in f or f.endswith('.json')], key=os.path.getmtime, reverse=True)
n=int(sys.argv[1]); f=files[n-1]; s=load(f)
want=set(sys.argv[2:])
parts=re.split(r'\n(?=\[\d+\] \[)', s)
for p in parts:
    m=re.match(r'\[(\d+)\] \[(.*?)\]\(.*?\) \((.*?)\)\n',p,re.S)
    if not m: continue
    if m.group(1) in want: print(p[:6000]); print('=====')
    elif not want: print(m.group(1), '|', m.group(2)[:150], '|', m.group(3)[-170:])
