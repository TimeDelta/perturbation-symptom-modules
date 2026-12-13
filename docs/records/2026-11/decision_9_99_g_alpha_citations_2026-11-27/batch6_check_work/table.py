import json,collections
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
u=json.load(open(D+'batch6_check_work/units.json'))
status={75:'corrected (C1)',80:'corrected (C1)'}
limit={4:'L5',10:'L3',19:'L3',23:'L2',26:'L2',64:'L1',65:'L4',69:'L4',49:'L6',79:'L7',83:'L8',24:'Q1',25:'Q1',27:'Q1',71:'L9',16:'L10',17:'L10',52:'L10'}
src={'11416224':'saved page 50afe6f6cd06ebb3','12711604':'saved Consensus text','12496283':'saved Consensus text','17876302':'saved page f828c30d78fdba2c','23554393':'saved page cd0d8985db8e5e8d'}
out=['| unit | receptor | PMID | family | batch verdict | lines (file line numbers) | quotation found in | result |','| --- | --- | --- | --- | --- | --- | --- | --- |']
tal=collections.Counter()
for o in u:
    s=status.get(o['unit'],'confirmed'+(' ('+limit[o['unit']]+')' if o['unit'] in limit else ''))
    tal[s.split(' ')[0]]+=len(o['lines'])
    v=o['verdict'] if not o['verdict'].startswith('unread') else 'unread'
    out.append('| %d | %s | %s | %s | %s | %s | %s | %s |'%(o['unit'],o['receptor'],o['pmid'],o['family'],v,', '.join(map(str,o['lines'])),src.get(o['pmid'],'PubMed abstract'),s))
open(D+'batch6_check_work/table.md','w').write('\n'.join(out)+'\n')
print(tal, sum(tal.values()))
