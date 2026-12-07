# Written with Claude (an AI model), 6 December 2026 (UTC), research round r31 (source `r31/structure/rootno.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r31 (AI-written, unreviewed): root numbers of the four curves Ep, Epp, ELU, E08 of the odd member of each partner
class in a recount jsonl, against the class's recount status. Usage: python3 -I rootno.py <recount.py> <rc.jsonl> [limit]"""
import sys, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**8)
src = open(sys.argv[1]).read()
DEFS = eval(src.split('DEFS = ', 1)[1].split('\ndef init')[0])
for s in DEFS: pari(s)
lim = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
for i, line in enumerate(open(sys.argv[2])):
    o = json.loads(line)
    if 'header' in o: continue
    if i > lim: break
    m, n = o['odd']['m'], o['odd']['n']
    w = [int(pari.ellrootno(pari('%s(%d,%d)' % (nm, m, n)))) for nm in ('Ep', 'Epp', 'ELU', 'E08')]
    print(json.dumps({'m': m, 'n': n, 'w': w, 'class': o['class'],
                      'odd': o['odd'].get('closes'), 'op': o['op'].get('closes')}), flush=True)
