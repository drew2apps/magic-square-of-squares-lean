# Written by an AI model (refk12), not read by a person.
"""Sanity test of isog_sel.lower_bound against PARI's ellrank C = T + r2 + s on small curves: L <= C must hold."""
import sys, random
import os  # i21
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
import isog_sel
import cypari2
pari = cypari2.Pari()
def tors_points(a, b):
    E = pari.ellinit([0, a, 0, b, 0])
    T = pari.elltors(E)
    orders = [int(x) for x in T[1]]; gens = list(T[2])
    pts = [pari('[0]')]
    for g, d in zip(gens, orders):
        pts = [pari.elladd(E, P, pari.ellmul(E, g, k)) for P in pts for k in range(d)]
    from fractions import Fraction as Fr
    out = []
    for P in pts:
        if len(P) == 1: continue
        out.append((Fr(str(P[0])), Fr(str(P[1]))))
    return out
rng = random.Random(5)
bad = 0; eq = 0; n = 0
for trial in range(300):
    a = rng.randint(-60, 60); b = rng.randint(-200, 200)
    if b == 0 or a*a - 4*b == 0: continue
    E = pari.ellinit([0, a, 0, b, 0])
    rk = pari.ellrank(E)
    t2 = 2 if (a*a-4*b) > 0 and int(pari.issquare(a*a-4*b)) else 1
    C = t2 + int(rk[1]) + int(rk[2])
    L, t2b, dphi, eps, dal = isog_sel.lower_bound(a, b, tors_points(a, b), seed=trial)
    assert t2 == t2b
    n += 1
    if L > C: bad += 1; print('BAD', a, b, L, C, dphi, eps, dal)
    if L == C: eq += 1
print('curves', n, 'L>C (bug)', bad, 'L==C', eq)
