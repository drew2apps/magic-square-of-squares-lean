# Written by an AI model (z37), not read by a person.
"""Plant weighted relations from brute-force lines only (no Gaussian integers): for centre roots e = M q^L <= E
(all primes = 1 mod 4), pick three lines whose q-adic valuations have the Step-A shape (all 0) or the Step-B shape
(two 0, one 2h with 1 <= h <= L), and the weights (d, d, n) with X1 +- X2 = (n/d) X3 * sign, q not dividing d n.
Prints weights 'c1,c2,c3' (one planted relation per weight), limited to N_A + N_B + N_B0 of them."""
import sys, random
from fractions import Fraction
from sympy import factorint
random.seed(37)
fn, E = sys.argv[1], int(sys.argv[2]); NA, NB, NB0 = 25, 25, 10
D = {}
for line in open(fn):
    e, u, v = map(int, line.split()); D.setdefault(e, []).append(2*u*v)
def vq(x, q):
    v = 0
    while x % q == 0: x //= q; v += 1
    return v
cand = {'A': [], 'B': [], 'B0': []}
for e, xs in D.items():
    f = factorint(e)
    if any(p % 4 != 1 for p in f) or len(f) < 2: continue
    for q, L in f.items():
        units = [x for x in xs if vq(x, q) == 0]
        others = [x for x in xs if 0 < vq(x, q) <= 2*L]
        for a in range(len(units)):
            for b in range(a + 1, len(units)):
                for s in (1, -1):
                    t = units[a] + s*units[b]
                    if t == 0: continue
                    for x3 in units[b+1:]:
                        fr = Fraction(abs(t), x3)
                        if fr.numerator % q and fr.denominator % q: cand['A'].append((e, q, fr))
                    for x3 in others:
                        h2 = vq(x3, q)
                        fr = Fraction(abs(t), x3)
                        if fr.numerator % q == 0 or fr.denominator % q == 0: continue
                        cand['B' if h2 < 2*L else 'B0'].append((e, q, fr))
out = []
for k, n in (('A', NA), ('B', NB), ('B0', NB0)):
    pool = cand[k]; random.shuffle(pool)
    print("#", k, "pool", len(pool), file=sys.stderr)
    seen = set()
    for e, q, fr in pool:
        w = (fr.denominator, fr.denominator, fr.numerator)
        if w in seen: continue
        seen.add(w); out.append(w)
        print("#", k, e, q, w, file=sys.stderr)
        if len(seen) >= n: break
print(" ".join(f"{a},{b},{c}" for a, b, c in out))
