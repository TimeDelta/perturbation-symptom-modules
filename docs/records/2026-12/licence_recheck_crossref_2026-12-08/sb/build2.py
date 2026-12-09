import json, re
root = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
E=json.load(open('entries.json')); rows=json.load(open('rows0.json')); L=json.load(open('licsents.json'))
ent={(e['file'],e['key']):e for e in E}
lics={(o['file'],o['key']):o['lic'] for o in L}
# reclass
RECLASS={'wanat2023chromatographic':'verified_already','mcgoldrick2018opening':'pending_or_owed'}
SECOND={
 'zou2025kpuu':'docs/label_source_review.md line 3365: "not open." PubMed\'s copyright record "The Author(s), under exclusive licence to American Association of Pharmaceutical Scientists", no PMC record, no licence recorded; agrees',
 'zou2026correction':'docs/label_source_review.md line 3365: the correction, "PubMed holds no copyright metadata for it"; agrees',
 'wanat2023chromatographic':'docs/label_source_review.md line 3366: "CC BY 4.0, verified: PubMed Central\'s record carries \'(c) 2023 by the authors.\' with the licence https://creativecommons.org/licenses/by/4.0/"; agrees',
 'hodgkin1949sodium':'docs/data_sources.md line 107: "licence unverified ... No licence sentence has been found"; agrees',
 'fagerholm2022human':'docs/data_sources.md line 112: "CC BY-ND, as the provider\'s machine-readable field states" (bioRxiv API), "Not read as prose"; agrees',
 'grimwood2009targetsite':'docs/data_sources.md line 126: "licence unverified; not open access, no PubMed Central record"; agrees',
 'degreef2011d2biomarker':'docs/data_sources.md line 119: "licence unverified: the PMC page carries only \'(c) American Association of Pharmaceutical Scientists 2010\' and no licence sentence"; agrees',
 'kuehn1996hrh2gq':'docs/label_source_review.md line 3722: "a copyright line only ... Licence unverified."; agrees',
 'leopoldt1997sf9gproteins':'docs/label_source_review.md line 3723: "(c) Springer-Verlag 1997 - a copyright line only. Licence unverified."; agrees',
 'hill1997iupharhistamine':'docs/label_source_review.md line 3724: "a copyright line only. Licence unverified."; agrees',
 'sunahara1996complexity':'docs/label_source_review.md lines 3745-3746 and 4115: "Licence, verified on the paper and restrictive. \'Copyright (c) 1996 by Annual Reviews Inc. All rights reserved\'"; agrees',
 'hermans2003multiplicity':'docs/label_source_review.md line 3726: "Licence read, and it is all rights reserved."; agrees',
 'kenakin1997stoichiometry':'docs/label_source_review.md line 3727: "Licence read, and it is all rights reserved."; agrees',
 'fukami2018gpcrgof':'docs/label_source_review.md line 3729: "no open-access or Creative Commons statement for this article. Licence unverified."; agrees',
 'parma1995tshrsomatic':'docs/label_source_review.md line 3730: "a copyright line only. Licence unverified."; agrees',
 'kazmi2026iqconsortium':'docs/data_sources.md line 114: "All rights reserved, verified 27 October 2026 on the paper\'s own pages"; agrees',
 'wang2014ppbvariability':'docs/data_sources.md line 115: "All rights reserved, verified 27 October 2026" from the copyright line in the abstract text; "Crossref registers for the DOI one licence only, Elsevier\'s text-and-data-mining user licence"; agrees',
 'ryu2019orthogonalppb':'docs/data_sources.md line 116: "All rights reserved, verified 27 October 2026" from PubMed\'s copyright record, "corroborated by Crossref, which registers only Elsevier\'s text-and-data-mining user licence"; agrees',
 'lynn2025crossspeciesplasma':'docs/data_sources.md line 117: the article "all rights reserved and not open access" from PubMed\'s copyright record, Crossref "only Elsevier\'s text-and-data-mining licences"; label_source_review.md line 3977 "NOT open access"; agrees',
 'panula2015iupharhistamine':'docs/label_source_review.md line 4240: "Its licence remains unverified"; agrees',
 'mondillo2005leydig':'docs/label_source_review.md lines 4052-4053: "Publisher licence unverified" (copyright line only; PubMed record no statement); the deposited CONICET copy "CC BY-NC-SA 2.5 Argentina, verified"; agrees',
 'zhu1994dualsignaling':'docs/label_source_review.md line 4056: "All rights reserved, verified on the paper" (owner-supplied PDF, p. 460); line 4054 (before the PDF) "Licence unverified"; agrees with the bib note',
 'dessauer2017iuphar':'docs/label_source_review.md line 4487: "Licence, verified on the paper and restrictive."; agrees',
 'alexander2013conciseguidegpcr':'docs/label_source_review.md lines 4219-4220: "Licence, verified by quotation from each article\'s own permissions block"; agrees',
 'alexander2025conciseguidegpcr':'docs/label_source_review.md lines 4219-4220: "Licence, verified by quotation from each article\'s own permissions block"; agrees',
 'yao2021taxonomy':'docs/label_source_review.md lines 4769-4770: "The article is not open access (\'Copyright (c) 2021 Elsevier Inc. All rights reserved.\', PubMed\'s copyright record)"; agrees',
 'casey2010sensors':'docs/data_sources.md line 101 (BioNumbers row): "the primary review is behind a publisher paywall"; agrees (no licence named)',
 'summerfield2008prediction':'docs/label_source_review.md line 4678: "both paywalled"; agrees (no licence named)',
 'alqassabi2024database':'docs/data_sources.md line 63: licence column "CC BY 4.0" (no sentence quoted); agrees',
 'siletti2023transcriptomic':'docs/data_sources.md lines 37-38: the Science article "closed to automated readers"; the dataset licences (CC BY 4.0 on CELLxGENE, CC BY-NC 4.0 at the Allen Institute) are recorded, not the article\'s',
 'luck2020reference':'docs/data_sources.md line 130 records the HuRI data licence (CC BY 4.0, verified at interactome-atlas.org), not the article\'s',
 'mitsuhashi1989hl60h2':'docs/label_source_review.md line 4055 (the Liao 1990 row) refers to "the same artefact the Mitsuhashi 1989 entry flags" (Europe PMC "cc by" beside isOpenAccess N); agrees',
 'huhn2019comparative':'not in label_source_review.md or data_sources.md; docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md records the Europe PMC XML licence (CC BY 4.0), Crossref vor by/4.0 from 2019-08-19 and PubMed\'s "All rights reserved"; agrees on CC BY 4.0',
 'mccutcheon2023datadriven':'not in label_source_review.md or data_sources.md; docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md (correction R-6, lines 457-467) records PMC XML CC BY and a Crossref vor CC BY 4.0 entry from 2023-04-12 beside PubMed\'s "All rights reserved"; DISAGREES with this note, which says the PMC licence is not verified by a second route',
}
def clean(s):
    s=re.sub(r"\\[\'`^\"~=.uvHc]\{?([A-Za-z])\}?", r"\1", s)
    s=s.replace('\\copyright{}','(c)').replace('\\_','_').replace('\\&','&').replace('\\#','#').replace('\\%','%').replace('\\$','$')
    s=s.replace('{','').replace('}','').replace('**','')
    return s
def flat_map(raw, startline):
    out=[];lines=[];ln=startline;prev_ws=False
    for ch in raw:
        if ch.isspace():
            if not prev_ws and out:
                out.append(' ');lines.append(ln)
            prev_ws=True
        else:
            out.append(ch);lines.append(ln);prev_ws=False
        if ch=='\n': ln+=1
    s=''.join(out).rstrip()
    return s, lines
negw=re.compile(r'unverified|not verified|not been verified|not established|not read|no licence|none given|no open licence|not open|isOpenAccess|open access|subscription|closed|copyright|rights|metadata|licence field|license field|tdm|text-mining|text-and-data|Crossref|OpenAlex|bioRxiv record|record only|not stated|states no|not located|disagree|CC BY|cc by|cc-by|terms|VERIFIED|verified|READ',re.I)
STRONG=re.compile(r'licen[cs]|copyright|rights|isopenaccess|open access|open-access|not open|crossref|cc[ -]?by|cc0|cc_by|tdm|text-mining|text-and-data|subscription|closed|oa_status|bronze|openalex|quotation only|conditions of use|permissions|paywall',re.I)
ANCH={'lynn2025crossspeciesplasma':'LICENCE OF THE ARTICLE, VERIFIED AND RESTRICTIVE','bormann1987mechanism':'**Licence verified, quotation only, not open access**',
      'fatimashad1993anion':'**Licence verified, quotation only**','tsybakov2009introduction':'"All rights reserved" on its copyright page','hodgkin1949sodium':'No licence sentence was read for this article','polyanskiy2024information':'whose front page says "This prepublication version'}
def pick(fe, row):
    e=ent[fe]; raw=e['fields']['note']; s,lmap=flat_map(raw, e['fieldlines']['note'])
    anc=row.get('anchor') or ANCH.get(fe[1])
    if anc:
        i=s.find(anc)
        if i>=0:
            j=max(0,i-40) if fe[1]=='tsybakov2009introduction' else i
            return s,lmap,i,[('...' if j>0 and j!=i else '')+s[j:j+300]]
    ls=lics.get((fe[0].split('/')[-1],fe[1]),[])
    cand=[x for x in ls if STRONG.search(x)]
    if not cand:
        m=re.search(r'[^.;]*(subscription|closed|Unpaywall|paywall)[^.;]*',s,re.I)
        if m: cand=[m.group(0).strip()]
    if not cand: return s,lmap,-1,[]
    outc=[]; pos=-1
    for k,c in enumerate(cand[:3]):
        m=STRONG.search(c); off=0
        if m and m.start()>100:
            off=s.find(' ', s.find(c[:40])+m.start()-90)-s.find(c[:40])+1
            c='...'+c[off:]
        if k==0:
            b=s.find(cand[0][:40]); pos=b+(m.start() if m else 0) if b>=0 else -1
        outc.append(c)
    return s,lmap,pos,outc
out=[]
def worklabel(e):
    f=e['fields']; au=clean(f.get('author',''))
    parts=[p.strip() for p in re.split(r'\s+and\s+',au) if p.strip()]
    def sur(p):
        if ',' in p: return p.split(',')[0].strip()
        t=p.split(); return t[-1] if t else p
    if not parts: name=clean(f.get('institution','') or f.get('howpublished','') or e['key'])
    elif len(parts)==1: name=sur(parts[0])
    elif len(parts)==2 and parts[1]!='others': name=sur(parts[0])+' and '+sur(parts[1])
    else: name=sur(parts[0])+' et al.'
    venue=clean(f.get('journal','') or f.get('booktitle','') or f.get('publisher','') or f.get('howpublished','') or f.get('institution',''))
    venue=re.sub(r'\s+',' ',venue)
    v=venue if len(venue)<=30 else venue[:28].rstrip()+'.'
    return f"{name} {clean(f.get('year',''))}, {v} ({e['key']})"
for r in rows:
    fe=(r['file'],r['key']); e=ent[fe]
    cls=RECLASS.get(r['key'],r['cls'])
    s,lmap,i,cand=pick(fe,r)
    line=lmap[i] if 0<=i<len(lmap) else e['fieldlines']['note']
    q=' ... '.join('"'+(clean(c).strip()[:260])+'"' for c in cand[:3])
    if len(q)>520: q=q[:517]+'..."'
    doi=clean(e['fields'].get('doi','')).strip().lower()
    pmid=e['fields'].get('pmid','').strip()
    out.append(dict(path=r['file'],line=line,work=worklabel(e),doi=doi,pmid=pmid,kind=r['kind'],current_state=q,state_class=cls,
                    second_source_recorded=SECOND.get(r['key'],''),kind_of_file='bibliography'))
json.dump(out,open('rows1.json','w'),indent=1)
print(len(out))
bad=[o for o in out if not o['current_state']]
print('empty states',len(bad),[ (o['path'][-20:],o['work'][-40:]) for o in bad])
