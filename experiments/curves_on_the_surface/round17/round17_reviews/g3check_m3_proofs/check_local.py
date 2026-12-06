#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

check_local.py -- referee g3check, independent recomputation (sympy, exact) of the local behaviour of omega_4:
 (A) pull-back by l = w^2 along one corner line, one edge line and the centre line (two transversal coordinates);
 (B) at the triple points (1,0), (0:1:0), (0:1:1): order nu of Phi^* omega_4 in the xi-plane, and the tensor in BOTH
     charts (z,h), (z',h') of the blow-up of the node, with the reduced denominators evaluated on the whole
     exceptional line (not only at its generic point);
 (C) restriction to the ramification curve over a corner line.
Own code; shares nothing with proofs_check.py.  Run: python3 -I check_local.py ; last line "# matches"/"# DIFFERS".
"""
import sympy as sp
OK = True
print("Written by an AI model, not read by a person.  Output of check_local.py (referee g3check, round 17).")
def chk(label, cond):
    global OK
    OK &= bool(cond)
    print(("[ok]   " if cond else "[FAIL] ") + label)

a, b, da, db = sp.symbols('a b da db')
def Qf(a, b, da, db):
    u0 = a*db - b*da
    return (u0**4 - a**2*db**4 - b**2*da**4 - 3*(a**2+b**2)*da**2*db**2
            + 4*a*b*da*db*(da**2+db**2) + 3*da**2*db**2)
def Df(a, b):
    return (1-a**2)*(1-b**2)*(1-(a-b)**2)*(1-(a+b)**2)

def pull(amap, bmap, X, Y, dX, dY):
    """omega_4 pulled back by (X,Y) -> (a,b) = (amap,bmap); returns dict {(i,j): reduced coefficient of dX^i dY^j}."""
    A1 = sp.diff(amap, X)*dX + sp.diff(amap, Y)*dY
    B1 = sp.diff(bmap, X)*dX + sp.diff(bmap, Y)*dY
    num = sp.Poly(sp.expand(sp.together(Qf(amap, bmap, A1, B1)).as_numer_denom()[0]), dX, dY)
    den0 = sp.together(Qf(amap, bmap, A1, B1)).as_numer_denom()[1]
    Dv = Df(amap, bmap)
    out = {}
    for (i, j), cf in num.terms():
        out[(i, j)] = sp.cancel(sp.together(cf/(den0*Dv)))
    return out

def ord_along(expr, var):
    n, d = sp.fraction(sp.cancel(expr))
    def lo(p):
        p = sp.Poly(sp.expand(p), var)
        return min(m[0] for m in p.monoms())
    return lo(n) - lo(d)

w, s, dw, ds = sp.symbols('w s dw ds')
print("== (A) along the lines, l = w^2 ==")
res = {}
res['corner a=1'] = pull(1 - w**2, s, w, s, dw, ds)
res['edge a+b=1'] = pull(s, 1 - s - w**2, w, s, dw, ds)
# centre line: chart alpha = 1, a = 1/e, b = c/e, e = w^2, c = s
res['centre, (e,c)=(w^2,s)'] = pull(1/w**2, s/w**2, w, s, dw, ds)
# same line, another transversal coordinate: c = s + e
res['centre, (e,c)=(w^2,s+w^2)'] = pull(1/w**2, (s + w**2)/w**2, w, s, dw, ds)
# same line in the chart beta = 1: a = c'/e', b = 1/e'
res['centre, chart beta=1'] = pull(s/w**2, 1/w**2, w, s, dw, ds)
for k, v in res.items():
    ords = [ord_along(v[(4-j, j)], w) if (4-j, j) in v else None for j in range(5)]
    print(f"       {k:28s} orders in w of coeff of dw^(4-j) ds^j, j=0..4: {ords}")
    chk(f"no pole along w=0: {k}", all(o is None or o >= 0 for o in ords))
# restriction to the ramification curve w = 0 (dw = 0)
r_corner = sp.factor(res['corner a=1'][(0, 4)].subs(w, 0))
r_centre = sp.factor(res['centre, (e,c)=(w^2,s)'][(0, 4)].subs(w, 0))
print("       restriction to the ramification curve: corner:", r_corner, "ds^4 ; centre:", r_centre, "ds^4")
chk("(C) corner: ds^4/(s^2(1-s^2)(4-s^2)); centre: ds^4/(s^2(s^2-1)^2)",
    sp.simplify(r_corner - 1/(s**2*(1-s**2)*(4-s**2))) == 0 and sp.simplify(r_centre - 1/(s**2*(s**2-1)**2)) == 0)

print("== (B) triple points ==")
x1, x2, d1, d2 = sp.symbols('xi1 xi2 dxi1 dxi2')
z, h, dz, dh = sp.symbols('z h dz dh')
y1 = x1**2 - x2**2 - 2*x1*x2
y2 = x1**2 - x2**2 + 2*x1*x2
ym = x1**2 + x2**2
chk("y1^2 + y2^2 = 2 ym^2", sp.expand(y1**2 + y2**2 - 2*ym**2) == 0)
# (a,b) as functions of the two outer line functions A, B (quotients by a form not vanishing at the point)
def at_10(A, B):       # A = 1-a-b, B = 1-a+b, middle 1-a
    return 1 - (A + B)/2, (B - A)/2
def at_010(A, B):      # chart alpha=1: A = e-c, B = e+c, middle e ; a = 1/e, b = c/e
    e, c = (A + B)/2, (B - A)/2
    return 1/e, c/e
def at_011(A, B):      # A = e+1-c ... wait: lines e, e-(1-c), e+(1-c): outer A = e-(1-c), B = e+(1-c), middle e
    e, c = (A + B)/2, 1 - (B - A)/2
    return 1/e, c/e
for name, f in (("(1,0)", at_10), ("(0:1:0)", at_010), ("(0:1:1)", at_011)):
    # nu in the xi-plane
    am, bm = f(y1**2, y2**2)
    t = pull(am, bm, x1, x2, d1, d2)
    lam = sp.symbols('lam')
    nus, regden = [], True
    for key, cf in t.items():
        n, d = sp.fraction(cf)
        regden &= (d.subs({x1: 0, x2: 0}) != 0)
        pn = sp.Poly(sp.expand(n.subs({x1: lam*x1, x2: lam*x2})), lam)
        nus.append(min(m[0] for m in pn.monoms()))
    print(f"       {name}: Phi^*omega_4 holomorphic at xi=0: {regden}; orders of the 5 coefficients: {nus}")
    chk(f"{name}: nu = min order = 4 = m (holomorphic in xi)", regden and min(nus) == 4)
    # radial contraction of the leading form
    R = 0
    for (i, j), cf in t.items():
        n, d = sp.fraction(cf)
        pn = sp.Poly(sp.expand(n.subs({x1: lam*x1, x2: lam*x2})), lam)
        lead = pn.coeff_monomial(lam**4)/d.subs({x1: 0, x2: 0})
        R += lead*x1**i*x2**j
    R = sp.factor(sp.expand(R))
    print(f"       {name}: radial contraction of the leading form R = {R}")
    for chart in (1, 2):
        if chart == 1:   # xi = (zeta, zeta h), z = zeta^2 : y = z*q(h)
            q1, q2 = 1 - h**2 - 2*h, 1 - h**2 + 2*h
        else:            # xi = (zeta' h', zeta'), z' = zeta'^2
            q1, q2 = h**2 - 1 - 2*h, h**2 - 1 + 2*h
        am, bm = f(z**2*q1**2, z**2*q2**2)
        t = pull(am, bm, z, h, dz, dh)
        ords, bad = [], set()
        for l in range(5):
            cf = t.get((4-l, l), sp.Integer(0))
            if cf == 0:
                ords.append(None); continue
            ords.append(ord_along(cf, z))
            n, d = sp.fraction(cf)
            d0 = sp.Poly(sp.expand(d).subs(z, 0), h)
            if d0.is_zero:
                bad.add('pole along E')
            else:
                bad |= set(sp.roots(d0).keys()) if d0.degree() > 0 else set()
        e0 = sp.factor(sp.cancel(t[(4, 0)]).subs(z, 0)) if (4, 0) in t else 0
        print(f"       {name} chart {chart}: orders in z of coeff of dz^(4-l) dh^l: {ords}; "
              f"points h of E where a reduced denominator vanishes: {sorted(bad, key=str) if bad else 'none'}")
        print(f"            coefficient of dz^4 on E (z=0): {e0}")
        chk(f"{name} chart {chart}: regular at EVERY point of the exceptional line of the chart, orders 0..4",
            not bad and ords == [0, 1, 2, 3, 4])
print("# matches" if OK else "# DIFFERS")
