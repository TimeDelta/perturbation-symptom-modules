"""A redirect whose Location carries a raw space (or non-ASCII): urllib's own handler percent-encodes it before
following; request_bytes hands it back raw, and the next request_bytes call raises InvalidURL."""
import http.server, threading, urllib.request
from experiments import read_public_page

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/start":
            self.send_response(302); self.send_header("Location", "/the article.html"); self.end_headers()
        else:
            body = b"<html><body>The article.</body></html>"
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass

server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_address[1]}"
read_public_page.OPENER_THAT_DOES_NOT_FOLLOW_REDIRECTS = urllib.request.build_opener(urllib.request.ProxyHandler({}), read_public_page.DoNotFollowRedirects)
try:
    read_public_page.request_bytes(base + "/start")
except read_public_page.RedirectAnswer as redirect:
    print("RedirectAnswer location:", repr(redirect.location))
    try:
        print(read_public_page.request_bytes(redirect.location))
    except Exception as error:
        print("next hop raised:", type(error).__name__, error)
# what urllib did before cdd1a49 (it followed the redirect itself)
following_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
with following_opener.open(base + "/start", timeout=10) as response:
    print("urllib's own redirect handling:", response.status, response.geturl(), response.read()[:40])
server.shutdown(); server.server_close()
