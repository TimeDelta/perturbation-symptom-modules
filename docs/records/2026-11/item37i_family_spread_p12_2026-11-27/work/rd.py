import json,subprocess,sys,time,os,hashlib
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX=os.path.join(D,'work','fetch_index.jsonl')
def _idx():
    d={}
    if os.path.exists(IDX):
        for l in open(IDX):
            r=json.loads(l); d[r['address']]=r
    return d
def read(url,tries=4):
    d=_idx()
    if url in d and d[url].get('read') and os.path.exists(d[url]['saved_as']): return d[url]
    for a in range(tries):
        p=subprocess.run([sys.executable,'experiments/read_public_page.py','--output-directory',os.path.join(D,'pages'),url],capture_output=True,text=True,env={**os.environ,'PYTHONPATH':'.'},cwd='/home/user/perturbation-symptom-modules')
        try: r=json.loads(p.stdout.strip().splitlines()[-1])
        except Exception: r={'address':url,'read':False,'raw':p.stdout[-300:]+p.stderr[-300:]}
        if r.get('read'):
            open(IDX,'a').write(json.dumps(r)+'\n'); time.sleep(1); return r
        time.sleep(5*(a+1))
    open(IDX,'a').write(json.dumps(r)+'\n'); return r
def js(url):
    r=read(url)
    if not r.get('read'): raise RuntimeError(str(r))
    return json.load(open(r['saved_as']))
