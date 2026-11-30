"""Written by an AI model, not read by a person.

7H-D-descent.py -- computed 2-Selmer ranks for the curves of the diagonal cone family, k = 4, 5, 6
(pattern e1 e3 = +1; the other pattern is isomorphic over Q, see 7H-D-curves.py), by h2descent.py.  No Sage.

Curves (t = circle parameter of U, x = t^2; all through a rational Weierstrass point, so odd-degree models):
  A0: y^2 = P(t)            B0: y^2 = (1+t^2) P(t)            D1: y^2 = H(x),  H(t^2) = P(t)P(-t).
For each: the etale algebra, S, the dimension of the local images, dim Sel^2, dim J(Q)[2], the bound, the
F_2-rank of the classes of the known points (rational points; for D1 also the listed points over quadratic
fields) in prod_{v in S, inf} L_v^*/L_v^*2, and the gcd of #J(F_p) for good p <= 31 (bounds the torsion).
The curves D2: y^2 = xH, D3: y^2 = (1+x)H, D4: y^2 = x(1+x)H and, for k = 5, 6, some of A0, B0 are attempted
with a guard: if the sampling of local points does not reach the dimension of J(Q_2)/2J(Q_2), the script prints
"local image not completed" (this is a limit of the sampling in h2descent.py, which uses divisors of degree <= 3
systematically and random polynomials otherwise; it is not a statement about the curve).

At the end of each k, D1 is run a second time with S = all primes dividing the discriminant.
Only invariants are printed (no generators, no points chosen by PARI).
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-descent.py
"""
import math
import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import h2descent as h  # noqa: E402

pari = h.pari
ok = True
EXPECT = {(4, 'A0'): 3, (4, 'B0'): 3, (4, 'D1'): 2, (5, 'A0'): 5, (5, 'D1'): 3, (6, 'B0'): 5, (6, 'D1'): 4}
EXPECT_KNOWN = {(4, 'D1'): 2, (5, 'D1'): 3, (6, 'D1'): 4}
QUADS = ["x^2 - 6*x + 1", "x^2 - 10*x + 5", "5*x^2 - 10*x + 1", "x^2 - 14*x + 1"]


def oddmodel(F, r):
    n = int(pari.poldegree(F))
    return pari("(F,r,n)->subst(z^n*subst(F,x,r+1/z),z,x)")(F, r, n)


print("Written by an AI model, not read by a person.")
for k in (4, 5, 6):
    P = pari("(k)->subst((1+t^2)^k + imag((1+I*t)^(2*k)) + (1+t^2)*imag((1+I*t)^(2*k-2)),t,x)")(k)
    HH = P * pari.subst(P, 'x', pari('-x'))
    H = pari("(HH,k)->sum(i=0,2*k,polcoef(HH,2*i)*x^i)")(HH, k)
    rP = -pari.polcoef(pari.factor(P)[0, 0], 0)  # the rational root of P
    curves = [("A0", "y^2 = P(t)", P, rP), ("B0", "y^2 = (1+t^2)P(t)", P * pari('1+x^2'), rP),
              ("D1", "y^2 = H(x)", H, 1), ("D2", "y^2 = xH(x)", pari('x') * H, 0),
              ("D3", "y^2 = (1+x)H(x)", pari('1+x') * H, 1), ("D4", "y^2 = x(1+x)H(x)", pari('x*(1+x)') * H, 0)]
    for name, desc, F, r in curves:
        deg = int(pari.poldegree(F))
        f = F if deg % 2 else oddmodel(F, r)
        print("k = %d  %s: %s   genus %d" % (k, name, desc, (int(pari.poldegree(f)) - 1) // 2))
        try:
            D = h.Descent(f, certify=True, verbose=False)
        except RuntimeError as e:
            print("    local image not completed (%s); no bound obtained" % str(e).split(',')[0])
            if (k, name) in EXPECT:
                ok = False
            continue
        for C in D.comps:
            print("    field of degree %d, signature %s, discriminant %s, class group %s, certified %s" % (
                C.deg, C.sign, str(pari.factor(C.disc)).replace('\n', ' '), C.cyc, C.certified))
        print("    discriminant of the monic model: %s ;  S = %s" % (D.disc_fact, D.S))
        for p in D.S:
            rp, dimM, dimI = D.local_info[p][:3]
            print("    p = %d: %d places, dim prod L_v^*/L_v^*2 = %d, dim of the local image = %d" % (p, rp, dimM, dimI))
        print("    infinity: %d real roots, dim of the local image = %d" % (
            sum(D.real_roots), len(D.local_image['inf'])))
        print("    dim Sel^2 = %d, dim J(Q)[2] = %d, computed rank bound = %d" % (D.dim_sel, D.dim_2tors, D.rank_bound))
        if (k, name) in EXPECT and EXPECT[(k, name)] != D.rank_bound:
            ok = False
            print("    <-- differs from the value recorded in CONE_DIAGONAL.md")
        # torsion
        g = 0
        for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            if int(pari.poldisc(D.f1)) % p == 0:
                continue
            g = math.gcd(g, int(pari.subst(pari.hyperellcharpoly(pari.Mod(1, p) * D.f1), 'x', 1)))
        print("    gcd of #J(F_p), good p <= 31: %d" % g)
        if name in ("A0", "B0", "D1") and deg % 2 == 0:
            # classes of known rational points of the even model F (other than the Weierstrass point r)
            pts = pari.hyperellratpoints(F, 5000)
            xs = sorted(set(Fraction(int(pari.numerator(q[0])), int(pari.denominator(q[0]))) for q in pts)
                        - {Fraction(int(r))})
            zs = [1 / (x0 - int(r)) for x0 in xs]
            if pari.issquare(pari.polcoef(F, deg)):
                zs.append(Fraction(0))  # the two points at infinity of the even model
            cls = [D.global_point_class(pari('x') - pari(str(D.x_to_monic(z0)))) for z0 in zs]
            nrat = h.gf2_rank(cls)
            line = "    known rational points: abscissas %s%s; F_2-rank of their classes: %d" % (
                [str(v) for v in xs], " and infinity" if len(zs) > len(xs) else "", nrat)
            if name == "D1":
                c = D.x_to_monic(1)
                used = []
                for qs in QUADS:
                    a = pari("(q,c)->my(b=numerator(subst(q,x,1+c/x)));b/pollead(b)")(pari(qs), pari(str(c)))
                    dd = pari.denominator(pari.content(a))
                    ad = pari("(a,d)->d^2*subst(a,x,w/d)")(a, dd)  # monic integral, root w = d * root of a
                    val = pari("(f,ad,d)->lift(Mod(subst(f,x,w/d),ad))")(D.f1, ad, dd)
                    isdiv = len(pari.nfroots(ad, pari('y^2') - val)) > 0
                    if isdiv:
                        cls.append(D.global_point_class(a))
                        used.append(qs)
                line += "; with the points over quadratic fields %s: %d" % (used, h.gf2_rank(cls))
                if EXPECT_KNOWN[(k, name)] != h.gf2_rank(cls):
                    ok = False
                # consistency: the known classes must lie in the computed Selmer group, and here they span it
                sel = D.selmer_classes()
                same = (h.gf2_rank(sel) == D.dim_sel and h.gf2_rank(sel + cls) == D.dim_sel
                        and h.gf2_rank(cls) == D.dim_sel)
                line += "\n    the classes of the known points span the computed Selmer group (compared in " \
                        "prod L_v^*/L_v^*2 over S and infinity): %s" % same
                if not same:
                    ok = False
            if name in ("A0", "B0"):
                sel = D.selmer_classes()
                line += "\n    the classes of the known points lie in the computed Selmer group: %s" % (
                    h.gf2_rank(sel + cls) == h.gf2_rank(sel))
                if h.gf2_rank(sel + cls) != h.gf2_rank(sel):
                    ok = False
            print(line)
    # robustness: D1 again with EVERY prime dividing the discriminant in S (no use of the lemma that odd primes
    # with p^2 not dividing disc(f) may be left out)
    fD1 = oddmodel(H, 1)
    D = h.Descent(fD1, certify=True, verbose=False, all_bad=True)
    print("k = %d  D1 again with S = all primes dividing the discriminant: S = %s, local image dims %s, "
          "dim Sel^2 = %d, bound = %d" % (k, D.S, [D.local_info[p][2] for p in D.S], D.dim_sel, D.rank_bound))
    if D.rank_bound != EXPECT[(k, 'D1')]:
        ok = False
print("# matches" if ok else "# DIFFERS")
