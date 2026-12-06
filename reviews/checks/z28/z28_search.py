"""Written by an AI model (z28), not read by a person.

Review z28 of experiments/seven_squares/sunit_r2, independent exact search. For all primes p < q = 1 (mod 4)
below 300 and 1 <= k, l <= 4 (6496 centre roots e = p^k q^l) the deviations x (e^2 +- x both squares) are taken
from PARI's qfbsolve (every representation 2e^2 = A^2 + B^2, imprimitive ones included), checked against the
count 2kl + k + l and against the formula |Im(G^2)| of SUNIT_R2.md §0 (own Gaussian arithmetic), and searched for
x1 + x2 = x3. The smallest nonzero |x1 + x2 - x3| / e^2 is compared exactly with s2_search.py's search() at
K = L = 4, and the three committed nearest misses of s2_search.txt (tiers 1-3) are recomputed from PARI's sets.
Run from this directory:  python3 -I z28_search.py   (about 8 s; needs cypari2).  Ends '# matches' or '# DIFFERS'.
"""
import sys, bisect
from fractions import Fraction
from pathlib import Path
import cypari2
pari = cypari2.Pari()
pari.allocatemem(10**9)
HERE = Path(__file__).resolve().parent
S2 = HERE.parent.parent.parent / 'experiments' / 'seven_squares' / 'sunit_r2'
sys.path.insert(0, str(S2))
QF = pari('Qfb(1,0,1)')
ok = True
def gm(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def gpw(a, n):
    r = (1, 0)
    for _ in range(n): r = gm(r, a)
    return r
def gprime(p):
    s = pari.qfbsolve(QF, p); return (abs(int(s[0])), abs(int(s[1])))
def xset(p, k, q, l):
    e = p**k * q**l
    sols = pari.qfbsolve(QF, [2*e*e, pari.matrix(3, 2, [2, 1, p, 2*k, q, 2*l])], 3)
    return e, sorted(set(abs(int(s[0])**2 - int(s[1])**2) // 2 for s in sols) - {0})
def formula(p, k, q, l):
    pi, si = gprime(p), gprime(q); pb = (pi[0], -pi[1]); sb = (si[0], -si[1]); F = set()
    for a in range(0, k+1):
        for b in range(-l, l+1):
            if a == 0 and b <= 0: continue
            G = gm(gm(gpw(pi, k+a), gpw(pb, k-a)), gm(gpw(si, l+b), gpw(sb, l-b)))
            F.add(abs(gm(G, G)[1]))
    return F
def scan(X):
    S = set(X); hits = 0; best = None
    for i in range(len(X)):
        for j in range(i, len(X)):
            s = X[i] + X[j]
            if s in S: hits += 1
            pos = bisect.bisect_left(X, s)
            for c in (pos-1, pos):
                if 0 <= c < len(X):
                    d = abs(s - X[c])
                    if d and (best is None or d < best): best = d
    return hits, best
primes = [int(p) for p in pari.primes([5, 300]) if int(p) % 4 == 1]
ncase = nbad_count = nbad_formula = nhits = 0; best = None
for i, p in enumerate(primes):
    for q in primes[i+1:]:
        for k in range(1, 5):
            for l in range(1, 5):
                e, X = xset(p, k, q, l); ncase += 1
                nbad_count += len(X) != 2*k*l + k + l
                nbad_formula += set(X) != formula(p, k, q, l)
                h, b = scan(X); nhits += h
                r = Fraction(b, e*e)
                if best is None or r < best[0]: best = (r, p, q, k, l)
print('primes = 1 (mod 4) below 300: %d; centre roots p^k q^l, k, l <= 4: %d; count != 2kl+k+l: %d; PARI set != formula set: %d;'
      ' solutions x1 + x2 = x3: %d' % (len(primes), ncase, nbad_count, nbad_formula, nhits))
print('nearest miss %.6e at (p, q, k, l) = %s' % (float(best[0]), best[1:]))
ok &= (ncase, nbad_count, nbad_formula, nhits) == (6496, 0, 0, 0)
src = (S2 / 's2_search.py').read_text()
ns = {'__file__': str(S2 / 's2_search.py'), '__name__': 's2s'}
exec(compile(src[:src.index('ok = True')], 's2_search.py', 'exec'), ns)
from s2lib import gauss_prime, primes_1mod4  # noqa: E402
tb = None
ps = primes_1mod4(300)
for i in range(len(ps)):
    for j in range(i+1, len(ps)):
        n, h, b = ns['search'](gauss_prime(ps[i]), gauss_prime(ps[j]), 4, 4)
        if tb is None or b < tb[0]: tb = (b, ps[i], ps[j])
print("s2_search.search() at K = L = 4 on the same pairs: nearest miss %.6e at %s; equal to the above (exactly): %s"
      % (float(tb[0]), tb[1:], tb[0] == best[0] and tb[1:] == best[1:3]))
ok &= tb[0] == best[0]
for (p, q, k, l, stated) in [(401, 1949, 6, 6, '3.994e-14'), (241, 269, 14, 14, '5.736e-17'), (5, 37, 30, 30, '1.995e-16')]:
    e, X = xset(p, k, q, l); h, b = scan(X)
    got = '%.3e' % (b / (e * e))
    print('committed nearest miss at (%d, %d), k = l = %d: recomputed %s from %d PARI deviations, %d solutions; stated %s'
          % (p, q, k, got, len(X), h, stated))
    ok &= (got == stated and h == 0)
print('# matches' if ok else '# DIFFERS')
