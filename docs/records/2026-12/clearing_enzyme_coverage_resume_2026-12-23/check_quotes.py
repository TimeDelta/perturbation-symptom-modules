"""Check that each quotation a row carries is word for word in its saved copy.

Written by the restarted pass of 23 December 2026. It decides nothing: it reads the saved copy named beside each
quotation (the `pdftotext -layout` text of a saved PDF, or a saved JSON response), collapses runs of white space in
both (a PDF's line breaks and column padding are layout, not words) and reports whether the quotation is a literal
substring. It also recomputes the SHA-256 of the saved file and compares it with the name it was saved under.
Usage: python check_quotes.py <quotes.tsv>   (columns: saved file stem, quotation)
"""
import hashlib, json, re, sys
from pathlib import Path

PAGES = Path("data/raw/public_pages/fable_2026-12-23_p5resume")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def text_of(stem):
    pdf = PAGES / f"{stem}.pdf"
    if pdf.exists():
        raw = pdf.read_bytes()
        return hashlib.sha256(raw).hexdigest(), (PAGES / f"{stem}.pdf.txt").read_text(errors="replace")
    txt = PAGES / f"{stem}.txt"
    raw = txt.read_bytes()
    body = raw.decode("utf-8", "replace")
    try:  # a JSON response: compare against its decoded strings as well as its raw text
        body = body + "\n" + json.dumps(json.loads(body), ensure_ascii=False).replace('\\"', '"')
    except Exception:
        pass
    return hashlib.sha256(raw).hexdigest(), body


ok = True
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    stem, quote = line.split("\t", 1)
    sha, body = text_of(stem)
    found = norm(quote) in norm(body)
    ok &= found and sha.startswith(stem)
    print(("OK  " if found else "MISS"), stem, "sha-ok" if sha.startswith(stem) else "SHA-MISMATCH", "|", quote[:90])
sys.exit(0 if ok else 1)
