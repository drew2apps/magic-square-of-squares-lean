"""Written by an AI model, not read by a person.

m1_single_class.py: the kill test for reading (a) of "descent set" (the single class d of COMPLETE.md, the set S(m, n)):
ten ratios off the exceptional locus (m^2+n^2 neither a square nor twice a square) with S(m, n) non-empty, each class
checked four ways.

  way 1: the criterion of COMPLETE.md section 7 (scripts/census/cover_descent/structure/class_selmer.criterion; residue symbols);
  way 2: class_selmer.direct (the local test of lean_cert.py at every prime below 620, every squarefree product of the primes
         of 2mn(m^2-n^2) as a candidate);
  way 3: scripts/census/cover_descent/cover_descent.run (the disc program of LAST_PAIR.md section 11, primes up to 150);
  way 4: own code, straight from Lemma 1 of COMPLETE.md: for every prime p that is 2, below 620, or bad for the ratio,
         an explicit primitive integer point (u, v) at which the four norms are squares in Q_p and d times each of the
         eight products alpha0 * alpha8^(+-) * alphaL^(+-) * alphaU^(+-) is a square in Q_p (x) Q(i)
         (exact p-adic tests, m1_lib.is_local_square).  Above 617 a good prime gives no condition (Theorem C').

The ratios are lines 1-5, 200, 400, 600, 799, 997 of scripts/census/cover_descent/structure/class_selmer_997.txt (line 800,
(4475,4307), was replaced by line 799: the disc program of way 3 did not finish on it within 100 s).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_local/m1_single_class.py
Needs sympy and cypari2.  About 15 minutes (use nohup; one block of lines per ratio as it goes).  Deterministic.  Last line: # matches / # DIFFERS.
"""
import sys, os
from pathlib import Path
from math import gcd, isqrt
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'cover_descent' / 'structure'))
sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'cover_descent'))
import m1_lib as L
import class_selmer as CS
import cover_descent as CD
import cypari2
PARI = cypari2.Pari(); PARI.allocatemem(4*10**8, silent=True)
ok = True


def fact(x): return [int(q) for q in PARI.factor(abs(int(x)))[0]]


def qp_square(x, p):
    """Is the non-zero integer x a square in Q_p?"""
    v = L.vp(x, p); x //= p**v
    if v % 2: return False
    return x % 8 == 1 if p == 2 else L.leg(x, p) == 1


def alphas(m, n, u, v):
    return [(m*v, n*u), (n*v, m*u), ((m + n)*(u - v), (m - n)*(u + v)), ((m - n)*(u - v), (m + n)*(u + v))]


def has_class(m, n, d, u, v, p):
    """(u, v) is a point of X_p and d is its class: the four norms are squares in Q_p, d * Q_f a square for the eight f."""
    A = alphas(m, n, u, v)
    for a in A:
        N = a[0]**2 + a[1]**2
        if N == 0 or not qp_square(N, p): return False
    for prec in (12, 40, 120):
        try:
            for s8 in (1, -1):
                for sL in (1, -1):
                    for sU in (1, -1):
                        z = L.gmul(L.gmul(A[0], (A[1][0], s8*A[1][1])), L.gmul((A[2][0], sL*A[2][1]), (A[3][0], sU*A[3][1])))
                        if not L.is_local_square((d*z[0], d*z[1]), p, prec=prec): return False
            return True
        except OverflowError: continue
    raise OverflowError


def candidates(m, n, p):
    """Small points first, then every residue t modulo p (p < 700) and the lifts over the zeros of the norms modulo p,
    then points near the places where a linear form vanishes modulo p (classes of odd valuation need them)."""
    seen = set()

    def gen():
        for a in range(0, 13):
            for b in range(-12, 13): yield a, b
        if p < 700:
            for t in range(p): yield t, 1
            for t in range(p):                      # points over a simple zero of a norm modulo p: lift to valuation 2
                for a in alphas(m, n, t, 1):
                    if (a[0]**2 + a[1]**2) % p == 0:
                        for k in range(p):
                            b = alphas(m, n, t + p*k, 1)
                            if any((z[0]**2 + z[1]**2) % (p*p) == 0 for z in b):
                                for j in range(min(p, 60)): yield t + p*k + p*p*j, 1
        for a in range(1, 41):
            for b in (1, -1, 2, -2, 3, -3, 5, -5):
                for u, v in ((p*a, b), (b, p*a), (b + p*a, b), (-b + p*a, b), (p*p*a, b), (b, p*p*a), (b + p*p*a, b), (-b + p*p*a, b)):
                    yield u, v
    for u, v in gen():
        if (u, v) != (0, 0) and gcd(u, v) == 1 and (u, v) not in seen:
            seen.add((u, v)); yield u, v


def witness(m, n, d, p):
    for u, v in candidates(m, n, p):
        try:
            if has_class(m, n, d, u, v, p): return (u, v)
        except OverflowError: continue
    return None


lines = [l.split() for l in open(REPO / 'scripts' / 'census' / 'cover_descent' / 'structure' / 'class_selmer_997.txt') if l.strip() and not l.startswith('#')]
print('ratios in class_selmer_997.txt: %d' % len(lines)); ok &= len(lines) == 997
SMALL = L.primes_upto(619)
for idx in (1, 2, 3, 4, 5, 200, 400, 600, 799, 997):
    m, n = (int(x) for x in lines[idx - 1][0].split(','))
    S = m*m + n*n
    assert gcd(m, n) == 1 and not L.degenerate(m, n)
    w1, why = CS.criterion(m, n)
    w2 = CS.direct(m, n, True)
    w3 = CD.run(m, n, pmax=150, verbose=False)[2]
    bad = sorted(set(fact(2*m*n*(m*m - n*n)) + fact(S) + fact(m**8 + 14*m**4*n**4 + n**8)))
    primes = sorted(set(SMALL) | set(bad))
    print('ratio (%d,%d): m^2+n^2 = %d; way 1 (criterion) %s; way 2 (lean_cert test below 620) %s; way 3 (disc program, primes <= 150) %s'
          % (m, n, S, w1, w2, w3))
    good = len(w1) >= 1 and w1 == w2 and set(w1) <= set(w3)
    for d in w1:
        miss = []; shown = []
        for p in primes:
            pt = witness(m, n, d, p)
            if pt is None: miss.append(p)
            elif p in bad: shown.append('%d:(%d,%d)' % (p, pt[0], pt[1]))
        print('   class d = %d: way 4, explicit local points at %d of %d primes (2, the %d primes below 620, the %d bad primes)'
              % (d, len(primes) - len(miss), len(primes), len(SMALL), len(bad)))
        print('     points at the bad primes, p:(u,v): ' + ' '.join(shown))
        if miss: print('     NO point found at: %s' % miss)
        good &= not miss
    ok &= good
print('# matches' if ok else '# DIFFERS')
