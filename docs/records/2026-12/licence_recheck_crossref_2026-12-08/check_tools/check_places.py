"""Check each section-2 row's DOI against the repository text it cites, and its bib key
against the Crossref record's title.

Reads the repository only through `git show <commit>:<path>` (read-only).
Usage: python3 -I check_places.py <scratch dir> <my_verdicts.json> <repo> <commit> <out json>
"""
import json
import re
import subprocess
import sys
import unicodedata
import urllib.parse


def cells(line):
    parts = re.split(r"(?<!\\)\|", line)
    return [p.strip() for p in parts[1:-1]]


def fold(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower()


CACHE = {}


def repo_file(repo, commit, path):
    if path not in CACHE:
        try:
            CACHE[path] = subprocess.run(["git", "-C", repo, "show", f"{commit}:{path}"],
                                         capture_output=True, check=True).stdout.decode("utf-8", "replace").split("\n")
        except subprocess.CalledProcessError:
            CACHE[path] = None
    return CACHE[path]


def doi_forms(doi):
    d = doi.lower()
    return {d, urllib.parse.quote(d, safe="/").lower(), d.replace("<", "&lt;").replace(">", "&gt;"),
            urllib.parse.quote(d, safe="/()").lower()}


def found_in(text_lines, doi):
    t = "\n".join(text_lines).lower()
    return any(f in t for f in doi_forms(doi))


def main(scratch, mine_path, repo, commit, out_path):
    lines = open(f"{scratch}/licence_recheck_crossref_2026-12-08.md").read().split("\n")
    mine = json.load(open(mine_path))["records"]
    by_doi = {r["requested_doi"]: r for r in mine.values()}
    start = next(i for i, l in enumerate(lines) if l.startswith("## 2. The places"))
    end = next(i for i, l in enumerate(lines) if l.startswith("### 2.1 "))
    res = {"not_in_window": [], "not_in_file": [], "file_missing": [], "key_title_miss": [], "checked": 0}
    for i in range(start, end):
        l = lines[i]
        if not re.match(r"^\| \d+ \|", l):
            continue
        num, place, work, doi = cells(l)[:4]
        if not doi.startswith("10."):
            continue
        path, lns = place.strip("`").split(":")
        lnums = [int(x) for x in lns.split(",")]
        text = repo_file(repo, commit, path)
        if text is None:
            res["file_missing"].append((num, place))
            continue
        res["checked"] += 1
        ok = False
        for ln in lnums:
            if path.endswith(".bib"):
                a = ln - 1
                while a > 0 and not text[a].lstrip().startswith("@"):
                    a -= 1
                b = ln
                while b < len(text) and not text[b].lstrip().startswith("@"):
                    b += 1
                win = text[a:b]
            else:
                win = text[max(0, ln - 1 - 3): ln - 1 + 4]
            if found_in(win, doi):
                ok = True
                break
        if not ok:
            if found_in(text, doi):
                # nearest line holding it
                hits = [k + 1 for k, t in enumerate(text) if any(f in t.lower() for f in doi_forms(doi))]
                near = min(hits, key=lambda h: min(abs(h - x) for x in lnums))
                res["not_in_window"].append((num, place, doi, work[:100], f"nearest mention line {near}",
                                             text[lnums[0] - 1][:300]))
            else:
                res["not_in_file"].append((num, place, doi, work[:100], text[lnums[0] - 1][:400]))
        # bib key vs title
        r = by_doi.get(doi)
        m = re.search(r"\(([a-z][a-z0-9]*?(1[89]\d\d|20\d\d)([a-z]+)[a-z0-9]*)\)", work)
        if r and m:
            word = m.group(3)
            title = fold(r["title"] + " " + r["container"])
            title_c = re.sub(r"[^a-z0-9]", "", title)
            if word not in title_c and len(word) > 2:
                res["key_title_miss"].append((num, doi, m.group(1), r["title"][:140]))
    json.dump(res, open(out_path, "w"), indent=1)
    for k in ("checked",):
        print(k, res[k])
    for k in ("file_missing", "not_in_file", "not_in_window", "key_title_miss"):
        print(k, len(res[k]))


if __name__ == "__main__":
    main(*sys.argv[1:6])
