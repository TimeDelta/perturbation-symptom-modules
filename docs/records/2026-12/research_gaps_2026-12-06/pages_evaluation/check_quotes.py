# checks that every quoted string of 30+ characters in the report occurs in a saved source (whitespace, quote and dash forms normalised)
import re,glob,json,sys,unicodedata
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/'
R='/home/user/perturbation-symptom-modules/'
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('–','-').replace('—','-').replace('−','-')
    s=re.sub(r'\[\d+(?:[-,–]\s*\d+)*\]','',s)
    return re.sub(r'[\s`*]+',' ',s).lower()
src=''
for f in glob.glob(G+'pages_evaluation/*.txt')+glob.glob(G+'pages_genetic/*.txt')+glob.glob(G+'pages_evaluation/*.json')+[G+'profile.md',R+'configs/registered_rules.json',R+'docs/preregistration.md',R+'docs/open_decisions.md',R+'docs/study_sheet.md',R+'docs/research_summary.md',R+'CLAUDE.md',G+'lens_evaluation.progress.md']:
    try: x=open(f).read()
    except Exception: continue
    if f.endswith('.json') and 'registered_rules' not in f:
        x=x.replace('\\n',' ').replace('\\"','"')
    src+=' '+x
src=norm(src)
rep=open(G+(sys.argv[1] if len(sys.argv)>1 else 'lens_evaluation.md')).read()
segs=rep.replace('\n',' ').split('"'); qs=[s for s in segs[1::2] if len(s)>=int(sys.argv[2]) ] if len(sys.argv)>2 else [s for s in segs[1::2] if len(s)>=18]
bad=0
for q in qs:
    parts=[x for x in re.split(r'\s*\.\.\.\s*',q) if len(x)>12]
    for part in parts:
        if norm(part).strip(' .,;') not in src:
            bad+=1; print('NOT FOUND:',part[:160])
print(len(qs),'quotes checked,',bad,'parts not found')
