# Written by an AI model (the conductor), not read by a person.
# Odd-prime part of PARITY_NOTE's w(E') and w(E''): product of the repo's local root numbers over odd p, against the
# formula with its 2-adic factor removed (E': w_2 taken as +1, as the formula implies; E'': w2'' of formula.gp).
import math, random
import os, sys  # I25
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), 'scripts', 'second_descent'))  # I25: was the conductor's clone, /home/claude/conductor/index/repo/scripts/second_descent
import lball_exact as L
from parity_barrier_check_Ep_Epp import model, wEp, wEpp, vp
from parity_barrier_check_E08_ELU import primes, v2
def oddprod(cv):
    LD = L.local_data(cv); ws = [T['w'] for p, T in LD['rows'].items() if p != 2]
    return None if None in ws else math.prod(ws), LD['rows'].get(2, {}).get('w')
def w2pp(m, n):
    e = v2(m*n); o = (m*n) >> e; j = 1
    for p in primes(o): j *= L.legendre(2, p)**vp(o, p)
    return -1 if e % 2 else -j
random.seed(41226)
P = [(m, n) for m in range(2, 41) for n in range(1, m) if math.gcd(m, n) == 1 and (m - n) % 2]
while len(P) < 481:
    m = random.randrange(2, 10**4); n = random.randrange(1, m)
    if math.gcd(m, n) == 1 and (m - n) % 2: P.append((m, n))
res = {"E'": [0, 0, 0], "E''": [0, 0, 0]}; bad = []
for m, n in P:
    for name, f, w2 in (("E'", wEp, lambda m, n: 1), ("E''", wEpp, w2pp)):
        po, _ = oddprod(model(m, n, name))
        if po is None: res[name][2] += 1; continue
        target = -f(m, n) * w2(m, n)          # w = -w_2 * prod_odd  =>  prod_odd = -w * w_2
        if po == target: res[name][0] += 1
        else: res[name][1] += 1; bad.append((name, m, n))
print(len(P), 'ratios; odd-prime part [agree, disagree, not computable]:', res, bad[:5])
