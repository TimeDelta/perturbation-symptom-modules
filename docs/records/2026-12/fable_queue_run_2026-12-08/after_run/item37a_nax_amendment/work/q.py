import re,sys,html,subprocess
P="/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_queue_2026-12-08/nax_scn7a_pore_class_2026-12-08_pages/"
def load(f):
    raw=open(P+f,encoding="utf-8").read()
    stripped=html.unescape(re.sub(r"<[^>]+>","",raw))
    return raw,stripped
nol=load("b0789f1605c116e4.txt"); mat=load("51afbe5f26349de8.txt"); sal_abs=load("69aa8fa3f595fe29.txt"); hiy13=load("54e000722651e6c6.txt")
pdf=subprocess.run(["pdftotext",P+"44df0f63523f6263.pdf","-"],capture_output=True,text=True).stdout
pdf1=re.sub(r"\s+"," ",pdf)
Q=[("noland",nol,"failed to reconstitute Na+-activated currents in cells expressing human NaX"),
("noland",nol,"defining a nonconductive state"),
("noland",nol,"non-selective among monovalent cations"),
("noland",nol,"This constitutively active NaX-QTT channel construct is non-selective among monovalent cations"),
("noland",nol,"does not effectively discriminate between Na+, K+, Cs+, or Li+ ions"),
("noland",nol,"future studies are required to define the biophysical properties of wild-type channels"),
("noland",nol,"This finding challenges prior suggestions that NaX is Na+-selective"),
("noland",nol,"NaX-QTT (F724Q-I1189T-I1492T)"),
("noland",nol,"Ca2+ does not permeate through NaX-QTT"),
("mats",mat,"No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to 130 mM"),
("mats",mat,"a threshold of ~150 mM for extracellular [Na+]"),
("mats",mat,"Na+ ≈ Li+ > Rb+ > Cs+"),
("mats",mat,"we could not measure precise reversal potentials because the currents were very small"),
("mats",mat,"disappeared rapidly when [Na+]o was returned to the basal level"),
("mats",mat,"159.8, 161.4, and 160.4"),
("salabs",sal_abs,"a cell-autonomous increase in Na+ conductance"),
("salabs",sal_abs,"significantly reduced by shRNA-mediated knockdown of Scn7A expression"),
("salabs",sal_abs,"in the low millimolar range"),
("hiy13",hiy13,"opened fully at a physiological [Na+]o (135-145 mM) with 1 nM ET-3"),
]
for name,(raw,st),q in Q:
    r = q in raw; s = q in st
    print(name, "RAW" if r else "raw-no", "STRIPPED" if s else "stripped-no", "|", q)
    if not s:
        # letters only
        lo=lambda t: re.sub(r"[^A-Za-z]","",t)
        i=lo(st).find(lo(q)); print("   letters-only:", i>=0)
        # context: find first 4 words
        w=q.split()[:3]; m=re.search(re.escape(" ".join(w)), st)
        if not m:
            m=re.search(re.escape(w[0])+r".{0,40}"+re.escape(q.split()[-1]), st)
        if m: print("   ctx stripped:", repr(st[m.start():m.start()+len(q)+60]))
    if not r and s:
        w=q.split()[0]
        # show raw around
        key=q.split()[-2]+" "+q.split()[-1]
        for m in re.finditer(re.escape(q[:12]), raw):
            seg=raw[m.start():m.start()+len(q)+200]
            if lo_ok:=True: print("   ctx raw:", repr(seg)); break
for q in ["ERev of 17.5","17.5 6 2.5 mV","selective ion channels","driving force","holding current","Scn7A","Noland et al., 2022","cell-autonomous"]:
    i=pdf1.find(q); print("PDF",q,i, repr(pdf1[max(0,i-200):i+300]) if i>=0 else "")
