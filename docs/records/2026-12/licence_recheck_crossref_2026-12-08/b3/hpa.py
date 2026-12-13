K="dated_record"
F1="docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md"
F2="docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md"
HPA="Human Protein Atlas per-cluster single-nuclei brain file (rna_single_nuclei_brain_cluster.tsv.zip)"
V="hpa_cluster_type_classes_2026-12-03.md lines 565-569: HPA licence page read 3 Dec 2026, 'licensed under the Creative Commons Attribution 4.0 International License for all copyrightable parts of our database', third-party constraints possible"
def e(F,line,work,state,cls,second="",doi="",pmid=""):
    return dict(path=F,line=line,work=work,doi=doi,pmid=pmid,kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
L=[
 e(F1,156,HPA,'"It is not used because it is a new input (a pin, a licence row, cluster identifiers ...)" (licence row not yet made)',"pending_or_owed",V),
 e(F1,445,HPA,'"The licence of HPA\'s per-cluster file was not verified, since the file is not proposed as an input; if it becomes one, the licence is verified first."',"unverified",V),
 e(F1,565,HPA,'"The licence of the per-cluster file, which section 9 left unverified: HPA\'s licence page, read on 3 December 2026 ... Creative Commons Attribution 4.0 International License"',"verified_already",""),
 e(F1,570,"Siletti et al. 2023 human brain atlas (third-party data inside the HPA file)",'"whose terms docs/data_sources.md already records (CC BY 4.0 on CELLxGENE, CC BY-NC 4.0 from the Allen Institute, which of the two governs left open for the owner)"',"pending_or_owed","docs/data_sources.md (as cited): CC BY 4.0 on CELLxGENE vs CC BY-NC 4.0 from the Allen Institute"),
 e(F2,70,HPA,'"HPA\'s licence for the per-cluster file was not verified in this pass."',"unverified",V),
 e(F2,301,HPA,'"B needs HPA\'s per-cluster file as an input ... (a pin, and its licence verified; the earlier record names that as not done)" (relies on later verification)',"pending_or_owed",V),
 e(F2,384,HPA,'"The licence of HPA\'s per-cluster file was not verified here."',"unverified",V),
]
