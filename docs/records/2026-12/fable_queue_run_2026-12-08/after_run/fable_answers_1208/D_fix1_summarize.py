import sys,json
for l in sys.stdin.read().strip().split('\n'):
    try: j=json.loads(l)
    except Exception: continue
    if 'address' not in j: continue
    print('##',j['address'],'| read',j.get('read'),'|',j.get('status_code'),'|',j.get('requested_at'),'|',(j.get('reason') or '')[:160],'|',(j.get('saved_as') or '').split('/')[-1])
    if j.get('read'):
        t=open(j['saved_as']).read(); d=json.loads(t[t.find('{'):])
        if 'message' in d:
            m=d['message']; print('   crossref', m.get('DOI'), [(x.get('content-version'),x.get('URL'),x['start']['date-parts'][0]) for x in m.get('license',[])])
        else:
            oa=d.get('open_access',{}); print('   openalex', d.get('doi'), 'oa:',oa.get('is_oa'),oa.get('oa_status'),oa.get('oa_url'))
            for loc in d.get('locations',[]):
                s=loc.get('source') or {}
                print('     loc', s.get('display_name'), '| host', s.get('host_organization_name'), '| is_oa',loc.get('is_oa'),'| lic',loc.get('license'),'| ver',loc.get('version'),'|',loc.get('landing_page_url'))
