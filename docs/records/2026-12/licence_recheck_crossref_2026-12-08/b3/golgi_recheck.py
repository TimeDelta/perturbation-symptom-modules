exec(open("/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/b3/golgi_progress.py").read().split("L=[")[0])
F="docs/records/2026-12/golgi_calcium_pair_2026-12-08.recheck.md"
def e(line,w,state,cls,second=""):
    t,d,p=W[w]
    return dict(path=F,line=line,work=t,doi=d,pmid=p,kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
L=[
 e(49,"zatt",'Saved Europe PMC record: "isOpenAccess": "N", licence null; OpenAlex "oa_status": "closed"',"unverified","PubMed copyright tool not_available (progress log line 213); record section 8 'Unverified'"),
 e(77,"brun","The XML's <permissions> holds only the copyright statement section 8 quotes, and no licence element; the PubMed copyright tool returns the same statement","unverified","record section 8: rights line, Europe PMC licence field empty, terms 'unverified'"),
 e(105,"zatt",'Licences: the two rows the fix added (Zatti 2006, Brunello 2009) ... "both are named unverified. No licence is relied on for anything entering the repository."',"unverified",SEC8),
 e(105,"brun",'Licences: the two rows the fix added (Zatti 2006, Brunello 2009) ... "both are named unverified."',"unverified",SEC8),
 e(126,"brun",'"The article\'s terms are unverified, so whether the copy goes in the pages folder or only its address and hash are recorded is for the session." (decision rests on the licence)',"unverified","copyright line '(c) 2009 The Authors Journal compilation ... Blackwell' (PubMed copyright tool, XML permissions)"),
 e(188,"brun","m3 resolved: `<permissions>` holds the copyright statement only (no licence)","unverified",SEC8),
 e(208,"brun",'"The one licence statement changed (Brunello 2009, section 8) adds the XML\'s <permissions> element ...; the terms stay named unverified, with the address."',"unverified",SEC8),
]
for w in ["liss","pint","sepu","vanb","cifu","aule","zatt","brun","greo","li13"]:
    L.append(e(58,w,'M10 "no address beside unverified licences": resolved, "the table under section 8; ten DOI addresses, each the paper\'s own"',"unverified",SEC8))
