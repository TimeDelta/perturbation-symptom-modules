"""Compare my verdicts (my_verdicts.json) with crossref_licences.json, DOI by DOI.

Usage: python3 -I compare_with_fetch_json.py <scratch dir> <my_verdicts.json>
"""
import json
import os
import sys
import urllib.parse

VERDICT_MAP = {"verified": "verified_by_crossref"}


def main(scratch, mine_path):
    mine = json.load(open(mine_path))["records"]
    by_file = {k: v for k, v in mine.items()}
    fetch = json.load(open(os.path.join(scratch, "crossref_licences.json")))
    mism = []
    seen_files = set()
    seen_dois = {}
    for row in fetch["dois"]:
        doi = row["doi"]
        if doi in seen_dois:
            mism.append((doi, "duplicate DOI in crossref_licences.json"))
        seen_dois[doi] = row
        fn = os.path.basename(row["saved_file"])
        if fn in seen_files:
            mism.append((doi, f"saved file {fn} shared with another DOI"))
        seen_files.add(fn)
        r = by_file.get(fn)
        if r is None:
            mism.append((doi, f"saved file {fn} not among crossref_pages"))
            continue
        exp_addr = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")
        if row["crossref_record_address"] != exp_addr:
            mism.append((doi, f"address {row['crossref_record_address']} != {exp_addr}"))
        if r["address"] != row["crossref_record_address"]:
            mism.append((doi, f"sidecar address {r['address']} != json address {row['crossref_record_address']}"))
        if r["requested_doi"] != doi:
            mism.append((doi, f"saved page requested {r['requested_doi']}"))
        if r["record_doi"] != row["crossref_doi"]:
            mism.append((doi, f"record DOI {r['record_doi']} != json crossref_doi {row['crossref_doi']}"))
        if r["record_doi"].lower() != doi.lower():
            mism.append((doi, f"record DOI {r['record_doi']} is another DOI"))
        if r["sha256"] != row["sha256"]:
            mism.append((doi, "sha256 differs"))
        if r["type"] != row["crossref_type"]:
            mism.append((doi, f"type {r['type']} != {row['crossref_type']}"))
        # licences list
        mine_l = sorted((e["URL"], e["content-version"]) for e in r["licences"])
        theirs_l = sorted((e["URL"], e["content-version"]) for e in row["licences"])
        if mine_l != theirs_l:
            mism.append((doi, f"licence list differs: {mine_l} vs {theirs_l}"))
        # start dates
        for e in row["licences"]:
            for m in r["licences"]:
                if m["URL"] == e["URL"] and m["content-version"] == e["content-version"]:
                    parts = m["start_parts"][0]
                    iso = "-".join(f"{x:02d}" if i else str(x) for i, x in enumerate(parts))
                    if iso != e["start"]:
                        mism.append((doi, f"start of {e['content-version']} {e['URL']}: record {iso} json {e['start']}"))
        if sorted(row["content_versions_present"]) != sorted(r["kinds"]):
            mism.append((doi, f"kinds {r['kinds']} != {row['content_versions_present']}"))
        mv = VERDICT_MAP.get(r["verdict"], r["verdict"])
        if mv != row["verdict"]:
            mism.append((doi, f"VERDICT mine {mv} json {row['verdict']}"))
        if r["verdict"] == "verified":
            eu = row.get("entry_used") or {}
            me = r["entry"]
            if (eu.get("URL"), eu.get("content-version"), eu.get("start")) != (me["URL"], me["content-version"], me["start"]):
                mism.append((doi, f"ENTRY USED mine {me} json {eu}"))
            if r["same_kind_in_force_urls_differ"] and not row.get("in_force_entries_name_different_licences"):
                mism.append((doi, "two in-force entries of one kind name different licences; json does not flag it"))
        elif row.get("entry_used"):
            mism.append((doi, f"json has entry_used {row['entry_used']} but my verdict is {r['verdict']}"))
    for fn in by_file:
        if fn not in seen_files:
            mism.append((by_file[fn]["requested_doi"], f"saved page {fn} not referenced by crossref_licences.json"))
    # counts
    from collections import Counter
    c = Counter(VERDICT_MAP.get(r["verdict"], r["verdict"]) for r in mine.values())
    if dict(c) != fetch["counts"]:
        mism.append(("COUNTS", f"mine {dict(c)} json {fetch['counts']}"))
    if fetch["total"] != len(mine):
        mism.append(("TOTAL", f"mine {len(mine)} json {fetch['total']}"))
    print(json.dumps({"mismatches": mism, "n": len(mism)}, indent=1))
    # show the flagged json extras
    for row in fetch["dois"]:
        for k in ("other_entries_in_force", "in_force_entries_name_different_licences"):
            if k in row:
                print(row["doi"], k, json.dumps(row[k]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
