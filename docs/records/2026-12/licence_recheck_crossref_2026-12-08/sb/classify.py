import json, re
L=json.load(open('licsents.json'))
def cls(o):
    t=' '.join(o['lic'])
    tl=t.lower()
    neg_unv = re.search(r'unverified|not verified|not been verified|not established|not read (as prose|on the (page|article|paper))|not read as a sentence|no licence sentence|licence (was )?not read|not stated|states no|no licence (stated|found|metadata|field|line|statement|recorded)|none given|no licence\b|no open licence|licence field empty|not located|record only|metadata, not read|not reconciled|sources disagree|not open\b|not open access|isopenaccess n|isopenaccess y|isopenaccess false|subscription|closed|presumed|copyright record|copyright tool|pmc.s copyright|bronze|oa_status|openalex', tl)
    tdm = re.search(r'\btdm\b|text-mining (entry|licen)|text-and-data-mining licen|text-mining licence|text mining licence', tl) and not re.search(r'including those for text and data mining', tl)
    nocr = re.search(r"crossref('s record)? (holds|has|gives|carries|registers) (no|none)|crossref (gives|give) none|pmc and crossref carry none|crossref: no licence|crossref.s record has no licence|crossref registering no licence|crossref give none", tl)
    vor_cc = re.search(r'creativecommons\.org/licenses|cc by[- ]?\S* 4\.0 for the version of record|version of record', tl) and 'crossref' in tl
    ver = re.search(r'licen[cs]e (sentence )?(read|verified)|verified from the article|read in the (article|xml|full text)|permissions (block|element|statement)|licence sentence in the article|licence read on|licence verified|licence read|licence, read|read on the paper|as printed in the article|licence as the xml|licence on the paper|licence, on the article|licence line on the page|verified (by|three|twice)|rights line in the article|from the article|from the manuscript', tl)
    if tdm and not re.search(r'creativecommons', tl): return 'tdm_only_recorded'
    if nocr: return 'no_crossref_licence_recorded'
    if neg_unv: return 'unverified'
    if ver: return 'SKIPverified'
    return 'SKIPother'
rows=[]
for o in L:
    c=cls(o)
    rows.append(dict(o, auto=c))
json.dump(rows,open('auto.json','w'),indent=0)
from collections import Counter
print(Counter(r['auto'] for r in rows))
with open('auto_table.txt','w') as f:
    for r in rows:
        t=' | '.join(r['lic'])
        f.write(f"{r['auto'][:14]:14s} {r['file'][:6]} {r['noteline']:5d} {r['key']} :: {t[:260]}\n")
