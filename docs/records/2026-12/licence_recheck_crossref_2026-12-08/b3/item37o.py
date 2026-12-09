import re
R="/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
F="docs/records/2026-12/item37o_vesicle_lumen_ph_2026-12-06.md"
K="dated_record"
lines=open(R+F).read().split("\n")
rows={}
for i in range(880,960):
    l=lines[i-1]
    if l.startswith("| ") and not l.startswith("| Key") and not l.startswith("|---"):
        c=[x.strip() for x in l.strip("|").split("|")]
        if len(c)<5: continue
        key,work,pmid,doi,held=c[:5]
        m=re.search(r'\[(10\.[^\]]+)\]',doi)
        rows[key]=dict(work=work,pmid=pmid,doi=(m.group(1).lower() if m else ""),held=held,line=i)
WORK_YR=lambda k: rows[k]["work"]
VER={"pejler2017acidic":"CC BY 4.0","hu2024ion":"CC BY 4.0","pizzi2025robust":"CC BY","zhao2019phluorin":"CC BY","toledo2023condensation":"CC BY-NC-ND 4.0","linders2022fluorescence":"non-commercial with no adaptations"}
def p(line,k,state,cls,second=""):
    r=rows[k]
    yr=re.search(r'(\d{4})',k).group(1)
    w=r["work"] if re.search(r'\d{4}',r["work"]) else r["work"]+" "+yr
    return dict(path=F,line=line,work=w,doi=r["doi"],pmid=r["pmid"],kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
def d(line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
L=[]
for k,v in VER.items():
    L.append(p(848,k,f'"The gaps pass read the licence sentence in the XML of each open full text it used" ({v})',"verified_already"))
for k in rows:
    if k in VER: continue
    L.append(p(849,k,'"No licence was read for the other works or for Reactome in this pass."',"unverified"))
L.append(d(849,"Reactome (pathway data)",'"No licence was read for the other works or for Reactome in this pass."',"unverified","data_sources.md row 69: CC0 by name"))
L.append(d(850,"BioNumbers (entries 115761 etc.)",'"BioNumbers\' licence stays unverified, as the module\'s docstring records."',"unverified"))
L.append(p(851,"johnson1978internal",'"Europe PMC\'s metadata marks the two platelet papers of the Journal of Biological Chemistry as CC BY on records it also marks not open access; no licence sentence was read and nothing rests on it."',"unverified","Europe PMC licence field CC BY (as this passage records)"))
L.append(p(851,"carty1981serotonin",'"Europe PMC\'s metadata marks the two platelet papers of the Journal of Biological Chemistry as CC BY on records it also marks not open access; no licence sentence was read and nothing rests on it."',"unverified","Europe PMC licence field CC BY (as this passage records)"))
# false hits (not about licences)
for ln,w,k,s in [(28,"scratch build commit stamp",None,'"commit stamp, so that is not verified" (about a build)'),
                 (118,"lysosome pH 4.7 lineage",None,'"lies behind the lysosome\'s 4.7 is not verified" (about a value)'),
                 (122,None,"ohkuma1978fluorescence",'"One candidate lineage, unverified: Ohkuma and Poole 1978" (about a value lineage)'),
                 (165,"reviews' secretory vesicle pH values",None,'"5.2 (2004 or 2000, unverified)" (about a value)'),
                 (261,None,"colgan2009activity",'"One lead is unverified: Colgan, Putzier and Levitan 2009" (about content)'),
                 (699,"secretory vesicle value 5.2",None,'"about 5.2 (unverified)" (about a value)'),
                 (808,"section heading",None,'"## 12. What stays unread or unverified" (readings)'),
                 (913,None,"colgan2009activity",'"an unverified lead" (about content)')]:
    if k: L.append(p(ln,k,s,"not_about_this_work"))
    else: L.append(dict(path=F,line=ln,work=w,doi="",pmid="",kind="web_page_or_other",current_state=s,state_class="not_about_this_work",second_source_recorded="",kind_of_file=K))
