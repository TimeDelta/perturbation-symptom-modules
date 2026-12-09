import json,glob,re,unicodedata,os
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_nosology/'
arts={}
for f in sorted(glob.glob(D+'pubmed_meta_batch*.json')):
    for a in json.load(open(f))['articles']:
        arts.setdefault(str(a['identifiers']['pmid']),a)
ep={}
for f in glob.glob(D+'epmc/*.txt')+glob.glob(D+'web/*.txt'):
    if f.endswith('log.txt'): continue
    try:
        r=json.load(open(f))['resultList']['result']
        if r: ep[str(r[0].get('pmid'))]=r[0]
    except Exception: pass
FT='full text read through the PubMed connector full-text tool on 6 December 2026'
PS='full text retrieved through the PubMed connector full-text tool on 6 December 2026 and saved; passages read, not every page'
AB='abstract only, read in the PubMed record on 6 December 2026'
held={ # pmid: (key, what is held, use in the gap report)
'39709070':('mccutcheon2025psychotropic',FT+' (PMC7617853, author manuscript; quotes in inline_fulltext_quotes.txt)','States gap 1: molecular and clinical effects of compounds must be evaluated "in the same representational space"'),
'40533548':('kas2025precision',FT+' (PMC12240818; quotes in inline_fulltext_quotes.txt)','ECNP roadmap; "bottom-up rebuilding of syndromes and symptoms, starting from biological processes"'),
'39230588':('seifert2025pharmacology',FT+' (PMC11825625; quotes in inline_fulltext_quotes.txt)','Proposes classification by responsiveness to a compound; symptom-grouped trials "rarely performed so far"'),
'36681669':('boschloo2023complex',FT+' (PMC9867733; quotes in inline_fulltext_quotes.txt)','Item-level direct and indirect effects of SSRIs on 17 HDRS items; items also capture adverse effects'),
'35692384':('cuthbert2022research',FT+' (PMC9187047; quotes in PMC9187047_quotes.txt)','RDoC at ten years; granularity "is not obvious"'),
'39480338':('deyoung2024hierarchical',PS+' (PMC11529694.txt: integration with NIH frameworks, future directions)','HiTOP "is a descriptive system that classifies clinical phenomena without specifying their etiology or mechanisms"'),
'41234426':('argyriou2025hierarchical',PS+' (PMC12605141.txt: abstract, discussion, limitations, recommendations)','Scoping review of HiTOP dimensions as moderators of psychotherapy response; "the field is still in its infancy"'),
'36841702':('brucar2023current',PS+' (PMC10038896.txt: validation strategies, results, discussion)','Audit of brain-based subtyping: differential treatment response tested in 0% of studies'),
'41372416':('grotzinger2026mapping',PS+' (PMC12779569.txt: introduction, discussion, limitations)','Five genomic factors across 14 disorders; implications for nosology stated, "much remains to be done"'),
'32498707':('kappelmann2020psychotherapy',PS+' (PMC7273646.txt: background, discussion, limitations)','Registered report: no robust symptom-specific differences between psychotherapy and antidepressant medication'),
'39911018':('mcgorry2025new',PS+' (PMC12017357.txt: critique, lumping and splitting, comparison of models)','RDoC, HiTOP and staging: "None is yet fit for purpose"; heterogeneity and pleiotropism'),
'38351173':('kotov2024psychosis',PS+' (PMC11731826.txt: treatment efficacy, clinical utility, limitations)','Nine listed limitations of the psychosis superspectrum, including treatment outcomes and guideline translation'),
'33798996':('michelini2021linking',PS+' (PMC8165014.txt: current gaps and limitations)','HiTOP "remains agnostic with regard to the etiology"; RDoC does not cover most presenting symptoms'),
'31724426':('ruggero2019integrating',PS+' (PMC6859953.txt: conclusion)','"more work is needed to prove its utility for improving patient care"'),
'29856539':('maj2018why','editorial; text as Consensus returned it for this open-access record on 6 December 2026 (consensus_1_validators.txt), not checked against PMC5980436. PEER REVIEW NOT DETERMINED (PubMed type: Editorial): cite only beside a source of known peer review','Alternatives must prove more useful for treatment choice: "This evidence is not available at the moment"'),
'35650658':('kotov2022hierarchical',AB+'; not in PMC, full text not obtained','HiTOP in practice and research; abstract says limitations are discussed'),
'37061079':('mccutcheon2023datadriven',AB,'Closest prior work for gap 1: 27 antipsychotics by 42 receptors, four clusters predicting clinical effects out of sample'),
'39568633':('hieronymus2024impact',AB,'Item-based patient-level comparison of mirtazapine, SSRIs and amitriptyline'),
'31059603':('boschloo2019symptomspecific',AB,'Symptom-specific efficacy of antidepressant medication against CBT, 17 trials'),
'35812988':('mallard2022multivariate',AB,'Multivariate GWAS of eight symptoms and disorders'),
'31059629':('fusarpoli2019transdiagnostic',AB+'; PMC sends no full text and Europe PMC answered 500 and a timeout (transient) on 6 December 2026','Systematic review: transdiagnostic approaches "have not delivered a credible paradigm shift"'),
'36073709':('stein2022psychiatric',AB+'; PMC sends no full text and Europe PMC answered 500 (transient) on 6 December 2026','"any promise of a paradigm shift for the field is not well grounded"'),
'30824865':('beijers2019datadriven',AB,'Systematic review of data-driven depression subtypes: lack of replication'),
'25879936':('fried2015depression',AB,'Foundational: individual depressive symptoms differ in biology, risk factors and impairment'),
'28873325':('fried2017moving',AB,'Network approach challenges, including the underpinnings of symptom associations'),
'31875792':('robinaugh2020network',AB,'Network approach agenda: robust phenomena and formal theories'),
'36073689':('epskamp2022new','short forum piece; text as Consensus returned it on 6 December 2026. PEER REVIEW NOT DETERMINED: cite only beside a source of known peer review','Network models may need biological and other factors beyond symptoms'),
'38733300':('schumacher2024methodological',AB,'Review of 56 network analyses in intervention research'),
'39715409':('robinaugh2024advancing',AB,'Computational model of panic disorder as a formal network theory'),
'29106281':('forbes2017evidence',AB,'Limited replicability of symptom networks'),
'31548702':('sanders2019framework',AB,'Rare genetic disorders: calls for consistent approaches across disorders and stages'),
'35236119':('jacquemont2022genes',AB,'Effects of rare genomic disorders on dimensional traits "remain unclear for many"'),
'36192458':('fiksinski2023geneticsfirst',AB,'Genetics-first approach, 22q11.2 deletion, and the descriptive basis of classification'),
'29317742':('smoller2019psychiatric',AB,'Asks whether a nosology based on genetically informed mechanisms is possible'),
'31835028':('lee2019genomic',AB,'Cross-disorder loci; mechanisms of pleiotropy "remain unclear"'),
'42699289':('martins2026refining',AB,'2026 fill check: affinity map of 25 antidepressants, pharmacology side only'),
'40720497':('elmore2025genetic',AB,'2025 fill check: adverse effects of six antipsychotics mapped to receptors'),
'42218337':('cheng2026hierarchical',AB,'2026 fill check: symptoms, circuits and transcripts within schizophrenia'),
'38886626':('tozzi2024personalized',AB,'2024 fill check for gap 3: six imaging biotypes differing in treatment response'),
'40531512':('lett2025framework','abstract, as far as the Consensus record showed it on 6 December 2026 (methods and aim; results not read)','2025 fill check for gap 2: brain-derived symptom dimensions'),
'40340892':('davis2025integrating',AB,'2025 fill check for gap 2: HiTOP spectra across RDoC units'),
'42355997':('szarpak2026beyond',AB,'Criteria for treating a dimension as a candidate disease axis'),
}
def tex(s): return s.replace('&','\\&').replace('%','\\%')
out=['%% Proposed entries for docs/references.bib from the Fable research pass "lens nosology" of 6 December 2026.',
'%% Fields are from each paper\'s PubMed record (PubMed connector). "Confirmed against Europe PMC" is stated per entry',
'%% only where the Europe PMC REST record was read on 6 December 2026 and its title, year, volume and pages agree;',
'%% otherwise the note says the confirmation is still owed. Not committed anywhere; nothing in the repository was edited.','']
rep=[]
for pmid,(key,h,use) in held.items():
    a=arts[pmid]; c=a.get('citation') or {}; e=ep.get(pmid)
    au=' and '.join(f"{x['last_name']}, {x.get('fore_name') or x.get('initials','')}" for x in a['authors'] if x.get('last_name'))
    n=len(a['authors'])
    if n>12: au=' and '.join(f"{x['last_name']}, {x.get('fore_name') or x.get('initials','')}" for x in a['authors'][:10] if x.get('last_name'))+' and others'
    y=a['publication_date']['year']
    if e:
        ji=e.get('journalInfo',{})
        norm=lambda s: re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s or '').lower())
        diffs=[]
        if norm(e.get('title'))!=norm(a['title']): diffs.append('title')
        if str(ji.get('yearOfPublication'))!=str(y): diffs.append(f"year (PubMed connector {y}, Europe PMC {ji.get('yearOfPublication')})")
        if (ji.get('volume') or '')!=(c.get('volume') or ''): diffs.append(f"volume (PubMed connector {c.get('volume')}, Europe PMC {ji.get('volume')})")
        if (e.get('pageInfo') or '')!=(c.get('pages') or ''): diffs.append(f"pages (PubMed connector {c.get('pages')}, Europe PMC {e.get('pageInfo')})")
        conf='Fields confirmed against Europe PMC (REST record read 6 December 2026)' if not diffs else 'Europe PMC record read 6 December 2026 DIFFERS in: '+'; '.join(diffs)
    else:
        conf='Europe PMC confirmation owed (service gave transient answers or was not reached for this record on 6 December 2026)'
    rep.append((pmid,key,conf))
    f=[f"  author  = {{{au}}}",f"  title   = {{{tex(a['title'].rstrip('.'))}}}",f"  journal = {{{tex(a['journal']['title'])}}}",f"  year    = {{{y}}}"]
    for k in ('volume','issue','pages'):
        if c.get(k): f.append(f"  {'number' if k=='issue' else k}{' '*(7-len('number' if k=='issue' else k))} = {{{c[k]}}}")
    f.append(f"  doi     = {{{a['doi']}}}"); f.append(f"  pmid    = {{{pmid}}}")
    pmc=a['identifiers'].get('pmc') or a['identifiers'].get('pmcid')
    if pmc: f.append(f"  pmcid   = {{{pmc}}}")
    f.append(f"  note    = {{Held: {tex(h)}. {tex(use)}. {conf}. PubMed lists {n} authors{'; the first ten are given' if n>12 else ''}}}")
    out.append(f"@article{{{key},\n"+',\n'.join(f)+'\n}\n')
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/'
open(G+'lens_nosology.bib','w').write('\n'.join(out))
import collections
cnt=collections.Counter('confirmed' if c.startswith('Fields') else ('differs' if 'DIFFERS' in c else 'owed') for _,_,c in rep)
print(cnt)
for p,k,c in rep:
    if 'DIFFERS' in c: print(p,k,c)
