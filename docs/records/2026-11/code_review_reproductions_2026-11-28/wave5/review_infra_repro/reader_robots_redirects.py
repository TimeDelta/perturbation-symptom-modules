"""Two robots-file cases of PublicPageReader at c24727c, answered locally (no network).
(1) A robots file that redirects to http: the rules are never read and the site is taken as unrestricted, so a page
    the rules disallow is read and saved, with the note "none served, which the protocol treats as no restriction".
(2) A robots-file redirect hop is requested without reason_address_is_not_requested: a hop to a REQUESTED_BLOCK_HOSTS
    address (or a PubChem address outside the pKa scope) is requested.
(3) A robots file answered with 503 is taken as no restriction (pre-existing; RFC 9309 2.3.1.4 says complete disallow)."""
import tempfile
from pathlib import Path
from experiments import read_public_page

read_public_page.SECONDS_BETWEEN_REQUESTS_TO_ONE_HOST = 0.0
RULES_THAT_CLOSE_THE_SITE = b"User-agent: *\nDisallow: /\n"

def run(case_name, answer_by_address, page_address):
    requested = []
    def answer(address):
        requested.append(address)
        result = answer_by_address.get(address, (200, "text/html", b"<html><body>The page.</body></html>"))
        if isinstance(result, str):
            raise read_public_page.RedirectAnswer(301, result)
        return result
    read_public_page.request_bytes = answer
    with tempfile.TemporaryDirectory() as output_directory:
        record = read_public_page.PublicPageReader(Path(output_directory)).read(page_address)
        saved = sorted(p.name for p in Path(output_directory).iterdir())
    record.pop("text", None)
    print(f"--- {case_name}\n  requested: {requested}\n  read: {record['read']}  robots_file: {record.get('robots_file')}  reason: {record.get('reason')}\n  saved: {saved}")

run("(1) robots file redirects https -> http, and the http copy closes the site",
    {"https://old.example.org/robots.txt": "http://old.example.org/robots.txt",
     "http://old.example.org/robots.txt": (200, "text/plain", RULES_THAT_CLOSE_THE_SITE)},
    "https://old.example.org/closed/page.html")
run("(2) robots file of an ordinary host redirects into a requested-block host",
    {"https://mirror.example.org/robots.txt": "https://api.cellxgene.cziscience.com/curation/v1/collections",
     "https://api.cellxgene.cziscience.com/curation/v1/collections": (200, "text/plain", b"")},
    "https://mirror.example.org/page.html")
print("  reason_address_is_not_requested of that hop:",
      read_public_page.reason_address_is_not_requested("https://api.cellxgene.cziscience.com/curation/v1/collections"))
run("(3) robots file answers 503 (pre-existing)",
    {"https://busy.example.org/robots.txt": (503, "text/html", b"busy")},
    "https://busy.example.org/page.html")
