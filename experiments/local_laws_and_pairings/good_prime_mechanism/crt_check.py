"""Written by an AI model, not read by a person.

GOOD_PRIME.md, item 3 (Proposition N): a computational check, and where the tuple of the degenerate solution dies.

M = 2^3 * 5^3 * 7^2 * (the other primes up to 61).  For (m, n) = (4, 3) + M (a, b) the Proposition says that the two
tuples of the degenerate solutions t = 1, -1 of the ratio 4:3 (computed by tuple_descent.magic(4, 3)) are locally
soluble at every prime p <= 61, through the points t = 1, -1 themselves.  Checked here with the repository's local
code (tuple_descent.Local at 2, depth 12; g1/exact_local.allowed_at at odd p) for the first 20 pairs (a, b), 0 <= b <= a, with m, n coprime and the ratio not degenerate.
Then, for the same ratios, the good primes p = 1 (mod 4), 61 < p < 3000, that kill each tuple (good_model's
enumeration), and the first of them.  Not done: the bad primes above 61 (the octic has about 208 digits).
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/crt_check.py"""
import sys, math, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent.parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
import numpy as np
from sympy import primerange
import good_model as GM
import z16_five as Z
X = Z.X; TD = Z.TD

SMALL = list(primerange(2, 62)); M = 8*125*49*math.prod(p for p in SMALL if p not in (2, 5, 7))
known = TD.magic(4, 3)[2]
print('M = %d (%d digits); tuples of t = 1, -1 at the ratio 4:3: %s' % (M, len(str(M)), known))
ok = len(known) == 2; cases = passed = 0; first = collections.Counter(); nk = []
def valid(a, b):
    m, n = 4 + M*a, 3 + M*b; C = m*m + n*n
    return m > n > 0 and math.gcd(m, n) == 1 and math.isqrt(C)**2 != C and math.isqrt(2*C)**2 != 2*C
pairs = [(a, b) for a in range(1, 8) for b in range(0, 8) if b <= a and valid(a, b)][:20]
for a, b in pairs:
    m, n = 4 + M*a, 3 + M*b; C = m*m + n*n
    forms = [((0, n), (m, 0)), ((0, -m), (n, 0)), (TD.gmul((1, 1), (m, -n)), TD.gmul((1, 1), (-n, m))), (TD.gmul((1, 1), (m, n)), TD.gmul((1, 1), (n, m)))]
    assert (m + n) % 7 == 0
    for p in SMALL:
        if p == 2: L = TD.Local(forms, 2, 12); al = L.allowed()
        else: L, al = X.allowed_at(forms, p)
        for t in known:
            cases += 1; passed += tuple(L.dlabel(d) for d in t) in al
    for t in known:
        kills = []
        for p in primerange(62, 3000):
            if p % 4 != 1: continue
            if n % p == 0: continue
            r = (m*pow(n, -1, p)) % p
            if r not in set(int(x) for x in GM.good_residues(p)): continue
            mask = int(GM.allowed_masks(p, [r])[0]); code = sum((0 if pow(d, (p - 1)//2, p) == 1 else 1) << j for j, d in enumerate(t))
            if not mask >> code & 1: kills.append(p)
        nk.append(len(kills)); first[kills[0] if kills else 0] += 1
print('local test at the %d primes <= 61, %d ratios, 2 tuples: %d of %d (ratio, prime, tuple) cases allowed' % (len(SMALL), len(pairs), passed, cases))
print('good primes p = 1 (4), 61 < p < 3000, that kill the tuple: between %d and %d per (ratio, tuple), mean %.1f' % (min(nk), max(nk), sum(nk)/len(nk)))
print('first good prime above 61 that kills: %s' % ' '.join('%d:%d' % kv for kv in sorted(first.items())))
ok &= passed == cases and min(nk) > 0
print('# matches' if ok else '# DIFFERS')
