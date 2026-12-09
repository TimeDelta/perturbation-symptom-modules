F="docs/records/2026-12/golgi_calcium_pair_2026-12-08.progress.md"
K="dated_record"
W={
 "liss":("Lissandron 2010, PNAS, trans-Golgi Ca2+ store","10.1073/pnas.1004702107","20439740"),
 "pint":("Pinton 1998, EMBO J, Golgi Ca2+ store","10.1093/emboj/17.18.5298","9736609"),
 "vanb":("Van Baelen 2004, BBA Mol Cell Res, Golgi pumps","10.1016/j.bbamcr.2004.08.018","15590060"),
 "wong":("Wong 2013, J Mol Cell Biol, Golgi Ca2+ heterogeneity","10.1093/jmcb/mjt024","23918284"),
 "cifu":("Cifuentes 2001, Cell Signal, ryanodine sites in neuronal Golgi","10.1016/s0898-6568(01)00132-2","11369517"),
 "sepu":("Sepulveda 2009, J Neurosci, SPCA1 silencing","10.1523/jneurosci.2014-09.2009","19793975"),
 "greo":("Greotti 2019, Cell Calcium, familial AD presenilin Golgi","10.1016/j.ceca.2019.02.005","30822648"),
 "aule":("Aulestia 2015, Biochem J, Golgi subcompartments","10.1042/bj20141358","25511127"),
 "li13":("Li 2013, Neurosignals, Golgi Ca2+ review","10.1159/000350471","23796968"),
 "zatt":("Zatti 2006, Cell Calcium, presenilin Golgi aequorin","10.1016/j.ceca.2006.03.002","16620965"),
 "brun":("Brunello 2009, J Cell Mol Med, presenilin ER Ca2+","10.1111/j.1582-4934.2009.00755.x","19382908"),
}
SEC8="golgi_calcium_pair_2026-12-08.md section 8 (licence table) names it unverified"
def e(line,w,state,cls,second=""):
    t,d,p=W[w]
    return dict(path=F,line=line,work=t,doi=d,pmid=p,kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
L=[
 e(28,"liss",'Licence line on PMC page: "Freely available online through the PNAS open access option." (no licence named)',"unverified","record section 8: PubMed copyright tool 'not_available'; terms of the PNAS OA option not read, licence 'unverified'"),
 e(63,"wong",'Licence line in text: "(c) The Author (2013). Published by Oxford University Press ... All rights reserved." (rights line read in Consensus rendering; no licence entry)',"unverified","PubMed copyright tool 'not_available' (line 97); record section 8 quotes the same rights line"),
 e(89,"liss","Next: ...; licences; bib. (licences of the pass's sources not yet looked up at this step; applies to all its works)","pending_or_owed",""),
 e(97,"liss",'PubMed connector copyright tool: "not_available"',"unverified","PMC page line 'Freely available online through the PNAS open access option' (line 28); record section 8 'unverified'"),
 e(97,"pint",'PubMed connector copyright tool: "not_available"',"unverified","record section 8: none stated on PMC page; 'Unverified'"),
 e(97,"vanb",'PubMed connector copyright tool: "not_available"',"unverified","record section 8: Europe PMC licence field empty; 'Unverified'"),
 e(97,"wong",'PubMed connector copyright tool: "not_available"',"unverified","rights line 'All rights reserved' (line 63)"),
 e(97,"cifu",'PubMed connector copyright tool: "not_available"',"unverified","record section 8: Europe PMC licence field empty; 'Unverified'"),
 e(98,"sepu",'PubMed copyright tool: "Copyright (c) 2009 Society for Neuroscience ..." (rights line, no licence type)',"unverified","Europe PMC licence field 'cc by-nc-sa' (line 116); record section 8: the two disagree, 'unverified'"),
 e(116,"sepu",'Europe PMC record: licence field "cc by-nc-sa" (reported, not checked on the article)',"unverified","SfN copyright line from PubMed copyright tool (line 98) disagrees; record section 8 'unverified'"),
 e(117,"greo",'Europe PMC record: licence field "cc by-nc-nd" (abstract only read; field reported, not verified on the article)',"unverified","record section 8: 'reported and not verified on the article'"),
 e(121,"sepu","Remaining: ... update licence table with the two Europe PMC licence fields (owed at that step)","pending_or_owed","Europe PMC 'cc by-nc-sa'"),
 e(121,"greo","Remaining: ... update licence table with the two Europe PMC licence fields (owed at that step)","pending_or_owed","Europe PMC 'cc by-nc-nd'"),
 e(123,"li13",'Europe PMC record for Li 2013 = PMID 23796968: licence field "cc by-nc" (reported)',"unverified","record section 8: 'Reported from the record, not verified on the article page'"),
 e(212,"brun",'PubMed copyright tool: 19382908 = "(c) 2009 The Authors Journal compilation (c) 2009 Foundation for Cellular and Molecular Medicine/Blackwell Publishing Ltd" (source pmc, no licence type)',"unverified","record section 8: Europe PMC licence field empty, isOpenAccess Y; terms 'unverified'"),
 e(213,"zatt",'PubMed copyright tool: 16620965 = not_available',"unverified","record section 8: Europe PMC licence field empty; OpenAlex oa_status closed; 'Unverified'"),
]
for w in ["liss","pint","sepu","vanb","cifu","aule","zatt","brun","greo","li13"]:
    L.append(e(228,w,'FIX PASS DONE: "Still open: ... licences named unverified (addresses now in section 8)"',"unverified",SEC8))
