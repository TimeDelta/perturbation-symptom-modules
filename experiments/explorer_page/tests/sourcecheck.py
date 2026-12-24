"""Report any drawing of the explorer page that reads a dataset its element does not declare.

Run it from this directory: python sourcecheck.py (it reads ../files).
"""

import re, os


def main() -> None:
    files_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'files')
    html = open(os.path.join(files_dir, 'index.html')).read()
    # Declared sources per drawing.
    declared = {}
    for m in re.finditer(r'data-draw="([^"]+)"[^>]*?data-source="([^"]*)"', html):
        declared[m.group(1)] = set(m.group(2).split())
    for m in re.finditer(r'data-draw="([^"]+)"(?![^>]*data-source)', html):
        declared.setdefault(m.group(1), set())

    # Helpers that stand for a dataset.
    helper_needs = {
        'pgEvidenceIndex': 'evidence', 'pgEvidenceRows': 'evidence', 'pgEvidenceNearby': 'evidence',
        'pgNodeClass': 'node_classes', 'pgShapeKey': 'node_classes',
        'pgSplitOf': 'population_splits',
        'pgRelLabel': 'edge_codes', 'pgSourceLabel': 'edge_codes',
        'pgEntityOf': 'evidence', 'pgEntityCount': 'evidence', 'pgFindEntities': 'evidence',
        'pgDescriptorOf': 'descriptors', 'pgCellClassOf': 'cell_classes',
    }
    # pgIndex stands for the two graph files, which nearly every drawing declares already.
    helper_needs['pgIndex'] = 'nodes'
    problems = []
    for name in sorted(os.listdir(files_dir)):
        if not name.endswith('.js'):
            continue
        src = open(os.path.join(files_dir, name)).read()
        # Each drawing's body, by brace matching from its opening.
        for m in re.finditer(r"dash\.draw\('([^']+)'\s*,\s*\(", src):
            drawing = m.group(1)
            start = m.end()
            depth = 1
            i = start
            while i < len(src) and depth:
                if src[i] == '(':
                    depth += 1
                elif src[i] == ')':
                    depth -= 1
                i += 1
            body = src[start:i]
            reads = set(re.findall(r"dash\.data\('([^']+)'\)", body))
            for helper, need in helper_needs.items():
                if helper + '(' in body:
                    reads.add(need)
            have = declared.get(drawing)
            if have is None:
                continue
            missing = reads - have
            if missing:
                problems.append((name, drawing, sorted(missing), sorted(have)))
    print('drawings checked:', sum(1 for _ in re.finditer(r"dash\.draw\('", ''.join(open(os.path.join(files_dir, n)).read() for n in os.listdir(files_dir) if n.endswith('.js')))))
    print('drawings reading a dataset they do not declare:', len(problems))
    for name, drawing, missing, have in problems:
        print(f'  - {drawing} ({name}) reads {missing}, declares {have}')


if __name__ == "__main__":
    main()
