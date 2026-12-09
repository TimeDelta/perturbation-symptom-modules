import json, re
root = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
E=json.load(open('entries.json')); A=json.load(open('auto.json'))
auto={(a['file'],a['key']):a['auto'] for a in A}
FS={'item21':'answers_item21_sheet_24_to_36_2026-12-08_bib_drafts.bib','mar5':'answers_mar11311_sheet_5_to_9_2026-12-08_bib_drafts.bib',
    'golgi':'golgi_calcium_pair_2026-12-08_bib_drafts.bib','marcc':'mar11311_calcium_channels_2026-12-08_bib_drafts.bib',
    'cur':'ph_optimum_curation_9135_2026-12-08_bib_drafts.bib','idc':'ph_optimum_identifiability_controls_2026-12-07.bib',
    'pred':'ph_optimum_predictors_2026-12-07.bib','trt':'treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib','refs':'references.bib'}
VER=set("""needham2019darkphosphoproteome pacini2022identification huhn2019comparative sunahara1996complexity hermans2003multiplicity
kenakin1997stoichiometry kazmi2026iqconsortium wang2014ppbvariability alexander2013conciseguidegpcr alexander2025conciseguidegpcr zhu1994dualsignaling
karnik2017mas1 lu2007neuronal silver1990intracellular halnes2013electrodiffusive dessauer2017iuphar vansteveninck1994effects fatimashad1993anion
bormann1987mechanism tsybakov2009introduction diel2006gbetagamma gao2007conditional zimmermann1996protein jiang2008regulation jiang2007use
zheng2015timeresolved schleifer2012pyrazole""".split())
TDM=set("ryu2019orthogonalppb lynn2025crossspeciesplasma".split())
SKIP=set("""hiemke2018consensus krishnan2026network galeano2020predicting bong2024tmco1 chen2023cryo harding2026iuphar""".split())
UNV_ADD=set("""greotti2019familial li2013golgi wong2013heterogeneity simcikova2019identification mellinaandreu2025phenolinker zou2026correction haghighi2000molecular
egan2004contribution jahr1990voltage kuner1996multiple almog2009characterization slee2013requirement chen2023pin1 yu2011chk2 kapoor2023leakage joeres2025datasail
varma2006biascv ivers2012allocation bernett2024cracking burke2015subgroup hutcheson2011serotonin chiu2022synaptic huang2014mg lyckenvik2025ion hansen2021structure
weaver2025dynamic banis2017binding calvier2017allometric kim2022time roberts2010structure wang2025rketamine choi2019interpretation gaohua2023interplay lin2023wholebrain
dandrea2025reduction yoshida2022prediction vanrongen2025changes sadana2009physiological baldwin2019insights hu2026enhancing hu2025heterogeneous bang2023biomedical
lebars2023predicting reyna2018hierarchical zheng2021hidef polyanskiy2024information landrum2024combining kramer2020crosssite gregoire2026protein turner2009bias
yen2024structure gao2026enzoracle hu2026acenet pahikkala2015realistic nguyen2019phenotypes minikel2025sideeffects duffy2020tissue minikel2020lof saeb2017usecase
wanat2023chromatographic morales2024unbound lee2015cytoplasmic sepulveda2009silencing lissandron2010unique urbut2019flexible ignatiadis2016data
siletti2023transcriptomic lombardo2024clearance kalvass2007unbound mendel1989freehormone bradberry2004phasic smith2000vivo bayewitch1998inhibition
angel1981determination michaelson1980determination""".split())
# dataset/software rows: (key)->(class, anchor)
DS={'qiu2025seq2topt':('verified_already','Code licence NOT verified'),'zhang2025deep':('unverified','Code licence not read'),
    'song2024accurately':('unverified','Code licence not read'),'sinharoy2026predicting':('verified_already','the licence of its data deposit'),
    'alqassabi2024database':('unverified','CC BY 4.0. The supplementary dataset')}
# extra second rows (pw + ds) : key -> (kind, class, anchor)
EXTRA={'zhang2025advancing':('dataset_or_database','unverified','Code licence not read'),
       'hornbeck2015phosphositeplus':('dataset_or_database','unverified','the licence (CC BY-NC-SA 3.0) is known to the project only')}
NAMED_NOSRC=set("hu2026enhancing hu2025heterogeneous bang2023biomedical lebars2023predicting banis2017binding calvier2017allometric kim2022time roberts2010structure wang2025rketamine choi2019interpretation gaohua2023interplay pahikkala2015realistic nguyen2019phenotypes minikel2025sideeffects duffy2020tissue minikel2020lof saeb2017usecase morales2024unbound lombardi2019interactions boffi2018kcc2".split())
def final_class(fshort,key):
    a=auto.get((fshort,key))
    if key in SKIP: return None
    if key in DS: return DS[key][0]
    if key in VER: return 'verified_already'
    if key in TDM: return 'tdm_only_recorded'
    if a in ('unverified','tdm_only_recorded','no_crossref_licence_recorded'): return a
    if key in UNV_ADD: return 'unverified'
    return None
json.dump(dict(VER=sorted(VER),TDM=sorted(TDM),SKIP=sorted(SKIP),UNV_ADD=sorted(UNV_ADD),DS=DS,EXTRA=EXTRA,NAMED_NOSRC=sorted(NAMED_NOSRC)),open('overrides.json','w'),indent=0)
rows=[]
for e in E:
    fshort=e['file'].split('/')[-1]
    c=final_class(fshort,e['key'])
    if c: rows.append(dict(file=e['file'],key=e['key'],cls=c,kind='dataset_or_database' if e['key'] in DS else 'published_work'))
    if e['key'] in EXTRA and c:
        k,cc,anc=EXTRA[e['key']]
        rows.append(dict(file=e['file'],key=e['key'],cls=cc,kind=k,anchor=anc))
from collections import Counter
print(len(rows), Counter(r['cls'] for r in rows), Counter(r['kind'] for r in rows))
print(Counter(r['file'].split('/')[-1] for r in rows))
# keys in UNV_ADD/VER not found
allkeys={e['key'] for e in E}
for s in (VER,TDM,UNV_ADD,set(DS),set(EXTRA)):
    miss=[k for k in s if k not in allkeys]
    if miss: print('MISSING',miss)
json.dump(rows,open('rows0.json','w'),indent=0)
