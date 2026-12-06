"""Written by an AI model, not read by a person.

ck_single.py: a small check of M1-A (the single class; kill (a) of the lane), first example only, plus the
bookkeeping lemma M1-1 on it.  Not a review of M1-A: one ratio of ten, and only the points printed in the note.

Ratio (291, 224), class d = 1442.  MOONSHOT_M1.md section 5 prints a point (u, v) at each of the 12 bad primes.
(1) At each of them: the four norms F0, F8, GL, GU are non-zero squares in Q_p (reviewer's Q_p test) and
    d * g0 * g8^(+-) * gL^(+-) * gU^(+-) is a square in Q_p (x) Q(i) for the eight choices of conjugates (third
    criterion of ck_lib: Q_p arithmetic only).  This is the definition of "d is the class of the point" (Lemma 1 of
    COMPLETE.md).
(2) M1-1 and M1-E' on this ratio: all 4-tuples (d0, d8, dL, dU) with d0, d8 | 2*7*97 and dL, dU | 2*103 (the group
    of M1-E': 1024 tuples) are tested with the exact local test at the bad primes below 10^6 and at every prime
    below 620.  Reported: how many survive the bad primes, the squarefree parts of d0 d8 dL dU of the survivors, how
    many survive all primes tested (the note quotes: T4 is empty for every off-locus ratio with m <= 30,000).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_single.py   (about 1 min)
"""
import sys, pathlib
from itertools import product
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
from sympy import factorint

m, n, d = 291, 224, 1442
PTS = {2: (1, -9), 3: (1, -11), 5: (0, -1), 7: (0, -1), 13: (0, -1), 61: (1, -2), 67: (0, -1), 97: (1, -10), 103: (1, -1),
       134857: (1, -12), 17261113: (1, -5), 22684758289: (0, -1)}
ok = True


def gm(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def cj(a):
    return (a[0], -a[1])


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


bad = sorted(set(factorint(2*m*n*(m*m - n*n)*(m*m + n*n)).keys()) | set(factorint(Q1(m, n)).keys()) | set(factorint(Q2(m, n)).keys()))
print('ratio (%d,%d): bad primes %s; the 12 primes with a printed point are exactly these: %s' % (m, n, bad, bad == sorted(PTS)))
ok &= bad == sorted(PTS)
good_pts = 0
for p, (u, v) in sorted(PTS.items()):
    g = [L.gval(m, n, j, u, v) for j in range(4)]
    T = 60
    while p**T < 2**500:
        T += 10
    norms_sq = all(L.qp_is_square(x*x + y*y, p, T) for (x, y) in g)
    prods = True
    for s8 in (0, 1):
        for sL in (0, 1):
            for sU in (0, 1):
                q = gm(gm(g[0], cj(g[1]) if s8 else g[1]), gm(cj(g[2]) if sL else g[2], cj(g[3]) if sU else g[3]))
                prods &= L.third_is_square(d*q[0], d*q[1], p)
    good_pts += norms_sq and prods
    if not (norms_sq and prods):
        print('   p = %d, point %s: norms squares %s, eight products squares %s' % (p, (u, v), norms_sq, prods))
print('(1) points of class %d (four norms squares in Q_p, d times each of the eight products a square): %d of %d' % (d, good_pts, len(PTS)))
ok &= good_pts == len(PTS)

D08 = [a*b*c for a in (1, 2) for b in (1, 7) for c in (1, 97)]
DLU = [a*b for a in (1, 2) for b in (1, 103)]
tuples = list(product(D08, D08, DLU, DLU))
F4 = (0, 1, 2, 3)
badsmall = [p for p in bad if p < 10**6]
surv = []
for t in tuples:
    if all(L.soluble(m, n, t + (1,), p, F4) for p in badsmall):
        surv.append(t)


def sqf(x):
    r = 1
    for q, e in factorint(x).items():
        if e % 2:
            r *= q
    return r


cls = sorted({sqf(t[0]*t[1]*t[2]*t[3]) for t in surv})
print('(2) tuples of the M1-E\' group: %d; locally soluble at every bad prime below 10^6 (%s): %d; squarefree parts of d0 d8 dL dU of these: %s'
      % (len(tuples), badsmall, len(surv), cls))
PR = [p for p in L.primes_upto(619) if p not in bad]
left = [t for t in surv if all(L.soluble(m, n, t + (1,), p, F4) for p in PR)]
firstkill = {}
for t in surv:
    for p in PR:
        if not L.soluble(m, n, t + (1,), p, F4):
            firstkill[p] = firstkill.get(p, 0) + 1
            break
print('    of these, locally soluble at every good prime below 620: %d; first good prime that fails, with the number of tuples: %s' % (len(left), dict(sorted(firstkill.items()))))
print('    M1-1 predicts: a tuple that passes everywhere has product class in S(291, 224) = {1442}; the survivors of the bad primes have product classes %s' % cls)
print('# matches' if ok else '# DIFFERS')
