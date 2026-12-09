import json
L=[]
def a(P,line, work, doi, kind, cur, cls, second="", pmid="", kf="dated_record"):
    L.append(dict(path=P,line=line,work=work,doi=doi.lower(),pmid=pmid,kind=kind,current_state=cur,state_class=cls,second_source_recorded=second,kind_of_file=kf))
a("docs/records/2026-10/allele_perturbations.md",132,"Gene2Phenotype dataset","", "dataset_or_database","'Decision 9.54's text of 16 October said G2P's licence was \"not yet verified\". It had been verified on 11 October'","verified_already",second="docs/label_source_review.md sections 11.2 and 32; docs/data_sources.md line 41")
a("docs/records/2026-10/pathway_test_options.md",155,"Pan-UKB","", "dataset_or_database","'Pan-UKB: reachable; ... licence page renders by script, not verified'","unverified")
a("docs/records/2026-10/pathway_test_options.md",158,"gnomAD constraint, Genebass, nSIDES","", "dataset_or_database","'gnomAD constraint, Genebass, nSIDES: licence not verified'","unverified",second="Genebass verified later: docs/label_source_review.md section 33.3 (CC BY 4.0, 17 October 2026); nSIDES: section 11.2 'none stated for the data'")
a("docs/records/2026-10/steady_state_readout_alternatives.md",175,"DrugBank half-life field","", "dataset_or_database","'DrugBank's half-life field is an alternative source under its licence; the repository rule is to verify licence first'","pending_or_owed",second="docs/label_source_review.md line 882: DrugBank 'unverified: DrugBank's terms page answered HTTP 403'")
json.dump(L,open("rec1.json","w"),indent=1)
print(len(L))
