"""Apply the candidate minimal fixes for F1-F5 to a scratch copy of the reader (never to the checkout)."""
import sys
from pathlib import Path

source_path, destination_path = Path(sys.argv[1]), Path(sys.argv[2])
text = source_path.read_text()
replacements = [
    # F3: percent-encode the Location as urllib's own redirect handler did before 27 November 2026
    ("import re\nimport sys\n", "import re\nimport string\nimport sys\n"),
    ("                raise RedirectAnswer(error.code, urllib.parse.urljoin(address, location)) from None",
     "                location = urllib.parse.quote(location, encoding=\"iso-8859-1\", safe=string.punctuation)\n"
     "                raise RedirectAnswer(error.code, urllib.parse.urljoin(address, location)) from None"),
    # F1 + F2: a robots-file hop is held to every limit a page address is; one it may not request refuses the page
    ("                if urllib.parse.urlsplit(redirect.location).scheme != \"https\":\n                    return None\n",
     "                hop_refusal = reason_address_is_not_requested(redirect.location)\n"
     "                if hop_refusal:\n"
     "                    raise RuntimeError(f\"it redirected to {redirect.location}, and {hop_refusal}\")\n"),
    # F4: a robots file answered with a server error (or a transient status) is not known yet: transient, not cached
    ("            if status_code == 404:\n                self.robots_file_by_host[host] = \"\"\n",
     "            if status_code in TRANSIENT_STATUS_CODES or 500 <= status_code < 600:\n"
     "                raise TransientRobotsAnswer(status_code)\n"
     "            if status_code == 404:\n                self.robots_file_by_host[host] = \"\"\n"),
    ("        except Exception as error:  # noqa: BLE001 - a network failure is reported, not raised\n            return f\"the robots file could not be requested ({error})\", None\n",
     "        except TransientRobotsAnswer:\n            raise\n"
     "        except Exception as error:  # noqa: BLE001 - a network failure is reported, not raised\n            return f\"the robots file could not be requested ({error})\", None\n"),
    ("            robots_refusal, robots_note = self._robots_answer(current_address)\n",
     "            try:\n"
     "                robots_refusal, robots_note = self._robots_answer(current_address)\n"
     "            except TransientRobotsAnswer as transient_answer:\n"
     "                return record | {\"reason\": on_redirect + f\"the robots file answered HTTP {transient_answer.status_code}, so its \"\n"
     "                                 f\"rules are not known and the page is not read now; this is not a refusal: wait and \"\n"
     "                                 f\"request this same address again\", \"transient\": True}\n"),
    ("class RedirectAnswer(Exception):\n",
     "class TransientRobotsAnswer(Exception):\n"
     "    def __init__(self, status_code: int) -> None:\n"
     "        super().__init__(f\"HTTP {status_code}\")\n"
     "        self.status_code = status_code\n\n\n"
     "LOGIN_FORM_PATH = re.compile(r\"/(?:log-?in|sign-?in|log-?on)(?:\\.[a-z]+)?/?$\", re.I)\n\n\n"
     "class RedirectAnswer(Exception):\n"),
    # F5: a redirect to a login form is a refusal (CLAUDE.md: a login stays a refusal)
    ("                    return record | {\"reason\": f\"more than {MAXIMUM_PAGE_REDIRECTS} redirects\"}\n",
     "                    return record | {\"reason\": f\"more than {MAXIMUM_PAGE_REDIRECTS} redirects\"}\n"
     "                if LOGIN_FORM_PATH.search(urllib.parse.urlsplit(redirect.location).path):\n"
     "                    return record | {\"reason\": f\"the address redirected to a login form ({redirect.location}), and a login is a refusal\"}\n"),
]
for old_text, new_text in replacements:
    assert text.count(old_text) == 1, old_text[:80]
    text = text.replace(old_text, new_text)
destination_path.write_text(text)
print("patched copy written:", destination_path)
