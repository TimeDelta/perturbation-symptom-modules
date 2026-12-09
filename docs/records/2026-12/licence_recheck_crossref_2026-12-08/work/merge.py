import json,glob,os
d=os.path.dirname(os.path.abspath(__file__))
L=[]
for f in sorted(glob.glob(os.path.join(d,"*.json"))):
    L+=json.load(open(f))
notes=open(os.path.join(d,"notes.txt")).read().strip()
json.dump({"locations":L,"notes":notes},open(os.path.join(d,"..","sort_batch1.json"),"w"),indent=1)
print(len(L))
