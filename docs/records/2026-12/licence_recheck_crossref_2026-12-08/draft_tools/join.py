"""Join the places the sort passes returned with the Crossref verdicts.

Reads only files in the scratch directory given as argv[1]; writes argv[1]/draft_tools/joined.json.
"""
import json, re, sys, collections

D = sys.argv[1]


def load(n):
    d = json.load(open(f"{D}/{n}"))
    return d["locations"] if isinstance(d, dict) else d


cr = json.load(open(f"{D}/crossref_licences.json"))
CR = {x["doi"]: x for x in cr["dois"]}

b1 = load("sort_batch1.json")
b2 = load("sort_batch2.json")
c2 = load("sort_batch3.compact2.json")
b3 = load("sort_batch3.json")
b4r = load("sort_batch4.return.json")
b4 = load("sort_batch4.json")
br = load("sort_bib.return.json")
bf = load("sort_bib.json")

DOI_RX = re.compile(r"doi:(10\.\d{4,9}/\S+?)(?=\s+pmid:|;\s|$|\s)", re.I)
LINES_RX = re.compile(r"^at lines ([\d,\s]+):\s*")

places = []


def add(src, ret, full, lines, dois, members=None):
    places.append(dict(
        src=src,
        path=ret["path"],
        lines=lines,
        work=full.get("work", ret["work"]) if full else ret["work"],
        work_short=ret["work"],
        dois=dois,
        pmid=(full or ret).get("pmid", ""),
        kind=ret["kind"],
        state_class=ret["state_class"],
        kind_of_file=ret["kind_of_file"],
        cur=(full or ret)["current_state"],
        cur_short=ret["current_state"],
        second=(full or ret).get("second_source_recorded", ""),
        second_short=ret.get("second_source_recorded", ""),
        members=members,
    ))


for x in b1:
    add("batch1", x, x, [x["line"]], [x["doi"].strip().lower()] if x["doi"] else [])
for x in b2:
    add("batch2", x, x, [x["line"]], [x["doi"].strip().lower()] if x["doi"] else [])

nv4 = [x for x in b4 if x["state_class"] != "verified_already"]
for r, f in zip(b4r, nv4):
    assert (r["path"], r["line"], r["doi"]) == (f["path"], f["line"], f["doi"])
    add("batch4", r, f, [r["line"]], [r["doi"].strip().lower()] if r["doi"] else [])

for r, f in zip(br, bf):
    assert (r["path"], r["line"], r["doi"]) == (f["path"], f["line"], f["doi"])
    add("bib", r, f, [r["line"]], [r["doi"].strip().lower()] if r["doi"] else [])

for x in c2:
    m = LINES_RX.match(x["current_state"])
    lines = [int(v) for v in m.group(1).replace(" ", "").split(",") if v] if m else [x["line"]]
    if x["work"].startswith("COLLECTIVE"):
        wdois = [d.lower().rstrip(".") for d in DOI_RX.findall(x["work"])]
        cand = [y for y in b3 if y["path"] == x["path"] and y["line"] in lines and y["doi"] in wdois]
        members = []
        # one member per work named in the passage (from the per-line rows of sort_batch3.json)
        seen = set()
        for y in cand:
            if y["doi"] in seen:
                continue
            seen.add(y["doi"])
            members.append(dict(work=y["work"], doi=y["doi"], pmid=y.get("pmid", ""), cur=y["current_state"],
                                second=y.get("second_source_recorded", ""), state_class=y["state_class"]))
        # works named in the passage without a DOI
        nodoi = [y for y in b3 if y["path"] == x["path"] and y["line"] in lines and not y["doi"]
                 and y["kind"] == "published_work"]
        add("batch3", x, cand[0] if cand else None, lines, wdois, members=members)
        places[-1]["collective_count_text"] = x["work"].split(":")[0]
        places[-1]["collective_nodoi_rows"] = [dict(work=y["work"], pmid=y.get("pmid", ""), cur=y["current_state"]) for y in nodoi]
    else:
        if x["doi"]:
            cand = [y for y in b3 if y["path"] == x["path"] and y["line"] in lines and y["doi"] == x["doi"]]
        else:
            cand = [y for y in b3 if y["path"] == x["path"] and y["line"] in lines and not y["doi"]
                    and y["kind"] == x["kind"] and y["state_class"] == x["state_class"]]
            # prefer the row whose work starts like the grouped row's work
            pref = [y for y in cand if y["work"][:25] == x["work"][:25]]
            cand = pref or cand
        full = cand[0] if cand else None
        p_cur = LINES_RX.sub("", x["current_state"])
        add("batch3", x, full, lines, [x["doi"].strip().lower()] if x["doi"] else [])
        places[-1]["cur_short"] = p_cur

# attach Crossref verdicts
for p in places:
    p["crossref"] = {}
    for d in p["dois"]:
        if d in CR:
            r = CR[d]
            p["crossref"][d] = dict(verdict=r["verdict"], entry_used=r.get("entry_used"), licences=r["licences"],
                                    address=r["crossref_record_address"], saved=r["saved_file"].split("/")[-1],
                                    sha256=r["sha256"], tdm_page=r.get("note_entry_used_names_a_text_and_data_mining_page"),
                                    other_in_force=r.get("other_entries_in_force"))
        else:
            p["crossref"][d] = None

json.dump(places, open(f"{D}/draft_tools/joined.json", "w"), indent=1, ensure_ascii=False)
c = collections.Counter(p["src"] for p in places)
print(len(places), c)
in_scope = [p for p in places if p["kind"] == "published_work" and p["state_class"] not in ("verified_already", "not_about_this_work")]
print("in scope", len(in_scope), "with doi field", sum(1 for p in in_scope if p["dois"] and not p["members"]),
      "collective", sum(1 for p in in_scope if p["members"] is not None), "no doi", sum(1 for p in in_scope if not p["dois"]))
unf = sorted({d for p in places for d, v in p["crossref"].items() if v is None})
print("dois not fetched", len(unf))
