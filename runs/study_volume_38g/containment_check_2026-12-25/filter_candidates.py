"""Separate the containments that can mislead from those that cannot, by a rule set before measuring.

The screen flags any term that is a whole-word run inside another gene's name. Most such names are
derived loci whose HGNC name is built from the parent's own name or symbol: "ACTB pseudogene 1",
"ACTA2 antisense RNA 1". A title carrying such a phrase is about that locus and so about the parent
gene too, and the phrase is rare in any case. The fault the classification pass found is different:
the longer phrase names a distinct entity with a literature of its own, as "N-ethylmaleimide-sensitive
factor attachment protein receptor" does for the SNARE proteins.

So a containment is set aside where the longer name is the term plus a structural suffix alone, and
kept where the longer name adds words of its own.
"""
import json, re
from pathlib import Path

SCRATCH = Path('/tmp/claude-0/s/913315976081/scratchpad/containment_1225')
DERIVED_LOCUS_WORDS = ('pseudogene', 'antisense', 'divergent transcript', 'overlapping transcript',
                       'host gene', 'intronic transcript', 'opposite strand', 'readthrough',
                       'upstream transcript', 'downstream transcript')

def tokens(text):
    return re.findall(r'[a-z0-9]+', text.lower())

candidates = json.loads((SCRATCH / 'containment_candidates.json').read_text())['candidates']
kept, set_aside = [], []
for entry in candidates:
    term_run = ' '.join(tokens(entry['term']))
    misleading = {}
    for other, names in entry['other_genes_with_a_longer_name'].items():
        for name in names:
            name_run = ' '.join(tokens(name))
            remainder = name_run.replace(term_run, ' ').strip()
            if any(word in remainder for word in DERIVED_LOCUS_WORDS) and \
               not any(word in term_run for word in DERIVED_LOCUS_WORDS):
                continue
            misleading.setdefault(other, []).append(name)
    (kept if misleading else set_aside).append({**entry, 'misleading_names': misleading})

(SCRATCH / 'filtered.json').write_text(json.dumps({'kept': kept, 'set_aside_count': len(set_aside)}, indent=1))
print(f"containments set aside as derived loci: {len(set_aside)}")
print(f"containments kept as possibly misleading: {len(kept)}")
print(f"  distinct endpoints: {len({entry['symbol'] for entry in kept})}")
print(f"  of them the term is the symbol: {sum(1 for entry in kept if entry['term_is_the_symbol'])}")
print()
for entry in kept[:16]:
    other, names = next(iter(entry['misleading_names'].items()))
    print(f"  {entry['symbol']:9s} \"{entry['term'][:40]}\" -> {other}: \"{names[0][:56]}\"")
