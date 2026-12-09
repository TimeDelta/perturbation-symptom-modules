"""Paced reader for ChEMBL's documented REST API (www.ebi.ac.uk/chembl/api/data), 1 request a second, back-off on 429/503.
Saves every response under pages/chembl with address, time and sha256 in an index file. Nothing of the owner's is sent."""
import json,time,urllib.request,urllib.error,hashlib,os,datetime
BASE="https://www.ebi.ac.uk/chembl/api/data/"
PAGES=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","pages","chembl")
_last=[0.0]
def get(path,name):
    fn=os.path.join(PAGES,name+".json")
    if os.path.exists(fn): return json.load(open(fn))
    u=BASE+path
    wait=1.0
    for attempt in range(6):
        dt=time.time()-_last[0]
        if dt<wait: time.sleep(wait-dt)
        _last[0]=time.time()
        try:
            req=urllib.request.Request(u,headers={"Accept":"application/json","User-Agent":"research-reader/0.1"})
            raw=urllib.request.urlopen(req,timeout=120).read()
            break
        except urllib.error.HTTPError as e:
            if e.code in (429,503,500): wait=min(wait*2,10); continue
            raise
        except Exception:
            wait=min(wait*2,10); continue
    else: raise RuntimeError("gave up "+u)
    open(fn,"wb").write(raw)
    with open(os.path.join(PAGES,"INDEX.tsv"),"a") as f:
        f.write("\t".join([name+".json",u,datetime.datetime.utcnow().isoformat()+"Z",hashlib.sha256(raw).hexdigest()])+"\n")
    return json.loads(raw)
