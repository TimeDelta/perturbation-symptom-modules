"""Fetch helper of the resumed pass (23 December 2026).

Wraps `experiments/read_public_page.py` (robots file first, human checks reported as refusals, pages saved with
address, time and SHA-256), appends every answer to `pages_index.tsv` beside this file, and repeats a transient
answer (429, 500, 503, timeout) on the same address after a wait, as CLAUDE.md asks. It never reads a cache or mirror.

Run from the checkout root: PYTHONPATH=. python <this file> <address> [<address> ...]
"""
import json, subprocess, sys, time, pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = "data/raw/public_pages/fable_2026-12-23_p5resume"
INDEX = HERE / "pages_index.tsv"


def fetch(address, tries=4, wait=20):
    """Return the reader's record (a dict) for one address, retrying transient answers."""
    rec = {}
    for attempt in range(tries):
        p = subprocess.run([sys.executable, "experiments/read_public_page.py", "--output-directory", OUT, address],
                           capture_output=True, text=True)
        rec = {}
        for line in p.stdout.splitlines():
            line = line.strip()
            if line.startswith("{"):
                try:
                    rec = json.loads(line)
                except ValueError:
                    pass
        if not rec:
            rec = {"address": address, "read": False, "error": (p.stdout + p.stderr)[-400:]}
        with open(INDEX, "a") as f:
            f.write("\t".join(str(rec.get(k, "")) for k in
                              ("address", "requested_at", "read", "status_code", "bytes", "sha256", "saved_as",
                               "reason", "transient")) + "\n")
        transient = rec.get("transient") or rec.get("status_code") in (429, 500, 503)
        if rec.get("read") or not transient:
            return rec
        time.sleep(wait * (attempt + 1))
    return rec


if __name__ == "__main__":
    for a in sys.argv[1:]:
        print(json.dumps(fetch(a)))
        time.sleep(1)
