import json
u=json.load(open('batch1_check_work/units.json'))
ST={}
def rng(l):
    l=sorted(l); out=[]; s=p=l[0]
    for x in l[1:]+[None]:
        if x is not None and x==p+1: p=x; continue
        out.append(str(s) if s==p else f'{s}-{p}'); s=p=x
    return ', '.join(out)
rows=[];tall={'confirmed':0,'corrected':0,'not found':0}
for x in u:
    st='confirmed'; rem=''
    if x['pmid'] in('14691055','20002100'):
        st='corrected'; rem='C1: string is PubMed\'s rendering, not the saved page\'s; verdict holds'
    elif x['pmid']=='8663363':
        st='corrected'; rem='C2: quotation found; the preceding sentence naming Gαq/11 is missing from the line; verdict holds under the batch\'s convention'
    elif x['pmid']=='7796937':
        st='corrected'; rem='C3: quotation and verdict hold; the GtoPdb half of the note is incomplete'
    elif x['pmid'].startswith('Intracellular'):
        rem='no quotation (unread); Crossref identification found on saved page 83ad96d7c153c621.txt'
    elif x['pmid']=='14623894' and x['family']=='Gs': rem='abstract level only; see caveat A1'
    elif x['pmid']=='26582739': rem='abstract level only; see caveat A2'
    elif x['pmid']=='2840317' and x['family']=='Gs': rem='abstract level only; see caveat A3'
    elif x['pmid']=='27237973': rem='abstract does not name the subtype; see caveat A4'
    elif x['pmid']=='17283075' and x['family']=='Gq/11': rem='see caveat A5'
    tall[st]+=len(x['lines'])
    src='PubMed abstract' if x['where'].startswith('PubMed record') else ('connector full text' if 'full-text tool' in x['where'] else ('saved page' if 'saved' in x['where'] else x['where'][:20]))
    rows.append(f"| {rng(x['lines'])} | {x['receptor']} | {x['family']} | {x['pmid'][:9]} | {x['verdict'].split(' (')[0]} | {src} | {st} | {rem} |")
print(tall,sum(tall.values()))
open('batch1_check_work/table.md','w').write('\n'.join(rows)+'\n')
