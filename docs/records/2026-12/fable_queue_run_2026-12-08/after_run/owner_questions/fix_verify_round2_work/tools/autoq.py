# Split each question block into labelled pieces and check each quoted piece in its record.
import re,sys
sys.path.insert(0,sys.path[0])
from parse import parse
from find import find, norm, load
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/'
E=parse(D+'owner_questions_1208.md')
FILES={'Item 21 transmitter and calcium record':'item21','Golgi pair record':'golgi_calcium_pair_2026-12-08.md','Nax record':'nax_scn7a_pore_class_2026-12-08.md','pH predictors record':'ph_optimum_predictors_2026-12-07.md','pH compartment record':'ph_optimum_compartment_tracking_2026-12-07.md','pH isozymes record':'ph_optimum_isozymes_and_brenda_2026-12-07.md'}
pat=re.compile(r'(?:^|(?<=" )|(?<="; )|(?<=\. ))([A-Z][^"]{0,120}?)\((lines?|l\.) ?(\d+)(?:-(\d+))?\)[^"]{0,40}?: "(.*?)"(?=(?: [A-Z(]|; |$))')
for n in map(int,sys.argv[1:]):
    e=E[n]; rec=e['head'].split(':')[0]
    f=FILES.get(rec)
    blk=' '.join(e['q'])
    where=[l for l in e['body'] if l.startswith('Record:')]
    # the file named in Where
    m=re.search(r'Where: (\S+?\.md)',' '.join(where))
    if m and f!='item21': f=m.group(1)
    found=list(pat.finditer(blk))
    if not found:
        r=find(f,blk.strip('"')) if f else '?'
        print(n,'WHOLE',r); continue
    for x in found:
        lo=int(x.group(3)); hi=int(x.group(4) or lo); q=x.group(5)
        print(n,f.split('_')[0],lo,hi,find(f,q,lo,hi),'|',q[:60])
