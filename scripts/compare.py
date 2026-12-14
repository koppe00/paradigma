"""Vergelijk toets A en B. Bij gelijk oordeel: schrijf claims.json. Print ids waar een scheidsrechter nodig is."""
import json, sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent / 'work'
need = []
for ident in sys.argv[1:]:
    d = W / ident
    a, b = d / 'toets_a.json', d / 'toets_b.json'
    if not (a.exists() and b.exists()):
        print(f'{ident}: toets ontbreekt', file=sys.stderr); continue
    A, B = json.loads(a.read_text()), json.loads(b.read_text())
    if A['oordeel'] == B['oordeel']:
        A['toetsing'] = {'a': A['oordeel'], 'b': B['oordeel'], 'eind': A['oordeel']}
        A['motivering'] = ''
        (d / 'claims.json').write_text(json.dumps(A, ensure_ascii=False, indent=1))
    else:
        need.append(ident)
print(' '.join(need))
