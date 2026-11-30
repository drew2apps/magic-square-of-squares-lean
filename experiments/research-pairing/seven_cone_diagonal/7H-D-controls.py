"""Written by an AI model, not read by a person.

7H-D-controls.py -- controls for h2descent.py (2-descent on odd-degree hyperelliptic Jacobians).  No Sage.

(a) Genus 2 curves from the LMFDB with one rational Weierstrass point (odd-degree model y^2 = 4g + h^2 of
    y^2 + h y = g).  Labels, equations, ranks and (where given) 2-Selmer ranks were read on 29 Nov 2026 from
    LMFDB search pages (num_rat_wpts=1 with analytic_rank = 0, 1, 2, and with two_selmer_rank=2, analytic_rank=0)
    and from the curve pages of 971.a.971.1 and 6443.a.6443.1.  For labels marked sel=None only the rank was read;
    there the test is  rank <= computed bound  (and equality is reported, not required).
(b) Genus 3: C: y^2 = (x^2-1) g(x^2), g cubic, has the quotients E: y^2 = (X-1) g(X) (genus 1) and
    C2: y^2 = X (X-1) g(X) (genus 2), and Jac(C) is isogenous to E x Jac(C2), so
    rank Jac(C)(Q) = rank E(Q) + rank Jac(C2)(Q).  The genus-3 run (odd model through the Weierstrass point
    x = 1; the algebra is Q x sextic field) is compared with PARI's ellrank on E (independent code) and with this
    code on C2.  Tests: the genus-3 bound is not below the ellrank lower bound for E; when ellrank is exact,
    the genus-3 bound has the parity of ellrank(E) + bound(C2); equality with the sum is reported (the isogeny
    has 2-power degree, so equality of the Selmer bounds is expected but is not a theorem).

Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-controls.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import h2descent as h  # noqa: E402

pari = h.pari
ok = True

# (label, h, g, rank, two_selmer_rank or None)
LMFDB = [
    ("277.a.277.2", "1", "x^5 - 9*x^4 + 14*x^3 - 19*x^2 + 11*x - 6", 0, None),
    ("461.a.461.2", "1", "x^5 - x^4 - 39*x^3 + 10*x^2 + 272*x - 306", 0, None),
    ("971.a.971.1", "1", "x^5 - 2*x^3 + x", 1, 1),
    ("997.b.997.1", "1", "x^5 - 2*x^4 + 2*x^3 - x^2", 1, None),
    ("1051.a.1051.1", "1", "x^5 - x^4 + x^2 - x", 1, None),
    ("1205.a.1205.1", "1", "x^5 + 2*x^4 - x^2", 1, None),
    ("6443.a.6443.1", "1", "x^5 - x^4 - 2*x^3 + x^2 + x", 2, 2),
    ("7403.a.7403.1", "1", "x^5 + x^4 - 2*x^3 - x^2 + x", 2, None),
    ("7445.a.7445.1", "1", "x^5 + 3*x^4 + 2*x^3", 2, None),
    ("7877.d.7877.1", "1", "x^5 + 3*x^4 - 5*x^2 - x + 2", 2, None),
    ("26362.a.26362.1", "x", "x^5 - 21*x^3 + 9*x^2 + 106*x - 118", 0, 2),
    ("57986.a.57986.1", "x", "x^5 - 23*x^4 + 14*x^3 + 7*x^2 - 3*x - 1", 0, 2),
    ("86986.a.86986.1", "x + 1", "x^5 - 55*x^3 + 36*x^2 + 718*x - 1266", 0, 2),
    ("93749.a.93749.1", "1", "x^5 + 16*x^4 + 16*x^3 + 8*x^2 + 2*x", 0, 2),
    ("114517.a.114517.1", "1", "x^5 - 92*x^4 - 111*x^3 - 50*x^2 - 10*x - 1", 0, 2),
]
print("Written by an AI model, not read by a person.")
print("(a) LMFDB genus 2 controls: label, rank (LMFDB), 2-Selmer rank (LMFDB, if read), computed dim Sel^2, "
      "dim J(Q)[2], computed bound")
nexact = nle = 0
for label, hh, gg, rank, sel in LMFDB:
    f = pari("(h,g)->4*g+h^2")(pari(hh), pari(gg))
    assert int(pari.poldegree(f)) == 5
    D = h.Descent(f, certify=True, verbose=False)
    line = "  %-18s rank %d  LMFDB Sel %s  computed dim Sel %d  dim J[2] %d  bound %d  S=%s certified=%s" % (
        label, rank, sel, D.dim_sel, D.dim_2tors, D.rank_bound, D.S, all(C.certified for C in D.comps))
    if sel is not None:
        nexact += 1
        if D.dim_sel != sel:
            ok = False
            line += "   <-- DIFFERS from LMFDB 2-Selmer rank"
    else:
        nle += 1
        if D.rank_bound < rank:
            ok = False
            line += "   <-- bound below the rank"
        elif D.rank_bound == rank:
            line += "   (bound = rank)"
        else:
            line += "   (bound > rank: Sha[2] or a wrong bound; not decided here)"
    print(line)
print("  %d curves compared exactly with the LMFDB 2-Selmer rank, %d curves tested for rank <= bound" % (nexact, nle))

print("(b) genus 3 split controls: C: y^2 = (x^2-1) g(x^2)")
GS = ["X^3 + X + 1", "X^3 - 2", "X^3 + 3*X - 1", "X^3 - X^2 + 2", "X^3 + 2*X^2 - 3", "X^3 - 4*X + 1",
      "X^3 + X^2 + 5", "X^3 - 7"]
n3 = 0
for gs in GS:
    g = pari(gs)
    if pari.poldisc(g) == 0 or pari.subst(g, 'X', 1) == 0 or pari.subst(g, 'X', 0) == 0:
        continue
    # genus 3: F(x) = (x^2-1) g(x^2); odd model through x = 1: f(z) = z^8 F(1 + 1/z)
    F = pari("(g)->(x^2-1)*subst(g,X,x^2)")(g)
    f3 = pari("(F)->subst(z^8*subst(F,x,1+1/z),z,x)")(F)
    assert int(pari.poldegree(f3)) == 7
    D3 = h.Descent(f3, certify=True, verbose=False)
    f2 = pari("(g)->x*(x-1)*subst(g,X,x)")(g)
    D2 = h.Descent(f2, certify=True, verbose=False)
    # E: y^2 = (X-1) g(X) is a quartic with the rational point X = 1: put X = 1 + 1/z: cubic in z
    cub = pari("(g)->subst(z^4*subst((X-1)*subst(g,X,X),X,1+1/z),z,x)")(g)
    assert int(pari.poldegree(cub)) == 3
    c3 = pari.polcoef(cub, 3)
    cubm = pari("(q,c)->c^2*subst(q,x,x/c)")(cub, c3)  # monic cubic
    E = pari.ellinit([0, pari.polcoef(cubm, 2), 0, pari.polcoef(cubm, 1), pari.polcoef(cubm, 0)])
    er = pari.ellrank(E)
    lo, hi = int(er[0]), int(er[1])
    line = "  g = %-18s bound(C, genus 3) %d ; ellrank(E) [%d, %d] ; bound(C2, genus 2) %d" % (
        gs, D3.rank_bound, lo, hi, D2.rank_bound)
    n3 += 1
    if D3.rank_bound < lo:
        ok = False
        line += "  <-- genus-3 bound below rank E"
    if (D3.rank_bound - hi - D2.rank_bound) % 2 and lo == hi:
        line += "  (parities differ)"
        ok = False
    if D3.rank_bound == hi + D2.rank_bound:
        line += "  (equal to the sum)"
    print(line)
print("  %d genus-3 curves" % n3)
print("# matches" if ok else "# DIFFERS")
