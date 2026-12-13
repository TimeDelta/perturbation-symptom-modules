import sys, zipfile, io, re
z = zipfile.ZipFile(sys.argv[1]); out = sys.argv[2]
print([ (i.filename, i.file_size) for i in z.infolist()])
for i in z.infolist():
    if i.filename.endswith('.docx'):
        d = zipfile.ZipFile(io.BytesIO(z.read(i)))
        x = d.read('word/document.xml').decode('utf8')
        rows = re.findall(r'<w:tr[ >].*?</w:tr>', x, flags=re.S)
        paras = re.findall(r'<w:p[ >].*?</w:p>', x, flags=re.S)
        txt = lambda s: ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', s))
        with open(out, 'w') as f:
            f.write('## PARAGRAPHS\n')
            for p in paras: 
                t = txt(p)
                if t.strip(): f.write(t + '\n')
            f.write('## ROWS\n')
            for r in rows:
                cells = re.findall(r'<w:tc[ >].*?</w:tc>', r, flags=re.S)
                f.write(' | '.join(txt(c) for c in cells) + '\n')
        print('rows', len(rows))
