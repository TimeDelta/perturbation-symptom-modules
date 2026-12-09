"""Strip a saved PMC HTML page to text. argv[1] = html path, argv[2] = output txt."""
import sys, re, html
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
s = re.sub(r"(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", s)
s = re.sub(r"(?i)</(p|h\d|div|li|tr|section)>", "\n", s)
s = re.sub(r"<[^>]+>", "", s)
s = html.unescape(s)
s = re.sub(r"[ \t\r\f\v]+", " ", s)
s = re.sub(r"\n\s*\n+", "\n", s)
open(sys.argv[2], "w", encoding="utf-8").write(s)
print(len(s))
