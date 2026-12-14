# Written with Claude (an AI model). Tier D. T' for 301 <= r <= 500 from push_lawAB's crit_301_500_nolaw5.json
# (cA = primes = 1 mod 4 of s1 s2 N W, all certified there; T' <=> (|ab|/p) = 1 for all p in cA), then for each tau in T':
# Theorem 1 (rank E_m = 0, PARI ellrank) and the sigma-descent of step13b (D(F_p) empty at a good p < 1200).
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step13b_cover_descent_sigma import run as drun
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
d = json.load(open('../../fibre_laws/crit_301_500_nolaw5.json'))
leg = lambda a, p: pow(a % p, (p - 1)//2, p) == 1
T = []
for k, v in d.items():
    s1, s2 = v['s1'], v['s2']; ab = abs((s1 + s2)*(s1 - s2))
    if all(leg(ab, p) for p in v['cA']): T.append(k)
print(f"T' for 301 <= r <= 500: {len(T)} of {len(d)}", flush=True)
nthm = ndesc = nboth = 0; open_ = []
for k in T:
    r, s = map(int, k.split(','))
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2
    R = pari.ellrank(pari.ellminimalmodel(pari.ellinit([0, 0, 0, -m*m, 0])))
    thm = int(R[1]) == 0
    dp, _ = drun(r, s, 1200)
    nthm += thm; ndesc += dp is not None; nboth += thm or (dp is not None)
    if not thm and dp is None: open_.append(k)
    print((r, s), 'rank E_m', [int(R[0]), int(R[1])], 'D fails at', dp, flush=True)
print(f"T' 301..500: {len(T)} fibres; Theorem 1: {nthm}; descent D: {ndesc}; either: {nboth}; open: {open_}")
