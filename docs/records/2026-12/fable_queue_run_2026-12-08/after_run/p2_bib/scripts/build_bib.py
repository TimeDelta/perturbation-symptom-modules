import json,re,sys,os
D=sys.argv[1]
sys.path.insert(0,D+'/scripts')
from pubmed_fields import PM
ep=json.load(open(D+'/epmc_fields.json')); dr=json.load(open(D+'/drafts_parsed.json'))
SKIP={'lissandron2010unique','vanbaelen2004ca2'}
TITLES={
'wang2016tmco1':'{TMCO1} Is an {ER} {Ca(2+)} Load-Activated {Ca(2+)} Channel',
'abbas2020structure':'Structure of {V-ATPase} from the mammalian brain',
'rasola1995molecular':'Molecular cloning and functional characterization of a {GABA}/betaine transporter from human kidney',
'uchida2015major':'Major involvement of {Na(+)} -dependent multivitamin transporter ({SLC5A6}/{SMVT}) in uptake of biotin and pantothenic acid by human brain capillary endothelial cells',
'yu1995variable':'Variable stoichiometric efficiency of {Ca2+} and {Sr2+} transport by the sarcoplasmic reticulum {ATPase}',
'toyoshima2004structural':'Structural basis of ion pumping by {Ca2+-ATPase} of the sarcoplasmic reticulum',
'vanoevelen2005secretory':'The secretory pathway {Ca2+}/{Mn2+}-{ATPase} 2 is a {Golgi}-localized pump with high affinity for {Ca2+} ions',
'mak2015inositol':'Inositol 1,4,5-trisphosphate receptors in the endoplasmic reticulum: {A} single-channel point of view',
'bong2024tmco1':'{TMCO1} is upregulated in breast cancer and regulates the response to pro-apoptotic agents in breast cancer cells',
'mcgilvray2020er':'An {ER} translocon for multi-pass membrane protein biogenesis',
'yang2022ca2':'{Ca2+} homeostasis maintained by {TMCO1} underlies corpus callosum development via {ERK} signaling',
'baker2013role':'The role of intracellular calcium stores in synaptic plasticity and memory consolidation',
'musshoff1996formaldehyde':'Formaldehyde-derived tetrahydroisoquinolines and tetrahydro-beta-carbolines in human urine',
'rokka2009pxmp2':'{Pxmp2} is a channel-forming protein in {Mammalian} peroxisomal membrane',
'shcheynikov2008slc26a4':'The {Slc26a4} transporter functions as an electroneutral {Cl-}/{I-}/{HCO3-} exchanger: role of {Slc26a4} and {Slc26a6} in {I-} and {HCO3-} secretion and in regulation of {CFTR} in the parotid duct',
'yoshida2004mechanism':'Mechanism of iodide/chloride exchange by pendrin',
'hagos2008organic':'Organic anion transporters {OAT1} and {OAT4} mediate the high affinity transport of glutarate derivatives accumulating in patients with glutaric acidurias',
'brauburger2011sodium':'The sodium-dependent di- and tricarboxylate transporter, {NaCT}, is not responsible for the uptake of {D}-, {L}-2-hydroxyglutarate and 3-hydroxyglutarate into neurons',
'barrett1975reaction':'The reaction of choline dehydrogenase with some electron acceptors',
'banerjee2022mitochondrial':'The mitochondrial coenzyme {Q} junction and complex {III}: biochemistry and pathophysiology',
'brocker2010aldehyde':'Aldehyde dehydrogenase {7A1} ({ALDH7A1}) is a novel enzyme involved in cellular defense against hyperosmotic stress',
'timney2016simple':'Simple rules for passive diffusion through the nuclear pore complex',
'matskevitch1999functional':'Functional characterization of the {Betaine}/gamma-aminobutyric acid transporter {BGT-1} expressed in {Xenopus} oocytes',
'juge2009vesicular':'Vesicular inhibitory amino acid transporter is a {Cl-}/gamma-aminobutyrate {Co}-transporter',
'chen2023cryo':'{Cryo-EM} structures of human {SPCA1a} reveal the mechanism of {Ca2+}/{Mn2+} transport into the {Golgi} apparatus',
'maruyama2001inhibitory':'Inhibitory effects of endogenous dopaminergic neurotoxin, norsalsolinol on dopamine secretion in {PC12} rat pheochromocytoma cells',
'cooper2004role':'The role of glutamine transaminase {K} ({GTK}) in sulfur and alpha-keto acid metabolism in the brain, and in the possible bioactivation of neurotoxicants',
}
ABBR=" PubMed abbreviates the last page ({pm}); the full range is as Europe PMC gives it."
CASE=" The DOI is written as PubMed gives it ({pmd}); Europe PMC's record and the draft wrote it in lower case ({epd}), a difference of letter case only."
EXTRA={
'toyoshima2004structural':" Neither record gives an issue number.",
'mcgilvray2020er':" PubMed's citation gives volume 9 and no issue or page; the article number e56889 in the pages field is Europe PMC's (pageInfo) and is the number in the DOI. Europe PMC gives no issue either.",
'yang2022ca2':" The two records disagree on the author list: Europe PMC lists the last author, Tang Tie-Shan, twice (two entries carrying different ORCID records), 13 names, and the draft copied that; PubMed lists 12 names with Tang Tie-Shan once, and PubMed is followed. PubMed writes the title's Ca2+ with superscript markup and Europe PMC with HTML tags; it is written Ca2+ here.",
'chen2023cryo':" The Europe PMC core record compared is the one for PMID 36867705 in the pass's saved keyword search (9 results), not a search by PMID. PubMed writes the title's Ca2+ and Mn2+ with superscript markup and Europe PMC with HTML tags; they are written Ca2+ and Mn2+ here.",
'cooper2004role':" Europe PMC's record lists an erratum (Neurochem Int. 2004 Oct;45(5):783), which was not read; the PubMed connector's answer carries no erratum field.",
'shcheynikov2008slc26a4':" Re-read on Fable on 8 December 2026 (PubMed connector): the two records disagree on the PMC id. PubMed gives PMC2538934; Europe PMC's record gives none (inPMC N), and the draft had none. The pmcid field is PubMed's; the PMC copy was not read.",
'brocker2010aldehyde':"",
}
TEX={'ä':'{\\"a}','ö':'{\\"o}','ü':'{\\"u}','é':"{\\'e}"}
def tex(s):
    for a,b in TEX.items(): s=s.replace(a,b)
    assert all(ord(c)<128 for c in s), s
    return s
def expand(pm):
    if not pm or '-' not in pm: return pm
    a,b=pm.split('-')
    if len(b)<len(a): b=a[:len(a)-len(b)]+b
    return a+'--'+b
FT={'bong2024tmco1':'cb7376a6b3ed00e1.txt','mcgilvray2020er':'56c9243f3a7cb4e6.txt','yang2022ca2':'c2828f43d99f886f.txt'}
out=D+'/p2_bib_settled.bib'; log=D+'/p2_bib_settled.progress.md'
rows=[]
for k,f in dr.items():
    if k in SKIP: continue
    p=f['pmid']; pm=PM[p]; e=ep[p]
    # title check: draft title equals Europe PMC's without the final full stop (markup aside)
    et=e['title'].rstrip('.')
    plain=TITLES[k].replace('{','').replace('}','')
    if k not in('yang2022ca2','chen2023cryo'): assert plain==et==f['title'],(k,plain,et)
    authors=' and '.join(f"{tex(a.split('|')[0])}, {tex(a.split('|')[1])}" for a in pm[0].split(';'))
    pages=expand(pm[5]) if pm[5] else e['pages']
    assert pages.replace('--','-')==e['pages'],(k,pages,e['pages'])
    note=f['note']; changes=[]; dis=[]
    was_draft=note.startswith('DRAFT:')
    if was_draft:
        m=re.match(r"DRAFT: fields are from the Europe PMC record alone \(read with experiments/read_public_page.py, 8 December 2026\); the PubMed record is still to be read before this entry is filed, as commit 8ad304c's convention requires\. ",note)
        assert m,k
        head=f"Fields read from the PubMed record (PubMed connector, 8 December 2026) and confirmed against Europe PMC (core record read by the pass with experiments/read_public_page.py on 8 December 2026, saved as pages/europepmc/{e['file']} in the pass's record directory)."
        note=head+' '+note[m.end():]
        changes.append('DRAFT sentence replaced by the PubMed and Europe PMC statement')
    extra=''
    if pm[5] and expand(pm[5]).replace('--','-')!=pm[5] and was_draft:
        extra+=ABBR.format(pm=pm[5])
    if pm[6]!=e['doi']:
        assert pm[6].lower()==e['doi'].lower()
        extra+=CASE.format(pmd=pm[6],epd=e['doi']) if was_draft else f" Re-read on Fable on 8 December 2026 (PubMed connector): the DOI is corrected to PubMed's form ({pm[6]}); the draft held Europe PMC's lower-case form ({e['doi']}), a difference of letter case only."
        changes.append(f"DOI letter case set to PubMed's ({pm[6]})"); dis.append(f"DOI letter case: PubMed {pm[6]}, Europe PMC {e['doi']}")
    extra+=EXTRA.get(k,'')
    if k in FT:
        note=note.replace("saved in the pass's pages",f"saved as pages/europepmc_fulltext/{FT[k]}")
        assert FT[k] in note,k
        changes.append('saved full-text file named')
    if k=='yang2022ca2': changes+=['duplicate last author removed (12 authors, as PubMed)','title markup written Ca2+']; dis.append('author list: Europe PMC lists Tang Tie-Shan twice (13 names), PubMed once (12)'); dis.append('title markup: PubMed Ca^2+^, Europe PMC HTML sup tags')
    if k=='chen2023cryo': changes.append('title markup written Ca2+/Mn2+'); dis.append('title markup only: PubMed Ca^2+^/Mn^2+^, Europe PMC HTML sup tags')
    if k=='mcgilvray2020er': dis.append('pages: PubMed gives none, Europe PMC e56889 (used)')
    if k=='shcheynikov2008slc26a4': changes.append('pmcid PMC2538934 added from PubMed'); dis.append('PMC id: PubMed PMC2538934, Europe PMC none')
    if k=='cooper2004role': dis.append('no field differs; Europe PMC alone lists an erratum (Neurochem Int. 2004 Oct;45(5):783)')
    if f.get('number')=='' : changes.append('empty number field dropped')
    if authors!=f['author'] and k!='yang2022ca2': changes.append('accented letters in author names written as TeX escapes')
    # insert extra before the trailing 'Europe PMC licence field' sentence
    i=note.rfind('Europe PMC licence field')
    assert i>0,k
    if extra: note=note[:i]+extra.strip()+' '+note[i:]
    note=note.rstrip()
    assert note.count('{')==note.count('}') and '%' not in note and '&' not in note and '#' not in note and all(ord(c)<128 for c in note),(k,[c for c in note if ord(c)>127])
    fields=[('author',authors),('title',TITLES[k]),('journal',pm[1].replace('&','\\&')),('year',pm[2]),('volume',pm[3])]
    if pm[4]: fields.append(('number',pm[4]))
    fields+=[('pages',pages),('doi',pm[6]),('pmid',p)]
    if pm[7]: fields.append(('pmcid',pm[7]))
    fields.append(('note',note))
    body=',\n'.join(f"  {n:<7} = {{{v}}}" for n,v in fields)
    with open(out,'a',encoding='ascii') as fh: fh.write(f"@article{{{k},\n{body}\n}}\n\n")
    status='settled from DRAFT' if was_draft else ('re-confirmed, corrected' if [c for c in changes if 'TeX' not in c] else 're-confirmed')
    with open(log,'a') as fh: fh.write(f"  - wrote {k} (PMID {p}): {status}; changes: {'; '.join(changes) or 'none beyond the formatting applied to all'}; disagreements: {'; '.join(dis) or 'none'}.\n")
    rows.append((k,p,status,changes,dis))
json.dump(rows,open(D+'/rows.json','w'),indent=1)
print(len(rows))
