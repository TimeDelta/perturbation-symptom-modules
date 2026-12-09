"""Read each saved Crossref record and write crossref_licences.json, with the licence rule applied mechanically.

Inputs (all in the work directory): tools/addresses.json (DOI -> address requested), fetch_records.jsonl (the
reader's stdout records, one per attempt, the last one per address being final), crossref_pages/ (the saved pages).

The rule (CLAUDE.md, "A licence is verified", as ruled on 8 December 2026, as the brief states it): an entry of
message.license whose content-version is "vor" or "unspecified" and whose start date has passed (start on or before
TODAY) verifies the work's licence; "vor" is preferred over "unspecified" when both are in force. "tdm" does not
verify; "am" does not verify the version of record.

Verdicts: verified_by_crossref, not_yet_in_force (a vor/unspecified entry exists but every one starts after TODAY),
tdm_only, am_only, tdm_and_am_only, other_versions_only (entries only of kinds outside vor/unspecified, at least one
of them neither tdm nor am, such as "stm-asf", the STM Article Sharing Framework policies; content_versions_present
lists them), no_licence_entry, no_crossref_record (HTTP 404), refused
(robots rule, or a check that the visitor is human), transient_unresolved (still 429/500/503/timeout after the
retries), fetch_failed (any other failure, with its reason).

Usage: python -I extract_licences.py <work directory>
"""
import hashlib
import json
import os
import sys
from collections import Counter
from datetime import date, datetime, timezone

WORK = sys.argv[1]
TODAY = date(2026, 12, 8)
VERIFYING_VERSIONS = ("vor", "unspecified")


def format_date_parts(parts):
    """YYYY-MM-DD from Crossref date-parts; a partial date keeps only the parts given (YYYY or YYYY-MM)."""
    if not parts or not parts[0] or parts[0][0] is None:
        return None
    values = parts[0]
    return "-".join([f"{values[0]:04d}"] + [f"{v:02d}" for v in values[1:3]])


def start_as_date(parts):
    """A date for comparison; a missing month or day is taken as the last one possible, so a partial start date is
    counted as in force only once the last day of the period it names has come (the latest reading of it)."""
    values = parts[0]
    year = values[0]
    month = values[1] if len(values) > 1 else 12
    if len(values) > 2:
        day = values[2]
    else:
        day = 31 if month == 12 else (date(year, month + 1, 1) - date(year, month, 1)).days
    return date(year, month, day)


def latest_records():
    latest = {}
    for line in open(os.path.join(WORK, "fetch_records.jsonl")):
        if line.strip():
            record = json.loads(line)
            latest[record["address"]] = record
    return latest


def classify_failure(record):
    reason = record.get("reason", "")
    if record.get("transient"):
        return "transient_unresolved"
    if record.get("status_code") == 404 or reason == "HTTP 404":
        return "no_crossref_record"
    if "robots file disallows" in reason or "check that the visitor is human" in reason or "login" in reason:
        return "refused"
    return "fetch_failed"


def main():
    mapping = json.load(open(os.path.join(WORK, "tools", "addresses.json")))
    records = latest_records()
    attempts = Counter()
    for line in open(os.path.join(WORK, "fetch_records.jsonl")):
        if line.strip():
            attempts[json.loads(line)["address"]] += 1
    results = []
    for item in mapping:
        doi, address = item["doi"], item["address"]
        record = records.get(address)
        entry = {"doi": doi, "crossref_record_address": address}
        if record is None:
            entry |= {"http_outcome": "not requested", "verdict": "fetch_failed", "reason": "no record of a request"}
            results.append(entry)
            continue
        entry["requests_made"] = attempts[address]
        entry["requested_at"] = record.get("requested_at")
        if not record.get("read"):
            entry["http_outcome"] = (f"HTTP {record['status_code']}" if "status_code" in record else "no answer")
            entry["reason"] = record.get("reason")
            if record.get("robots_file"):
                entry["robots_file"] = record["robots_file"]
            entry["verdict"] = classify_failure(record)
            results.append(entry)
            continue
        saved = record["saved_as"]
        body = open(saved, "rb").read()
        digest = hashlib.sha256(body).hexdigest()
        entry |= {"http_outcome": f"HTTP {record['status_code']}", "saved_file": saved, "sha256": digest}
        if digest != record["sha256"]:
            entry["sha256_mismatch_with_reader_record"] = record["sha256"]
        message = json.loads(body)["message"]
        entry["crossref_doi"] = message.get("DOI")
        if (message.get("DOI") or "").lower() != doi.lower():
            entry["doi_differs_from_requested"] = True
        entry["crossref_type"] = message.get("type")
        licences = []
        for raw in message.get("license", []) or []:
            parts = (raw.get("start") or {}).get("date-parts")
            licences.append({
                "URL": raw.get("URL"),
                "content-version": raw.get("content-version"),
                "start": format_date_parts(parts),
                "delay-in-days": raw.get("delay-in-days"),
                "_start_date_parts": parts,
            })
        in_force, future = [], []
        partial_starts = []
        for licence in licences:
            parts = licence["_start_date_parts"]
            if licence["content-version"] not in VERIFYING_VERSIONS:
                continue
            if not parts or not parts[0] or parts[0][0] is None:
                future.append(licence)  # no start date: not shown to have passed
                partial_starts.append(licence)
                continue
            if len(parts[0]) < 3:
                partial_starts.append(licence)
            (in_force if start_as_date(parts) <= TODAY else future).append(licence)
        clean = [{k: v for k, v in l.items() if not k.startswith("_")} for l in licences]
        entry["licences"] = clean
        entry["content_versions_present"] = sorted({l["content-version"] or "" for l in licences})
        if partial_starts:
            entry["note_partial_or_missing_start"] = [{k: v for k, v in l.items() if not k.startswith("_")} for l in partial_starts]
        if in_force:
            vor = [l for l in in_force if l["content-version"] == "vor"]
            pool = vor or in_force
            chosen = max(pool, key=lambda l: (start_as_date(l["_start_date_parts"]), l["URL"] or ""))
            entry["verdict"] = "verified_by_crossref"
            entry["entry_used"] = {k: v for k, v in chosen.items() if not k.startswith("_")}
            distinct = sorted({(l["URL"] or "").rstrip("/").lower() for l in in_force})
            if len(distinct) > 1:
                entry["other_entries_in_force"] = [{k: v for k, v in l.items() if not k.startswith("_")}
                                                   for l in in_force if l is not chosen]
                entry["in_force_entries_name_different_licences"] = True
            if "tdm" in (chosen["URL"] or "").lower() or "text-and-data-mining" in (chosen["URL"] or "").lower():
                # reported, not settled: the rule takes a vor/unspecified entry whatever licence it names
                entry["note_entry_used_names_a_text_and_data_mining_page"] = True
            if any(start_as_date(l["_start_date_parts"]) == TODAY for l in in_force):
                entry["note_start_is_today"] = True
        elif future:
            entry["verdict"] = "not_yet_in_force"
        elif not licences:
            entry["verdict"] = "no_licence_entry"
        else:
            versions = {l["content-version"] for l in licences}
            if versions == {"tdm"}:
                entry["verdict"] = "tdm_only"
            elif versions == {"am"}:
                entry["verdict"] = "am_only"
            elif versions == {"tdm", "am"}:
                entry["verdict"] = "tdm_and_am_only"
            else:
                entry["verdict"] = "other_versions_only"
        results.append(entry)
    counts = Counter(r["verdict"] for r in results)
    output = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "today": TODAY.isoformat(),
        "rule": ("An entry of message.license with content-version 'vor' or 'unspecified' whose start date is on or "
                 "before today verifies the work's licence alone; 'vor' is preferred over 'unspecified' when both are "
                 "in force, and among entries of one kind the one with the latest start already passed is used. "
                 "'tdm' does not verify; 'am' does not verify the version of record. A partial start date (year or "
                 "year-month) is compared at the last day it names."),
        "reader": "experiments/read_public_page.py run from the repository root with PYTHONPATH=. "
                  "(worktree record-answers-1208, commit 666599cc1b70ba21699546660dcc9b3ddf17af4d)",
        "address_encoding": "https://api.crossref.org/works/ + urllib.parse.quote(doi, safe='/')",
        "counts": dict(sorted(counts.items())),
        "total": len(results),
        "dois": results,
    }
    with open(os.path.join(WORK, "crossref_licences.json"), "w") as handle:
        json.dump(output, handle, indent=1)
    print(json.dumps(output["counts"]), output["total"])


if __name__ == "__main__":
    main()
