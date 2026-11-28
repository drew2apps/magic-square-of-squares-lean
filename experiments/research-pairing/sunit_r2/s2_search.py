"""Written by an AI model, not read by a person.

Exact search for seven-square configurations whose three circle points lie in a group of rank 2.
Run from the repository root (about 30 s; the time is in NOTES.md):
    python3 -I experiments/research-pairing/sunit_r2/s2_search.py

For Gaussian integers xi, eta and bounds K, L the script lists the integers
    x(alpha, beta) = Im( xi^{2(K+alpha)} xibar^{2(K-alpha)} eta^{2(L+beta)} etabar^{2(L-beta)} ),
(alpha, beta) != 0 in [-K,K] x [-L,L] modulo sign, i.e. N^2 Im(z^alpha w^beta) with N = N(xi)^K N(eta)^L,
z = (xi/xibar)^2, w = (eta/etabar)^2, and looks for x1 + x2 = x3 among the absolute values (x1 = x2 allowed).
A hit is exactly a solution of  eps_a Im(z^..w^..) + eps_b Im(..) + eps_c Im(..) = 0  with exponents in the box.
For xi, eta Gaussian primes above p, q this covers every centre root p^k q^l with k <= K, l <= L (the table for
(K, L) contains the tables for smaller exponents, multiplied by a constant).
It also records the smallest non-zero |x1 + x2 - x3| / N^2 seen ("nearest miss", exact rational, printed as a float).

Tier 1: primes p < q < 2000 (both = 1 mod 4), K = L = 6.
Tier 2: primes p < q < 300, K = L = 14.
Tier 3: primes p < q < 100, K = L = 30.
Tier 4: all pairs of primitive Gaussian integers xi = m + n i (m > n > 0 coprime, m + n odd) of norm <= 400,
        including pairs whose norms are not coprime, K = L = 6.  (xi and eta need not be prime.)
"""
import sys
import bisect
from fractions import Fraction
from pathlib import Path
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from s2lib import gmul, gconj, gauss_prime, primes_1mod4, x_table  # noqa: E402


def search(xi, eta, K, L):
    """Return (number of values, number of exact hits, smallest non-zero |a+b-c| as a Fraction of N^2)."""
    tab = x_table(xi, eta, K, L)
    vals = sorted(abs(v) for v in tab.values())
    n = len(vals)
    if len(set(vals)) != n or vals[0] == 0:
        return n, -1, None
    N2 = (xi[0] ** 2 + xi[1] ** 2) ** (2 * K) * (eta[0] ** 2 + eta[1] ** 2) ** (2 * L)
    hits = 0
    best = None
    top = vals[-1]
    for i in range(n):
        a = vals[i]
        for j in range(i, n):
            s = a + vals[j]
            if s > top + (best if best is not None else top):
                break
            pos = bisect.bisect_left(vals, s)
            for c in (pos - 1, pos):
                if 0 <= c < n:
                    d = abs(s - vals[c])
                    if d == 0:
                        hits += 1
                    elif best is None or d < best:
                        best = d
    return n, hits, Fraction(best, N2)


ok = True
tiers = [("tier 1", 2000, 6, 6), ("tier 2", 300, 14, 14), ("tier 3", 100, 30, 30)]
for name, bound, K, L in tiers:
    ps = primes_1mod4(bound)
    cases = 0
    hits = 0
    best = None
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            n, h, b = search(gauss_prime(ps[i]), gauss_prime(ps[j]), K, L)
            if h < 0:
                ok = False
                print("coincident values:", ps[i], ps[j])
                continue
            cases += 1
            hits += h
            if best is None or b < best[0]:
                best = (b, ps[i], ps[j])
    if hits:
        ok = False
    print("%s: %d primes = 1 (mod 4) below %d, %d pairs (p, q), exponents up to K = %d, L = %d "
          "(%d values x per pair); solutions x1 + x2 = x3: %d; nearest miss |x1+x2-x3|/N^2 = %.3e at (p, q) = (%d, %d)"
          % (name, len(ps), bound, cases, K, L, n, hits, float(best[0]), best[1], best[2]))
    sys.stdout.flush()

# Tier 4
prim = [(m, n) for m in range(2, 21) for n in range(1, m) if gcd(m, n) == 1 and (m + n) % 2 == 1 and m * m + n * n <= 400]
cases = 0
hits = 0
coprime_pairs = 0
best = None
for i in range(len(prim)):
    for j in range(i + 1, len(prim)):
        for eta in (prim[j],):
            n, h, b = search(prim[i], eta, 6, 6)
            if h < 0:
                # coincident values can only come from a multiplicative relation between z and w (rank 1)
                continue
            cases += 1
            hits += h
            Ni, Nj = prim[i][0] ** 2 + prim[i][1] ** 2, prim[j][0] ** 2 + prim[j][1] ** 2
            coprime_pairs += (gcd(Ni, Nj) == 1)
            if best is None or b < best[0]:
                best = (b, prim[i], prim[j])
if hits:
    ok = False
print("tier 4: %d primitive Gaussian integers of norm <= 400, %d pairs with no coincident values (%d with coprime "
      "norms), K = L = 6; solutions: %d; nearest miss %.3e at xi = %s, eta = %s"
      % (len(prim), cases, coprime_pairs, hits, float(best[0]), best[1], best[2]))
print("# matches" if ok else "# DIFFERS")
