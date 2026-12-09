"""For each record file, list keyword lines whose text is not found in the sheet, nor within a line range the sheet cites."""
import re, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse_sheet import parse, OQ
R = '/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/owner_questions/critic_work/at_fee608e3/docs/records/2026-12'
RECS = ['mar11311_calcium_channels_2026-12-08','golgi_calcium_pair_2026-12-08','nax_scn7a_pore_class_2026-12-08','item21_gpx_rows_question32_2026-12-08','decision_9166_recount_check_2026-12-08','cyclase_gnb5_and_ac3478_2026-12-08','ph_optimum_curation_9135_2026-12-08','ph_optimum_controls_reading_2026-12-08','ph_optimum_compartment_tracking_2026-12-07','ph_optimum_isozymes_and_brenda_2026-12-07','ph_optimum_predictors_2026-12-07','ph_optimum_identifiability_controls_2026-12-07','planted_treatment_differentiation_reading_2026-12-08','label_view_audit_9165_2026-12-07','item21_9151_transmitter_calcium_changes_2026-12-08','treatment_data_posted_item_results_2026-12-07','treatment_data_participant_level_access_2026-12-07','treatment_data_precedent_and_sufficiency_2026-12-07','treatment_data_g3_check_recheck_2026-12-08']
KW = re.compile(r'owner|question|Q-|to decide|ruling', re.I)
def norm(s):
    s = s.replace('**','').replace('`','').replace('*','')
    s = s.replace('“','"').replace('”','"').replace('’',"'")
    return re.sub(r'\s+',' ',s).strip()
sheet = norm(open(os.path.join(OQ,'owner_questions_1208.md'),encoding='utf-8').read())
es = parse()
def files(rec):
    out = [('.md', os.path.join(R, rec+'.md'))]
    for s in ['.check.md','.recheck.md']:
        p = os.path.join(R, rec+s)
        if os.path.exists(p): out.append((s,p))
    for sub in ['check']:
        d = os.path.join(R, rec, sub)
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith('.verify.md'): out.append(('verify', os.path.join(d,f)))
    return out
def cited_ranges(rec):
    rng = {'.md': [], '.check.md': [], '.recheck.md': [], 'verify': []}
    for e in es:
        if e['record'] != rec: continue
        t = e['text']
        for m in re.finditer(r'(?:lines?|l\.)\s*(\d+)(?:\s*(?:-|to|–)\s*(\d+))?', t):
            pre = t[max(0,m.start()-40):m.start()].lower()
            a = int(m.group(1)); b = int(m.group(2) or a)
            if b < a: b = a
            key = '.md'
            if 'recheck' in pre[-40:]: key = '.recheck.md'
            elif 'check' in pre[-40:] or 'verify' in pre[-40:]: key = '.check.md'
            rng[key].append((a,b))
    rng['verify'] = rng['.check.md']
    return rng
report = {}
for rec in RECS:
    rng = cited_ranges(rec)
    for key, p in files(rec):
        L = open(p, encoding='utf-8').read().split('\n')
        unc = []
        for i, l in enumerate(L, 1):
            if not KW.search(l): continue
            n = norm(l)
            # covered if a 40-char piece of the line appears in the sheet
            pieces = [n[k:k+45] for k in range(0, max(1,len(n)-44), 20)] if len(n) >= 45 else [n]
            textcov = sum(1 for pc in pieces if pc in sheet) / max(1,len(pieces))
            incited = any(a-2 <= i <= b+2 for a,b in rng[key])
            if textcov >= 0.5 or incited: continue
            unc.append((i, l))
        report[f'{rec}{key if key!="verify" else ":"+os.path.basename(p)}'] = unc
tot = 0
for k, v in report.items():
    print(k, len(v)); tot += len(v)
print('total', tot)
json.dump(report, open(os.path.join(OQ,'critic_work','uncovered.json'),'w'), indent=0)
