import json
P="docs/development_sessions.md"
L=[]
def a(line, work, doi, kind, cur, cls, second="", pmid="", kf="dated_record"):
    L.append(dict(path=P,line=line,work=work,doi=doi.lower(),pmid=pmid,kind=kind,current_state=cur,state_class=cls,second_source_recorded=second,kind_of_file=kf))
a(89,"Siletti et al. 2023 atlas aggregate loom","10.1126/science.add7046","dataset_or_database","'Recorded and unresolved: ... the Siletti aggregate carries no licence of its own, CC BY 4.0 being inferred from the CELLxGENE copy'","unverified",second="docs/data_sources.md line 37",pmid="37824663")
a(145,"RGD rat gene to MP annotations","", "dataset_or_database","'Left to the owner: ... RGD's licence, unverified behind RGD's robots file'","unverified",second="docs/data_sources.md line 52")
a(146,"Licence readings of the 22-24 October 2026 session (on Opus, before the Fable rule)","", "dataset_or_database","'This session ran on Claude Opus 5.5 ... so its licence readings, source appraisals and the ratios read for 9.91 and 9.94 need the Fable recheck that rule asks for'","pending_or_owed")
a(272,"Panula et al. 2015, Pharmacol Rev (panula2015iupharhistamine)","10.1124/pr.114.010249","published_work","'Only the Panula entry rests on a full text, from its PMC record; its licence is unverified and Europe PMC does not mark it open access'","unverified",second="docs/label_source_review.md line 4240: 'Its licence remains unverified ... the PMC record states \"Copyright (c) 2015 by The American Society for Pharmacology and Experimental Therapeutics\" and names no licence'",pmid="26084539")
a(487,"Fenckova et al. 2019, Biol Psychiatry","10.1016/j.biopsych.2019.04.029","published_work","'Withdrawn: the Fenckova et al. 2019 licence reading \"All rights reserved\" ... was wrong; a Fable recheck found CC BY-NC-ND 4.0 on the publisher's PDF'","verified_already",second="docs/data_sources.md line 57 (Crossref vor licence from 14 May 2019); docs/label_source_review.md section 36",pmid="31272685")
a(495,"Zou et al. 2025, AAPS J 27(2):52, with its correction","10.1208/s12248-025-01035-8","published_work","'Still open: Zou et al. 2025 ... with its correction doi:10.1208/s12248-026-01256-5 (PMID 42209871), is not open access ... and has not been read'","unverified",second="docs/label_source_review.md line 3365: 'not open ... no licence recorded'",pmid="40021548")
json.dump(L,open("devs.json","w"),indent=1)
print(len(L))
