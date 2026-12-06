import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
# Written by an AI model (z49), not read by a person.
# Independent Chabauty check for C+: y^2 = (x+2) Dt5(x) at p = 5 (and other primes), using Sage's Coleman
# integration (Balakrishnan-Bradshaw-Kedlaya), not X7's code.
# Criterion (Stoll's per-disk bound, p >= 3): if omega in Ann (integral, primitive) has reduction not vanishing at
# a point Pbar of C(F_p), the residue disk of Pbar contains at most one rational point.
import sys, time; sys.path.insert(0, str(_I16A_HERE))
from sagestub import *
R = PolynomialRing(QQ, 'x'); x = R.gen()
Dt5 = x**10 + x**9 - 10*x**8 - 9*x**7 + 35*x**6 + 27*x**5 - 50*x**4 - 30*x**3 + 25*x**2 + 10*x + 1
f = (x + 2) * Dt5
g = 5
print("# Written by an AI model (z49), not read by a person.")
print("f =", f, " disc factor:", factor(f.discriminant()))
assert f(2) == 36 and f(-2) == 0
H = HyperellipticCurve(f)
def affine_points_mod(p):
    F = GF(p); fp = f.change_ring(F)
    pts = []
    for a in F:
        v = fp(a)
        if v == 0: pts.append((int(a), 0))
        elif v.is_square():
            s = v.sqrt(); pts.append((int(a), int(s))); pts.append((int(a), int(-s)))
    return pts
for p in [Integer(5), Integer(7), Integer(11), Integer(13)]:
    if f.discriminant() % p == 0: print(p, "bad"); continue
    pts = affine_points_mod(p)
    known = sorted(set([(2 % p, 6 % p), (2 % p, (-6) % p), ((-2) % p, 0)]))
    print("p =", p, ": #C(F_p) =", len(pts) + 1, " affine:", sorted(pts), " reductions of known affine points:", known)
for p in [Integer(5), Integer(7), Integer(11), Integer(13)]:
    t0 = time.time()
    K = Qp(p, 40)
    HK = H.change_ring(K)
    P = HK(K(2), K(6)); Pm = HK(K(2), K(-6)); W = HK(K(-2), K(0)); Inf = HK(0, 1, 0)
    I_PmP = HK.coleman_integrals_on_basis(Pm, P)
    I_WP = HK.coleman_integrals_on_basis(W, P)
    I_InfP = HK.coleman_integrals_on_basis(Inf, P)
    L = [I_PmP[i] / 2 for i in range(g)]
    print("p =", p, "time %.1fs" % (time.time() - t0))
    print("  log P = (1/2) int_{(2,-6)}^{(2,6)} w_i, i=0..4: valuations", [l.valuation() for l in L], " precisions", [l.precision_absolute() for l in L])
    print("  check int_W^P - logP:", [(I_WP[i] - L[i]).valuation() for i in range(g)], "; int_oo^P - logP:", [(I_InfP[i] - L[i]).valuation() for i in range(g)])
    v = min(l.valuation() for l in L)
    Lb = [GF(p)(l / p**v) for l in L]
    print("  normalised log P mod p:", Lb)
    pts = affine_points_mod(p)
    V = VectorSpace(GF(p), g)
    Lv = V(Lb)
    ok = True
    # point at infinity: normal e_{g-1}
    normals = [("oo", V([0]*(g-1) + [1]))] + [(pt, V([GF(p)(pt[0])**i for i in range(g)])) for pt in pts]
    for name, nv in normals:
        prop = (matrix(GF(p), [list(Lv), list(nv)]).rank() < 2)
        if prop: ok = False
        print("   disk", name, ": Ann-bar contains a differential not vanishing there:", not prop)
    print("  => each residue disk mod", p, "has at most one rational point:", ok, "; #C(F_p) =", len(pts) + 1)
print("# end")
