import json
P="docs/item37_rulings_draft_2026-11-13.md"
L=[]
def a(line, work, doi, kind, cur, cls, second="", pmid="", kf="other"):
    L.append(dict(path=P,line=line,work=work,doi=doi.lower(),pmid=pmid,kind=kind,current_state=cur,state_class=cls,second_source_recorded=second,kind_of_file=kf))
a(877,"GENCODE annotation (transcript length)","", "dataset_or_database","'GENCODE, whose annotation gives the length, has no named licence found and no row in docs/data_sources.md'","unverified")
a(920,"GTEx (bulk and v9 snRNA-seq)","", "dataset_or_database","'GTEx is recorded as open access with no named licence found, unverified, with the routes tried ... and the portal's licence page left for the owner to open'","unverified",second="docs/data_sources.md line 28: 'GTEx open-access data; data-use terms of the GTEx portal apply'")
a(1112,"PubChem measured pKa records (each depositor's licence)","", "dataset_or_database","'PubChem's records carry each depositor's own licence, so a record's licence is verified before its value is relied on'","pending_or_owed")
a(1135,"Kang et al. 2023 islet single-nucleus data (GEO GSE217837; three donors)","10.1186/s13073-023-01179-2","dataset_or_database","'15. The islet class stays converted GTEx bulk, not the Kang nuclei: those are three donors ... and their licence is unverified'","unverified",second="docs/data_sources.md line 35 and docs/label_source_review.md section 48.1: verified 28 November 2026 (NCBI policy; Kang et al. 2023 article CC BY 4.0 with CC0 waiver for data)")
a(2025,"GENCODE and GTEx licence rows","", "dataset_or_database","'Records. ... the GENCODE licence row and GTEx recorded as unverified'","pending_or_owed")
json.dump(L,open("i37.json","w"),indent=1)
print(len(L))
