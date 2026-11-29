"""Written by an AI model, not read by a person.

Task (C): general P (not prime powers).  120 random primitive Gaussian P = P1 + i P2, 1 <= P1 <= 60, |P2| <= 60
(fixed seed; the same list as in b_search.py and b_mwsieve.py), d = squarefree part of N(P).  For E1, E3, E4:
Selmer dimension, prescribed class in Sel^2 and not killed (engine), rank of the known points (trivial points of D_P),
PARI rank bounds.  Also exact checks, for every P of this list and of the prime-power table, of the explicit points
reported by the research session:  X = +-d N(P) on E1,  X = -N(P)^2 on E3,  and for d = 1 the class identity
(A, A, 1) = class of (-A, 0) + G_N + G_{-N} on y^2 = x(x+A)(x+B).
Run from the repository root:  python3 -I experiments/research-pairing/hourglass_four_forms/c_generic.py
"""
import sys, pathlib, random, collections
from math import gcd
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dplib import (gmul, gpow, gprime, primes_1mod4, ABd, curves, sorted_class, trivial_xi, on_DP, Curve, ell, point,
                   reg_rank, pari, issq_q, sqf, gnorm)

rng = random.Random(20261128)
gen = []
while len(gen) < 120:
    P = (rng.randint(1, 60), rng.randint(-60, 60))
    if P[1] == 0 or abs(P[0]) == abs(P[1]) or gcd(P[0], P[1]) != 1: continue
    if P in gen: continue
    gen.append(P)

ok = True
# ---------------- explicit points
def cls(x):
    x = Fr(x); return sqf(x.numerator*x.denominator)
pp = []
for p in primes_1mod4(200):
    for k in (1, 2, 3):
        Q = gpow(gprime(p), 2*k); pp += [Q, gmul(Q, (1, 1))]
n1 = n3 = nid = 0; bad = 0
for P in gen+pp:
    A, B, d = ABd(P); N = gnorm(P)
    for X in (d*N, -d*N):
        n1 += 1; bad += not issq_q(X*(X+d*A)*(X+d*B))
    X = -N*N; n3 += 1; bad += not issq_q(X*(X+A*A)*(X+B*B))
    if d == 1:
        # classes (x, x+A, x+B):  T_A = (-A, 0), G_N = (N, .), G_-N = (-N, .)
        tA = (cls(-A), cls(-A*(B-A)), cls(B-A)); gN = (cls(N), cls(N+A), cls(N+B)); gm = (cls(-N), cls(A-N), cls(B-N))
        tot = tuple(sqf(tA[i]*gN[i]*gm[i]) for i in range(3))
        nid += 1; bad += tot != (sqf(A), sqf(A), 1)
nsq = sum(1 for P in gen+pp if ABd(P)[2] == 1 and ABd(P)[0] > 0 and ABd(P)[1] > 0 and issq_q(ABd(P)[0]) and issq_q(ABd(P)[1]))
print('P with d = 1 and A, B both squares (only then D_P has rational points over xi = 0, infinity): %d of %d' % (nsq, len(gen+pp)))
ok = ok and nsq == 0
print('explicit points: X = +-dN on E1 (%d cases), X = -N^2 on E3 (%d cases), class identity for d = 1 (%d cases): failures %d' % (n1, n3, nid, bad))
ok = ok and bad == 0

# ---------------- ranks for random P
stat = collections.Counter(); prof = collections.Counter()
print('P | A B d | per curve: sel in kill known pari[lo,hi] | trivial pts')
for P in gen:
    A, B, d = ABd(P); triv = trivial_xi(P)
    assert all(on_DP(P, x) for x in triv)
    cs = curves(P); cells = []; lows = {}
    for nm in ('E1', 'E3', 'E4'):
        roots, cl, xm = cs[nm]; e, c = sorted_class(roots, cl)
        C = Curve(e); classes = [c]
        if nm == 'E1': classes.append(sorted_class(*cs['E2'][:2])[1])
        ins = all(C.insel(x) for x in classes); kill = any(C.killed(x) is True for x in classes)
        E = ell(e)
        xs = [xm(x) for x in triv]
        if nm == 'E1': xs += [cs['E2'][2](x) for x in triv]
        if nm == 'E4': xs += [cs['E5'][2](x) for x in triv]
        if nm == 'E4' and d == 1: xs.append(xm(Fr(3)))
        known = reg_rank(E, [point(E, x) for x in xs])
        r = pari.ellrank(E, 1); lo, hi = int(r[0]), int(r[1])
        ok = ok and ins and not kill and known <= hi
        lows[nm] = max(lo, known)
        stat[(nm, 'known', known)] += 1
        if lo == hi: stat[(nm, 'rank', lo)] += 1
        else: stat[(nm, 'rank undetermined')] += 1
        stat[(nm, 'class in Sel^2 and not killed', ins and not kill)] += 1
        cells.append('%s: %d %s %s %d [%d,%d]' % (nm, len(C.basis), 'Y' if ins else 'N', 'Y' if kill else 'N', known, lo, hi))
    j = 2*lows['E1']+lows['E3']+2*lows['E4']
    stat[('rank Jac lower bound', j)] += 1
    ok = ok and j >= 5
    print('%s | %d %d %d | %s | %d' % (P, A, B, d, ' | '.join(cells), 16*len(triv)), flush=True)
print()
print('SUMMARY over %d random P' % len(gen))
for key in sorted(stat, key=str): print('  ', key, stat[key])
print('every D_P has rational points (the trivial ones); smallest lower bound for rank Jac(D_P): %d (genus 5)' % min(k[1] for k in stat if k[0] == 'rank Jac lower bound'))
print('# matches' if ok else '# DIFFERS')
