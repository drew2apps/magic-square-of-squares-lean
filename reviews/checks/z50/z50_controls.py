"""Written by an AI model (z50), not read by a person.

Controls for z50_descent.py: elliptic curves without rational 2-torsion (irreducible cubic), whose 2-Selmer
dimension is known from PARI's ellrank ([r,R,s,L] with r = R: dim Sel^2 = R + s), including 571a1
(rank 0, Sha[2] of dimension 2) and curves of rank 1, 2, 3; plus two genus-2 curves of known Jacobian
rank structure (Y^2 = X^5 - X + 1: rank 2 lower bound by points).
"""
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z50_descent import Descent, pari, P

print("Written by an AI model (z50), not read by a person.")
ells = [
    ("571a1", [0, -1, 1, -929, -10595]),
    ("37a1", [0, 0, 1, -1, 0]),
    ("389a1", [0, 1, 1, -2, 0]),
    ("5077a1", [0, 0, 1, -7, 6]),
    ("11a3", [0, -1, 1, 0, 0]),
    ("681b1?", [1, 1, 0, -1154, -15345]),
    ("y^2=x^3-x-1 (disc -23*4)", [0, 0, 0, -1, -1]),
    ("y^2=x^3+17", [0, 0, 0, 0, 17]),
    ("y^2=x^3-82x (2-torsion; skipped)", None),
]
for name, ai in ells:
    if ai is None:
        continue
    E = pari.ellinit(ai)
    c4, c6 = E[9], E[10]
    f = P('x')**3 - 27 * c4 * P('x') - 54 * c6
    if int(pari.matsize(pari.factor(f))[0]) != 1:
        print(f"{name}: rational 2-torsion, skipped")
        continue
    t0 = time.time()
    r = pari.ellrank(E)
    D = Descent(f, extra=(3, 5, 7), log=lambda *a: None)
    dim, info = D.selmer()
    expected = int(r[1]) + int(r[2]) if int(r[0]) == int(r[1]) else None
    print(f"{name}: f = {f}; local images (p, dim, target) = {[(i[0], i[1], i[2]) for i in info]}; dim Sel^2 = {dim}; "
          f"ellrank {r[:3]} -> expected {expected}; agree {dim == expected}; class-map spot check mismatches {D.check_class_maps(3)}; {time.time()-t0:.1f}s")
    sys.stdout.flush()

# genus 2 controls
for name, f, lower in [("Y^2 = X^5 - X + 1", "x^5 - x + 1", 2), ("Y^2 = X^5 + 1 (rank 0 known: J(Q) finite, CM)", "x^5 + 1", None)]:
    fp = P(f)
    if int(pari.matsize(pari.factor(fp))[0]) != 1:
        print(f"{name}: reducible f, skipped")
        continue
    t0 = time.time()
    D = Descent(fp, extra=(3, 5), log=lambda *a: None)
    dim, info = D.selmer()
    print(f"{name}: local images {[(i[0], i[1], i[2]) for i in info]}; dim Sel^2 = {dim}; lower bound from points {lower}; {time.time()-t0:.1f}s")
    # classes of the points with x in -1..1
    vecs = []
    for x0 in range(-3, 4):
        y2 = pari.subst(fp, 'x', x0)
        if pari.issquare(y2) and y2 != 0:
            v, el = D.divisor_class_vector(P('x') - x0)
            vecs.append(v)
    from z50_descent import f2_rank
    print(f"   F2-rank of classes of integral points x in [-3,3]: {f2_rank(vecs)}")
