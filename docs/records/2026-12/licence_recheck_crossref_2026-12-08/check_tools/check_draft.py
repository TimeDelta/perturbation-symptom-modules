"""Check the draft record licence_recheck_crossref_2026-12-08.md against my verdicts.

Usage: python3 -I check_draft.py <scratch dir> <my_verdicts.json> <out json>

Checks:
 A. section 7 table (DOI, address, saved file, SHA-256, verdict) against the saved records;
 B. every row of section 2 with a DOI: the Crossref cell and the New state cell against my
    verdict for that DOI; a DOI marked "not fetched" that was in fact fetched; a DOI written
    with another case or with stray characters;
 C. the same for the tables of section 2.1;
 D. every proposed sentence of section 5 (address, entry URL, version word, start date,
    saved file, and the DOI written beside it) against the saved record;
 E. the Work cell of every row against the record's authors and years (heuristic; flags
    go to manual review).
"""
import datetime as dt
import json
import re
import sys
import unicodedata
import urllib.parse

MONTHS = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July", "August",
     "September", "October", "November", "December"], start=1)}


def cells(line):
    parts = re.split(r"(?<!\\)\|", line)
    return [p.strip() for p in parts[1:-1]]


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def section_bounds(lines, heading):
    for i, l in enumerate(lines):
        if l.startswith(heading):
            return i
    raise KeyError(heading)


def main(scratch, mine_path, out_path):
    lines = open(f"{scratch}/licence_recheck_crossref_2026-12-08.md").read().split("\n")
    mine = json.load(open(mine_path))["records"]
    by_doi = {r["requested_doi"]: r for r in mine.values()}
    by_doi_lower = {k.lower(): v for k, v in by_doi.items()}
    by_file = {r["file"]: r for r in mine.values()}
    out = {"A_section7": [], "B_section2": [], "C_section21": [], "D_section5": [], "E_work": [],
           "notes": []}

    s2 = section_bounds(lines, "## 2. The places")
    s21 = section_bounds(lines, "### 2.1 ")
    s3 = section_bounds(lines, "## 3. ")
    s5 = section_bounds(lines, "## 5. ")
    s6 = section_bounds(lines, "## 6. ")
    s7 = section_bounds(lines, "## 7. ")

    # ---------- A: section 7
    seen7 = set()
    vmap = {"verified by crossref": "verified", "tdm only": "tdm_only",
            "no licence entry": "no_licence_entry", "other versions only": "other_versions_only"}
    for i in range(s7, len(lines)):
        l = lines[i]
        if not l.startswith("| 10."):
            continue
        c = cells(l)
        doi, addr, fn, sha, verd = c[0], c[1], c[2].strip("`"), c[3].strip("`"), c[4]
        seen7.add(doi)
        r = by_doi.get(doi)
        if r is None:
            out["A_section7"].append((i + 1, doi, "DOI not among the saved records"))
            continue
        if r["file"] != fn:
            out["A_section7"].append((i + 1, doi, f"file {fn} but record is in {r['file']}"))
        if r["sha256"] != sha:
            out["A_section7"].append((i + 1, doi, "sha256 differs"))
        if r["address"] != addr:
            out["A_section7"].append((i + 1, doi, f"address {addr} != {r['address']}"))
        if vmap.get(verd) != r["verdict"]:
            out["A_section7"].append((i + 1, doi, f"verdict '{verd}' but mine {r['verdict']}"))
    missing7 = set(by_doi) - seen7
    if missing7:
        out["A_section7"].append((None, None, f"{len(missing7)} saved records not listed: {sorted(missing7)[:10]}"))
    out["notes"].append(f"section 7 rows: {len(seen7)}")

    # ---------- helpers for B/C
    def expected_crossref_cell(r):
        v = r["verdict"]
        if v == "verified":
            e = r["entry"]
            return f"{e['URL']} ({e['content-version']}, from {e['start']})"
        if v == "tdm_only":
            return "tdm only: " + " ".join(sorted({x["URL"] for x in r["licences"]}))
        if v == "no_licence_entry":
            return "no licence entry"
        if v == "other_versions_only":
            return "no vor/unspecified entry; entries of kind " + ", ".join(r["kinds"])
        return v

    def check_crossref_cell(cell, r):
        v = r["verdict"]
        if v == "verified":
            m = re.match(r"^(\S+) \((vor|unspecified), from (\d{4}-\d\d-\d\d)\)", cell)
            if not m:
                return f"Crossref cell '{cell[:120]}' but mine verified {r['entry']}"
            e = r["entry"]
            if (m.group(1), m.group(2), m.group(3)) != (e["URL"], e["content-version"], e["start"]):
                return f"Crossref cell {m.groups()} but mine {e}"
            return None
        if v == "tdm_only":
            if not cell.startswith("tdm only:"):
                return f"Crossref cell '{cell[:120]}' but mine tdm_only"
            urls = set(cell[len("tdm only:"):].replace(",", " ").split())
            mu = {x["URL"] for x in r["licences"]}
            if urls != mu:
                return f"tdm URLs {urls} != record {mu}"
            return None
        if v == "no_licence_entry":
            return None if cell == "no licence entry" else f"Crossref cell '{cell[:120]}' but mine no_licence_entry"
        if v == "other_versions_only":
            exp = "no vor/unspecified entry; entries of kind " + ", ".join(r["kinds"])
            return None if cell == exp else f"Crossref cell '{cell[:120]}' but mine {exp}"
        return f"unhandled verdict {v}"

    def check_state(state, r, rowref):
        v = r["verdict"]
        problems = []
        if state.startswith("VERIFIED"):
            m = re.match(r"VERIFIED \((vor|unspecified)\)", state)
            if v != "verified":
                problems.append(f"New state VERIFIED but mine {v}")
            elif not m or m.group(1) != r["entry"]["content-version"]:
                problems.append(f"New state '{state}' but entry kind {r['entry']['content-version']}")
        elif state.startswith("unchanged: tdm entry only"):
            if v != "tdm_only":
                problems.append(f"'{state}' but mine {v}")
        elif state.startswith("unchanged: no licence entry"):
            if v != "no_licence_entry":
                problems.append(f"'{state}' but mine {v}")
        elif state.startswith("unchanged: stm-asf"):
            if v != "other_versions_only":
                problems.append(f"'{state}' but mine {v}")
        elif state.startswith("unchanged: already verified (Crossref: "):
            said = state[len("unchanged: already verified (Crossref: "):].rstrip(")")
            if vmap.get(said) != v:
                problems.append(f"'{state}' but mine {v}")
        elif state.startswith("unchanged:"):
            pass  # reason-based; reviewed separately
        elif state.startswith("PARTLY VERIFIED"):
            pass
        else:
            problems.append(f"unrecognised New state '{state}'")
        return problems

    doi_re = re.compile(r"^10\.\d{4,9}/\S+$")

    # ---------- B: section 2 rows
    rows2 = []
    for i in range(s2, s21):
        l = lines[i]
        if re.match(r"^\| \d+ \|", l):
            c = cells(l)
            rows2.append((i + 1, c))
    out["notes"].append(f"section 2 rows: {len(rows2)}")
    state_by_verdict = {}
    for ln, c in rows2:
        num, place, work, doi, now, cr, state, second = c
        if doi.startswith("collective"):
            if cr != "per work, section 2.1" or not state.startswith("PARTLY VERIFIED"):
                out["B_section2"].append((num, ln, doi, f"collective row: Crossref '{cr}', state '{state[:60]}'"))
            continue
        if doi in ("-", ""):
            if cr not in ("-", "per work, section 2.1"):
                out["B_section2"].append((num, ln, doi, f"no DOI but Crossref cell '{cr[:80]}'"))
            continue
        if not doi_re.match(doi):
            out["B_section2"].append((num, ln, doi, "DOI cell is not a single DOI"))
        if doi != doi.lower():
            out["B_section2"].append((num, ln, doi, "DOI cell has capitals"))
        r = by_doi.get(doi) or by_doi_lower.get(doi.lower())
        if r is None:
            if cr != "DOI not fetched":
                out["B_section2"].append((num, ln, doi, f"DOI not among records but Crossref cell '{cr[:80]}'"))
            if not state.startswith("unchanged: already verified") and not state.startswith("unchanged: a dataset") \
                    and not state.startswith("unchanged: a web page") and not state.startswith("unchanged: not a licence"):
                out["B_section2"].append((num, ln, doi, f"DOI not fetched and New state '{state}'"))
            continue
        if r["requested_doi"] != doi:
            out["B_section2"].append((num, ln, doi, f"matched record only case-insensitively ({r['requested_doi']})"))
        if cr == "DOI not fetched":
            out["B_section2"].append((num, ln, doi, "Crossref cell says DOI not fetched, but its record is saved"))
        elif cr.startswith(r["entry"]["URL"] + " (" ) if r.get("entry") else False:
            # possibly with a second entry appended
            p = check_crossref_cell(cr.split("; second vor entry in force")[0], r)
            if p:
                out["B_section2"].append((num, ln, doi, p))
        elif cr != "-":
            p = check_crossref_cell(cr, r)
            if p:
                out["B_section2"].append((num, ln, doi, p))
        for p in check_state(state, r, num):
            out["B_section2"].append((num, ln, doi, p))
        key = (r["verdict"], re.sub(r"\d+", "N", state)[:90])
        state_by_verdict[key] = state_by_verdict.get(key, 0) + 1
        # E: work vs record
        out["E_work"].append(work_check("2", num, ln, work, r))
    out["state_by_verdict"] = sorted(([k[0], k[1], v] for k, v in state_by_verdict.items()))

    # ---------- C: section 2.1
    cur = None
    for i in range(s21, s3):
        l = lines[i]
        m = re.match(r"^\*\*Row (\d+): `([^`]+)`\*\*", l)
        if m:
            cur = m.group(1)
            continue
        if l.startswith("| ") and not l.startswith("| Work") and not l.startswith("|---"):
            c = cells(l)
            if len(c) != 5:
                out["C_section21"].append((cur, i + 1, None, f"{len(c)} cells"))
                continue
            work, doi, cr, state, second = c
            if doi in ("-", "") or doi.startswith("no DOI found"):
                if state.startswith("VERIFIED"):
                    out["C_section21"].append((cur, i + 1, doi, "no DOI but VERIFIED"))
                continue
            r = by_doi.get(doi) or by_doi_lower.get(doi.lower())
            if r is None:
                if cr not in ("not fetched", "DOI not fetched"):
                    out["C_section21"].append((cur, i + 1, doi, f"not among records but Crossref cell '{cr[:80]}'"))
                if state.startswith("VERIFIED"):
                    out["C_section21"].append((cur, i + 1, doi, "not fetched but VERIFIED"))
                continue
            if "not fetched" in cr:
                out["C_section21"].append((cur, i + 1, doi, "says not fetched but record is saved"))
                continue
            p = check_crossref_cell(cr, r)
            if p:
                out["C_section21"].append((cur, i + 1, doi, p))
            for p in check_state(state, r, cur):
                out["C_section21"].append((cur, i + 1, doi, p))
            out["E_work"].append(work_check("2.1", cur, i + 1, work, r))

    # ---------- D: section 5 sentences
    unit_starts = []
    for i in range(s5, s6):
        l = lines[i]
        if l.startswith("> - ") or re.match(r"^\| \d+ \|", l) or l.startswith("> (added") or l.startswith("> Added") \
                or l.startswith("Replace ") or l.startswith("> "):
            unit_starts.append(i)
    n_units = 0
    for i in unit_starts:
        l = lines[i]
        addrs = re.findall(r"https://api\.crossref\.org/works/([^\s)]+)", l)
        if not addrs:
            continue
        n_units += 1
        entries = re.findall(r"(version-of-record|unspecified-version) entry (https?://[^\s,]+), in force from (\d{1,2}) ([A-Z][a-z]+) (\d{4})", l)
        saved = re.findall(r"saved `?([0-9a-f]{16}\.txt)", l)
        dois_written = [balance(x) for x in re.findall(r"doi:(10\.\d{4,9}/\S+)", l)]
        for a in addrs:
            a = a.rstrip(".,;:")
            doi = urllib.parse.unquote(a)
            r = by_doi.get(doi)
            if r is None:
                out["D_section5"].append((i + 1, doi, "address names a DOI with no saved record"))
                continue
            if r["address"] != "https://api.crossref.org/works/" + a.rstrip(".,;"):
                out["D_section5"].append((i + 1, doi, f"address spelt {a} vs saved {r['address']}"))
            if r["verdict"] != "verified":
                out["D_section5"].append((i + 1, doi, f"proposed text cites the record but my verdict is {r['verdict']}"))
        if len(addrs) == 1:
            doi = urllib.parse.unquote(addrs[0].rstrip(".,;:"))
            r = by_doi.get(doi)
            if r and r["verdict"] == "verified":
                e = r["entry"]
                if not entries:
                    out["D_section5"].append((i + 1, doi, "no 'entry URL, in force from DATE' phrase found"))
                for kind, url, d, mon, y in entries[:1]:
                    date = dt.date(int(y), MONTHS[mon], int(d)).isoformat()
                    k = "vor" if kind == "version-of-record" else "unspecified"
                    if (url, k, date) != (e["URL"], e["content-version"], e["start"]):
                        out["D_section5"].append((i + 1, doi, f"sentence says {(url, k, date)} but entry {e}"))
                if saved and saved[0] != r["file"]:
                    out["D_section5"].append((i + 1, doi, f"sentence names saved {saved[0]} but record is {r['file']}"))
                if not saved:
                    out["D_section5"].append((i + 1, doi, "no saved file named"))
                for dw in dois_written:
                    dw = dw.rstrip(".")
                    if dw.lower() != doi.lower():
                        out["D_section5"].append((i + 1, doi, f"doi written {dw} differs from address DOI"))
        else:
            # several addresses in one line: check each (url, date) phrase follows its own address
            segs = re.split(r"(?=https://api\.crossref\.org/works/)", l)
            out["notes"].append(f"line {i+1}: {len(addrs)} addresses in one unit")
            # pair each entry phrase with the nearest following address
            for m in re.finditer(r"(version-of-record|unspecified-version) entry (https?://[^\s,]+), in force from (\d{1,2}) ([A-Z][a-z]+) (\d{4}) \(https://api\.crossref\.org/works/([^\s)]+)\)", l):
                kind, url, d, mon, y, a = m.groups()
                doi = urllib.parse.unquote(a)
                r = by_doi.get(doi)
                date = dt.date(int(y), MONTHS[mon], int(d)).isoformat()
                k = "vor" if kind == "version-of-record" else "unspecified"
                if r is None or r["verdict"] != "verified" or (url, k, date) != (r["entry"]["URL"], r["entry"]["content-version"], r["entry"]["start"]):
                    out["D_section5"].append((i + 1, doi, f"paired phrase {(url, k, date)} vs {r and r.get('entry')}"))
    out["notes"].append(f"section 5 units with a Crossref address: {n_units}")
    json.dump(out, open(out_path, "w"), indent=1, default=str)
    for k in ("A_section7", "B_section2", "C_section21", "D_section5"):
        print(k, len(out[k]))
    print("E flagged", sum(1 for x in out["E_work"] if x and x[-1]))
    for n in out["notes"]:
        print(n)


def balance(x):
    x = x.rstrip(".,;:")
    while x.endswith(")") and x.count(")") > x.count("("):
        x = x[:-1].rstrip(".,;:")
    return x


def work_check(sec, rowref, ln, work, r):
    """Heuristic: does the Work cell name a family name and a year of the record?"""
    w = strip_accents(work).lower()
    fams = [strip_accents(f).lower() for f in r["family_names"] if f]
    years = set(r["years"])
    # also take the year of the issued date and any year in licence starts? no: publication years only
    name_hit = any(f and (f in w or f.replace(" ", "") in w.replace(" ", "")
                          or f.split()[-1] in w or f.split("-")[0] in w) for f in fams)
    ys = [int(y) for y in re.findall(r"\b(1[89]\d\d|20\d\d)\b", work)]
    year_hit = (not ys) or any(abs(y - yy) <= 1 for y in ys for yy in years) if years else True
    flags = []
    if fams and not name_hit:
        flags.append("no author family name of the record in the Work cell")
    if not year_hit:
        flags.append(f"year(s) {ys} vs record years {sorted(years)}")
    if not fams:
        flags.append("record lists no authors (check by title)")
    return (sec, rowref, ln, r["requested_doi"], work[:140], r["family_names"][:4], sorted(years),
            r["title"][:120], r["container"][:60], "; ".join(flags))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
