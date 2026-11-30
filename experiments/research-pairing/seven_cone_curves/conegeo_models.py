"""Written by an AI model, not read by a person.

Prints the explicit models over Q of the cone curves (statement 7H-G-2 of CONE_CURVES.md):
 - for each of the 36 non-separable invariants (m; eta) and the 12 invariants of the symmetric family: the vectors
   w_1, w_2, w_3, the Laurent form  sum_j eta_j (X^a_j Y^b_j - X^-a_j Y^-b_j) = 0  (X, Y of norm one in Q(i)), and the
   polynomial R(t, r) in Z[t, r] with X = (1 + i t)/(1 - i t), Y = (1 + i r)/(1 - i r);
 - a check of each R against the definition at 5 random rational points (exact);
 - for each of the 112 open sign patterns: the invariant and the two characters giving (X, Y) from
   (Z, W) = ((a/abar)^2, (b/bbar)^2), or for the diagonal family (one minor zero) the lattice data only;
 - the plane model D(u, v) of C_Lambda / iota for the 11 triples m (one eta each; identity checked exactly at 5
   points each), and in full the model of the genus-10 quotient C/<iota, sigma0> for m = (1, 19, 24).
Pure Python.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_models.py
"""
import random
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402

ok = True
rng = random.Random(7)
print("Written by an AI model, not read by a person.")
cases = L.cone_cases()
keys = {}
for k, l, vs, sh, op in cases:
    for eps in op:
        g, m, eta, perm, flips, glob = L.invariant(vs, eps)
        if m[0] > 0:
            keys.setdefault((m, eta), []).append((k, l, vs, eps))


def show(R):
    terms = []
    for (i, j) in sorted(R, reverse=True):
        c = R[(i, j)]
        mon = ("t^%d" % i if i > 1 else ("t" if i == 1 else "")) + ("*" if i and j else "") + ("r^%d" % j if j > 1 else ("r" if j == 1 else ""))
        if not mon:
            mon = "1"
        terms.append(("+" if c > 0 else "-") + ("" if abs(c) == 1 and mon != "1" else str(abs(c)) + ("*" if mon != "1" else "")) + (mon if mon != "1" or abs(c) != 1 else ""))
    return " ".join(terms)


print("Models: R_{m,eta}(t, r) = (1+t^2)^A (1+r^2)^B * sum_j eta_j Im(X^a_j Y^b_j) / content, (A, B) = (max|a_j|, max|b_j|)")
n = 0
for (m, eta) in sorted(keys):
    ws = L.canonical_triple(m)
    R, cont, bideg = L.circle_model(ws, eta)
    for _ in range(5):
        t = Fraction(rng.randint(-20, 20), rng.randint(1, 20))
        r = Fraction(rng.randint(-20, 20), rng.randint(1, 20))
        X, Y = L.eval_circle(t), L.eval_circle(r)
        lhs = sum(e * L.cmul(L.cpow(X, a), L.cpow(Y, b))[1] for (a, b), e in zip(ws, eta))
        rhs = Fraction(cont * sum(c * t**i * r**j for (i, j), c in R.items())) / ((1 + t * t)**(bideg[0] // 2) * (1 + r * r)**(bideg[1] // 2))
        if lhs != rhs:
            ok = False
    n += 1
    fam = "non-separable" if len(set(m)) == 3 else "symmetric family"
    print("m=%s eta=%s (%s; %d open sign patterns of the list) w=%s content=%d bidegree<=%s terms=%d" % (m, eta, fam, len(keys[(m, eta)]), ws, cont, bideg, len(R)))
    print("  Laurent form: " + " ".join("%s(X^%d*Y^%d - X^%d*Y^%d)" % ("+" if e > 0 else "-", a, b, -a, -b) for (a, b), e in zip(ws, eta)) + " = 0")
    print("  R(t,r) = " + show(R))
print("models printed: %d" % n)
print("Per support and open sign pattern:")
npat = 0
for k, l, vs, sh, op in cases:
    for eps in op:
        g, m, eta, perm, flips, glob = L.invariant(vs, eps)
        npat += 1
        if m[0] == 0:
            print("  %d %d %s signs %s: diagonal family, index %d, minors/g = %s (one minor zero; see the sibling folder)" % (k, l, vs, eps, g, tuple(x // g for x in L.minors(vs))))
            continue
        ws = L.canonical_triple(m)
        us = [(flips[j] * vs[perm[j]][0], flips[j] * vs[perm[j]][1]) for j in range(3)]
        d = L.det(ws[0], ws[1])
        chars = []
        for e in ((1, 0), (0, 1)):
            x = Fraction(L.det(e, ws[1]), d)
            y = Fraction(L.det(ws[0], e), d)
            chars.append((int(x * us[0][0] + y * us[1][0]), int(x * us[0][1] + y * us[1][1])))
        print("  %d %d %s signs %s: index %d, (m; eta) = (%s; %s), X = Z^%d W^%d, Y = Z^%d W^%d, relation (C) = %s * (Laurent form)/(2i)" % (
            k, l, vs, eps, g, m, eta, chars[0][0], chars[0][1], chars[1][0], chars[1][1], "+1" if glob > 0 else "-1"))
print("patterns: %d" % npat)
if npat != 112 or n != 48:
    ok = False
# quotient models (functions of conegeo_genus_sage.py; importing it does not import Sage)
import conegeo_genus_sage as Q   # noqa: E402
print("Quotient C_Lambda / iota: plane model D(u, v) = (1-u^2) P^2 - (1-v^2) Q^2, u = Re X, v = Re Y; identity D(Re X, Re Y) = product over the two signs of sum_j eta_j Im(X^a_j Y^(+-b_j)), checked at 5 rational points per class")
done = set()
nq = 0
for (m, eta) in sorted(keys):
    if len(set(m)) < 3 or m in done:
        continue
    done.add(m)
    ws = L.canonical_triple(m)
    D = Q.quotient_model(ws, eta)
    for _ in range(5):
        t = Fraction(rng.randint(-20, 20), rng.randint(1, 20))
        r = Fraction(rng.randint(-20, 20), rng.randint(1, 20))
        X, Y = L.eval_circle(t), L.eval_circle(r)
        Yc = (Y[0], -Y[1])
        f1 = sum(e * L.cmul(L.cpow(X, a), L.cpow(Y, b))[1] for (a, b), e in zip(ws, eta))
        f2 = sum(e * L.cmul(L.cpow(X, a), L.cpow(Yc, b))[1] for (a, b), e in zip(ws, eta))
        val = sum(c * X[0]**i * Y[0]**j for (i, j), c in D.items())
        if val != f1 * f2:
            ok = False
    nq += 1
    bd = (max(i for i, j in D), max(j for i, j in D))
    print("  m=%s eta=%s: D has bidegree %s in (u, v), %d terms" % (m, eta, bd, len(D)))
    if m == (1, 19, 24):
        sig = (1, -1)
        DG = Q.sigma_quotient(D, sig)
        print("  the smallest visible quotient of all, C/<iota, sigma0> for m = (1, 19, 24), genus 10: D_G(u, v') with v' = v^2 (D is even in v), bidegree %s, %d terms:" % ((max(i for i, j in DG), max(j for i, j in DG)), len(DG)))
        print("  D_G(u,v') = " + show({(i, j): c for (i, j), c in DG.items()}).replace("t", "u").replace("r", "v'"))
print("quotient models checked: %d" % nq)
if nq != 11:
    ok = False
print("# matches" if ok else "# DIFFERS")
