import sys,re
kw=re.compile(r"(remain[s]? (unclear|unknown|poorly|elusive|largely|a challenge|challenging|to be|limited|open|difficult|incomplete)|poorly understood|not (yet )?(well )?(understood|known|been|possible|available|clear)|little is known|lack(s|ing)? |unknown|major challenge|key challenge|challenge[s]? |future (work|research|studies|direction)|limitation|unmet|gap[s]? |need(ed)? (for|to)|scarce|rarely|under-?(studied|recogni|diagnos|explored|represented)|has(n't| not) been|have not been|difficult to|unable to|cannot |open question|it is unclear|incomplete|bias)",re.I)
f=sys.argv[1]; extra=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 else None
t=open(f).read(); t=t.replace('\n',' ')
i=t.find('FULL TEXT'); 
sents=re.split(r'(?<=[.!?])\s+(?=[A-Z(])',t)
for n,s in enumerate(sents):
    if (extra.search(s) if extra else kw.search(s)) and len(s)<900: print(f"[{n}] {s.strip()}")
