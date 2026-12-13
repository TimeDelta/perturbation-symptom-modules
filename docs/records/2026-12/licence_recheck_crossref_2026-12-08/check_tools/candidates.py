import json,re,subprocess
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208'
cov=json.load(open(D+'/check_tools/covered.json'))
idx=json.load(open(D+'/check_tools/index.json'))
dd=set(json.load(open(D+'/check_tools/draft_dois.json')))
E=json.load(open(D+'/check_tools/notes_classified.json'))
# lines that are bib note lines (handled separately)
noteblock={}
for e in E:
    noteblock.setdefault(e['file'],[]).append((e['line'],e['end']))
neg=re.compile(r'licen[cs]\w*[^.;]{0,100}?(unverified|not (yet )?verified|unknown|not stated|states? no|not read|unread|owed|pending|not found|none|not established|not checked|not confirmed|unconfirmed|to verify|to be verified|not given|still to|not open)|(unverified|not verified|no|without|neither)[^.;]{0,40}licen[cs]|rights reserved|\btdm\b|text[- ]and[- ]data[- ]mining|text-mining licen|isOpenAccess:? N|not open access|copyright tool|copyright record|quotation only|QUOTATION ONLY|short (quotations?|extracts?) only|did not verify any[^.]{0,40}licen|under its own terms|not verified at the publisher|licen[cs]e not checked',re.I)
falsehit=re.compile(r'Therapeutic drug monitoring|does not license|not licensed|text-mining (layer|readers)|ExTRI|its own terms\)|own terms (were|caught)',re.I)
dataset=re.compile(r'\b(HPA|Human Protein Atlas|proteinatlas|UniProt|Reactome|GTEx|EFO\b|OmniPath|CellPhoneDB|liana|MetalinksDB|BRENDA|Human-GEM|CTD\b|SIDER|GtoPdb|ChEMBL|CELLxGENE|zenodo|GitHub|github\.com|LICENSE file|Ensembl|HGNC|QuickGO|GOA\b|SIGNOR|ClinicalTrials|Health Canada|TGA\b|HPRA|MHRA|EMA\b|EPAR|CPIC|nsides|MGI\b|ZFIN|G2P|Gene2Phenotype|Genebass|DECIPHER|IMPC|Open Targets|scPerturb|pertpy|arXiv|Allen Institute|aggregate|loom|Dropbox|data page|download page|footer|README|code licen|PubChem|DrugBank|OnSIDES|FAERS|Orphadata|HPO\b|Monarch|OLS\b|NeMO|SABIO|BioNumbers|Unpaywall)\b',re.I)
doirx=re.compile(r'10\.\d{4,9}/[^\s,;"\'|<>\]\)`}]+')
pmidrx=re.compile(r'(?:PMID[:\s]*|pubmed[/ ]|PubMed )(\d{6,8})',re.I)
keys=sorted(idx['key2doi'].keys(),key=len,reverse=True)
keyrx=re.compile(r'\b('+'|'.join(re.escape(k) for k in keys if len(k)>8)+r')\b')
files=[f for f in subprocess.check_output(['git','ls-files','docs','configs','README.md']).decode().split('\n') if f.endswith(('.md','.csv','.tsv','.bib'))]
rows=[]
for f in files:
    if '/pages/' in f or '/consensus/' in f: continue
    L=open(f,encoding='utf-8',errors='replace').read().split('\n')
    s=set(cov.get(f,[]))
    nb=noteblock.get(f,[])
    for i,l in enumerate(L,1):
        if not neg.search(l): continue
        if i in s or any(abs(i-x)<=2 for x in s): continue
        if any(a<=i<=b for a,b in nb): continue   # bib entries handled separately
        ids=set(d.rstrip('.').lower() for d in doirx.findall(l))
        for p in pmidrx.findall(l): ids.add(idx['pmid2doi'].get(p,'PMID:'+p))
        for k in keyrx.findall(l): ids.add(idx['key2doi'][k])
        how='line'
        if not ids:
            j=i-1
            while j>=1 and i-j<=12 and L[j-1].strip():
                t=L[j-1]
                ids|=set(d.rstrip('.').lower() for d in doirx.findall(t))
                for p in pmidrx.findall(t): ids.add(idx['pmid2doi'].get(p,'PMID:'+p))
                for k in keyrx.findall(t): ids.add(idx['key2doi'][k])
                j-=1
            how='context' if ids else 'none'
        rows.append(dict(file=f,line=i,covered_file=f in cov,ids=sorted(ids),how=how,dataset=bool(dataset.search(l)),false=bool(falsehit.search(l)),in_draft=[d in dd for d in sorted(ids)],text=l.strip()[:600]))
json.dump(rows,open(D+'/check_tools/candidates.json','w'),indent=0)
import collections
print(len(rows), collections.Counter((r['covered_file'],r['how'],r['dataset'],r['false']) for r in rows))
