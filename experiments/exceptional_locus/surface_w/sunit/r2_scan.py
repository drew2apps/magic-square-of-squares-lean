# Written with Claude (an AI model). Non-degenerate solutions of Im U1 + Im U2 + Im U3 = 0 with U_j in the circle group
# Gamma_S (S-units of Q(i) of norm 1), for small S, in an exponent box |k_p| <= K. Exact integer arithmetic.
# Gamma_S = mu_4 x <pi_p/pibar_p : p in S>. Im of an element, times the common denominator D = prod p^K, is an integer.
# Usage: python3 -I r2_scan.py K p1 p2 [p3 ...]
import sys, itertools
from math import gcd

def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gpow(x, k):
    r = (1, 0)
    for _ in range(k): r = gmul(r, x)
    return r
def gauss_prime(p):
    for a in range(1, p):
        b2 = p - a*a
        if b2 <= 0: break
        b = int(round(b2**0.5))
        if b*b == b2: return (a, b)
    raise ValueError(p)

K = int(sys.argv[1]); primes = [int(x) for x in sys.argv[2:]]
D = 1
for p in primes: D *= p**K
# element with exponents k: prod (pi/pibar)^k = prod pi^{2k}/p^k for k>=0, pibar^{2|k|}/p^{|k|} for k<0
# times D: integer Gaussian number  w = prod (pi or pibar)^{2|k|} * p^{K-|k|}
pis = {p: gauss_prime(p) for p in primes}
vals = {}      # integer Im*D -> list of (unit, exps)
elems = []
for ex in itertools.product(range(-K, K+1), repeat=len(primes)):
    w = (1, 0)
    for p, k in zip(primes, ex):
        a, b = pis[p]
        base = (a, b) if k >= 0 else (a, -b)
        w = gmul(w, gpow(base, 2*abs(k)))
        w = (w[0]*p**(K-abs(k)), w[1]*p**(K-abs(k)))
    for m, un in enumerate([(1, 0), (0, 1), (-1, 0), (0, -1)]):
        x = gmul(w, un)
        elems.append((x, m, ex))
        vals.setdefault(x[1], []).append((m, ex))
ims = sorted(v for v in vals if v != 0)
imset = set(ims)
# solutions with all Im non-zero: x + y + z = 0
sols = []
for i, x in enumerate(ims):
    for y in ims[i:]:
        zv = -(x + y)
        if zv != 0 and zv in imset:
            sols.append((x, y, zv))
nondeg_triples = 0
for (x, y, zv) in sols:
    nondeg_triples += len(vals[x]) * len(vals[y]) * len(vals[zv]) * (1 if x == y else 2)
print(f"S={primes} K={K}: {len(elems)} elements, {len(ims)} non-zero Im values; unordered Im-triples x+y+z=0 "
      f"(all non-zero): {len(sols)}")
for s in sols[:12]:
    x, y, zv = s
    print("  ", [ (v, vals[v][:2]) for v in s])
