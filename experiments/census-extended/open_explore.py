"""Written by an AI model (x9k), not read by a person. Exploration (PARI) of the three open degenerate ratios of G3:
E_a (Theorem M2-U), and global.py's twelve quotient curves of the ratio and of its partner (ranks, PARI)."""
import json, sys
sys.path.insert(0, '.')
from ea_check import analyse, pari
from inventory import global_model, G, partner
for m, n in [(11165, 7548), (12204, 9853), (13899, 1180)]:
    p = partner(m, n)
    for k in ((m, n), p):
        try: print('E_a', json.dumps(analyse(*k)), flush=True)
        except Exception as ex: print('E_a', k, 'error', ex, flush=True)
        for name in G['curves'](*k):
            E = pari.ellinit(global_model(k[0], k[1], name))
            rk = pari.ellrank(pari.ellminimalmodel(E), 1)
            print('Q', k, name, [int(rk[0]), int(rk[1])], 'w', int(pari.ellrootno(E)), flush=True)
