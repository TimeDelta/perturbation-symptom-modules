"""Audit: which pages saved by experiments/read_public_page.py before 27 November 2026 were reached through a redirect,
and would the fixed reader have refused them. The first hop is a HEAD request (no body); only an address that answers
with a redirect is walked further, through the fixed reader, into a scratch directory."""
import collections, glob, json, os, sys, threading, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0, "/home/user/perturbation-symptom-modules")
import importlib.util
spec = importlib.util.spec_from_file_location("rpp", "/home/user/perturbation-symptom-modules/experiments/read_public_page.py")
rpp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rpp)

AUDIT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
ROOTS = ["/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad",
         "/home/user/perturbation-symptom-modules/data"]
records_by_address = {}
for root in ROOTS:
    for path in glob.glob(root + "/**/*.json", recursive=True):
        if AUDIT_DIRECTORY in path or os.path.getsize(path) > 200000:
            continue
        try:
            record = json.load(open(path))
        except Exception:
            continue
        if isinstance(record, dict) and record.get("read") and "saved_as" in record and "address" in record and "redirects" not in record:
            records_by_address.setdefault(record["address"], []).append(path)

previous_results = [json.loads(line) for line in open(os.path.join(AUDIT_DIRECTORY, "audit_results.jsonl"))]
settled_addresses = {r["address"] for r in previous_results if r["head_status"] in (200, 301, 302, 303, 307, 308, 403, 404, 410)}
addresses_by_host = collections.defaultdict(list)
for address in records_by_address:
    if address in settled_addresses:
        continue
    addresses_by_host[urllib.parse.urlsplit(address).hostname].append(address)

results = []
lock = threading.Lock()

def head_status(address):
    status, location = head_status_once(address)
    if status in (405, 501):  # HEAD not allowed: a GET that does not follow redirects
        try:
            status = rpp.request_bytes(address)[0]
            location = None
        except rpp.RedirectAnswer as redirect:
            status, location = redirect.status_code, redirect.location
        except Exception as error:
            status, location = f"error: {error}", None
    elif status == 429 or str(status).startswith("error"):
        time.sleep(15)
        status, location = head_status_once(address)
    return status, location

def head_status_once(address):
    request = urllib.request.Request(address, method="HEAD", headers={"User-Agent": rpp.USER_AGENT})
    try:
        with rpp.OPENER_THAT_DOES_NOT_FOLLOW_REDIRECTS.open(request, timeout=60) as response:
            return response.status, None
    except urllib.error.HTTPError as error:
        location = error.headers.get("Location") if error.headers else None
        return error.code, (urllib.parse.urljoin(address, location) if location else None)
    except Exception as error:
        return f"error: {error}", None

def audit_host(host, addresses):
    reader = rpp.PublicPageReader(os.path.join(AUDIT_DIRECTORY, "walked_pages"))
    for address in addresses:
        time.sleep(2.0)
        status, location = head_status(address)
        outcome = {"address": address, "head_status": status, "saved_records": records_by_address[address]}
        if status in rpp.REDIRECT_STATUS_CODES and location:
            outcome["head_location"] = location
            walked = reader.read(location)
            walked.pop("text", None)
            outcome["fixed_reader_on_target"] = {k: walked.get(k) for k in ("read", "reason", "redirects", "final_address", "robots_file")}
        with lock:
            results.append(outcome)
            with open(RESULTS_FILE, "a") as handle:
                handle.write(json.dumps(outcome) + "\n")

RESULTS_FILE = os.path.join(AUDIT_DIRECTORY, "audit_results_part2.jsonl")
open(RESULTS_FILE, "w").close()
threads = [threading.Thread(target=audit_host, args=item) for item in addresses_by_host.items()]
for thread in threads: thread.start()
for thread in threads: thread.join()
redirected = [r for r in results if "head_location" in r]
refused = [r for r in redirected if not r["fixed_reader_on_target"]["read"]]
print(f"{len(results)} addresses; {len(redirected)} redirected at the first hop; {len(refused)} the fixed reader would not read")
for r in refused:
    print(r["address"], "->", r["head_location"], "|", r["fixed_reader_on_target"]["reason"])
