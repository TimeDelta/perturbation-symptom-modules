import sys,json,re
for f in sys.argv[1:]:
    t=json.load(open(f))[0]["text"]
    for m in re.finditer(r"\n\[(\d+)\] \[(.*?)\]\(https://consensus[^)]*\) \((.*?)\)\n", "\n"+t):
        print(m.group(1), "|", m.group(2)[:150], "|", m.group(3)[-170:])
