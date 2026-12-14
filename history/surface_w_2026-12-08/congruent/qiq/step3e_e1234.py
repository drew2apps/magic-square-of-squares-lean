# Written with Claude (an AI model). Tier D. E'_1234 (base change of Jac D) ranks over Q(i) on the 48 survivors.
import sys, json
sys.path.insert(0, '.')
from qiq_lib import *
R = json.load(open('step3_e34.json'))
cache = {}
for row in R:
    for side in ('T', 'S'):
        d = row[side]; base = tuple(d['base']); k = d['kappa']; c = core(k[0]*k[1]*k[2]*k[3])
        if (base, c) not in cache: cache[(base, c)] = rank_E1234(base, c)
        lo, hi, parts = cache[(base, c)]
        d['E1234'] = [lo, hi]; d['E1234parts'] = [list(p) for p in parts]
    print(row['tau'], row['sigma'], 'E1234 F_tau', row['T']['E1234'], row['T']['E1234parts'], '| F_sig', row['S']['E1234'], row['S']['E1234parts'], flush=True)
json.dump(R, open('step3_e34_e1234.json', 'w'))
print('E1234 proved rank 0 on some side:', sum(1 for r in R if r['T']['E1234'][1] == 0 or r['S']['E1234'][1] == 0))
print('E1234 proved positive on both sides:', sum(1 for r in R if r['T']['E1234'][0] >= 1 and r['S']['E1234'][0] >= 1))
