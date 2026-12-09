"""Audit, part 3 (27 November 2026): the addresses part 2 left unchecked when it was stopped at its two-hour limit, and
the ones parts 1 and 2 got no settled answer for (a 500 or 405 to HEAD, a 429, a 503, a timeout).

Each address is asked once with a GET that does not follow redirects (rpp.request_bytes), since www.ebi.ac.uk answers
HEAD with 500; www.ema.europa.eu is asked with HEAD first, because its addresses are PDFs. A 429 or 503 is retried after
a backoff (10 s on www.ebi.ac.uk, its robots crawl delay being the ceiling a backed-off pace slows to; 30 s elsewhere),
twice at most. Results are appended one line per address, and an address already in the results file is skipped, so a
stopped run continues where it stopped."""
import collections, glob, json, os, sys, threading, time, urllib.error, urllib.parse, urllib.request
import importlib.util
spec = importlib.util.spec_from_file_location("rpp", "/home/user/perturbation-symptom-modules/experiments/read_public_page.py")
rpp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rpp)

AUDIT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
ROOTS = ["/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad",
         "/home/user/perturbation-symptom-modules/data"]
SETTLED_STATUSES = (200, 301, 302, 303, 307, 308, 403, 404, 410)
RESULTS_FILE = os.path.join(AUDIT_DIRECTORY, "audit_results_part3.jsonl")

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

settled_addresses = set()
for earlier_file in ("audit_results.jsonl", "audit_results_part2.jsonl"):
    for line in open(os.path.join(AUDIT_DIRECTORY, earlier_file)):
        result = json.loads(line)
        if result["head_status"] in SETTLED_STATUSES:
            settled_addresses.add(result["address"])
already_in_part3 = set()
if os.path.exists(RESULTS_FILE):
    already_in_part3 = {json.loads(line)["address"] for line in open(RESULTS_FILE)}

addresses_by_host = collections.defaultdict(list)
for address in records_by_address:
    if address in settled_addresses or address in already_in_part3:
        continue
    addresses_by_host[urllib.parse.urlsplit(address).hostname].append(address)
print({host: len(addresses) for host, addresses in addresses_by_host.items()}, flush=True)

lock = threading.Lock()


def ask_once(address, use_head):
    if use_head:
        request = urllib.request.Request(address, method="HEAD", headers={"User-Agent": rpp.USER_AGENT})
        try:
            with rpp.OPENER_THAT_DOES_NOT_FOLLOW_REDIRECTS.open(request, timeout=60) as response:
                return response.status, None
        except urllib.error.HTTPError as error:
            location = error.headers.get("Location") if error.headers else None
            return error.code, (urllib.parse.urljoin(address, location) if location else None)
        except Exception as error:
            return f"error: {error}", None
    try:
        return rpp.request_bytes(address)[0], None
    except rpp.RedirectAnswer as redirect:
        return redirect.status_code, redirect.location
    except Exception as error:
        return f"error: {error}", None


def ask(address, host):
    backoff_seconds = 10 if host == "www.ebi.ac.uk" else 30
    use_head = host == "www.ema.europa.eu"
    attempts = []
    for attempt_number in range(3):
        status, location = ask_once(address, use_head)
        attempts.append(str(status))
        if use_head and status in (405, 500, 501):
            use_head = False
            status, location = ask_once(address, False)
            attempts.append(f"GET {status}")
        if status in (429, 503) or str(status).startswith("error"):
            time.sleep(backoff_seconds * (attempt_number + 1))
            continue
        break
    return status, location, attempts


def audit_host(host, addresses):
    reader = rpp.PublicPageReader(os.path.join(AUDIT_DIRECTORY, "walked_pages"))
    for address in addresses:
        time.sleep(2.0)
        status, location, attempts = ask(address, host)
        outcome = {"address": address, "head_status": status, "attempts": attempts, "saved_records": records_by_address[address]}
        if status in rpp.REDIRECT_STATUS_CODES and location:
            outcome["head_location"] = location
            walked = reader.read(location)
            walked.pop("text", None)
            outcome["fixed_reader_on_target"] = {k: walked.get(k) for k in ("read", "reason", "redirects", "final_address", "robots_file")}
        with lock:
            with open(RESULTS_FILE, "a") as handle:
                handle.write(json.dumps(outcome) + "\n")


threads = [threading.Thread(target=audit_host, args=item) for item in addresses_by_host.items()]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
results = [json.loads(line) for line in open(RESULTS_FILE)]
redirected = [r for r in results if "head_location" in r]
refused = [r for r in redirected if not r["fixed_reader_on_target"]["read"]]
unsettled = [r for r in results if r["head_status"] not in SETTLED_STATUSES]
print(f"{len(results)} addresses; {len(redirected)} redirected at the first hop; {len(refused)} the fixed reader would not read; "
      f"{len(unsettled)} still without a settled answer")
for r in refused:
    print(r["address"], "->", r["head_location"], "|", r["fixed_reader_on_target"]["reason"])
for r in unsettled:
    print("unsettled:", r["address"], r["attempts"])
