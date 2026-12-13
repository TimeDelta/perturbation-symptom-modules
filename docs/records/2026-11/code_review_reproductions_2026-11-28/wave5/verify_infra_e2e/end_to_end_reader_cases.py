"""End-to-end check of findings F1-F5 against the real request_bytes of a reader version (no stub of request_bytes).

Local HTTPS and HTTP servers answer for a few made-up host names; socket.getaddrinfo is patched in this process alone
so those names (and no other) resolve to 127.0.0.1, and any other name raises, so nothing leaves the machine. The
proxy is bypassed for those names only (no_proxy), and the test CA is trusted for this process only (SSL_CERT_FILE).

Usage: python end_to_end_reader_cases.py <reader file> <tls directory>
"""
from __future__ import annotations

import http.server
import importlib.util
import json
import os
import socket
import ssl
import sys
import tempfile
import threading
from pathlib import Path

reader_file = Path(sys.argv[1])
tls_directory = Path(sys.argv[2])

MADE_UP_HOSTS = ("old.example.org", "busy.example.org", "spaces.example.org", "mirror.example.org",
                 "fine.example.org", "www.guidetopharmacology.org", "api.cellxgene.cziscience.com",
                 "pubchem.ncbi.nlm.nih.gov")
for proxy_bypass_variable in ("no_proxy", "NO_PROXY"):
    os.environ[proxy_bypass_variable] = ",".join(filter(None, [os.environ.get(proxy_bypass_variable, ""), *MADE_UP_HOSTS]))
os.environ["SSL_CERT_FILE"] = str(tls_directory / "ca.pem")

RULES_THAT_CLOSE_THE_SITE = b"User-agent: *\nDisallow: /\n"
ORDINARY_PAGE = b"<html><head><title>A page</title></head><body>" + b"<p>The page text.</p>" * 20 + b"</body></html>"
LOGIN_FORM = (b"<html><head><title>Login</title></head><body><form action='/login' method='post'>"
              b"Username <input name='user'> Password <input type='password' name='password'>"
              b"<input type='submit' value='Log in'></form></body></html>")

# (scheme, host, path) -> (status, headers, body)
ANSWERS = {
    ("https", "old.example.org", "/robots.txt"): (301, {"Location": "http://old.example.org/robots.txt"}, b""),
    ("http", "old.example.org", "/robots.txt"): (200, {"Content-Type": "text/plain"}, RULES_THAT_CLOSE_THE_SITE),
    ("https", "old.example.org", "/closed/page.html"): (200, {"Content-Type": "text/html"}, ORDINARY_PAGE),
    ("https", "busy.example.org", "/robots.txt"): (503, {"Content-Type": "text/html"}, b"<html><body>busy</body></html>"),
    ("https", "busy.example.org", "/page.html"): (200, {"Content-Type": "text/html"}, ORDINARY_PAGE),
    ("https", "spaces.example.org", "/robots.txt"): (404, {"Content-Type": "text/plain"}, b""),
    ("https", "spaces.example.org", "/start"): (302, {"Location": "/the article.html"}, b""),
    ("https", "spaces.example.org", "/the%20article.html"): (200, {"Content-Type": "text/html"}, ORDINARY_PAGE),
    # UTF-8 bytes of "/café.html" sent raw, as some servers do; send_header encodes str as latin-1
    ("https", "spaces.example.org", "/start-utf8"): (302, {"Location": "/cafÃ©.html"}, b""),
    ("https", "spaces.example.org", "/caf%C3%A9.html"): (200, {"Content-Type": "text/html"}, ORDINARY_PAGE),
    ("https", "mirror.example.org", "/robots.txt"): (301, {"Location": "https://api.cellxgene.cziscience.com/curation/v1/collections"}, b""),
    ("https", "api.cellxgene.cziscience.com", "/curation/v1/collections"): (200, {"Content-Type": "text/plain"}, b""),
    ("https", "mirror.example.org", "/page.html"): (200, {"Content-Type": "text/html"}, ORDINARY_PAGE),
    ("https", "fine.example.org", "/robots.txt"): (301, {"Location": "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/aspirin/JSON"}, b""),
    ("https", "pubchem.ncbi.nlm.nih.gov", "/rest/pug/compound/name/aspirin/JSON"): (200, {"Content-Type": "text/plain"}, b""),
    ("https", "fine.example.org", "/page.html"): (200, {"Content-Type": "text/html"}, ORDINARY_PAGE),
    ("https", "www.guidetopharmacology.org", "/robots.txt"): (404, {"Content-Type": "text/plain"}, b""),
    ("https", "www.guidetopharmacology.org", "/GRAC/ObjectDisplayForward?objectId=1"): (302, {"Location": "/login.jsp"}, b""),
    ("https", "www.guidetopharmacology.org", "/login.jsp"): (200, {"Content-Type": "text/html"}, LOGIN_FORM),
}
requests_received: list[str] = []


def handler_for(scheme: str):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            host = (self.headers.get("Host") or "").split(":")[0]
            requests_received.append(f"{scheme}://{host}{self.path}")
            status, headers, body = ANSWERS.get((scheme, host, self.path), (404, {"Content-Type": "text/plain"}, b"no such test page"))
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *arguments):
            pass
    return Handler


https_server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler_for("https"))
server_tls_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
server_tls_context.load_cert_chain(tls_directory / "server.pem", tls_directory / "server.key")
https_server.socket = server_tls_context.wrap_socket(https_server.socket, server_side=True)
http_server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler_for("http"))
for server in (https_server, http_server):
    threading.Thread(target=server.serve_forever, daemon=True).start()
LOCAL_PORT_BY_STANDARD_PORT = {443: https_server.server_address[1], 80: http_server.server_address[1]}

real_getaddrinfo = socket.getaddrinfo


def getaddrinfo_for_made_up_hosts_only(host, port, *arguments, **keyword_arguments):
    if host in MADE_UP_HOSTS:
        return real_getaddrinfo("127.0.0.1", LOCAL_PORT_BY_STANDARD_PORT[int(port)], *arguments, **keyword_arguments)
    if host == "127.0.0.1":
        return real_getaddrinfo(host, port, *arguments, **keyword_arguments)
    raise socket.gaierror(f"this test resolves only its made-up hosts, not {host!r}")


socket.getaddrinfo = getaddrinfo_for_made_up_hosts_only

specification = importlib.util.spec_from_file_location("reader_under_test", reader_file)
reader_module = importlib.util.module_from_spec(specification)
specification.loader.exec_module(reader_module)
reader_module.SECONDS_BETWEEN_REQUESTS_TO_ONE_HOST = 0.0

CASES = [
    ("F1 robots file redirects https -> http, whose copy closes the site", "https://old.example.org/closed/page.html"),
    ("F2 robots file redirects into a requested-block host's API path", "https://mirror.example.org/page.html"),
    ("F2 robots file redirects to a PubChem address outside the pKa scope", "https://fine.example.org/page.html"),
    ("F3 page redirects to a Location with a raw space", "https://spaces.example.org/start"),
    ("F3 page redirects to a Location with raw UTF-8 bytes", "https://spaces.example.org/start-utf8"),
    ("F4 robots file answers 503", "https://busy.example.org/page.html"),
    ("F5 page redirects to a login form", "https://www.guidetopharmacology.org/GRAC/ObjectDisplayForward?objectId=1"),
]
print(f"reader under test: {reader_file.name}")
for case_name, address in CASES:
    requests_received.clear()
    with tempfile.TemporaryDirectory() as output_directory:
        reader = reader_module.PublicPageReader(Path(output_directory))
        record = reader.read(address)
        saved_files = sorted(path.name for path in Path(output_directory).iterdir())
    record.pop("text", None)
    record.pop("requested_at", None)
    print(f"--- {case_name}\n  address: {address}\n  requests received: {requests_received}")
    print("  record: " + json.dumps({key: record.get(key) for key in ("read", "reason", "robots_file", "final_address", "status_code", "redirects") if key in record}))
    print(f"  saved: {saved_files}")
for server in (https_server, http_server):
    server.shutdown()
    server.server_close()
