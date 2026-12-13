# Builds item37a_same_pore_populations_2026-12-12.csv; every quotation is checked to be a substring of its saved source.
import json,re,csv,sys,collections
S='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad'
P=S+'/fable_queue_1212/P1-SAMEPORE_pages'
OLD=S+'/fable_passes_2026-11-27/item37a'
W='/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1212/docs/records/2026-12/'
norm=lambda s: re.sub(r'\s+',' ',s).strip()
U=json.load(open(P+'/work/uniprot_all.json'))
def utext(g):
    r=U[g]; x=r['Subunit structure']+' '+r['Function [CC]']
    x=re.sub(r' ?\{ECO[^}]*\}','',x); x=re.sub(r' ?\(PubMed:[^)]*\)','',x); return norm(x)
SRC={'G':norm(open(OLD+'/work/concise_guide.txt',encoding='utf8').read()),
     'T17':norm(open(P+'/work/tcdb_1.A.17.1.plain.txt').read()),'T46':norm(open(P+'/work/tcdb_1.A.46.plain.txt').read()),
     'T48':norm(open(P+'/work/tcdb_1.A.48.plain.txt').read()),
     'C':norm(' || '.join(r['quotation'] for r in csv.DictReader(open(OLD+'/check_2026-11-28/values.checked.csv',encoding='utf8'))))}
for f in ['PMC14656','PMC124253','PMC3271006','PMC5599800','PMC9623876']:
    SRC['F:'+f]=norm(open(P+'/work/'+f+'.plain.txt',encoding='utf8').read())
LAB={'G':'Concise Guide 2023/24 (PMC11339754; doi 10.1111/bph.16178)','T17':'TCDB 1.A.17.1','T46':'TCDB 1.A.46','T48':'TCDB 1.A.48',
 'F:PMC14656':'Cui et al. 2001 full text (PMID 11136227; PMC14656; doi 10.1073/pnas.011370498)',
 'F:PMC124253':'Hofmann et al. 2002 full text (PMID 12032305; PMC124253; doi 10.1073/pnas.102596199)',
 'F:PMC3271006':'Storch et al. 2012 full text (PMID 22157757; PMC3271006; doi 10.1074/jbc.M111.283218)',
 'F:PMC5599800':'Broeker-Lai et al. 2017 full text (PMID 28790178; PMC5599800; doi 10.15252/embj.201696369)',
 'F:PMC9623876':'Sancho et al. 2022 author manuscript (PMID 35349300; PMC9623876; doi 10.1126/scisignal.abl5405)'}
bad=[]
def ev(key,q,label=None):
    if key.startswith('U:'):
        g=key[2:]; ok=norm(q) in utext(g); lab='UniProtKB %s (%s)'%(U[g]['Entry'],g)
    else:
        ok=norm(q) in SRC[key]; lab=label or LAB[key]
    if not ok: bad.append((key,q))
    return (lab,q)
POP=collections.OrderedDict()
def pop(pid,ruled,genes,partners,evs,second,note=''):
    POP[pid]=dict(ruled=ruled,genes=genes,partners=partners,evs=evs,second=second,note=note)
C=lambda q,lab: ev('C',q,lab)
# ---------------- populations (strict grain: joined only where a source read names the co-assembly) ----------------
pop('SLC26A7','SLC26 chloride pore',['SLC26A7'],'none named (UniProt has no subunit comment for SLC26A7)',
 [C('We found that when expressed in Xenopus oocytes or HEK293 cells SLC26A7 functions as a pH(i)-regulated Cl(-) channel with minimal OH(-)/HCO(3)(-) permeability.','Kim et al. 2005 abstract (PMID 15591059; doi 10.1074/jbc.m409162200), carried from the 27 Nov pass'),
  C('May function as a channel ( Ohana et al. , 2008 ).','TCDB 2.A.53.2.6, carried from the 28 Nov check')],
 'TCDB 2.A.53.2.6; UniProt Q8TE54 (channel, with exchanger reports)','No source read names an SLC26A7/SLC26A9 heteromer; TCDB family text (28 Nov check): SulPs "assembled as dimers composed of two identical subunits".')
pop('SLC26A9','SLC26 chloride pore',['SLC26A9'],'homodimer',
 [ev('U:SLC26A9','Homodimer'),C('We found that SLC26A9 provides a constitutively active basal Cl(-) conductance in polarized grown CFTR-expressing CFBE airway epithelial cells','Ousingsawat et al. 2012 abstract (PMID 21809345; doi 10.1002/jcp.22967), carried from the 27 Nov pass')],
 'TCDB 2.A.53.2.10 ("anion exchanger, channel and Na + -transporter": emphasis differs from UniProt, recorded 28 Nov)','Homodimer rests on UniProt alone.')
pop('KATP_Kir6.1','K_ATP Kir6.1',['KCNJ8'],'ABCC9 (SUR2) and ABCC8 (SUR1) as obligate regulatory subunits; Kir6.2 disputed (see note)',
 [ev('U:KCNJ8','Interacts with ABCC9'),ev('G','the ATP-sensitive K channels (Kir6.x, which combine with sulphonylurea receptors (SUR1-3))'),
  C('ATP-sensitive potassium channels composed of Kir6.1 and SUR1 subunits','Parsons and Hirasawa 2010 abstract (PMID 20554857; doi 10.1523/JNEUROSCI.5741-09.2010): orexin neurons, mouse slices')],
 'Concise Guide; Parsons and Hirasawa 2010 (abstract only; PMC page refused, connector returned no text)',
 'Kir6.1 with Kir6.2 in one pore: FOR Cui 2001 (full text read 12 Dec: HEK293, co-IP both ways, dominant negatives, single channels), Pountney 2001 (abstract, HEK293), Teramoto 2009 (abstract, native pig urethral smooth muscle, inferred from conductance); AGAINST Seharaseyon 2000 (abstract; A549 cells and rabbit ventricular myocytes). No source read shows or excludes it in a neuron or any central cell. Ruled two populations (17 Nov, ruling 1).')
pop('KATP_Kir6.2','K_ATP Kir6.2',['KCNJ11'],'ABCC8 (SUR1) and ABCC9 (SUR2); Kir6.1 disputed (see KATP_Kir6.1)',
 [ev('U:KCNJ11','Forms an heterooctamer with ABCC8/SUR1; one KCNJ11 homotetramer interacts with four ABCC8/SUR1 molecules. Interacts with ABCC9/SUR2'),
  ev('F:PMC14656','In conclusion, Kir 6.1 and Kir 6.2 readily coassemble to produce functional channels')],
 'Concise Guide (Kir6.x with SUR1-3)','See KATP_Kir6.1 for the co-assembly dispute.')
pop('5HT3','5-HT3',['HTR3A','HTR3B','HTR3C','HTR3D','HTR3E'],'HTR3A homopentamer; HTR3A with HTR3B, HTR3C, HTR3D or HTR3E (none of B-E functional alone)',
 [ev('U:HTR3A','Forms homopentameric as well as heteropentameric serotonin-activated cation-selective channel complexes with HTR3B or HTR3C or HTR3D or HTR3E'),
  ev('G','homo-oligomeric assemblies of 5-HT3A and hetero-oligomeric assemblies of 5-HT3A and 5-HT3B subunits have been characterised in detail')],'Concise Guide','Every pore of both reactions is built on HTR3A.')
pop('AMPA','AMPA',['GRIA1','GRIA2','GRIA3','GRIA4'],'homo- and heterotetramers of GRIA1-4',
 [ev('U:GRIA1','Homotetramer or heterotetramer of pore-forming glutamate receptor subunits'),ev('G','AMPA receptors assemble as homomers, or heteromers, that may be drawn from GluA1, GluA2, GluA3 and GluA4 subunits.')],'Concise Guide',
 'The calcium-permeable (GRIA2-lacking) and calcium-impermeable (GRIA2-containing) reactions are two permeability classes of one co-assembling set, not two disjoint subunit sets.')
pop('HCN','HCN',['HCN1','HCN2','HCN3','HCN4'],'homo- and heterotetramers',
 [ev('U:HCN1','Homotetramer. Heterotetramer with HCN2 (By similarity)'),ev('U:HCN3','Interacts with HCN1 (By similarity)'),ev('G','It is believed that the channels can form heteromers with each other, as has been shown for HCN1 and HCN4 [27].')],'Concise Guide','')
pop('NALCN','NALCN',['NALCN'],'UNC79, UNC80 (and NALF1, CALM1, not catalysts) as indispensable auxiliary subunits',
 [ev('U:NALCN','Component of the NALCN channelosome complex, composed of NALCN, NALF1, CALM1, UNC79 and UNC80; the auxiliary subunits NALF1, UNC79, and UNC80 are indispensable for channel function'),
  ev('G','UNC80 which links Navi2.1 to the protein UNC79 in the same complex [739]')],'Concise Guide','')
pop('Nax','Nax',['SCN7A'],'no pore partner; regulatory beta subunits such as SCN3B',
 [ev('U:SCN7A','The sodium channel formed by SCN7A is probably a heterooligomeric complex consisting of the ion conducting pore forming alpha subunit SCN7A and regulatory beta subunits such as SCN3B')],
 'Noland et al. 2022 as read in docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md section 1.3 ("the human NaX channel in complex with the auxiliary beta3-subunit"; the beta subunit does not change the mutant current)',
 'The single-source state of 28 Nov is closed by the 8 December Nax record. No source names a NALCN partner for SCN7A.')
pop('NMDA','NMDA',['GRIN1','GRIN2A','GRIN2B','GRIN2C','GRIN2D'],'obligate heterotetramers of GRIN1 with GRIN2A-D',
 [ev('U:GRIN1','Forms heterotetrameric channels composed of two GluN1/zeta subunits (GRIN1)'),ev('G','NMDA receptors assemble as obligate heteromers that may be drawn from GluN1, GluN2A, GluN2B, GluN2C, GluN2D, GluN3A and GluN3B subunits.')],'Concise Guide',
 'One population at this grain; the per-GluN2 classes are [P 6] and were not attempted.')
pop('TRPM4','TRPM4/5',['TRPM4'],'homotetramer; no heteromer with TRPM5 named',[ev('U:TRPM4','Homotetramer')],'none taken: the Guide tabulates TRPM4 and TRPM5 separately and states no heteromer between them','One source for the assembly.')
pop('TRPM5','TRPM4/5',['TRPM5'],'homotetramer; no heteromer with TRPM4 named',[ev('U:TRPM5','Homotetramer')],'none taken (as TRPM4)','One source for the assembly.')
pop('kainate','kainate',['GRIK1','GRIK2','GRIK3','GRIK4','GRIK5'],'GRIK1-3 homo- and heteromers; GRIK4 and GRIK5 only with GRIK1-3',
 [ev('U:GRIK3','Homotetramer, and heterotetramer with either GRIK4 or GRIK5. Can form functional heteromeric receptors with GRIK2'),ev('U:GRIK4','Can form functional heteromeric receptors with GRIK1, GRIK2 and GRIK3'),
  ev('G','GluK1-3 subunits are also capable of assembling into heterotetramers (e.g. GluK1/K2; [681, 960, 974]).')],'Concise Guide',
 'Edited and unedited forms are editing variants of the same subunits. Direction of calcium permeability: unedited (Q) is the more permeable by Egebjerg and Heinemann 1993, Burnashev et al. 1995 and the Guide; the abstract of Koehler et al. 1993 reads the other way and could not be read in full (no permitted route).')
pop('nAChR_het','nicotinic, heteromeric neuronal',['CHRNA2','CHRNA3','CHRNA4','CHRNA5','CHRNA6','CHRNB2','CHRNB3','CHRNB4'],'alpha 2-6 with beta 2-4',
 [ev('U:CHRNB2','CHRNB2/Beta-2 subunit can be combined to CHRNA2/alpha-2, CHRNA3/alpha-3 or CHRNA4/alpha-4, CHRNA5/alpha-5, CHRNA6/alpha-6 and CHRNB3/beta-3'),
  ev('G','Other nicotinic receptors are assembled as combinations of α (2-6) and β(2-4) subunits.')],'Concise Guide','Ruled one unit across the three reactions (D1).')
pop('nAChR_a7','nicotinic alpha-7',['CHRNA7'],'homopentamer; also with CHRNB2 (crosses into nAChR_het)',
 [ev('U:CHRNA7','Homopentamer. Can also form heteropentamers with CHRNB2, mainly found in basal forebrain cholinergic neurons'),ev('G','The α7, α8, and α9 subunits form functional homo-oligomers, but can also combine with a second subunit to constitute a hetero-oligomeric assembly (e.g. α7β2 and α9α10).')],'Concise Guide','')
pop('nAChR_a9','(excluded by ruling B: not brain-expressed)',['CHRNA9'],'CHRNA10 (not a catalyst)',
 [ev('U:CHRNA9','Forms homo- or heteropentameric channels in conjunction with CHRNA10'),ev('G','appears to be largely confined to cochlear and vestibular hair cells')],'Concise Guide','Still a catalyst of RCT_629595 on the 6 December build; counted in neither total.')
for g,n in [('CACNA1A','Cav2.1'),('CACNA1B','Cav2.2'),('CACNA1E','Cav2.3')]:
    pop(n,'Cav2',[g],'one alpha-1 per channel; auxiliary CACNA2D, CACNB, CACNG subunits',[ev('U:'+g,'The channel activity is directed by the pore-forming and voltage-sensitive alpha-1 subunit'),ev('G','The α 1 subunit is pore-forming and provides the binding site(s) for practically all agonists and antagonists.')],'Concise Guide','No source names two alpha-1 subunits in one pore.')
pop('TRPA1','TRPA1',['TRPA1'],'homotetramer',[ev('U:TRPA1','Homotetramer')],'none taken in this pass for the assembly; the Guide tabulates TRPA1 alone','')
pop('TRPV1','TRPV1',['TRPV1'],'homotetramer; may form a heteromer with TRPV3 (crosses into TRPV3)',[ev('U:TRPV1','Homotetramer'),ev('U:TRPV1','Interacts with TRPV3 and may also form a heteromeric channel with TRPV3')],'none taken for the assembly','')
pop('TRPC1/4','TRPC1/4',['TRPC1','TRPC4'],'TRPC1 with TRPC4 (TRPC4 also a homotetramer); in native mouse brain TRPC1, TRPC4 and TRPC5 assemble with each other',
 [ev('U:TRPC1','Heterotetramer with TRPC4 and/or TRPC5. Forms a heteromeric ion channel with TRPC4, with a 1:3 TRPC1:TRPC4 stoichiometry. Unlike other TRP channel proteins, does not form a homomeric channel'),
  ev('F:PMC124253','TRPC1 has the ability to form channel complexes together with TRPC4 and TRPC5'),
  ev('F:PMC5599800','Thus, TRPC1/4/5 channels may form ternary assemblies (TRPC1‐C4‐C5), as well as heteromers from two distinct subunits (TRPC1‐TRPC4, TRPC1‐TRPC5, TRPC4‐TRPC5). The formation of TRPC homomeric channels cannot be excluded by the results of the MS analysis either.')],
 'Hofmann 2002 (HEK293; FRET, co-IP, dominant negatives, cotrafficking); Broeker-Lai 2017 (mouse brain and hippocampus membranes, knockout-controlled affinity purification with mass spectrometry)',
 'TRPC1/4 and TRPC1/5 are not disjoint by the native-brain source: ternary and TRPC4-TRPC5 assemblies are named. Two populations is the ruling ("keep 1/4 and 1/5 as nodes since the proportions for splitting can\'t be sourced"). Storch 2012 (full text: HEK293 co-expression, electrophysiology; Gn11 immortalised GnRH neurons) has TRPC1 also with TRPC3, -6 and -7; Hofmann 2002 and Broeker-Lai 2017 do not.')
pop('TRPC1/5','TRPC1/5',['TRPC1','TRPC5'],'TRPC1 with TRPC5 (TRPC5 also a homotetramer); see TRPC1/4',
 [ev('U:TRPC5','Homotetramer. Heterotetramer with TRPC1 and/or TRPC4'),C('We demonstrate here that TRPC1 and TRPC5 are subunits of a heteromeric neuronal channel.','Struebing et al. 2001 abstract (PMID 11301024; doi 10.1016/s0896-6273(01)00240-9)'),
  ev('F:PMC5599800','TRPC1, TRPC4, and TRPC5 assemble into heteromultimers with each other, but not with other TRP family members in the mouse brain and hippocampus')],'Struebing 2001; Broeker-Lai 2017','See TRPC1/4.')
pop('TRPC3/6/7','TRPC3/6/7',['TRPC3','TRPC6','TRPC7'],'homo- or heterotetramers within TRPC3/6/7',
 [ev('F:PMC124253','All other TRPCs exclusively assemble into homo- or heterotetramers within the confines of TRPC subfamilies—e.g., TRPC4/5 or TRPC3/6/7'),ev('U:TRPC3','Homotetramer')],
 'the Guide groups TRPC3/C6/C7 as one subgroup without stating the heteromer; UniProt states no TRPC3/6/7 heteromer','The heteromer rests on one primary source (Hofmann 2002, HEK293).')
pop('TRPM1/3','TRPM1/3',['TRPM1','TRPM3'],'TRPM3 homotetramer; heteromultimer with TRPM1',[ev('U:TRPM3','Interacts with TRPM1; the interaction results in the formation of a heteromultimeric cation channel complex that are functionally different from the homomeric channels')],'none taken','One source (UniProt, two entries). TRPM1 is below 1 TPM in every GTEx brain tissue (0.77); TRPM3 is not.')
pop('TRPM2','TRPM2',['TRPM2'],'homotetramer',[ev('U:TRPM2','Homotetramer')],'none taken','')
pop('TRPM6/7','TRPM6/7',['TRPM6','TRPM7'],'TRPM6 and TRPM7 homomers and TRPM6/7 heteromers',[ev('U:TRPM6','Forms heteromers with TRPM7; TRPM6 increases the current amplitude of TRPM6/7 heteromers as compared to TRPM7 homomer'),ev('U:TRPM7','Forms heteromers with TRPM6; heteromeric channels are functionally different from the homomeric channels')],'the Guide groups TRPM6 and 7 without stating the heteromer','')
pop('TRPM8','TRPM8',['TRPM8'],'homotetramer',[ev('U:TRPM8','Homotetramer')],'none taken','')
pop('TRPV2','TRPV2',['TRPV2'],'homotetramer',[ev('U:TRPV2','Homotetramer (By similarity)')],'none taken','')
pop('TRPV3','TRPV3',['TRPV3'],'homotetramer; may form a heteromer with TRPV1',[ev('U:TRPV3','Homotetramer'),ev('U:TRPV3','Interacts with TRPV1; may form a heteromeric channel with TRPV1')],'none taken','')
pop('TRPV4','TRPV4',['TRPV4'],'homotetramer',[ev('U:TRPV4','Homotetramer (Probable)')],'none taken','')
pop('ANO1','ANO1',['ANO1'],'homodimer; co-immunoprecipitates with ANO2 (recombinant)',
 [ev('U:ANO1','Homodimer'),C('We found that TMEM16A coimmunoprecipitated with the more closely related homolog, TMEM16B, but not the more distant homolog, TMEM16F ( Fig. 1 D ).','Tien et al. 2013 full text (PMID 23576756; PMC3631655; doi 10.1073/pnas.1303672110), read 28 Nov')],
 'Sheridan et al. 2011 (PMID 21056985; Ano1 a dimer); TCDB 1.A.17.1','ANO1 with ANO2 rests on one source (Tien 2013: mouse clones in HEK293). Ruled three populations (17 Nov, ruling 2); No. 47 of the 7 December sheet asks three or two.')
pop('ANO2','ANO2',['ANO2'],'homodimer; co-immunoprecipitates with ANO1 (recombinant)',
 [ev('U:ANO2','Homodimer (By similarity)'),ev('T17','TMEM16B (Anoctamin-2, ANO2) anion channel. Exists in the membrane as a homodimer where the cytoplasmic N-terminus functions in dimerization ( Tien et al. 2013 ).')],'TCDB 1.A.17.1.3 (cites Tien 2013, so not independent of it)','See ANO1.')
pop('ANO6','ANO6',['ANO6'],'homodimer; co-immunoprecipitates with neither ANO1 nor ANO2',
 [ev('U:ANO6','Homodimer'),C('Moreover, TMEM16F did not coimmunoprecipitate with either TMEM16A or TMEM16B ( Fig. 1 F ).','Tien et al. 2013 full text (PMID 23576756; PMC3631655)'),
  ev('T17','It has also been reported to be an anion channel with delayed Ca 2+ activation ( Adomaviciene et al. 2013 ) as well as a Ca 2+ -activated cation channel with activity that is required for lipid scrambing ( Yang et al. 2012 ). However, Suzuki et al. ( 2013 ) showed that TMEM16F is a Ca 2+ -dependent phospholipid scramblase that exposes phosphatidylserine (PS) to the cell surface but lacks calcium-dependent chloride channel activity')],
 'TCDB 1.A.17.1.4 (entry text, read 12 Dec 2026)','37a (vi): TCDB\'s entry text opens "Ca 2+ -dependent phospholipid scramblase (flippase)" and records the dispute over its ion; elsewhere on the page "a largely non-selective ion channel". UniProt Q4KMQ2 opens with a nonselective cation channel and adds chloride currents in two cell types. Neither supports a chloride-selective pore; the ruling keeps ANO6 as a chloride population "on the reading that it is a channel that also scrambles".')
for g,n,part,q in [('CLCN1','ClC-1','homodimer','Homodimer'),('CLCN2','ClC-2','homodimer; auxiliary HEPACAM (not a catalyst)','Homodimer. Interacts with auxiliary subunit HEPACAM'),('CLCNKA','ClC-Ka','homodimer with BSND (barttin)','Homodimer. Interacts with BSND'),('CLCNKB','ClC-Kb','homodimer with BSND (barttin)','Interacts with BSND')]:
    pop(n,'ClC plasma-membrane channels',[g],part,[ev('U:'+g,q),ev('G','ClC-1 and ClC-2 are plasma membrane chloride channels. ClC-Ka and ClC-Kb are also plasma membrane channels (largely expressed in the kidney and inner ear) when associated with barttin')],'Concise Guide','No source read names a heterodimer between two ClC genes (a ClC-1/ClC-2 heteromer is reported in the literature and was not read).')
pop('TTYH2','TTYH2/3',['TTYH2'],'homodimer; no heteromer named',[ev('U:TTYH2','Homodimer'),ev('T48','Li et al. 2021 suggested that TTYHs are not pore forming subunits of anion channels')],'TCDB 1.A.48 (DISAGREES with UniProt on whether it is a pore)','37a (vi) disagreement: UniProt "Calcium-independent, swelling-dependent volume-regulated anion channel (VRAC-swell)"; TCDB family text: structures "seem to lack ion conducting pathways, and channel activity was not observed" (Li et al. 2021, mouse TTYH2 and TTYH3) and "did not find an indication of ion conduction" (Sukalskaia et al. 2021, human TTYH1-3). Neither primary paper was read.')
pop('TTYH3','TTYH2/3',['TTYH3'],'homodimer or homotetramer; no heteromer named',[ev('U:TTYH3','Homotetramer; disulfide-linked (By similarity). Homodimer'),ev('T48','These TTYH structures seem to lack ion conducting pathways, and channel activity was not observed.')],'TCDB 1.A.48 (DISAGREES with UniProt)','See TTYH2.')
pop('TTYH1','TTYH1',['TTYH1'],'homodimer or homotetramer',[ev('U:TTYH1','Homotetramer; disulfide-linked (By similarity). Homodimer'),ev('T48','As none of the proteins shows attributes reminiscent of an anion channel, the authors revisited functional experiments and did not find an indication of ion conduction.')],'TCDB 1.A.48 (DISAGREES with UniProt)','See TTYH2.')
for i in '1234':
    pop('BEST'+i,'bestrophins',['BEST'+i],'homomeric; "little or no interaction with other hBests" (stated for hBest1)',
     [ev('T46','Using single-molecule subunit analysis, Bharill et al. 2014 found that human Best1, 2, 3 and 4 each preferentially self-assembles into a homotetrameric channel. Thus, despite considerable conservation among human Bests, hBest1 has little or no interaction with other hBests or mTMEM16A.')]+([ev('U:BEST2','Pentamer')] if i=='2' else []),
     'UniProt: channel function for each; assembly only for BEST2 ("Pentamer")','That the four do not co-assemble rests on TCDB citing Bharill et al. 2014 (not read). Stoichiometry differs between statements (homotetramer by Bharill; pentamer by UniProt BEST2 and by Kane Dickson 2014 on the same TCDB page).')
pop('GABA_A','GABA_A',['GABRA1','GABRA2','GABRA3','GABRA4','GABRA5','GABRA6','GABRB1','GABRB2','GABRB3','GABRD','GABRG2','GABRG3','GABRQ'],'heteropentamers drawn from alpha, beta, gamma, delta, theta',
 [ev('U:GABRA2','Heteropentamer, formed by a combination of alpha (GABRA1-6), beta (GABRB1-3), gamma (GABRG1-3), delta (GABRD), epsilon (GABRE), rho (GABRR1-3), pi (GABRP) and theta (GABRQ) subunits'),ev('G','Many GABAA receptor subtypes contain α-, β- and γ-subunits with the likely stoichiometry 2α.2β.1γ [627, 908].')],'Concise Guide','UniProt lists rho among the combinable subunits ("Rho-1/GBRR1 subunits can also associate with alpha-1/GBRA1", by similarity), which crosses into GABA_A-rho.')
pop('GlyR','glycine receptor',['GLRA1','GLRA2','GLRA3','GLRB'],'alpha homopentamers; alpha with GLRB',[ev('U:GLRB','Forms heteropentamers with glycin receptor alpha subunits'),ev('G','The glycine receptor is expressed either as a homo-pentamer of α subunits, or a complex of 4α and 1β subunits [1422], that contains an intrinsic anion channel.')],'Concise Guide','No source read names two different alpha subunits in one pentamer; they are joined through GLRB.')
pop('GABA_A-rho','GABA_A-rho',['GABRR1','GABRR2','GABRR3'],'rho homo- and heteropentamers',[ev('U:GABRR1','Three rho subunits (rho-1/GBRR1, rho-2/GBRR2 and rho-3/GBRR3) coassemble either to form functional homopentamers or heteropentamers'),ev('G','The three ρ-subunits, (ρ1-3) function as either homo- or hetero-oligomeric assemblies [179, 1400].')],'Concise Guide','')
pop('GIRK','GIRK',['KCNJ3','KCNJ5','KCNJ6','KCNJ9'],'KCNJ3 with KCNJ5, KCNJ6 or KCNJ9; KCNJ5 with KCNJ6',
 [ev('U:KCNJ3','Associates with KCNJ5/GIRK4 or KCNJ6/GIRK2 to form a G protein activated heteromultimer pore-forming unit'),ev('G','while in the brain it is Kir3.1/3.2, Kir3.1/3.3 and Kir3.2/3.3')],'Concise Guide','')
pop('IK','IK (KCa3.1)',['KCNN4'],'homotetramer; "Heterotetramer of potassium channel proteins (Probable)" with no partner named',[ev('U:KCNN4','Homodimer. Homotetramer. Heterotetramer of potassium channel proteins (Probable)')],'none taken; the Guide tabulates KCa3.1 alone','One source for the assembly.')
pop('BK','BK',['KCNMA1'],'homotetramer; KCNMB1-4 accessory',[ev('U:KCNMA1','Homotetramer; which constitutes the calcium-activated potassium channel'),ev('U:KCNMA1','Beta and gamma subunits are accessory, and modulate its activity')],'Concise Guide tabulates KCa1.1 (KCNMA1) as the channel','')
pop('SK','SK',['KCNN1','KCNN2','KCNN3'],'heteromultimers among KCNN1-3',[ev('U:KCNN1','Heteromultimer with KCNN2 and KCNN3'),ev('G','the pore-forming a subunits form tetramers and heteromeric channels may be formed within subfamilies')],'Concise Guide (a permission within subfamilies, not a named SK heteromer)','')
pop('Kir1.1','Kir1.1/Kir4.1/Kir5.1 ("potassium transport channels")',['KCNJ1'],'none named',[ev('U:KCNJ1','Interacts with SGK1 and SLC9A3R2/NHERF2')],'Concise Guide tabulates Kir1.1 alone; no heteromer with Kir4.1 or Kir5.1 is stated in either source','UniProt\'s subunit comment for KCNJ1 names no channel partner.')
pop('Kir4.1/5.1','Kir1.1/Kir4.1/Kir5.1 ("potassium transport channels")',['KCNJ10','KCNJ16'],'KCNJ10 homotetramer; KCNJ10 with KCNJ16 (KCNJ16 also with KCNJ15, "May" with KCNJ2)',
 [ev('U:KCNJ10','Homotetramer (By similarity). In kidney cells, it forms heteromeric channels with Kir5.1/KCNJ16'),ev('U:KCNJ16','It forms heteromeric channels with Kir4.1/KCNJ10')],'none taken: the Guide tabulates Kir4.1, Kir4.2 and Kir5.1 together and states no heteromer','UniProt states the heteromer for kidney cells; a central (astroglial) Kir4.1/Kir5.1 source was not read.')
pop('Kir2','Kir2',['KCNJ2','KCNJ12','KCNJ4'],'KCNJ2 with KCNJ4; KCNJ12 with KCNJ4',[ev('U:KCNJ4','Homomultimeric and heteromultimeric association with KCNJ2 and KCNJ12'),ev('G','The pore-forming α subunits form tetramers, and heteromeric channels may be formed within subfamilies')],'Concise Guide','')
pop('Kir2.4','Kir2',['KCNJ14'],'none named (UniProt has no subunit comment for KCNJ14)',[ev('G','The pore-forming α subunits form tetramers, and heteromeric channels may be formed within subfamilies')],'none','No source read names KCNJ14 in a pore with another Kir2 subunit; the Guide tabulates it as Kir2.4.')
# Kv
pop('Kv1','Kv',['KCNA1','KCNA2','KCNA4','KCNA5','KCNA6','KCNA7'],'homo- and heterotetramers among these six; KCNAB1-3 beta subunits',
 [ev('U:KCNA1','Homotetramer and heterotetramer with other channel-forming alpha subunits, such as KCNA2, KCNA4, KCNA5, KCNA6 and KCNA7'),ev('G','Heteromeric channels can only be formed within subfamilies (e.g. Kv1.1 with Kv1.2; Kv7.2 with Kv7.3)')],'Concise Guide','')
pop('Kv1.3','Kv',['KCNA3'],'"Homotetramer"; no Kv1 partner named in the sources read',[ev('U:KCNA3','Homotetramer')],'none','Joined to Kv1 by no source read (UniProt names KCNA2, KCNA4, KCNA5, KCNA6, KCNA7 for KCNA1, not KCNA3); a primary source may name it.')
pop('Kv1.8','Kv',['KCNA10'],'"Homotetramer"; no Kv1 partner named',[ev('U:KCNA10','Homotetramer')],'none','As Kv1.3.')
pop('Kv2','Kv',['KCNB1','KCNB2','KCNF1','KCNG1','KCNG2','KCNG3','KCNG4','KCNS1','KCNS2','KCNS3','KCNV1','KCNV2'],'KCNB1/KCNB2 homo- and heterotetramers, and with the non-conducting KCNF, KCNG, KCNS, KCNV subunits',
 [ev('U:KCNB1','Homotetramer or heterotetramer with KCNB2. Heterotetramer with non-conducting channel-forming alpha subunits such as KCNF1, KCNG1, KCNG3, KCNG4, KCNH1, KCNH2, KCNS1, KCNS2, KCNS3 and KCNV1'),ev('U:KCNG2','Heterodimer with KCNB1'),ev('U:KCNV2','Heteromultimer with KCNB1, KCNC1 and KCNF1. Does not form homomultimers')],
 'Concise Guide (within-subfamily rule; DISAGREES with the cross-subfamily partners UniProt lists)','UniProt lists KCNH1 and KCNH2 among KCNB1\'s non-conducting partners and KCNC1 as a partner of KCNV2, against the Guide\'s "can only be formed within subfamilies"; recorded, not settled.')
pop('Kv3','Kv',['KCNC1','KCNC2','KCNC3'],'KCNC1 with KCNC2 and with KCNC3',[ev('U:KCNC1','Heteromultimer with KCNC2 (By similarity). Heterotetramer with KCNC3')],'Concise Guide (within-subfamily rule)','')
pop('Kv3.4','Kv',['KCNC4'],'"Heterotetramer of potassium channel proteins (By similarity)", no partner named',[ev('U:KCNC4','Homotetramer (Probable). Heterotetramer of potassium channel proteins (By similarity)')],'none','Joined to Kv3 by no source read.')
pop('Kv4','Kv',['KCND1','KCND2','KCND3'],'homo- and heterotetramers among KCND1-3',[ev('U:KCND2','Homotetramer or heterotetramer with KCND1 or KCND3')],'Concise Guide (within-subfamily rule)','')
pop('Kv7','Kv',['KCNQ1','KCNQ2','KCNQ3','KCNQ4','KCNQ5'],'KCNQ2 with KCNQ3; KCNQ3 with KCNQ5; KCNQ5 with KCNQ1; KCNQ4 "May" with KCNQ3',
 [ev('U:KCNQ3','Heterotetramer with KCNQ2; forms heterotetrameric native M-channel responsible for the M-current'),ev('U:KCNQ5','Heterotetramer with KCNQ1; forms a functional voltage-gated potassium channel'),ev('G','Heteromeric channels can only be formed within subfamilies (e.g. Kv1.1 with Kv1.2; Kv7.2 with Kv7.3)')],'Concise Guide','KCNQ1 is joined through KCNQ5 alone (UniProt); the neuronal M-channel is KCNQ2/3/5.')
pop('Kv10','Kv',['KCNH1','KCNH5'],'KCNH1 with KCNH5',[ev('U:KCNH1','Heteromultimer with KCNH5/EAG2')],'UniProt KCNH5 ("Heteromultimer with KCNH1/EAG")','Two UniProt entries, one source.')
pop('Kv11','Kv',['KCNH2','KCNH6','KCNH7'],'KCNH2 with KCNH6 and KCNH7',[ev('U:KCNH2','Heteromultimer with KCNH6/ERG2 and KCNH7/ERG3 (By similarity)'),ev('U:KCNH6','can associate only within their subfamily')],'none beyond UniProt','')
for g,n in [('KCNH8','Kv12.1'),('KCNH3','Kv12.2'),('KCNH4','Kv12.3')]:
    pop(n,'Kv',[g],'"homo- or heterotetrameric complex", no partner named',[ev('U:'+g,'The potassium channel is probably composed of a homo- or heterotetrameric complex of pore-forming alpha subunits that can associate with modulating beta subunits')],'none','No source read names a Kv12 heteromer.')
pop('TREK','TREK/TRAAK',['KCNK2','KCNK4','KCNK10'],'homodimers and heterodimers among KCNK2, KCNK4, KCNK10; also KCNK2 with KCNK1 and with KCNK18 (cross-reaction)',
 [ev('U:KCNK4','Forms heterodimers with other 2-pore domain K(+) channel subunits, such as KCNK2 and KCNK10'),ev('G','Some of the K2P subunits can form heterodimers across subfamilies (e.g. K2P3.1 with K2P9.1)')],'Concise Guide (general statement)','')
pop('THIK1','THIK',['KCNK13'],'homodimer; heterodimer with KCNK12 (not a catalyst)',[ev('U:KCNK13','Homodimer. Heterodimer with KCNK12')],'none taken','')
pop('TWIK1','TWIK',['KCNK1'],'homodimer; heterodimers with KCNK2, KCNK3, KCNK9 (all cross-reaction)',[ev('U:KCNK1','In astrocytes, forms mostly heterodimeric potassium channels with KCNK2, with only a minor proportion of functional channels containing homodimeric KCNK1 (By similarity). Interacts with KCNK3 and KCNK9, forming functional heterodimeric channels')],'none taken','By UniProt the astrocytic TWIK1 pore is mostly a TWIK1/TREK1 heterodimer, which spans RCT_1299304 and RCT_1296348.')
pop('TWIK2','TWIK',['KCNK6'],'homodimer',[ev('U:KCNK6','Homodimer; disulfide-linked. Dimerization is essential to form a functional channel'),ev('U:KCNK6','K(+) channel that conducts outward rectifying currents at the membranes of the endolysosomal system')],'none taken','UniProt places its currents at endolysosomal membranes, which bears on whether it is a plasma-membrane pore at VM_c.')
pop('KCNK7','TWIK',['KCNK7'],'homodimer',[ev('U:KCNK7','Homodimer'),ev('U:KCNK7','No channel activity observed in vitro as protein remains in the endoplasmic reticulum')],'none taken','UniProt: "Probable potassium channel subunit. No channel activity observed in vitro".')
pop('TASK','TASK',['KCNK3','KCNK9'],'homodimers; KCNK3 with KCNK9; each also with KCNK1 (cross-reaction)',[ev('U:KCNK9','Homodimer. Heterodimer with KCNK1. Heterodimer with KCNK3 (By similarity)'),ev('G','Some of the K2P subunits can form heterodimers across subfamilies (e.g. K2P3.1 with K2P9.1)')],'Concise Guide','')
pop('TRESK','TRESK',['KCNK18'],'homodimer; heterodimers with KCNK2 and KCNK10 (cross-reaction)',[ev('U:KCNK18','Homodimer. Heterodimer with KCNK2. Heterodimer with KCNK10')],'none taken','')
pop('TALK','TALK',['KCNK16','KCNK17'],'homodimers; KCNK16 with KCNK17; each with KCNK5 (not a catalyst)',[ev('U:KCNK16','Homodimer; disulfide-linked. Heterodimer with KCNK17 and KCNK5')],'UniProt KCNK17 (same source)','')
pop('ASIC1-3','ASIC',['ASIC1','ASIC2','ASIC3'],'homo- and heterotrimers',[ev('U:ASIC2','Forms heterotrimers with ASIC1'),ev('U:ASIC2','Forms heterotrimers with ASIC3'),ev('G','ASIC subunits contain 2 TM domains and assemble as homo- or hetero-trimers')],'Concise Guide','')
pop('ASIC5','ASIC',['ASIC5'],'homotrimer; no heterotrimer named',[ev('U:ASIC5','Forms homotrimeric channels'),ev('U:ASIC5','Forms bile acid-gated sodium channels and may play a role in bile acid-dependent absorption and secretion by epithelial cells of the bile ducts')],'none taken (the Guide names BASIC as a separate "orphan" channel)','Not gated by protons by UniProt\'s description; a bile-duct epithelial channel.')
pop('ENaC','ENaC',['SCNN1A','SCNN1B','SCNN1D','SCNN1G'],'heterotrimer alpha-beta-gamma or delta-beta-gamma',[ev('U:SCNN1D','Can form an alternative heterotrimeric epithelial sodium channel (ENaC), composed of a delta (SCNN1D), beta (SCNN1B), and gamma (SCNN1G) subunit'),ev('G','ENaC activity can be reconstituted fully only as a heterotrimer with an αβγ or a δβγ composition [584].')],'Concise Guide','Whether ENaC sits on a central cell class was examined by no pass.')
for g in ['SCN1A','SCN2A','SCN3A','SCN4A','SCN5A','SCN8A','SCN9A','SCN10A','SCN11A']:
    n={'SCN1A':'Nav1.1','SCN2A':'Nav1.2','SCN3A':'Nav1.3','SCN4A':'Nav1.4','SCN5A':'Nav1.5','SCN8A':'Nav1.6','SCN9A':'Nav1.7','SCN10A':'Nav1.8','SCN11A':'Nav1.9'}[g]
    pop(n,'Nav',[g],'one alpha subunit per channel; SCN1B-4B regulatory',[ev('G','Sodium channels comprise of one pore-forming α subunit, which may be associated with either one or two β subunits [516].')]+([ev('U:SCN1A','consists of an ion-conducting alpha subunit SCN1A which is functional on its own')] if g=='SCN1A' else []),'UniProt (SCN1A: "functional on its own"); Concise Guide','No source names two alpha subunits in one pore.')
pop('P2X1-6','P2X',['P2RX1','P2RX2','P2RX3','P2RX4','P2RX5','P2RX6'],'homotrimers and heterotrimers: P2RX1 with P2RX2, P2RX4, P2RX5; P2RX2 with P2RX3 and P2RX6',
 [ev('U:P2RX1','Forms heterodimer with P2RX2. Forms heterodimer with P2RX4. Forms heterodimer with P2RX5'),ev('U:P2RX3','Forms heterotrimer with P2RX2'),ev('U:P2RX6','Forms heterotrimer with P2RX2'),
  ev('G','Native receptors may occur as either homotrimers (e.g. P2X1 in smooth muscle) or heterotrimers (e.g. P2X2:P2X3 in the nodose ganglion [1264], P2X1:P2X5 in mouse cortical astrocytes [652]')],'Concise Guide','')
pop('P2X7','P2X',['P2RX7'],'homotrimer; "Interacts with P2RX7" stated for P2RX4, no heterotrimer named',[ev('U:P2RX7','Homotrimers'),ev('U:P2RX4','Interacts with P2RX7 (via C-terminus); this interaction is functional only in the presence of ATP')],'none taken','')
for g,n in [('CACNA1C','Cav1.2'),('CACNA1D','Cav1.3'),('CACNA1F','Cav1.4'),('CACNA1S','Cav1.1')]:
    q={'CACNA1C':'it contains only one of each type of subunit','CACNA1D':'The channel activity is directed by the pore-forming and voltage-sensitive alpha-1 subunit','CACNA1F':'The channel activity is directed by the pore-forming and voltage-sensitive alpha-1 subunit','CACNA1S':'Component of a calcium channel complex consisting of a pore-forming alpha subunit (CACNA1S) and the ancillary subunits CACNB1 or CACNB2, CACNG1 and CACNA2D1'}[g]
    pop(n,'Cav1',[g],'one alpha-1 per channel',[ev('U:'+g,q),ev('G','The α 1 subunit is pore-forming and provides the binding site(s) for practically all agonists and antagonists.')],'Concise Guide','')
for g,n in [('CACNA1G','Cav3.1'),('CACNA1H','Cav3.2'),('CACNA1I','Cav3.3')]:
    pop(n,'Cav3',[g],'one alpha-1 per channel (UniProt states no assembly for this entry)',[ev('G','The α 1 subunit is pore-forming and provides the binding site(s) for practically all agonists and antagonists.')],'none for this alpha-1 in particular','UniProt\'s subunit comment for this gene states no channel assembly.')
pop('ORAI','ORAI',['ORAI1','ORAI2','ORAI3'],'homomeric and heteromeric ORAI complexes',[ev('U:ORAI1','Oligomerizes in homomeric and heteromeric ORAI complexes. Native CRAC channels most likely consist of hexameric ORAI heteromers, implying that diverse ORAI1, ORAI2 and ORAI3 subunit combinations'),ev('G','ORAI1 and ORAI2 proteins form heteromeric complexes that constitute the pore of Ca2+ release-activated Ca2+ (CRAC) channels.')],'Concise Guide','')
# ---------------- reactions ----------------
RX=collections.OrderedDict([
('MAR06058',(['SLC26A7','SLC26A9'],'')),
('MAR06534',(['SLC26A7','SLC26A9'],'SLC26A2 and SLC26A8 are carriers by UniProt and TCDB (28 Nov): the ruled carrier node, not a pore population.')),
('MAR05433',(['KATP_Kir6.1','KATP_Kir6.2'],'ABCC8, ABCC9 regulatory (SUR), joined to each Kir6 by the gene rule (all four pairs).')),
('RCT_9648983',(['5HT3'],'')),('RCT_975311',(['5HT3'],'')),
('RCT_399711',(['AMPA'],'')),('RCT_399712',(['AMPA'],'')),('RCT_420980',(['AMPA'],'')),('RCT_438037',(['AMPA'],'')),
('RCT_1296043',(['HCN'],'')),
('RCT_2730664',(['NALCN'],'UNC79, UNC80 auxiliary.')),
('RCT_432164',(['NMDA'],'ACTN2, CAMK2A, CAMK2B, CAMK2D, CAMK2G, DLG1-4, LRRC7, NEFL are not pore subunits by their UniProt function comments (scaffold, kinase, cytoskeleton).')),
('RCT_3295580',(['TRPM4','TRPM5'],'')),
('RCT_451310',(['kainate'],'')),('RCT_451311',(['kainate'],'CALM1, DLG1, DLG3, DLG4, NCALD are not pore subunits.')),
('RCT_622325',(['nAChR_het'],'')),('RCT_622326',(['nAChR_het'],'')),('RCT_629595',(['nAChR_het','nAChR_a7','nAChR_a9'],'')),
('RCT_210420',(['Cav2.1','Cav2.2','Cav2.3'],'CACNA2D2, CACNA2D3, CACNB1-4, CACNG2, CACNG4 auxiliary.')),
('RCT_3295579',(['TRPA1','TRPV1','TRPC1/4','TRPC1/5','TRPC3/6/7','TRPM1/3','TRPM2','TRPM6/7','TRPM8','TRPV2','TRPV3','TRPV4'],'')),
('RCT_9701055',(['TRPA1'],'')),('RCT_9701141',(['TRPV1'],'')),
('RCT_2684901',(['ANO1','ANO2','ANO6'],'ANO3, ANO4, ANO5, ANO7, ANO8, ANO10: scramblases or "Does not exhibit calcium-activated chloride channel (CaCC) activity" (UniProt); ANO9 "PKA-activated nonselective cation channel" (UniProt). Their removal is ruled (37a v) and not built.')),
('RCT_2744228',(['ClC-1','ClC-2','ClC-Ka','ClC-Kb'],'BSND (barttin) regulatory subunit of the two ClC-K channels.')),
('RCT_2744242',(['TTYH2','TTYH3'],'')),('RCT_2744349',(['TTYH1'],'')),
('RCT_2744361',(['BEST1','BEST2','BEST3','BEST4'],'')),
('RCT_9659568',(['ANO1'],'')),
('RCT_975340',(['GABA_A'],'ARHGEF9 (collybistin) is a GEF, not a subunit.')),
('RCT_975389',(['GlyR'],'')),('RCT_975449',(['GABA_A-rho'],'')),
('RCT_1013020',(['GIRK'],'GABBR1, GABBR2, GNB1-5, GNG2-13, GNGT1, GNGT2: the gating receptor and G beta-gamma, not pore subunits. KCNJ2, KCNJ4, KCNJ10, KCNJ12, KCNJ15, KCNJ16: no source names a Kir3 partner for them; their removal is ruled (17 Nov, ruling 4) and not built.')),
('RCT_1296024',(['KATP_Kir6.1','KATP_Kir6.2'],'ABCC8 (SUR1) regulatory.')),
('RCT_1296035',(['IK'],'')),('RCT_1296037',(['BK'],'KCNMB1-4 accessory.')),('RCT_1296039',(['SK'],'')),
('RCT_1296045',(['Kir1.1','Kir4.1/5.1'],'')),
('RCT_1296046',(['Kir2','Kir2.4'],'')),
('RCT_1296127',(['Kv1','Kv1.3','Kv1.8','Kv2','Kv3','Kv3.4','Kv4','Kv7','Kv10','Kv11','Kv12.1','Kv12.2','Kv12.3'],'KCNAB1, KCNAB2, KCNAB3 are beta (auxiliary) subunits of Kv1 channels.')),
('RCT_1296348',(['TREK'],'')),('RCT_1299297',(['THIK1'],'')),('RCT_1299304',(['TWIK1','TWIK2','KCNK7'],'')),('RCT_1299318',(['TASK'],'')),('RCT_1299338',(['TRESK'],'')),('RCT_1299359',(['TALK'],'')),
('RCT_1369017',(['KATP_Kir6.1','KATP_Kir6.2'],'ABCC9 (SUR2) regulatory.')),
('RCT_2671885',(['ASIC1-3','ASIC5'],'')),
('RCT_2672334',(['ENaC'],'')),
('MAR_HCN_CURRENT',(['HCN'],'')),
('MAR_SODIUM_LEAK',(['NALCN','Nax'],'')),
('MAR_NAV_SODIUM',(['Nav1.1','Nav1.2','Nav1.3','Nav1.4','Nav1.5','Nav1.6','Nav1.7','Nav1.8','Nav1.9'],'')),
('MAR_P2X_CATION_ENTRY',(['P2X1-6','P2X7'],'')),
('MAR_CAV1_CALCIUM',(['Cav1.2','Cav1.3','Cav1.4','Cav1.1'],'')),
('MAR_CAV3_CALCIUM',(['Cav3.1','Cav3.2','Cav3.3'],'')),
('MAR_ORAI_CALCIUM',(['ORAI'],'')),
('MAR_ENAC_SODIUM',(['ENaC'],'')),
])
if bad:
    for b in bad: print('QUOTE NOT FOUND:',b)
    sys.exit(1)
rxrows={r['reaction_id']:r for r in csv.DictReader(open(W+'item37a_pore_reactions_2026-12-06.csv',encoding='utf8'))}
gene={r['gene']:r for r in csv.DictReader(open(W+'item37a_pore_reactions_2026-12-06_catalyst_genes.csv',encoding='utf8'))}
assert set(RX)==set(rxrows), set(rxrows)^set(RX)
GT=json.load(open(P+'/work/gtex_brain_max.json'))
def tpm(g):
    return GT.get(g)
out=[]; used=collections.defaultdict(list)
for rid,(pids,rnote) in RX.items():
    cats=[g.strip() for g in rxrows[rid]['catalyst_genes'].split(',')]
    cats=[re.sub(r' \(graph only.*','',g) for g in cats]
    assigned=set()
    for pid in pids:
        p=POP[pid]; here=[g for g in p['genes'] if g in cats]
        if not here: print('NO GENE OF',pid,'IN',rid, cats); sys.exit(1)
        assigned|=set(here); used[pid].append(rid)
        low=[g for g in p['genes'] if (tpm(g) is None or tpm(g)<1.0)]
        allow=all((tpm(g) is None or tpm(g)<1.0) for g in p['genes'])
        out.append(dict(reaction_id=rid,reaction_name=rxrows[rid]['reaction_name'],pore_class=rxrows[rid]['pore_class'],
          catalyst_genes_of_this_population_in_the_reaction=', '.join(here),population_id=pid,population_at_reaction_grain=p['ruled'],
          co_assembling_partners=p['partners'],evidence=' | '.join('%s: "%s"'%(l,q) for l,q in p['evs']),
          source=' ; '.join(dict.fromkeys(l for l,q in p['evs'])),second_source=p['second'],
          pore_genes_below_1_TPM_in_every_GTEx_brain_tissue=', '.join('%s (%.2f)'%(g,tpm(g)) if tpm(g) is not None else g+' (absent)' for g in low),no_pore_gene_reaches_1_TPM='yes' if allow else 'no',
          note=p['note'],reaction_note='',other_catalysts_not_in_a_population=''))
    rest=[g for g in cats if g not in assigned]
    first=[o for o in out if o['reaction_id']==rid][0]; first['reaction_note']=rnote; first['other_catalysts_not_in_a_population']=', '.join(rest)
for o in out: o['reactions_holding_this_population']='; '.join(used[o['population_id']])
cols=['reaction_id','reaction_name','pore_class','catalyst_genes_of_this_population_in_the_reaction','population_id','population_at_reaction_grain','reactions_holding_this_population','co_assembling_partners','evidence','source','second_source','pore_genes_below_1_TPM_in_every_GTEx_brain_tissue','no_pore_gene_reaches_1_TPM','note','other_catalysts_not_in_a_population','reaction_note']
w=csv.DictWriter(open(W+'item37a_same_pore_populations_2026-12-12.csv','w',encoding='utf8',newline=''),fieldnames=cols); w.writeheader(); [w.writerow(o) for o in out]
# ---------------- counts ----------------
live=[p for p in POP if p!='nAChR_a9']
fine=len(live); ruled=sorted(set(POP[p]['ruled'] for p in live))
print('rows',len(out),'reactions',len(RX)); print('strict populations',fine); print('reaction-grain populations',len(ruled))
multi=[p for p in live if len(used[p])>1]; print('strict populations on >1 reaction',len(multi),multi)
rmulti=collections.defaultdict(set)
for p in live:
    for r in used[p]: rmulti[POP[p]['ruled']].add(r)
print('reaction-grain populations on >1 reaction',sum(1 for k,v in rmulti.items() if len(v)>1),[k for k,v in rmulti.items() if len(v)>1])
nodes_ruled=set((r,POP[p]['ruled']) for p in live for r in used[p]); print('pore nodes (reaction x reaction-grain population)',len(nodes_ruled))
print('pore nodes strict',sum(len(used[p]) for p in live))
nob=[p for p in live if all((tpm(g) is None or tpm(g)<1.0) for g in POP[p]['genes'])]; print('strict populations with no pore gene at 1 TPM (GTEx)',len(nob),nob)
allg=set(g for p in POP.values() for g in p['genes']); print('pore-forming genes placed',len(allg))
json.dump({'fine':live,'ruled':ruled,'multi':multi,'nob':nob,'used':used},open(P+'/work/counts.json','w'),indent=1)
