import re, json, sys
root = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
files = """docs/records/2026-12/answers_item21_sheet_24_to_36_2026-12-08_bib_drafts.bib
docs/records/2026-12/answers_mar11311_sheet_5_to_9_2026-12-08_bib_drafts.bib
docs/records/2026-12/golgi_calcium_pair_2026-12-08_bib_drafts.bib
docs/records/2026-12/mar11311_calcium_channels_2026-12-08_bib_drafts.bib
docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib
docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.bib
docs/records/2026-12/ph_optimum_predictors_2026-12-07.bib
docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib
docs/references.bib""".split()

def parse(path):
    txt = open(root+path, encoding="utf-8").read()
    # line offsets
    starts = [0]
    for i,c in enumerate(txt):
        if c == "\n": starts.append(i+1)
    import bisect
    def lineof(pos): return bisect.bisect_right(starts, pos)
    out = []
    i = 0
    n = len(txt)
    comments = []
    for ln, line in enumerate(txt.split("\n"), 1):
        if line.lstrip().startswith("%"):
            comments.append((ln, line))
    for m in re.finditer(r'@(\w+)\s*\{\s*([^,\s]+)\s*,', txt):
        etype, key = m.group(1), m.group(2)
        # find matching close brace of entry
        depth = 0; j = m.start() + txt[m.start():].index("{")
        k = j
        while k < n:
            if txt[k] == "{": depth += 1
            elif txt[k] == "}":
                depth -= 1
                if depth == 0: break
            k += 1
        body_start = m.end(); body_end = k
        body = txt[body_start:body_end]
        fields = {}
        p = 0
        for fm in re.finditer(r'(?m)^\s*(\w+)\s*=\s*', body):
            pass
        # parse fields sequentially
        q = 0
        while True:
            fm = re.compile(r'\s*,?\s*(\w+)\s*=\s*').match(body, q)
            if not fm: break
            name = fm.group(1).lower(); q = fm.end()
            if q < len(body) and body[q] == "{":
                d = 0; r = q
                while r < len(body):
                    if body[r] == "{": d += 1
                    elif body[r] == "}":
                        d -= 1
                        if d == 0: break
                    r += 1
                val = body[q+1:r]; vstart = body_start + q + 1; q = r + 1
            elif q < len(body) and body[q] == '"':
                r = body.index('"', q+1); val = body[q+1:r]; vstart = body_start+q+1; q = r+1
            else:
                vm = re.compile(r'[^,\n]*').match(body, q); val = vm.group(0); vstart = body_start+q; q = vm.end()
            fields[name] = (val, lineof(vstart))
        out.append(dict(file=path, key=key, type=etype, line=lineof(m.start()), endline=lineof(body_end), fields={k:v[0] for k,v in fields.items()}, fieldlines={k:v[1] for k,v in fields.items()}))
    return out, comments

allents = []; allcom = []
for f in files:
    e, c = parse(f)
    allents += e
    allcom += [dict(file=f, line=l, text=t) for l,t in c]
    print(f, len(e), "entries", len(c), "comment lines", sum(1 for x in e if 'note' in x['fields']), "with note")
json.dump(allents, open(sys.argv[1], "w"), indent=0)
json.dump(allcom, open(sys.argv[2], "w"), indent=0)
