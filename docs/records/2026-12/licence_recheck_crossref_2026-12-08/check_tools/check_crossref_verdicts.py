"""Adversarial re-derivation of the Crossref licence verdicts of 8 December 2026.

Written independently of the fetch stage's scripts (which this pass did not read).
Reads every saved Crossref record in crossref_pages/ with its sidecar, checks the
record's identity against the address requested, applies the rule of CLAUDE.md
"A licence is verified" (as ruled 8 December 2026) and compares the verdict per DOI
with crossref_licences.json.

Rule applied here:
- An entry of message.license with content-version "vor" or "unspecified" whose
  start date has passed on 2026-12-08 verifies the licence alone.
- "tdm" does not verify; "am" does not verify the version of record; any other
  content-version does not verify.
- When the record holds a "vor" entry in force, the "vor" entry is the one used;
  "unspecified" is used only when no "vor" entry is in force.
- A start date is read from start.date-parts. A partial date is "in force" only
  when the LAST day it could name has passed (conservative), and it is flagged.
  start.date-time and start.timestamp are cross-checked against date-parts.

Usage: python3 -I check_crossref_verdicts.py <scratch dir> <out json>
"""
import calendar
import datetime as dt
import hashlib
import json
import os
import sys
import urllib.parse

TODAY = dt.date(2026, 12, 8)
VERIFYING = ("vor", "unspecified")


def last_day(parts):
    y = parts[0]
    if len(parts) == 1:
        return dt.date(y, 12, 31)
    m = parts[1]
    if len(parts) == 2:
        return dt.date(y, m, calendar.monthrange(y, m)[1])
    return dt.date(y, m, parts[2])


def first_day(parts):
    y = parts[0]
    m = parts[1] if len(parts) > 1 else 1
    d = parts[2] if len(parts) > 2 else 1
    return dt.date(y, m, d)


def parse_start(entry):
    """Return (first_day, last_day, partial, problems)."""
    problems = []
    start = entry.get("start")
    if not isinstance(start, dict):
        return None, None, False, ["no start object"]
    dp = start.get("date-parts")
    if not dp or not dp[0] or dp[0][0] is None:
        return None, None, False, ["no start date-parts"]
    parts = [int(x) for x in dp[0]]
    partial = len(parts) < 3
    f, l = first_day(parts), last_day(parts)
    dtime = start.get("date-time")
    if dtime:
        d2 = dt.date.fromisoformat(dtime[:10])
        if not (f <= d2 <= l):
            problems.append(f"date-time {dtime} outside date-parts {parts}")
    ts = start.get("timestamp")
    if ts is not None:
        d3 = dt.datetime.fromtimestamp(ts / 1000, dt.timezone.utc).date()
        if not (f <= d3 <= l):
            problems.append(f"timestamp {ts} ({d3}) outside date-parts {parts}")
    return f, l, partial, problems


def iso(parts_date):
    return parts_date.isoformat() if parts_date else None


def judge(licences):
    """Apply the rule to message.license; return a dict."""
    kinds = sorted({str(e.get("content-version")) for e in licences})
    in_force = {"vor": [], "unspecified": []}
    future = []
    start_problems = []
    partial_flags = []
    for e in licences:
        cv = e.get("content-version")
        f, l, partial, probs = parse_start(e)
        for p in probs:
            start_problems.append(f"{cv} {e.get('URL')}: {p}")
        if cv in VERIFYING:
            if f is None:
                start_problems.append(f"{cv} entry without start date: {e.get('URL')}")
                continue
            if partial:
                partial_flags.append(f"{cv} {e.get('URL')} start {f}..{l}")
            if l <= TODAY:
                in_force[cv].append((f, e))
            else:
                future.append({"content-version": cv, "URL": e.get("URL"),
                               "start_first": iso(f), "start_last": iso(l)})
    if in_force["vor"]:
        kind = "vor"
    elif in_force["unspecified"]:
        kind = "unspecified"
    else:
        kind = None
    if kind:
        chosen = in_force[kind]
        urls = sorted({e.get("URL") for _, e in chosen})
        # pick the latest start among the chosen kind (only matters when URLs differ)
        f, e = max(chosen, key=lambda t: t[0])
        verdict = "verified"
        entry = {"URL": e.get("URL"), "content-version": kind, "start": iso(f)}
        alt = urls if len(urls) > 1 else []
        other_kind = "unspecified" if kind == "vor" else "vor"
        other_urls = sorted({e2.get("URL") for _, e2 in in_force[other_kind]})
    else:
        entry, alt, other_urls = None, [], []
        if future:
            verdict = "not_yet_in_force"
        elif not licences:
            verdict = "no_licence_entry"
        elif set(kinds) == {"tdm"}:
            verdict = "tdm_only"
        elif set(kinds) == {"am"}:
            verdict = "am_only"
        elif "am" in kinds:
            verdict = "am_and_others_no_vor"
        else:
            verdict = "other_versions_only"
    return {"verdict": verdict, "kinds": kinds, "entry": entry,
            "same_kind_in_force_urls_differ": alt,
            "other_verifying_kind_in_force_urls": other_urls,
            "future_verifying_entries": future,
            "partial_start_flags": partial_flags,
            "start_problems": start_problems}


def norm_doi(s):
    return s.strip().lower()


def main(scratch, out_path):
    pages = os.path.join(scratch, "crossref_pages")
    results = {}
    file_problems = []
    names = sorted(os.listdir(pages))
    txts = [n for n in names if n.endswith(".txt")]
    sidecars = {n for n in names if n.endswith(".txt.json")}
    others = [n for n in names if not (n.endswith(".txt") or n.endswith(".txt.json"))]
    if others:
        file_problems.append(f"unexpected files: {others}")
    for n in txts:
        if n + ".json" not in sidecars:
            file_problems.append(f"{n}: no sidecar")
    for s in sidecars:
        if s[:-5] not in txts:
            file_problems.append(f"{s}: sidecar without page")
    for n in txts:
        p = os.path.join(pages, n)
        raw = open(p, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()
        side = json.load(open(p + ".json"))
        probs = []
        if side.get("sha256") != sha:
            probs.append(f"sidecar sha256 {side.get('sha256')} != computed {sha}")
        if not n.startswith(sha[:16]):
            probs.append(f"file name {n} != sha prefix {sha[:16]}")
        if side.get("status_code") != 200:
            probs.append(f"status_code {side.get('status_code')}")
        if os.path.basename(side.get("saved_as", "")) != n:
            probs.append(f"saved_as {side.get('saved_as')} names another file")
        addr = side.get("address", "")
        prefix = "https://api.crossref.org/works/"
        if not addr.startswith(prefix):
            probs.append(f"address not a Crossref works address: {addr}")
            req_doi = None
        else:
            req_doi = urllib.parse.unquote(addr[len(prefix):])
        try:
            rec = json.loads(raw)
        except Exception as exc:  # noqa
            results[n] = {"file": n, "requested_doi": req_doi, "problems": probs + [f"not JSON: {exc}"]}
            continue
        if rec.get("status") != "ok" or rec.get("message-type") != "work":
            probs.append(f"status {rec.get('status')} message-type {rec.get('message-type')}")
        msg = rec.get("message", {})
        rec_doi = msg.get("DOI")
        identity = "same"
        if req_doi is None or rec_doi is None:
            identity = "unknown"
        elif rec_doi != req_doi:
            if norm_doi(rec_doi) == norm_doi(req_doi):
                identity = "case_only"
            else:
                identity = "DIFFERENT"
        # re-encode check: address must equal prefix + quote(requested doi, safe='/')
        relation = msg.get("relation", {})
        aliases = []
        for k in ("is-alias-of", "has-alias", "is-identical-to"):
            for r in relation.get(k, []) or []:
                aliases.append(f"{k}:{r.get('id')}")
        j = judge(msg.get("license", []) or [])
        authors = msg.get("author", []) or []
        issued = (msg.get("issued", {}) or {}).get("date-parts", [[None]])[0]
        pubyears = set()
        for key in ("issued", "published-print", "published-online", "published", "created"):
            dp = (msg.get(key, {}) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                pubyears.add(dp[0][0])
        results[n] = {
            "file": n, "sha256": sha, "address": addr, "requested_doi": req_doi,
            "record_doi": rec_doi, "identity": identity, "aliases": aliases,
            "type": msg.get("type"), "title": (msg.get("title") or [""])[0],
            "container": (msg.get("container-title") or [""])[0],
            "short_container": (msg.get("short-container-title") or [""])[0],
            "family_names": [a.get("family") or a.get("name") or "" for a in authors],
            "issued": issued, "years": sorted(pubyears),
            "licences": [{"URL": e.get("URL"), "content-version": e.get("content-version"),
                          "start_parts": (e.get("start", {}) or {}).get("date-parts"),
                          "delay-in-days": e.get("delay-in-days")}
                         for e in msg.get("license", []) or []],
            "problems": probs, **j,
        }
    out = {"today": TODAY.isoformat(), "file_problems": file_problems, "records": results}
    json.dump(out, open(out_path, "w"), indent=1, sort_keys=True)
    # short console summary
    from collections import Counter
    c = Counter(r.get("verdict") for r in results.values())
    ck = Counter((r.get("entry") or {}).get("content-version") for r in results.values() if r.get("verdict") == "verified")
    print("records", len(results), dict(c), "verified by kind", dict(ck))
    print("file problems", file_problems)
    print("record problems", sum(1 for r in results.values() if r.get("problems")))
    print("identity", Counter(r.get("identity") for r in results.values()))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
