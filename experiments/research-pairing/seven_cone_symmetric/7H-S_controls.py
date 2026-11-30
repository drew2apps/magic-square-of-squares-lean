"""Written by an AI model, not read by a person.

7H-S: controls for hyp2descent.py (PARI through cypari2, no Sage).
  1. genus 2, LMFDB 3125.a.3125.1 (y^2 + y = x^5, Mordell-Weil group Z/5, rank 0; label and data recalled from
     memory by the AI model, NOT re-read from the LMFDB in this session): model y^2 = x^5 + 256.
  2. genus 2, seven curves y^2 = (x^2 - r^2)(x^4 + a x^2 + b): the Jacobian is isogenous to E1 x E2,
     E1: y^2 = (X - r^2)(X^2 + aX + b), E2: w^2 = (1 - r^2 u)(1 + a u + b u^2); the rank is ellrank(E1) + ellrank(E2)
     (PARI, independent of this code).  Ranks 1 and 2 occur.
  3. genus 3, curves y^2 = (x^2 - r^2) q(x^2), q cubic: J ~ E x Jac(D), E: y^2 = (X - r^2) q(X) (ellrank),
     D: y^2 = X (X - r^2) q(X) (genus 2, this code).  Compared: bound(C) with ellrank(E) + bound(D).
  4. genus 3, curves y^2 = x^7 + a x^2 + b x + c^2 with rational points: Selmer bound >= lower bound from the points.
Printed: bounds only (no generators).  Last line: # matches iff 1 and 2 agree exactly, in 3 bound(C) >= the
ellrank lower bound, and in 4 no bound is below the lower bound; the number of exact agreements in 3 is printed.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_symmetric/7H-S_controls.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hyp2descent import pari, Descent, torsion_bound, odd_model, lower_bound_from_points
print("Written by an AI model, not read by a person.")
x = pari("x")
OK = True

def bound(F):
    D = Descent(F, verbose=False)
    b = D.run()
    return b, all(d["complete"] for d in D.local.values()), D

def cubic_rank(c3):
    c3 = pari(c3); lc = pari.pollead(c3)
    m = pari.subst(c3, x, x / lc) * lc**2
    co = [pari.polcoef(m, i) for i in range(4)]
    rk = pari.ellrank(pari.ellinit([0, co[2], 0, co[1], co[0]]))
    return int(rk[0]), int(rk[1])

b, comp, D = bound("x^5+256")
tg = torsion_bound("x^5+256")[0]
print("1. y^2 = x^5 + 256 (3125.a.3125.1, rank 0): bound %d, local images complete %s, gcd #J(F_p) = %d" % (b, comp, tg))
OK &= (b == 0 and comp)

n2 = 0
for (r, a, bb) in [(1, 1, 2), (1, 3, 5), (2, 1, 3), (1, -3, 7), (3, 2, 2), (1, 5, -3), (2, -1, 5)]:
    h = pari("(x^2-%d)*(x^4+%d*x^2+%d)" % (r*r, a, bb))
    F, c = odd_model(h, r)
    r1 = cubic_rank("(x-%d)*(x^2+%d*x+%d)" % (r*r, a, bb)); r2 = cubic_rank("(1-%d*x)*(1+%d*x+%d*x^2)" % (r*r, a, bb))
    b, comp, D = bound(F)
    exact = r1[0] == r1[1] and r2[0] == r2[1]
    good = comp and exact and b == r1[0] + r2[0]
    n2 += good
    print("2. (r,a,b) = (%d,%d,%d): ellrank E1 %s, E2 %s; Selmer bound for J: %d; local images complete %s; agree: %s" % (r, a, bb, r1, r2, b, comp, good))
OK &= n2 == 7

n3 = n3eq = 0
for (r, q) in [(1, "x^3+x+1"), (1, "x^3-2*x+2"), (2, "x^3+x^2+3"), (1, "x^3+3*x^2+1"), (3, "x^3-x+5")]:
    qq = pari(q)
    h = (x**2 - r*r) * pari.subst(qq, x, x**2)
    F, c = odd_model(h, r)
    bC, compC, _ = bound(F)
    # E: y^2 = (X - r^2) q(X): quartic with the rational root r^2 -> cubic
    Fe, ce = odd_model((x - r*r) * qq, r*r)
    re_ = cubic_rank(str(Fe))
    Fd = x * (x - r*r) * qq
    bD, compD, _ = bound(Fd)
    n3 += 1
    eq = (bC == re_[1] + bD) and re_[0] == re_[1]
    n3eq += eq
    OK &= bC >= re_[0] and compC and compD
    print("3. r = %d, q = %s: bound(C, genus 3) = %d; ellrank(E) = %s, bound(D, genus 2) = %d; equal: %s" % (r, q, bC, re_, bD, eq))
print("3. exact agreement bound(C) = rank(E) + bound(D) in %d of %d cases" % (n3eq, n3))

n4 = n4sharp = 0
for (a, b1, c) in [(0, 1, 1), (1, 0, 1), (1, 1, 1), (0, -1, 1), (2, -1, 1), (0, 3, 2), (1, -2, 2), (-1, 1, 1), (3, 1, 1), (0, 2, 3)]:
    F = x**7 + a*x**2 + b1*x + c*c
    if int(pari.poldegree(pari.gcd(F, pari.deriv(F)))) > 0 or not pari.polisirreducible(F):
        continue
    bF, comp, D = bound(F)
    pts = pari.hyperellratpoints(F, 200)
    xs = sorted(set(str(P[0]) for P in pts if P[1] != 0))
    lb = lower_bound_from_points(F, xs) if xs else 0
    n4 += 1; n4sharp += (lb == bF)
    OK &= lb <= bF
    print("4. y^2 = %s: Selmer bound %d (local images complete %s), lower bound from %d x-coordinates: %d" % (F, bF, comp, len(xs), lb))
print("4. lower bound <= Selmer bound in all %d cases; equal in %d" % (n4, n4sharp))
print("# matches" if OK else "# DIFFERS")
