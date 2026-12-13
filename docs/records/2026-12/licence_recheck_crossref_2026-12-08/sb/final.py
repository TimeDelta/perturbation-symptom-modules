import json,re,collections
S="/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208"
R=json.load(open('rows1.json'))
R.append(dict(path='docs/references.bib',line=6342,work='GROUP: the nine owner-supplied publisher PDFs of 26 October 2026 (header comment above their entries)',doi='',pmid='',kind='published_work',
  current_state='"Each note says what the entry is cited for and what was quoted, and names the licence as read on the file\'s own page or as unverified (docs/label_source_review.md section 37)."',
  state_class='unverified',second_source_recorded='docs/label_source_review.md section 37 (the per-paper rows at lines 3722-3730: four unverified, two verified open, two all rights reserved)',kind_of_file='bibliography'))
R.append(dict(path='docs/records/2026-12/answers_item21_sheet_24_to_36_2026-12-08_bib_drafts.bib',line=16,work='GROUP: every entry of this draft file (correction-round header comment)',doi='',pmid='',kind='published_work',
  current_state='"the licence part of each note now gives the routes tried (PubMed connector copyright tool; Crossref\'s record of the DOI, whose licence field is an address the publisher deposited and not a sentence of the article; ...)"',
  state_class='unverified',second_source_recorded='',kind_of_file='bibliography'))
R.sort(key=lambda r:(r['path']!='docs/references.bib', r['path'], r['line']))
# full file
json.dump(dict(locations=R),open(f"{S}/sort_bib.json","w"),ensure_ascii=False,indent=1)
def cut(s,n):
    return s if len(s)<=n else s[:n-3].rsplit(' ',1)[0]+'..."'
def cs(full):
    if len(full)<=150: return full
    if 'Crossref' in full and 'Crossref' not in full[:150]:
        parts=full.split('" ... "')
        cr=[p for p in parts if 'Crossref' in p]
        if cr:
            p=cr[0].strip('"'); i=p.find('Crossref')
            frag=p[i:] if i<60 else '...'+p[i:]
            return cut(full,75).rstrip('"')+'" ... "'+cut(frag,95).lstrip('"')
    return cut(full,150)
C=[]
for r in R:
    c=dict(path=r['path'],line=r['line'],work=cut(r['work'],80) if not r['work'].startswith('GROUP') else r['work'],doi=r['doi'],kind=r['kind'],
           current_state=cs(r['current_state']),state_class=r['state_class'],second_source_recorded=cut(r['second_source_recorded'],110).rstrip('"'),kind_of_file='bibliography')
    if r['pmid']: c['pmid']=r['pmid']
    C.append(c)
json.dump(C,open(f"{S}/sort_bib.compact.json","w"),ensure_ascii=False,separators=(',',':'))
print(len(R), len(json.dumps(C,ensure_ascii=False,separators=(',',':'))))
print(collections.Counter(r['state_class'] for r in R)); print(collections.Counter(r['kind'] for r in R)); print(collections.Counter(r['path'].split('/')[-1] for r in R))
