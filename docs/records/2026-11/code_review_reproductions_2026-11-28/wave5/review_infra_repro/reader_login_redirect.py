"""A page that answers 302 to a login form (CLAUDE.md: GtoPdb target pages "answer 302 to /login.jsp", and "its
website login stays a refusal"). Answered locally; the login page body is a plain form with no challenge marker."""
import tempfile
from pathlib import Path
from experiments import read_public_page

read_public_page.SECONDS_BETWEEN_REQUESTS_TO_ONE_HOST = 0.0
target_page = "https://www.guidetopharmacology.org/GRAC/ObjectDisplayForward?objectId=1"
login_page = "https://www.guidetopharmacology.org/login.jsp"
login_form = (b"<html><head><title>Login</title></head><body><form action='/login' method='post'>"
              b"Username <input name='user'> Password <input type='password' name='password'>"
              b"<input type='submit' value='Log in'></form></body></html>")
requested = []
def answer(address):
    requested.append(address)
    if address.endswith("/robots.txt"):
        return 404, "text/plain", b""
    if address == target_page:
        raise read_public_page.RedirectAnswer(302, login_page)
    return 200, "text/html", login_form
read_public_page.request_bytes = answer
with tempfile.TemporaryDirectory() as directory:
    record = read_public_page.PublicPageReader(Path(directory)).read(target_page)
    saved = sorted(p.name for p in Path(directory).iterdir())
record.pop("text", None)
print("requested:", requested)
print("read:", record["read"], "final_address:", record.get("final_address"), "reason:", record.get("reason"))
print("saved:", saved)
