import json,sys,re
for f in sys.argv[1:]:
    t=json.load(open(f))[0]['text']
    for m in re.finditer(r'\n\[(\d+)\] \[(.*?)\]\(.*?\) \((.*?)\)\n',t):
        print(m.group(1),m.group(2)[:120],'|',m.group(3)[-120:])
    print('=====')
