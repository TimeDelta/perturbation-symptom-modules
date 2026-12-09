# builds gaps/lens_evaluation.bib from saved PubMed metadata, Europe PMC answers (where they arrived) and Crossref/OpenAlex answers
import json,glob,re,os,unicodedata
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/'; P=G+'pages_evaluation/'
REFS=open('/home/user/perturbation-symptom-modules/docs/references.bib').read()
arts={}
for f in sorted(glob.glob(P+'pubmed_meta_batch*.json')):
    for a in json.load(open(f))['articles']: arts.setdefault(str(a['identifiers']['pmid']),a)
ep={}
for f in glob.glob(P+'epmc/*.txt'):
    try:
        r=json.load(open(f))['resultList']['result']
        if r: ep[str(r[0].get('pmid'))]=(r[0],os.path.basename(f))
    except Exception: pass
FT=lambda pmc,how='PubMed connector full-text tool':f'the full text, read by sentence search (passages quoted, not every page) through the {how} on 6 December 2026, saved as pages_evaluation/{pmc}.txt'
FTG=lambda pmc:f'the full text, saved by the genetic lens as pages_genetic/{pmc}.txt and read by sentence search on 6 December 2026'
INL='the full text, read in full as the PubMed connector full-text tool returned it inline on 6 December 2026; quoted passages kept in pages_evaluation/inline_fulltext_quotes.txt'
AB='the abstract only, read in the PubMed record on 6 December 2026'
EPF=lambda pmc:FT(pmc,'Europe PMC REST full-text service (experiments/read_public_page.py)')
H={ # pmid: (gap, held, use)
'41250104':('E1, E7, E9',FT('PMC12621394'),'"it is uncommon for expression forecasting methods to outperform simple baselines"; evaluation "has enough degrees of freedom to show many methods as the best performer"'),
'40854979':('E1',EPF('PMC13271886'),'Systema: "generalizing to unseen perturbations remains a substantial challenge"; common metrics lead "to overestimated performance"'),
'40407144':('E1',EPF('PMC12202205'),'"simple but appropriate benchmarks to compare predictive methods" are lacking; a CRISPR-informed mean beats deep models'),
'41056421':('E2',EPF('PMC12560816')+' (introduction read)','impact of topological patterns on knowledge-graph completion in biomedical graphs "remains an open question"'),
'34729589':('E3',AB,'Review of 29 positive-unlabelled applications in bioinformatics; "existing issues of PU learning"'),
'36727493':('E3',AB,'NIAPU; fill check: abstract names no labelling propensity'),
'39432684':('E3',AB,'PONYTA; fill check: abstract names no labelling propensity'),
'37938585':('E3',AB,'Speos; fill check: abstract names no labelling propensity'),
'30864316':('E4',INL,'Performance estimates under positive-unlabelled labels "can be wildly inaccurate"; recommends reporting corrected estimates. PubMed gives no DOI; Crossref holds 10.1142/9789813279827_0012 (pages_evaluation/xref)'),
'42832592':('E4, E5',FT('PMC13657403'),'"Standard benchmarks commonly rely on randomized splits and artificially balanced test sets"; prospective evaluation'),
'25161254':('E4',EPF('PMC4147924'),'Counterweight: impact of missing annotations on evaluation "is surprisingly small" under realistic assumptions'),
'33975646':('E7',INL,'New methods ranked better in 94.7% of comparisons in their own papers against 64.3% in neutral ones'),
'36890629':('E7, E9',AB,'Questionable practices in comparative simulation studies; suggests "preregistering simulation protocols"'),
'40366867':('E7',FT('PMC12077397'),'Registered models: discovery and validation "separated by the public disclosure (e.g., preregistration)"; "external validation is often neglected in practice"'),
'31774490':('E7',FT('PMC7250718'),'"Of the 100 studies assessed, 45 reported an in-sample statistical association as the sole support for the claims of prediction"'),
'32591634':('E7',AB,'Systematic review of ML genetic prediction of psychiatric disorders: "viewing of the test set during training" a common cause of high risk of bias'),
'38691601':('E7',FT('PMC11092361'),'REFORMS checklist; "no widely applicable best practices"; "not a replacement for existing requirements within fields, such as preregistration"'),
'39541533':('E7, E9',EPF('PMC7616844'),'ADEMP-PreReg template for simulation studies; 100 of 321 articles report a simulation study'),
'38111213':('E7',AB,'Fill check: a registered report on machine-learning prediction of treatment response (patient level)'),
'42775236':('E7',AB,'Fill check: pre-registered treatment matching; held-out test null'),
'31842878':('E8',EPF('PMC6912996'),'"calibration is assessed far less often than discrimination"'),
'40715097':('E8',AB,'Evidential deep learning for medication to target prediction; "overconfident and incorrect predictions" named as a challenge'),
'39650456':('E3, E8',AB,'PULSNAR: class proportion without the random-labelling assumption; violation gives "poor model calibration"'),
'43008011':('E5',FT('PMC13750547')+'. A Perspective article; peer review as the journal applies it to Perspectives, not stated on the page read','"The term cold start is used inconsistently across DDI and DTI studies"; overlap can "make interpolation appear to be extrapolation"'),
'39122953':('E5',AB,'Seven guiding questions; "Data leakage can be difficult to detect in biological datasets due to their complex dependencies"'),
'41346001':('E5',FT('PMC12850620'),'Systematic review of 59 studies: "merely 18.6% conducted external validation"'),
'42103971':('E5',AB,'KG-bench: "standardized benchmarks for deep learning evaluation are lacking"'),
'26481350':('E6',FT('PMC4702794'),'SIDER 4: frequency "available for 39% of drug-ADR pairs, 19% of which can be compared to the frequency under placebo treatment"'),
'40179876':('E6',FT('PMC12256195'),'OnSIDES: "computational extraction methods are prone to errors"; "there may be known ADEs that are not yet reflected on drug labels"'),
'36939789':('E6',AB+'; a copy of the full text is in pages_genetic/PMC9590544.txt, not read in this lens','Open topics: "the selection of negative HPO annotations and detecting HPO misannotations"'),
'42368786':('E9',FT('PMC13308562'),'"we currently lack a principled approach to assess whether BiNNs will successfully detect this signal"; simulation frameworks'),
'42807426':('E8',FT('PMC13617071'),'Meta-analysis of adverse reaction prediction: "insufficient calibration assessment" in six of eleven studies; "mandatory external validation" called for'),
'40493194':('E2',FTG('PMC12184500'),'"the impact of degree distribution is largely ignored while evaluating new link prediction algorithms". Also proposed by the genetic lens (gaps/lens_genetic.bib); add once'),
# already in docs/references.bib: listed commented out
'35880623':('E2',AB,'Entity frequency drives knowledge-graph embedding rankings'),
'37031187':('E5',FT('PMC10082765'),'Models "learn the binding patterns from the degree of the nodes"'),
'40199913':('E5',FT('PMC11978981'),'DataSAIL similarity-based splits'),
'32917868':('E6',FT('PMC7486409'),'"a zero entry indicates that a specific side effect was not detected"; about 95% of associations unobserved'),
'33782690':('E9',AB,'Active-module methods "mainly learn from the node degrees"'),
'40759747':('E1',INL,'"None of the deep learning models was able to consistently outperform the mean prediction or the linear model"'),
'33206638':('E1, E4',FTG('PMC7710064'),'Naive frequency baseline Fmax 0.358 against 0.398; absence of knowledge treated as negative'),
'38323677':('E2',FTG('PMC10848215'),'"performance attributable to factors other than degree is often only a small portion of overall performance"'),
'22479173':('E2, E9',FT('PMC3315453'),'"functional information within gene networks is typically concentrated in only a very few interactions"'),
'30226837':('E2',EPF('PMC6143198'),'Publications per gene predictable from intrinsic features; inequality constant since 2000'),
'37720327':('E5, E7',INL,'Leakage in 294 papers across 17 fields; mitigations "remain understudied"'),
'37953324':('E6',FTG('PMC10767975'),'"the subjective and contextual nature of behavioral abnormalities creates challenges for representation as ontology terms"'),
}
def asc(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode()
def key(a):
    w=[x for x in re.findall(r"[A-Za-z]+",asc(a['title'])) if x.lower() not in('a','an','the','on','of','in','for','and','to','with','is','by')]
    return (re.sub(r'[^a-z]','',asc(a['authors'][0]['last_name']).lower())+str(a['publication_date']['year'])+w[0].lower())
out=['% Proposed entries for docs/references.bib from the research gaps pass, lens "evaluation" (Fable, 6 December 2026).',
'% Scratch file; nothing in the repository was edited. Convention of commit 8ad304c: fields read from the PubMed record',
'% (PubMed connector, get_article_metadata; saved as pages_evaluation/pubmed_meta_batch*.json) and compared with Europe PMC\'s',
'% REST service where it answered (saved under pages_evaluation/epmc/). Europe PMC answered HTTP 503 for many requests on',
'% 6 December 2026 (transient); each note says whether its confirmation arrived, and an entry whose note says "confirmation',
'% owed" must be confirmed before it is added. Works PubMed does not hold take fields from Crossref compared with OpenAlex',
'% (pages_evaluation/xref/). Author lists longer than ten are shortened to the first author and "others". Entries whose PMID',
'% is already in docs/references.bib are commented out. No preprint is included. The journal field is PubMed\'s ISO',
'% abbreviation.','']
stats={'new':0,'dup':0,'confirmed':0,'owed':0,'mismatch':[]}
def norm(s): return re.sub(r'[^a-z0-9]','',asc(str(s)).lower())
for pmid,(gap,held,use) in H.items():
    a=arts[pmid]; c=a.get('citation',{}); doi=a.get('doi') or a['identifiers'].get('doi')
    au=a['authors']; names=[f"{x['last_name']}, {x.get('fore_name') or x.get('initials','')}" for x in au if x.get('last_name')]
    author=' and '.join(names) if len(names)<=10 else names[0]+' and others'
    conf='confirmation owed: Europe PMC answered HTTP 503 (transient) on 6 December 2026 and no answer is saved'
    if pmid in ep:
        e,fn=ep[pmid]; issues=[]
        if norm(e.get('title','')).rstrip('.')!=norm(a['title']).rstrip('.') and norm(e.get('title',''))[:60]!=norm(a['title'])[:60]: issues.append('title')
        if str(e.get('pubYear'))!=str(a['publication_date']['year']) : issues.append(f"year (Europe PMC {e.get('pubYear')})")
        ji=e.get('journalInfo',{})
        if c.get('volume') and str(ji.get('volume'))!=str(c.get('volume')): issues.append(f"volume (Europe PMC {ji.get('volume')})")
        if doi and e.get('doi') and e['doi'].lower()!=doi.lower(): issues.append('doi')
        pages=c.get('pages') or e.get('pageInfo')
        conf=f'Bibliographic fields from the PubMed record, confirmed against Europe PMC (epmc/{fn})'+('' if not issues else '; DIFFERENCES: '+', '.join(issues))
        if issues: stats['mismatch'].append((pmid,issues))
        stats['confirmed']+=1
    else:
        pages=c.get('pages'); stats['owed']+=1
    dup=bool(re.search(r'pmid\s*=\s*\{'+pmid+r'\}',REFS))
    f=[('author',author),('title',a['title'].rstrip('.')),('journal',a['journal']['iso_abbreviation']),('year',a['publication_date']['year'])]
    if c.get('volume'): f.append(('volume',c['volume']))
    if c.get('issue'): f.append(('number',c['issue']))
    if pages: f.append(('pages',str(pages).replace('-','--') if '--' not in str(pages) else pages))
    if doi: f.append(('doi',doi))
    f.append(('pmid',pmid))
    f.append(('note',f'Research gaps pass, lens evaluation, Fable, 6 December 2026. {gap}. {use}. Held: {held}. {conf}'))
    lines=['@article{'+key(a)+','] + [f'  {k:<7} = {{{v}}},' for k,v in f]; lines[-1]=lines[-1].rstrip(','); lines.append('}')
    if dup:
        out.append('% already in docs/references.bib (same PMID); not proposed again, shown for the record'); out += ['% '+l for l in lines]; stats['dup']+=1
    else: out += lines; stats['new']+=1
    out.append('')
open(G+'lens_evaluation.bib.pubmed_part','w').write('\n'.join(out))
print(stats)
