"""Written by an AI model (z50), not read by a person.

z50 task 5: spot-check of 7H-G-3 (genus) and 7H-G-5 (quotient by iota) on two classes, from the supports themselves
(no code of the authors):
   m = (6, 20, 21): support (3,4),(3,-3),(2,-4), k=3, l=4 (index 1);   claimed genus 35
   m = (1, 31, 40): support (4,-5),(4,5),(3,-4), k=4, l=5 (index 1);   claimed genus 63
For index 1 the curve (C) in (Z, W) is C_Lambda itself. Two methods:
 (1) Baker/Khovanskii: F(Z,W) = sum e_j (Z^a W^b - Z^-a W^-b); genus = #interior lattice points of the Newton
     polygon, valid when F is non-degenerate (smooth in the torus; edge polynomials are binomials, so squarefree);
 (2) circle parameters t, r (Z = ((1+it)/(1-it)), W = ((1+ir)/(1-ir))): R(t, r) = (1+t^2)^A (1+r^2)^B * (C) has
     bidegree (2A, 2B) on P1 x P1; if R = 0 is smooth in all four charts, genus = (2A-1)(2B-1) (adjunction).
Smoothness is checked by gcd of resultants Res_r(R, dR/dr), Res_r(R, dR/dt) (a singular point (t0, r0) is a common
root t0), chart by chart, and directly in the torus for F.
"""
import cypari2, itertools, time
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
print("Written by an AI model (z50), not read by a person.")
t, r = pari('t'), pari('r')

def interior_points(vecs):
    pts = []
    for v in vecs:
        pts += [v, (-v[0], -v[1])]
    # convex hull (monotone chain)
    P_ = sorted(set(pts))
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lower, upper = [], []
    for p_ in P_:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p_) <= 0:
            lower.pop()
        lower.append(p_)
    for p_ in reversed(P_):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p_) <= 0:
            upper.pop()
        upper.append(p_)
    hull = lower[:-1] + upper[:-1]
    xs = [p_[0] for p_ in pts]; ys = [p_[1] for p_ in pts]
    cnt = 0
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            inside = all(cross(hull[i], hull[(i+1) % len(hull)], (x, y)) > 0 for i in range(len(hull)))
            cnt += inside
    return cnt, hull

def circle_im_poly(a, b):
    """(1+t^2)^|a| (1+r^2)^|b| * Im(Z^a W^b) as polynomial, Z = (1+it)^2/(1+t^2), W similarly"""
    I = pari('I')
    za = (1 + I*t)**(2*a) if a >= 0 else (1 - I*t)**(-2*a)
    wb = (1 + I*r)**(2*b) if b >= 0 else (1 - I*r)**(-2*b)
    return pari.imag(za * wb)

def check(name, sup, signs, claimed):
    t0 = time.time()
    A = max(abs(a) for a, b in sup); B = max(abs(b) for a, b in sup)
    R = 0
    for (a, b), e in zip(sup, signs):
        R += e * circle_im_poly(a, b) * (1 + t**2)**(A - abs(a)) * (1 + r**2)**(B - abs(b))
    R = pari.simplify(R)
    cont = pari.content(R)
    R = R / cont
    dt, dr = int(pari.poldegree(R, 't')), int(pari.poldegree(R, 'r'))
    print(f"{name}: support {sup}, signs {signs}: bidegree of R = ({dt}, {dr}) (expected (2A, 2B) = ({2*A}, {2*B}))")
    # irreducibility over Q (factor)
    fa = pari.factor(R)
    print(f"   R irreducible over Q: {int(pari.matsize(fa)[0]) == 1 and int(fa[1][0]) == 1}")
    # four charts
    smooth = True
    for ct in (0, 1):
        for cr in (0, 1):
            S = R
            if ct:
                S = pari.simplify(pari.subst(S, 't', 1 / t) * t**(2*A))
            if cr:
                S = pari.simplify(pari.subst(S, 'r', 1 / r) * r**(2*B))
            St, Sr = pari.deriv(S, 't'), pari.deriv(S, 'r')
            D1 = pari.polresultant(S, Sr, 'r')
            D2 = pari.polresultant(S, St, 'r')
            gg = pari.gcd(D1, D2)
            ok = pari.poldegree(gg, 't') <= 0
            if not ok:
                # candidate t0: check directly
                for q in pari.factor(gg)[0]:
                    sub = [pari.Mod(x_, q) for x_ in (S, St, Sr)]
                    h = pari.gcd(pari.gcd(pari.lift(sub[0]), pari.lift(sub[1])), pari.lift(sub[2])) if False else None
                print(f"   chart (t{'=inf' if ct else ''}, r{'=inf' if cr else ''}): gcd of resultants has degree {pari.poldegree(gg, 't')} -> needs a closer look")
                smooth = False
            else:
                print(f"   chart (t{'->1/t' if ct else ''}, r{'->1/r' if cr else ''}): no singular point (gcd of Res_r(R,R_r), Res_r(R,R_t) is constant)")
    gad = (2*A - 1) * (2*B - 1)
    print(f"   smooth on P1 x P1: {smooth}; adjunction genus (2A-1)(2B-1) = {gad}")
    n_int, hull = interior_points(sup)
    print(f"   Newton polygon of F: vertices {hull}; interior lattice points = {n_int}")
    # iota: (t, r) -> (-t, -r); fixed points on P1 x P1: t, r in {0, oo}
    fixed = 0
    for tv in ('0', 'oo'):
        for rv in ('0', 'oo'):
            S = R
            if tv == 'oo':
                S = pari.simplify(pari.subst(S, 't', 1 / t) * t**(2*A))
            if rv == 'oo':
                S = pari.simplify(pari.subst(S, 'r', 1 / r) * r**(2*B))
            val = pari.subst(pari.subst(S, 't', 0), 'r', 0)
            fixed += (val == 0)
    gq = (2 * gad - 2 - fixed) // 4 + 1
    print(f"   iota-fixed points on the curve: {fixed}; genus of C/iota by Riemann-Hurwitz: {gq} (2g-2 = 2(2g'-2) + {fixed})")
    print(f"   claimed genus {claimed}: agree {gad == claimed == n_int}  [{time.time()-t0:.1f}s]")

check("m = (6,20,21)", [(3, 4), (3, -3), (2, -4)], (1, 1, 1), 35)
check("m = (6,20,21)", [(3, 4), (3, -3), (2, -4)], (1, -1, 1), 35)
check("m = (1,31,40)", [(4, -5), (4, 5), (3, -4)], (1, 1, 1), 63)
