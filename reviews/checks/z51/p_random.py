# Written by an AI model (z51), not read by a person.
"""z51, task 1, fresh range: random coprime r > s > 0 of opposite parity with RLO <= r < RHI, a, b, k prime,
k = 5 (mod 8), on the summand with beta = 7 (mod 8) and (k/alpha) = +1 (dim Sel^2 = 4): X8's congruence law (P) and
XF-3's product (own code, as in p_vs_xf.py) against PARI ellrank, until N curves.  usage: p_random.py RLO RHI N SEED"""
import sys, random
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
from sympy import isprime, factorint
def leg(x, p): return 1 if pow(x % p, (p - 1) // 2, p) == 1 else -1
def xf_pair(alpha, beta, r, s):
    for (r1, s1) in ((r, s), (r, -s), (s, r), (s, -r)):
        if r1 % 2 == 0: continue
        a1 = r1*r1 - 2*r1*s1 - s1*s1; b1 = r1*r1 + 2*r1*s1 - s1*s1
        if abs(a1) == alpha and abs(b1) == beta: return r1, s1, a1, b1
def xf_value(r1, s1, a1, b1, k):
    p = abs(a1); t = -1 if (s1 % 4 == 0 and a1 < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in factorint(abs(b1)).items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t
RLO, RHI, N, SEED = map(int, sys.argv[1:5]); rng = random.Random(SEED); st = {}; n = 0; seen = set()
while n < N:
    r = rng.randrange(RLO, RHI); s = rng.randrange(1, r)
    if (r - s) % 2 == 0 or gcd(r, s) != 1 or (r, s) in seen: continue
    seen.add((r, s))
    a = r*r + 2*r*s - s*s; b0 = r*r - 2*r*s - s*s; b = abs(b0); k = r*r + s*s
    if k % 8 != 5 or b < 2 or not (isprime(a) and isprime(b) and isprime(k)): continue
    for side in ('E', 'T'):
        alpha, beta, X = (b, a, r + s) if side == 'E' else (a, b, (r - s) if s % 2 else (r + s))
        if beta % 8 != 7 or leg(k, alpha) == -1: continue
        Pc = -1 if X % 16 in (7, 9, 11, 13) else 1
        XFv = xf_value(*xf_pair(alpha, beta, r, s), k)
        R = pari.ellrank(pari.ellinit([0, beta*beta - alpha*alpha, 0, -alpha*alpha*beta*beta, 0])); hi, sh = int(R[1]), int(R[2])
        ok = hi + sh == 2 and ((sh == 2) == (Pc == -1)) and Pc == XFv
        key = (side, 'ok' if ok else 'BAD'); st[key] = st.get(key, 0) + 1; n += 1
        if not ok: print('BAD', r, s, side, Pc, XFv, [int(R[0]), hi, sh], flush=True)
print("Written by an AI model (z51), not read by a person.")
print('random prime triples, k = 5 (mod 8), %d <= r < %d, seed %d: %d curves in the pairing case' % (RLO, RHI, SEED, n), st)
bad = sum(v for k_, v in st.items() if k_[1] == 'BAD')
print('# matches' if bad == 0 else '# DIFFERS'); sys.exit(1 if bad else 0)
