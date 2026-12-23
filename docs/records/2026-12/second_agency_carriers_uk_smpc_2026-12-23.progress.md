# Recheck progress log (2026-12-23)
- Stripped all 23 p*.html to text in /tmp/recheck_txt (scripts in /tmp/recheck_scripts, python3 -I). All complete SmPCs.
- Per file, five terms (text and raw): 993 0; 994 0; 995 0; 996 0; 997 0; 998 0; 5269 0; 5270 0; 6414 0; 6564 0; 6697 0; 6698 0; 8519 0; 8520 0; 9875 0; 10819 0; 11768 0; 11789 0; 11790 0; 13264 0; 13265 0; 101928 0; 101929 0.
- Secondary terms: binding statements found in 993, 996, 6564, 9875, 10819, 13264, 13265, 6697, 6698, 101928, 101929; none names a protein. Read 5.2 in full for the rest: no binding text.
- Finding: 6698 wording differs ("about 90% will be protein or membrane bound").
- Quotes checked: 996 exact, 993 exact, promazine exact in 3 of 4.
- Search pages: benperidol, reboxetine 0 bytes; sertindole no products.
- Report written to /tmp/emc/recheck_report.md. Done; next step: hand back.

## Second pass, 23 December 2026, after the owner's second MHRA retry
- products.mhra.gov.uk/robots.txt 200, allows all, names sitemap.xml; medicines.api.mhra.gov.uk 503 on two tries.
- sitemap.xml 4,973,488 bytes, 21,589 product and 3,769 substance addresses, no PDFs. Lists Edronax and Anquil, no sertindole or serdolect.
- A products.mhra.gov.uk search page for a listed compound contains zero occurrences of its name, so the site is script-rendered and gives no label text.
- eMC redirects a single-match search to the product SmPC. Following redirects found Edronax 4mg Tablets (1578) and Anquil Tablets (6580).
- Edronax section 5.2 names alpha-1 acid glycoprotein and albumin, 97% young and 92% elderly. Confirmed live; saved copy sha256 first16 033ec1dfd7c5dd6e.
- Anquil: zero hits for protein, albumin, globulin, orosomucoid, bound or binding. Saved copy af5a9af152b45ffa.
- Coverage recheck of the other six substances: all result lists, no redirects, eMC reporting 3, 6, 6, 2, 2 and 4 results, ids identical to the table's 23.
