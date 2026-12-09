import json,glob,re,unicodedata
G='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/'
arts={}
for f in sorted(glob.glob(G+'pages_mechanistic/pubmed_meta_batch*.json')):
    for a in json.load(open(f))['articles']: arts[str(a['identifiers']['pmid'])]=a
ep={}
for f in glob.glob(G+'pages_mechanistic/epmc/*.txt'):
    if f.endswith('log.txt'): continue
    try:
        for r in json.load(open(f))['resultList']['result']:
            if r.get('pmid'): ep[str(r['pmid'])]=r
    except Exception: pass
E1='full text read by sentence search (not cover to cover) on 6 December 2026, from Europe PMC fullTextXML through experiments/read_public_page.py; saved copy pages_mechanistic/ft/%s.sent.txt'
C1='full text read by sentence search (not cover to cover) on 6 December 2026, through the PubMed connector full-text tool; saved copy pages_mechanistic/ft/%s.connector.txt'
AB='abstract only, read in the PubMed and Europe PMC records on 6 December 2026'
held={
'37072707':('hosseinigerami2023benchmarking',E1,'Benchmark of four causal reasoning algorithms; target recovery depends on node connectivity; "more benchmarking studies are required"'),
'41348604':('svinin2025causal',E1,'Systematic review; "absence of comprehensive ground truth datasets"; methods "constrained by the quality and completeness of the prior knowledge"'),
'31728204':('liu2019expression',E1,'CARNIVAL, signed causal network contextualisation; closest prior method, cited as such only'),
'33502086':('dugourd2021causal',E1,'COSMOS; metabolic network turned into signed causal edges as a "first approximation"'),
'35880747':('garridorodriguez2022integrating',E1,'Review; "the field lacks benchmark studies"; function known for under 5 percent of phosphorylations; context transfer of prior knowledge'),
'35654811':('nilsson2022artificial',E1,'LEMBAS, recurrent network on a signed prior network solved to steady state; parameters not identifiable'),
'38323677':('zietz2024probability',E1,'Degree-only permutation baseline; "performance attributable to factors other than degree is often only a small portion"'),
'40493194':('yilmaz2025bias',E1,'Degree bias in link-prediction evaluation persists across network snapshots'),
'43115712':('rahimi2026biological',E1,'STRING against 25 degree-preserving rewired networks for gene essentiality; "it remains unclear whether improvements ... reflect biologically meaningful interaction structure"'),
'40759747':('ahlmanneltze2025deep',E1,'"prediction of perturbation effects still remains an open challenge"'),
'41250104':('kernfeld2025comparison',E1,'"most evaluations are negative, with very simple baselines often performing at least as well"'),
'40854979':('vinas2025systema',E1,'Unseen-perturbation prediction "substantially harder than standard metrics suggest"'),
'42823510':('miller2026deep',AB,'Counterpoint: under calibrated metrics deep models can outperform uninformative baselines'),
'41381899':('wei2025benchmarking',AB,'Benchmark of 27 methods; "concerns remain about their true efficacy"'),
'41628222':('liu2026learning',E1,'Mechanistic models "hold greater potential for extrapolation" but "limited to relatively small studies"'),
'42561153':('caranzano2026sparsity',E1,'29 pathway-informed networks against structure-matched randomised versions; "need for rigorous, structure-matched null models"'),
'37816807':('esserskala2023reliable',E1,'Of 25 biology-inspired models one trained in replicates and one compared with shuffled-label controls'),
'40746431':('selby2025visible',E1,'Systematic review of visible neural networks; standards "do not yet exist"'),
'42502984':('nordenstorm2026biologically',C1,'Spurious prior edges are down-weighted under sufficient L2 regularisation'),
'29925605':('santolini2018predicting',AB+'; the PubMed connector returned no full text for PMC6142275','Sign and strength of perturbation patterns recovered from topology in 87 kinetic models; closest prior work to a linear-response encoder'),
'41429577':('signorini2025signing',C1,'Interaction measurement gives "only the existence of an interaction without any information on its functional roles"'),
'42623034':('briere2026benchmarking',C1,'"current benchmarking practices may overestimate how well KGE models generalize"; degree permutation control'),
'39322717':('huang2024foundation',C1,'TxGNN; zero-shot performance of prior models "drops drastically"'),
'31674729':('geerts2020quantitative',E1,'NIH workshop report; "it remains challenging to link multiscale data types"'),
'33719204':('bloomingdale2021quantitative',C1,'Integration from molecular level to "behavioral clinical end points remains a major challenge"'),
'40300598':('halassa2025developing',C1,'Psychiatry "has lacked - a vertically integrated theory"'),
'36880400':('liu2023competitive',AB,'Phenylketonuria: "FBA does not accommodate such competitive interactions"; three-compartment extension with dopamine and serotonin synthesis'),
'33741907':('ruiz2021identification',C1,'Multiscale interactome, unsigned biased random walks; closest unsigned diffusion work'),
'33749993':('turei2021integrated',C1,'OmniPath; "contradictory information" on directions and effect signs across resources'),
'31479437':('picartarmada2019benchmarking',C1,'"Standard cross-validation led to over-optimistic performance estimates due to the presence of protein complexes"'),
'33782690':('lazareva2021limits',AB,'Active module methods "mainly learn from the node degrees"'),
'39481469':('chesebro2025challenges',AB,'"the same circuit can have multiple points of failure ... divergent signs and symptoms"'),
'32565027':('ietswaart2020machine',C1,'"it remains unclear which of these targets cause adverse effects in the human body"'),
'42715312':('li2026systematic',C1,'Benchmark of 13 methods on 25 datasets; "no method consistently generalized across cell types"'),
'41876492':('huang2026explainable',C1,'HHAN-DSI, central nervous system side effects from a knowledge graph; does not "differentiate between drug SEs and indications"'),
'38736280':('alidoost2024preclinical',C1,'PathFX; network models "tend to overpredict drug phenotypes"'),
'39911831':('diazsantiago2024better',C1+' (opened for its design only)','Compound to HPO phenotype through shared targets, overlap with SIDER'),
'41385310':('toonsi2026causal',C1+' (opened for its design only)','Causal knowledge graph with cohort data for adverse effects'),
}
EPFT={'37072707','41348604','31728204','33502086','35880747','35654811','38323677','40493194','43115712','40759747','41250104','40854979','41628222','42561153','37816807','40746431','31674729'}
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',(s or '')).encode('ascii','ignore').decode().lower())
out=["%% Proposed entries for docs/references.bib from the Fable research pass \"lens mechanistic\" of 6 December 2026.",
"%% Fields are from each paper's PubMed record (PubMed connector, pages_mechanistic/pubmed_meta_batch*.json). \"Confirmed against Europe PMC\"",
"%% is stated only where the Europe PMC REST record (pages_mechanistic/epmc/) agrees on title, year, volume and pages; a",
"%% disagreement is written into the note. Not committed anywhere; nothing in the repository was edited.",""]
rep=[]
for p,(key,how,use) in held.items():
    a=arts[p]; e=ep.get(p); c=a.get('citation',{}) or {}
    au=a.get('authors',[]); names=[f"{x.get('last_name')}, {x.get('fore_name') or x.get('initials')}" for x in au if x.get('last_name')]
    n=len(names); shown=names[:10]+(['others'] if n>10 else [])
    pmc=a['identifiers'].get('pmc')
    how2=how%pmc if '%s' in how else how
    yr=a['publication_date']['year']
    conf=''
    if e:
        d=[]
        if norm(e.get('title'))!=norm(a.get('title')): d.append('title')
        ji=e.get('journalInfo',{})
        if str(e.get('pubYear'))!=str(yr): d.append(f"year (Europe PMC {e.get('pubYear')})")
        if str(ji.get('volume') or '')!=str(c.get('volume') or ''): d.append(f"volume (Europe PMC {ji.get('volume')})")
        if norm(e.get('pageInfo'))!=norm(c.get('pages')): d.append(f"pages (Europe PMC {e.get('pageInfo')})")
        conf='Fields confirmed against Europe PMC (REST record read 6 December 2026)' if not d else 'Europe PMC record read 6 December 2026 differs from PubMed on: '+', '.join(d)
        rep.append((p,key,d))
    else: conf='Europe PMC confirmation still owed'; rep.append((p,key,['NO EPMC']))
    note=f"Held: {how2}. {use}. {conf}. PubMed lists {n} authors"+("; the first ten are given" if n>10 else "")
    f=[('author',' and '.join(shown)),('title',a['title'].rstrip('.')),('journal',a['journal']['title']),('year',yr),('volume',c.get('volume')),('number',c.get('issue')),('pages',c.get('pages')),('doi',a.get('doi')),('pmid',p),('pmcid',pmc),('note',note)]
    out.append('@article{'+key+',')
    out += [f"  {k:<7} = {{{v}}}," for k,v in f if v]
    out[-1]=out[-1].rstrip(','); out.append('}'); out.append('')
open(G+'lens_mechanistic.bib','w').write('\n'.join(out))
for r in rep: print(r)
