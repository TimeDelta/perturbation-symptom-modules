K="dated_record"
F="docs/records/2026-12/noradrenergic_medullary_check_2026-12-03.progress.md"
HPA="Human Protein Atlas per-cluster single-nuclei brain file (rna_single_nuclei_brain_cluster.tsv.zip), source C"
V="hpa_cluster_type_classes_2026-12-03.md lines 565-569: HPA licence page CC BY 4.0"
def d(line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
L=[d(14,HPA,'"Its licence was not verified by the predecessor (record section 9)."',"unverified",V),
   d(79,HPA,'"Next: ... then the licence of source C." (owed at that step)',"pending_or_owed",V),
   d(89,HPA,'"Licence of source C: HPA\'s licence page read ... CC BY 4.0 for the copyrightable parts, third-party constraints the user\'s responsibility"',"verified_already",""),
   d(91,"Siletti et al. 2023 atlas (third-party data in the HPA file)",'"the third party is Siletti et al. 2023, already in docs/data_sources.md"',"pending_or_owed","data_sources.md: CC BY 4.0 on CELLxGENE vs CC BY-NC 4.0 from the Allen Institute (which governs left open for the owner, per hpa_cluster_type_classes_2026-12-03.md line 570)"),
]
