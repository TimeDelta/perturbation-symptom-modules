"""Fetch Crossref records with the repository's reader, in batches, one request at a time.

Runs experiments/read_public_page.py (which paces 2 s between requests to one host and reads the robots file) from
the repository root with PYTHONPATH=., on batches of addresses. Every stdout record is appended to
fetch_records.jsonl with its attempt number, and one line per record is appended to fetch.progress.md. A record
marked "transient" (429, 500, 503, a timeout, or a robots file answering one of those) is requested again after a
wait, up to 4 retries, waits 5, 10, 20, 40 s. Nothing else is retried.

Usage: python -I fetch_driver.py <work directory> <repository root> [--batch-size N]
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

WORK = sys.argv[1]
REPO = sys.argv[2]
BATCH_SIZE = int(sys.argv[sys.argv.index("--batch-size") + 1]) if "--batch-size" in sys.argv else 50
PAGES = os.path.join(WORK, "crossref_pages")
RECORDS = os.path.join(WORK, "fetch_records.jsonl")
LOG = os.path.join(WORK, "fetch.progress.md")
RETRY_WAITS = [5, 10, 20, 40]


def now():
    return datetime.now(timezone.utc).strftime("%H:%M:%S")


def log(line):
    with open(LOG, "a") as handle:
        handle.write(line + "\n")


def done_addresses():
    """Addresses whose latest record is final (read, or not transient)."""
    latest = {}
    if os.path.exists(RECORDS):
        for line in open(RECORDS):
            if line.strip():
                record = json.loads(line)
                latest[record["address"]] = record
    return {a for a, r in latest.items() if r.get("read") or not r.get("transient")}


def run_reader(addresses, attempt):
    command = [sys.executable, "experiments/read_public_page.py", "--output-directory", PAGES] + addresses
    environment = dict(os.environ, PYTHONPATH=".")
    process = subprocess.run(command, cwd=REPO, env=environment, capture_output=True, text=True, timeout=3600)
    records = []
    for line in process.stdout.splitlines():
        line = line.strip()
        if line.startswith("{"):
            record = json.loads(line)
            record["attempt"] = attempt
            records.append(record)
    with open(RECORDS, "a") as handle:
        for record in records:
            handle.write(json.dumps(record) + "\n")
    for record in records:
        if record.get("read"):
            outcome = f"HTTP {record.get('status_code')}, saved {os.path.basename(record['saved_as'])} (sha256 {record['sha256'][:16]}...)"
        else:
            outcome = f"not read: {record.get('reason')}" + (" [transient]" if record.get("transient") else "")
        log(f"- {now()} attempt {attempt} {record['address']}: {outcome}")
    returned = {r["address"] for r in records}
    missing = [a for a in addresses if a not in returned]
    if missing or process.returncode not in (0, 1):
        log(f"- {now()} reader exited {process.returncode}; {len(missing)} address(es) gave no record; stderr tail: "
            f"{process.stderr[-500:]!r}")
    return records, missing


def main():
    mapping = json.load(open(os.path.join(WORK, "tools", "addresses.json")))
    already = done_addresses()
    todo = [m["address"] for m in mapping if m["address"] not in already]
    log(f"- {now()} driver start: {len(todo)} addresses to fetch, batch size {BATCH_SIZE}")
    for start in range(0, len(todo), BATCH_SIZE):
        batch = todo[start:start + BATCH_SIZE]
        records, missing = run_reader(batch, 1)
        pending = [r["address"] for r in records if not r.get("read") and r.get("transient")] + missing
        for attempt, wait in enumerate(RETRY_WAITS, start=2):
            if not pending:
                break
            log(f"- {now()} waiting {wait} s before retrying {len(pending)} transient address(es)")
            time.sleep(wait)
            records, missing = run_reader(pending, attempt)
            pending = [r["address"] for r in records if not r.get("read") and r.get("transient")] + missing
        if pending:
            log(f"- {now()} still transient after 4 retries: {pending}")
        log(f"- {now()} batch {start // BATCH_SIZE + 1} done ({min(start + BATCH_SIZE, len(todo))}/{len(todo)}). "
            f"Next: next batch, or the extraction script when all batches are done.")
    log(f"- {now()} driver finished")


if __name__ == "__main__":
    main()
