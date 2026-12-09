import json,glob,sys
base='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/measurement_error_pass/'
recs={}
for d in ('method_comparison_pages','method_comparison_check_pages'):
    for f in glob.glob(base+d+'/*.txt'):
        try: j=json.load(open(f))
        except Exception: continue
        for r in j.get('resultList',{}).get('result',[]):
            k=r.get('pmid') or r.get('doi') or r.get('id')
            if k not in recs or len(json.dumps(r))>len(json.dumps(recs[k])): recs[k]=r
def show(r,abs_=False):
    ji=r.get('journalInfo',{})
    print(f"{r.get('pmid','-')}|{r.get('pmcid','-')}|{r.get('doi','-')}|{r.get('pubYear')}|{r.get('journalTitle') or ji.get('journal',{}).get('medlineAbbreviation')}|vol {r.get('journalVolume') or ji.get('volume')}({r.get('issue') or ji.get('issue')}):{r.get('pageInfo')}|{r.get('authorString')}|{r.get('title')}|src={r.get('source')}|pubTypes={r.get('pubTypeList',{}).get('pubType')}")
    if abs_: print('   ABS:',r.get('abstractText'))
if __name__=='__main__':
    ab='--abs' in sys.argv
    keys=[a for a in sys.argv[1:] if a!='--abs']
    for k in (keys or sorted(recs,key=str)):
        hit=[r for r in recs.values() if k in (r.get('pmid'),r.get('doi','').lower(),r.get('doi'))] if keys else [recs[k]]
        if not hit: print('NOREC',k)
        for r in hit: show(r,ab)
