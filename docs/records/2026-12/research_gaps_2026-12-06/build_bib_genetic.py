import json,glob,re,os,unicodedata,sys
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps'
P=D+'/pages_genetic'
pm={}
for f in sorted(glob.glob(P+'/pubmed_meta_batch*.json')):
    for a in json.load(open(f))['articles']: pm[a['identifiers']['pmid']]=a
# PubMed records returned inline (not saved by the harness); fields copied from the tool output of this pass
inline={
 '36880400':dict(title='Competitive, multi-objective, and compartmented Flux Balance Analysis for addressing tissue-specific inborn errors of metabolism.',journal='J Inherit Metab Dis',year='2023',volume='46',issue='4',pages='573-585',doi='10.1002/jimd.12603',authors=[('Liu','Yanhua'),('Westerhoff','Hans V')]),
 '40163513':dict(title='Human genetic evidence enriched for side effects of approved drugs.',journal='PLoS Genet',year='2025',volume='21',issue='3',pages='e1011638',doi='10.1371/journal.pgen.1011638',authors=[('Minikel','Eric Vallabh'),('Nelson','Matthew R')]),
 '41050905':dict(title='Genetic evidence informs the direction of therapeutic modulation in drug development.',journal='NPJ Drug Discov',year='2025',volume='2',issue='1',pages='24',doi='10.1038/s44386-025-00027-0',authors=[('Chen','Robert')]+[('x','x')]*10),
 '32463598':dict(title='Personalized whole-body models integrate metabolism, physiology, and the gut microbiome.',journal='Mol Syst Biol',year='2020',volume='16',issue='5',pages='e8982',doi='10.15252/msb.20198982',authors=[('Thiele','Ines'),('Sahoo','Swagatika'),('Heinken','Almut'),('Hertel','Johannes'),('Heirendt','Laurent'),('Aurich','Maike K'),('Fleming','Ronan Mt')]),
 '41027901':dict(title='Development of a genetic priority score to predict drug side effects using human genetic evidence.',journal='Nat Commun',year='2025',volume='16',issue='1',pages='8713',doi='10.1038/s41467-025-63762-y',authors=[('Duffy','Áine')]+[('x','x')]*11),
 '39911831':dict(title='Better understanding the phenotypic effects of drugs through shared targets in genetic disease networks.',journal='Front Pharmacol',year='2024',volume='15',issue='',pages='1470931',doi='10.3389/fphar.2024.1470931',authors=[('Díaz-Santiago','Elena'),('Moya-García','Aurelio A'),('Pérez-García','Jesús'),('Yahyaoui','Raquel'),('Orengo','Christine'),('Pazos','Florencio'),('Perkins','James R'),('Ranea','Juan A G')]),
 '37981189':dict(title='Towards personalized genome-scale modeling of inborn errors of metabolism for systems medicine applications.',journal='Metabolism',year='2024',volume='150',issue='',pages='155738',doi='10.1016/j.metabol.2023.155738',authors=[('Heinken','Almut'),('El Kouche','Sandra'),('Guéant-Rodriguez','Rosa-Maria'),('Guéant','Jean-Louis')]),
 '30952858':dict(title='Phenotypes associated with genes encoding drug targets are predictive of clinical trial side effects.',journal='Nat Commun',year='2019',volume='10',issue='1',pages='1579',doi='10.1038/s41467-019-09407-3',authors=[('Nguyen','Phuong A'),('Born','David A'),('Deaton','Aimee M'),('Nioi','Paul'),('Ward','Lucas D')]),
}
def rec(p):
    if p in pm:
        a=pm[p]; c=a.get('citation') or {}
        return dict(title=a['title'],journal=a['journal']['iso_abbreviation'],year=a['publication_date']['year'],volume=c.get('volume',''),issue=c.get('issue',''),pages=c.get('pages',''),doi=a.get('doi',''),authors=[(x.get('last_name') or x.get('collective_name',''),x.get('fore_name','')) for x in a['authors']],pmc=a['identifiers'].get('pmc',''))
    return inline[p]
ep={}
for lg in glob.glob(P+'/epmc/*.log'):
    p=os.path.basename(lg)[:-4]
    try:
        j=json.loads(open(lg).read().strip().splitlines()[-1])
        if not j.get('read'): continue
        t=open(j['saved_as']).read(); r=json.loads(t[t.find('{'):])['resultList']['result']
        if r: ep[p]=(r[0],os.path.basename(j['saved_as']))
    except Exception as e: print('ERR',p,e,file=sys.stderr)
bibtxt=open('/home/user/perturbation-symptom-modules/docs/references.bib').read()
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',(s or '')).encode('ascii','ignore').decode().lower())
notes=json.load(open(D+'/bib_notes_genetic.json'))
out=[]; rep=[]
for p,(held,why) in notes.items():
    r=rec(p); m=re.search(r'@\w+\{([^,]+),(?:(?!\n@).)*?pmid\s*=\s*\{%s\}'%p,bibtxt,re.S)
    exist=m.group(1) if m else None
    chk='Europe PMC: not confirmed (no answer saved)'
    if p in ep:
        e,fn=ep[p]; ji=e.get('journalInfo',{})
        diffs=[]; extra=''
        if norm(e.get('title'))!=norm(r['title']): diffs.append('title')
        if str(ji.get('yearOfPublication'))!=str(r['year']): diffs.append('year PubMed %s, Europe PMC %s'%(r['year'],ji.get('yearOfPublication')))
        if (ji.get('volume') or '')!=(r['volume'] or ''): diffs.append('volume PubMed %s, Europe PMC %s'%(r['volume'],ji.get('volume')))
        if not r['pages'] and e.get('pageInfo'): r['pages']=e['pageInfo']; extra=' (the PubMed record has no page field; the article number is from Europe PMC)'
        elif norm(e.get('pageInfo'))!=norm(r['pages']): diffs.append('pages PubMed %s, Europe PMC %s'%(r['pages'],e.get('pageInfo')))
        if norm(e.get('doi'))!=norm(r['doi']): diffs.append('doi')
        if norm(ji.get('journal',{}).get('isoabbreviation'))!=norm(r['journal']): diffs.append('journal PubMed %s, Europe PMC %s'%(r['journal'],ji.get('journal',{}).get('isoabbreviation')))
        chk='fields from the PubMed record, confirmed against Europe PMC (epmc/%s)%s'%(fn,extra) if not diffs else 'fields from the PubMed record; Europe PMC (epmc/%s) differs on: %s'%(fn,'; '.join(diffs))
    rep.append((p,exist,chk))
    au=r['authors']; first=au[0][0]
    key=norm(first)+str(r['year'])+norm(re.sub(r'^(a|an|the|on|towards?)\s+','',r['title'].lower()).split()[0])
    if len(au)>10: austr='%s, %s and others'%(au[0][0],au[0][1])
    else: austr=' and '.join('%s, %s'%(l,f) if f else '{%s}'%l for l,f in au)
    f=['  author  = {%s}'%austr,'  title   = {%s}'%r['title'].rstrip('.'),'  journal = {%s}'%r['journal'],'  year    = {%s}'%r['year']]
    if r['volume']: f.append('  volume  = {%s}'%r['volume'])
    if r['issue']: f.append('  number  = {%s}'%r['issue'])
    if r['pages']: f.append('  pages   = {%s}'%r['pages'].replace('-','--'))
    f+=['  doi     = {%s}'%r['doi'],'  pmid    = {%s}'%p]
    f.append('  note    = {Research gaps pass, lens genetic, Fable, 6 December 2026. %s. Held: %s. Bibliographic %s}'%(why,held,chk))
    pre='%% already in docs/references.bib as %s; not proposed again, shown for the record\n'%exist if exist else ''
    body='@article{%s,\n%s\n}\n'%(key,',\n'.join(f))
    if exist: body=''.join('% '+l+'\n' for l in body.splitlines())
    out.append(pre+body)
hdr='''% Proposed entries for docs/references.bib from the research gaps pass, lens "genetic" (Fable, 6 December 2026).
% Scratch file; nothing in the repository was edited. Convention of commit 8ad304c: fields read from the PubMed record
% (PubMed connector, get_article_metadata) and confirmed against Europe PMC's REST service (saved answers under
% pages_genetic/epmc/); each note says what is held. Author lists longer than ten are shortened to the first author and
% "others". Entries whose PMID is already in docs/references.bib are commented out. No preprint is included.
% The journal field is PubMed's ISO abbreviation; expand to the full title when adding if the file's convention needs it.

'''
open(D+'/lens_genetic.bib','w').write(hdr+'\n'.join(out))
for x in rep: print(*x,sep=' | ')
