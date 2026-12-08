import sys, os, re, unicodedata
d = sys.argv[1]
def norm(s):
    s = unicodedata.normalize('NFKC', s)
    for a, b in [('“','"'),('”','"'),('‘',"'"),('’',"'"),('–','-'),('—','-'),('­',''),('‑','-')]:
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()
T = {f: norm(open(os.path.join(d, f)).read()) for f in os.listdir(d)}
DUC='1478adf0964cc50f.pdf.txt'; TUT='nda2__e0c2ab1b564b82c5.pdf.txt'; LAND='5604e6bdb798eb4c.html.txt'
FAQ='vivli__f5d6051b3428d575.html.txt'; DRF='vivli2__67b320c00ce3af28.txt.txt'; VDUA='vivli2__b4a3ecfeb3aafd22.pdf.txt'
DOCU='vivli2__3b78d23047dfc3e6.pdf.txt'; REQ='vivli__ecef1015d32838e8.pdf.txt'; POL='vivli__a8eb86e2c8e82395.pdf.txt'
PROC='vivli__b6e0078020cb23cc.html.txt'; SRE='yoda_msd__b7c555b79b89f812.html.txt'; GSK='vivli__8e4a6be23cea0978.html.txt'
LIL='vivli__28ae29ea2f7485b6.html.txt'; GSKPDF='vivli__97ce45a4e0ce8310.pdf.txt'; CG='vivli__f40b58bbdcca292c.html.txt'
CL='yoda_msd__06dbafeda41f613f.html.txt'; AZ='vivli2__4bad5af830ceaafa.html.txt'; LUN='vivli2__e8c577c39eb466f5.html.txt'
OTS='vivli2__f5507131dd6aebf9.html.txt'; ABB='vivli2__4c085ea7f17006fa.html.txt'; YREL='yoda_msd__c14bc1a9ce4780a4.pdf.txt'
YJ='yoda_msd__d0dc8875e48b5636.pdf.txt'; YREQ='yoda_msd__aa9c43d0557384f6.html.txt'; YREV='yoda_msd__d15f4a519c613e5a.html.txt'
YD='yoda_msd__0396b1df6913d2b2.pdf.txt'; EZ='yoda_msd__269cb9b23ee176fd.html.txt'; MSD='yoda_msd__c89dcfc2794bd78f.html.txt'
C2081='collections__a6a0993186d70f10.html.txt'; C2199='collections__1415f786a107e4bd.html.txt'; C2147='collections__7dd082cca06eb7f5.html.txt'; C2148='4a881c20394163ae.html.txt'
Q = [
(LAND,"This repository is under review for potential modification in compliance with Administration directives."),
(LAND,"Wednesday, December 9th at 3:00PM ET"),(LAND,"NDA Office Hours"),
(DUC,"Last updated: July 2026"),(DUC,"0925-0667"),(DUC,"Expiration Date: 07/31/2029"),
(DUC,"Attestation on Principal Investigator Credentials"),
(DUC,"By checking this box, I attest that the Data Access Requester is a permanent employee of this sponsoring institution at a level equivalent to, but not limited to, that of an academic professor (e.g., assistant, associate, or non-tenure or tenure-track professor) or senior researcher. This does not include lab technicians or trainees, e.g., post-docs or graduate students. I also attest that all other recipients are associated with the sponsoring institution."),
(DUC,"All Other Recipients should have the same Institutional Affiliation as the Lead Recipient. Collaborators at other Institutions should submit a separate Data Use Certification."),
(DUC,"List all individuals who will access, use, or analyze the data regardless of position title or data use role. This should include any IT staff who clean or manage the data."),
(TUT,"Once approved, access is granted to all personnel listed on the DUC and is valid for one full year."),
(DUC,"I, as the PI requesting access to this data, attest that data will be secured, at a minimum, in accordance with NIST SP 800-171 or the equivalent ISO/IEC 27001/27002 standards"),
(DUC,"Lead Recipients must submit the Data Use Certification from the NIMH Data Archive Permissions Dashboard"),
(DUC,"I certify that I am affiliated with the sponsoring institution and meet the criteria of the DUC"),
(DUC,"the individual that has institutional authority to legally bind the institution in grants administration matters"),
(DUC,"typically located in its Office of Sponsored Research or equivalent"),
(DUC,"requires the signature of an Authorized Institutional Business Official and an active Federal Wide Assurance (FWA) number"),
(TUT,"Last Updated: APRIL 2024"),
(TUT,"You must be affiliated with an NIH-recognized research institution, defined by registration in the NIH's eRA (Electronic Research Administration) Commons system."),
(TUT,"Your institution must also maintain an active Federalwide Assurance (FWA) with the Office of Human Protections."),
(TUT,"You must have a research-related need to access the data."),
(TUT,'Signing Officials are defined by the assignment of the "SO" role in your institution\'s eRA Commons profile.'),
(TUT,"Signatures cannot be typed; they must be either digitally or physically signed."),
(TUT,"The DUC must be signed by both the lead recipient and an authorized Signing Official from the lead recipient's institute."),
(DUC,"Research Data Use Statement"),(DUC,"Describe the purpose of the scientific investigation"),
(DUC,"Describe how NDA data will be accessed by all recipients on this DUC. If data will be downloaded, describe how the data will be managed throughout the course of the proposed research, including the plan for data deletion."),
(TUT,"Your research question or interest"),(TUT,"The general data you are interested in"),(TUT,"How the data will be accessed"),
(DUC,"15 min to 1.5 hours per response"),
(DUC,"Recipients are responsible for determining whether their proposed research with data from the NIMH Data Archive necessitates consultation with their Institutional Review Board."),
(DUC,"Requires IRB Approval: Yes / No"),
(TUT,"Once NDA receives a Data Use Certification, it is: 1. Checked for completeness. 2. Sent to the Data Access Committee (DAC) for review and approval. This process can take up to 10 business days, and additional clarification of your research plan may be requested."),
(TUT,"Qualified researchers can request access to shared data within the NIMH Data Archive (NDA) free of charge."),
(TUT,"Once approved, researchers can download, or access in place, their desired data"),
(DUC,"cloud computing and/or a third-party system"),
(DUC,"not to distribute controlled-access data to any entity or individual not identified in the request"),
(DUC,"listed on a non-expired DUC for the same Permission Group"),
(DUC,"for a period of one year and this DUC will automatically terminate at that time"),
(TUT,"will become an option 60 days prior to the DAR expiration date"),
(DUC,"destroy all copies, versions, and data derivatives of the data"),
(DUC,"NIMH Data Archive Study"),(DUC,"for each publication, computational pipeline, or other public disclosure of results"),(DUC,"whether reporting positive or negative results"),
(TUT,"newly signed by the lead recipient and the institutional Signing Official"),
(DUC,"Recipients who change institutional affiliation will be removed from the DUC and must submit a new request"),
(DUC,"a description of sponsorship requirements"),
(C2081,"perphenazine, fluphenazine decanoate, clozapine, olanzapine, quetiapine, risperidone and ziprasidone"),
(C2081,"rerandomized to a new treatment in the event of treatment failure"),
(C2148,"citalopram, escitalopram, bupropion SR plus escitalopram, and venlafaxine plus mirtazapine"),
(C2199,"citalopram, bupropion, and cognitive behavioral therapy"),
(C2147,"several different studies"),(C2148,"item three"),(C2148,"Limited to General Research Use."),
(CG,"GSK studies listed on CSDR platform span the period from December 2000 to December 2022. Starting in 2023, all new data requests are directed to the Vivli platform (www.vivli.org) for further assessment and data sharing."),
(GSKPDF,"July 2025"),(GSKPDF,"GSK studies listed since December 2000"),(GSKPDF,"To request data visit: www.Vivli.org"),
(GSKPDF,"Starting in 2023, all new data requests are directed to the Vivli platform"),
(CL,"Lilly is no longer accepting data sharing requests via this Clinical Study Data Request consortium. Please refer to Lilly Clinical Study Data Sharing for details on how to make a data access request via an alternative platform."),
(LIL,"Data requestors should use the Vivli Data request form to request Lilly data package(s)."),
(FAQ,"To request data, a researcher or team must first create an account on Vivli and submit a research proposal. You do not have to be a member to request data using Vivli."),
(DRF,"(If the degree is in progress, enter the current year and make a note in the Education box above)"),
(VDUA,"WHEREAS, Recipient is an institution that desires access"),
(DRF,"list only one organization (full name) under which you will carry out the research and which will sign the Data Use Agreement"),
(DOCU,"The Institution Official is the authorized signatory for the institution."),
(FAQ,"is non-negotiable"),(REQ,"will need to have a DUA in place from their institution"),
(POL,"All research teams submitting a Vivli data request must include a qualified statistician. The statistician must have a degree in statistics, or similar field, or publications relevant to the proposed research where the individual conducted the statistical analysis."),
(REQ,"Lay summary explaining the relevance of the project to science and public health"),
(REQ,"Project timeline, dissemination and publication plan"),(REQ,"Statistical Analysis Plan"),(REQ,"Information about funding"),
(PROC,"Vivli Administrator form check"),(PROC,"Data Contributor Review - Check feasibility of fulfilling request"),
(PROC,"Approving Entity, Scientific Panel, or Independent Review Panel - Reviews based upon the merits of the research proposal."),
(FAQ,"On average it takes a few months to access data in the Vivli platform, but the timeline will vary depending on the number of data contributors, the number of studies, and your availability to respond to comments."),
(REQ,"could take an additional 2-5 months"),(POL,"one time"),
(FAQ,"Requesting data is free and available to everyone."),
(SRE,"No charge, 365 days"),(SRE,"$12/day after 365 days"),(SRE,"Office 365, Jupyter Notebook, Python, STATA and R"),
(SRE,"No charge, 90 days"),(SRE,"$25/day after 90 days"),(SRE,"$50/day"),(SRE,"Computer Charge (for 2025)"),
(FAQ,"Users either can access the data by downloading it or have access to a remote desktop workspace in a secure virtual research environment."),
(SRE,"Users may bring in their own data, tools, algorithms, and statistical software"),(SRE,"upon request"),
(REQ,"You may request to export intermediate or final results"),(SRE,"does not support Docker"),
(REQ,"The Data Use Agreement allows for 1 year for accessing the data from the date it was executed by Vivli."),
(REQ,"DUA extensions are given in 1-year intervals."),(REQ,"at least 30 days prior to journal submission"),
(LIL,"Raw dataset. This is the data collected for each patient in the clinical study"),
(GSK,"Raw dataset. This is the data collected for each patient in the clinical study"),
(GSK,"Further research must therefore study the medicine or disease that was researched in the original studies."),
(GSK,"Research teams must be appropriately qualified and should include a biostatistician to perform analyses."),
(GSK,"Data will not be provided to the requesters to construct an AI-ML model that will serve as the foundation for a commercial product or where the codes, scripts, parameters, final model, resulting software are not made accessible to the wider community via an open-source platform like GitHub, regardless of publication."),
(GSKPDF,"Access to GSK data is provided only for a period of 12 months."),
(GSKPDF,"includes requirements to publish results of the analysis in a scientific journal or pre-print option and open-source release of any software or models."),
(LIL,"data are provided in a secure research environment"),
(LIL,"Data will not be provided to requestors to construct an AI-ML model that will serve as the foundation for a commercial product."),
(LIL,"a fully independent review panel"),(LIL,"on or after 1999"),
(AZ,"reserves the right to decline requests for data where proposed research will involve Artificial Intelligence (AI) solutions deemed High or Very High risk level and where risk of patient re-identification persists alongside significant commercial risk to AstraZeneca."),
(LUN,"for products and indications approved in the United States and/or the European Union after January 1st, 2014, will be listed"),
(OTS,"filed with the US and EU medicines regulatory agencies on or after January 1, 2014"),
(ABB,"completed as of May 1, 2004, and from legacy Allergan products Phase II-IV interventional clinical studies in patients completed after 2008"),
(YREL,"The Principal Investigator must be affiliated with an academic institution, research or healthcare organization, or government agency that will be required to certify by signing the Data Use Agreement that the organization assumes full responsibility for the research on behalf of the Principal Investigator, that the data will not be used in pursuit of litigation or for commercial interest, and that Human Research Protection Trainings have been completed."),
(YREL,"Last Updated January 2025"),(YJ,"DATA USER'S INSTITUTION"),
(YREQ,"Names, degrees, and SCOPUS IDs (if available)"),(YREQ,"Conflict of Interest form for the PI and Key Personnel"),(YREQ,"Data Use Agreement Training"),(YREQ,"redacted full CSRs or IPD"),
(YREL,"project title, scientific abstract, brief project background and statement of project significance, specific aims, research methods, narrative summary, project timeline, dissemination plan, and bibliography"),
(YREV,"The YODA Project estimates that a decision to grant or deny data access will be made within 30 days of receipt of the complete data request."),
(YREV,"The goal is to provide access to data within 30 days of the YODA Project's receipt of the researcher's signed Data Use Agreement."),
(YD,"Metrics as of July 1, 2026"),(YD,"Median: 80"),(YD,"IQR: 50.5-126"),(YD,"Range: 9-714"),
(YJ,"at no cost to Data User. However, Data User shall bear its own costs regarding the conduct of the Research."),
(YREL,"For requests approved to access participant-level data sets, all work on the data must take place within the secure platform."),
(YREL,"researchers have access to analytical tools, such as Stata, R, RStudio, Notepad, and OpenOffice. If needed, researchers are able to upload additional data sets to the secure platform."),
(YJ,"Data User shall not export the Data to any data platform other than the secure data platform"),
(YJ,"A maximum of three researchers will be granted access to the data platform per approved research proposal."),
(YJ,"This Agreement will remain in effect for one (1) year from the Effective Date. At the discretion of Yale, this agreement may be eligible for renewal for additional one-year periods for on-going projects"),
(YREV,"The YODA Project will publicly post all data requests and associated registration materials, including Research Proposals"),
(EZ,"EngageZone was retired and replaced at the end of 2024. If you were an EngageZone user, please contact your MSD Representative for more information."),
(MSD,"external data requestors must submit a Data Sharing Request proposal via the External Data Sharing Application with their research proposal for consideration. If the request is approved and a Data Sharing Agreement (DSA) signed, MSD will upload the anonymized data into the Vivli platform for use by researchers in the secure Vivli research environment."),
(MSD,"Only qualified researchers with appropriate competencies who are engaged in rigorous, independent, and novel scientific research can submit a request"),
(MSD,"The research team must include a trained biostatistician."),
(MSD,"Background and rationale"),(MSD,"Objectives of the research"),(MSD,"Scientific Hypothesis"),(MSD,"Statistical analysis plan"),(MSD,"Publication plan"),(MSD,"Curricula Vitae of all researchers including the biostatistician"),
(MSD,"an internal MSD review committee comprised of subject matter experts"),
(MSD,"controls are in place to prevent the download of anonymized data provided for access"),
(MSD,"MSD-sponsored global interventional clinical trials that are published on ClinicalTrials.gov"),
(MSD,"made available for request approximately 18 months after clinical trial completion"),
(MSD,"was co-developed with a partner or obtained from an external partner"),
(MSD,"Funding requests are not supported under this procedure."),
(FAQ,"within 1-2 business days"),
]
bad = 0
for f, q in Q:
    nq = norm(q)
    if nq in T[f]: continue
    bad += 1
    where = [g for g in T if nq in T[g]]
    ci = nq.lower() in T[f].lower()
    # closest context: first 5 words
    k = ' '.join(nq.split()[:4]); i = T[f].find(k)
    print('MISS', f, '|', q[:90], '| elsewhere:', where, '| case-insens:', ci, '\n    ctx:', T[f][i:i+len(nq)+80] if i >= 0 else None)
print(len(Q), 'checked,', bad, 'missing')
