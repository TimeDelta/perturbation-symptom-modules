# converts the Europe PMC fullTextXML answers saved by read_public_page.py into plain text named <PMCID>.txt
import re,os,html
O=os.path.dirname(os.path.abspath(__file__))+'/epmc_ft/'
for l in open(O+'log.txt'):
    if ' OK ' not in l: continue
    pmc=l.split()[0]; f=re.search(r'"saved_as": "([^"]+)"',l).group(1)
    if os.path.exists(O+'../'+pmc+'.txt'): continue
    x=open(f).read()
    x=re.sub(r'<ref-list>.*?</ref-list>','',x,flags=re.S)
    x=re.sub(r'<(title|p|sec|abstract|caption)[ >]',lambda m:'\n'+m.group(0),x)
    t=html.unescape(re.sub(r'<[^>]+>','',x)); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    open(O+'../'+pmc+'.txt','w').write(f'SOURCE: Europe PMC REST fullTextXML, read 6 December 2026 with experiments/read_public_page.py; raw answer epmc_ft/{os.path.basename(f)}\nFULL TEXT\n'+t)
    print(pmc,len(t))
