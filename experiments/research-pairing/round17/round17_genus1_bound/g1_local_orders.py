"""Written by an AI model, not read by a person.

G1 (round 17), script 1: the divisor of omega_4 restricted to plane curves, type by type.

Run from the repository root:  python3 -I experiments/research-pairing/round17_genus1_bound/g1_local_orders.py
Needs sympy only.  Deterministic (no random numbers: fixed integer coefficients).  About 2 to 4 minutes.

For a rational plane curve given by polynomials (E, al, be)(tau), omega_4 restricted to it is R(tau) dtau^4 with
R = Q(a', b')/D (chart E = 1, a = al/E, b = be/E; closed form of MOONSHOT_M3 10.4).  The script computes the order
o_x of R dtau^4 at every point of the curve on a cell line and the number Z of zeros elsewhere (with
multiplicity), and compares with the table of GENUS1_BOUND.md G1-2:
    transversal crossing of one line (any of the nine)        o = -1
    simple tangency at a point of one line (generic)          o =  0
    smooth passage (1,1) through a double point               o = -2
    smooth passage (1,1,1) through a triple point             o = -2
    cuspidal passage (2,2) / (2,2,2) (generic)                o =  0
    smooth branch tangent to one line at a double point (2,1) o = -1   (ramified upstairs, a zero there)
    contact mu >= 3 with one line at a simple point (generic) o =  0   (mu odd: ramified upstairs, a zero there)
    cusp off the lines                                        o = +4
and with the global identity  sum of all orders = -8  (which holds for every rational curve: it is the degree
of the fourth power of the canonical bundle of P^1).  It also checks the first integral: with p = b'/a',
u = a p - b, F = p (p^2 - u^2)/(u^2 - 1):  dF/dtau = -p' Q(a', b') / (a'^4 (u^2 - 1)^2), and deg F against
3 d* - (number of tangent cell lines), and Riemann-Hurwitz for F.
Last line: '# matches' or '# DIFFERS'.
"""
import sys
from sympy import symbols, Rational, cancel, together, fraction, factor_list, Poly, degree, diff, simplify, expand, gcd, QQ, limit, S

tau = symbols('tau')
A, B, dA, dB = symbols('A B dA dB')

def Qform(a, b, da, db):
    u0 = a*db - b*da
    return (u0**4 - a**2*db**4 - b**2*da**4 - 3*(a**2 + b**2)*da**2*db**2
            + 4*a*b*da*db*(da**2 + db**2) + 3*da**2*db**2)

def Dform(a, b):
    return (1 - a**2)*(1 - b**2)*(1 - (a - b)**2)*(1 - (a + b)**2)

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
print("Written by an AI model, not read by a person.")
ok = True
def check(name, cond):
    global ok
    if not cond:
        ok = False
    print(f"   [{'ok' if cond else 'FAIL'}] {name}")

def ordpoly(f, g):
    """multiplicity of the irreducible polynomial g in the polynomial f (both in tau)"""
    f = Poly(f, tau, domain=QQ); g = Poly(g, tau, domain=QQ)
    k = 0
    while True:
        q, r = f.div(g)
        if r.is_zero:
            f = q; k += 1
        else:
            return k

def analyse(name, E, al, be, expect=None):
    """E, al, be polynomials in tau, tau = infinity must be a general point (not on a cell line)."""
    d = max(degree(E, tau), degree(al, tau), degree(be, tau))
    a = al/E; b = be/E
    R = cancel(together(Qform(a, b, diff(a, tau), diff(b, tau))/Dform(a, b)))
    num, den = fraction(R)
    num = Poly(num, tau, domain=QQ); den = Poly(den, tau, domain=QQ)
    ord_inf = den.degree() - num.degree() - 8
    # points on the cell lines
    cellpol = {c: Poly(expand(E + c[0]*al + c[1]*be), tau, domain=QQ) for c in CELLS}
    irr = {}
    for c, P in cellpol.items():
        for g, k in P.factor_list()[1]:
            irr.setdefault(g.monic(), {})[c] = k
    rows = []
    total = ord_inf
    numrest = num
    for g, cont in irr.items():
        o = ordpoly(num, g) - ordpoly(den, g)
        for _ in range(ordpoly(num, g)):
            numrest = numrest.div(g)[0]
        pattern = tuple(sorted(cont.values(), reverse=True))
        centre = (0, 0) in cont
        rows.append((pattern, centre, o, g.degree()))
        total += o*g.degree()
    Z = numrest.degree()
    total += Z
    # every pole must be on the cell lines
    denrest = den
    for g in irr:
        for _ in range(ordpoly(den, g)):
            denrest = denrest.div(g)[0]
    summary = {}
    for pattern, centre, o, dg in rows:
        key = (pattern, 'centre line among them' if centre else 'no centre line', o)
        summary[key] = summary.get(key, 0) + dg
    print(f"{name}: plane degree {d}")
    for key in sorted(summary):
        print(f"   contacts {key[0]} ({key[1]}): order {key[2]} at {summary[key]} point(s)")
    print(f"   zeros off the cell lines (with multiplicity): Z = {Z}; order at tau = infinity: {ord_inf}; sum of all orders: {total}")
    check("no pole off the cell lines", denrest.degree() == 0)
    check("sum of orders = -8", total == -8)
    if expect is not None:
        for k, v in expect.items():
            if k == 'Z':
                check(f"Z = {v}", Z == v)
            else:
                got = sorted(o for (pattern, centre, o, dg) in rows if pattern == k for _ in range(dg))
                check(f"orders at contacts {k}: all in {sorted(set(v))}, at {len(got)} point(s)", len(got) > 0 and set(got) == set(v))
    return a, b, d

def first_integral(name, a, b, dstar, ntangent, expect_deg):
    p = cancel(diff(b, tau)/diff(a, tau)); u = cancel(a*p - b)
    F = cancel(p*(p**2 - u**2)/(u**2 - 1))
    lhs = cancel(diff(F, tau) + diff(p, tau)*Qform(a, b, diff(a, tau), diff(b, tau))/(diff(a, tau)**4*(u**2 - 1)**2))
    num, den = fraction(F)
    N = max(Poly(num, tau).degree(), Poly(den, tau).degree())
    print(f"   first integral on {name}: dF/dtau = -p' Q(a',b')/(a'^4 (u^2-1)^2): {lhs == 0}; deg F = {N}; "
          f"3 d* - (tangent cell lines) = {3*dstar - ntangent}; ramification 2N - 2 = {2*N - 2}")
    check("identity for dF", lhs == 0)
    check(f"deg F = {expect_deg}", N == expect_deg)
    return N

print("1. homogeneous form: omega_4 = N_4(w)/(E^2 P_8), w = x cross dx (so the numerator is a section of Sym^4 Omega(10))")
E_, al_, be_, dE_, dal_, dbe_ = symbols('E al be dE dal dbe')
w0 = al_*dbe_ - be_*dal_; w1 = be_*dE_ - E_*dbe_; w2 = E_*dal_ - al_*dE_
N4 = (E_**2*w0**4 - al_**2*w1**4 - be_**2*w2**4 - 3*(al_**2 + be_**2)*w1**2*w2**2
      - 4*al_*be_*w1*w2*(w1**2 + w2**2) + 3*E_**2*w1**2*w2**2)   # db = -w1/E^2, da = w2/E^2, u0 = w0/E^2
P8 = 1
for (i, j) in CELLS:
    if (i, j) != (0, 0):
        P8 = P8*(E_ + i*al_ + j*be_)
a_ = al_/E_; b_ = be_/E_
da_ = (E_*dal_ - al_*dE_)/E_**2; db_ = (E_*dbe_ - be_*dE_)/E_**2
lhs = cancel(Qform(a_, b_, da_, db_)/Dform(a_, b_) - N4/(E_**2*P8))
check("chart formula = N_4/(E^2 P_8)", lhs == 0)
# is N_4 divisible by E as a tensor?  (w0, w1, w2 satisfy E w0 + al w1 + be w2 = 0.)  On E = 0 with dE = 0 the numerator vanishes:
check("N_4 vanishes on the centre line E = 0 restricted to its own tangent direction", expand(N4.subs({E_: 0, dE_: 0})) == 0)

print("2. the centre line (the 16 known curves of genus 1): chart al = 1, e = E/al, c = be/al, restricted to e = 0")
e, c, de, dc = symbols('e c de dc')
aa = 1/e; bb = c/e
daa = -de/e**2; dbb = dc/e - c*de/e**2
W = cancel(together(Qform(aa, bb, daa, dbb)/Dform(aa, bb)))
Wc = cancel(cancel(W.subs(de, 0)).subs(e, 0)/dc**4)
print(f"   omega_4 on E = 0: ({Wc}) dc^4")
check("equals dc^4/(c^2 (c^2-1)^2)", cancel(Wc - 1/(c**2*(c**2 - 1)**2)) == 0)
print("   orders: -2 at c = 0, 1, -1 and at c = infinity (4 - 8 + ... : numerator degree 0, denominator degree 6, so order 6 - 8 = -2): sum -8")
print("   the four points are the triple points of the centre line; the cover (degree 8, 16 components) has e = 2 there: upstairs order 2*(-2) + 4 = 0: omega_4 has no zero on a centre curve")

print("3. the line a = b (the 32 curves of genus 5 of the non-distinct locus; E = 1 + 3 tau to move infinity off the lines)")
# param: (E, al, be) = (1 + 3 tau, tau, tau): a = b = tau/(1+3tau)
analyse("line al = be", 1 + 3*tau, tau, tau,
        expect={(1,): [-1, -1], (1, 1): [-2, -2], (1, 1, 1): [-2], 'Z': 0})
print("   branch points b = 5 (two crossings, two double points, one triple point), cover of degree 16: zeros upstairs 2 at each of the 8 points over a crossing: 32 = 4(2g-2), g = 5")

print("4. general curves (all 9d crossings transversal): Z = 9d - 8")
a2, b2, _ = analyse("conic", 1 + tau + 3*tau**2, 2 + 5*tau - tau**2, 3 - tau + 7*tau**2, expect={(1,): [-1], 'Z': 10})
first_integral("the conic", a2, b2, 2, 0, 6)
a3, b3, _ = analyse("cubic", 1 + tau + 3*tau**2 + 2*tau**3, 2 + 5*tau - tau**2 + tau**3, 5 - tau + 2*tau**2 - 4*tau**3, expect={(1,): [-1], 'Z': 19})
first_integral("the cubic", a3, b3, 4, 0, 12)
print("   (cubic: ramification of F = 22 = Z + 3 flexes; conic: 10 = Z)")
a3, b3, _ = analyse("nodal cubic through a triple point (found by accident)", 1 + tau + 3*tau**2 + 2*tau**3, 2 + 5*tau - tau**2 + tau**3, 3 - tau + 2*tau**2 - 4*tau**3, expect={(1,): [-1], (1, 1, 1): [-2], 'Z': 18})
first_integral("this cubic", a3, b3, 4, 0, 12)
print("   (ramification of F = 22 = Z + 3 flexes + 1 at the passage through the triple point, as in G1-4)")
analyse("quartic", 1 + tau + 3*tau**2 + 2*tau**3 - tau**4, 2 + 5*tau - tau**2 + tau**3 + 2*tau**4, 3 - tau + 2*tau**2 - 3*tau**3 + 5*tau**4, expect={(1,): [-1], 'Z': 28})

print("5. special passages")
# conic through the triple point (E:al:be) = (1:1:0) (cells E - al, E - al + be, E - al - be) at tau = 0
a5, b5, _ = analyse("conic through the triple point (1:1:0)", 1 + tau + 3*tau**2, 1 + 5*tau - tau**2, 3*tau - 5*tau**2,
        expect={(1, 1, 1): [-2], 'Z': 9})
first_integral("this conic", a5, b5, 2, 0, 6)
# conic through the double point (1:1:1)?  cells E-al = 0 and E-be = 0 meet at (1:1:1); E - al - be = -1 no. double point.
a6, b6, _ = analyse("conic through the double point (1:1:1)", 1 + tau + 3*tau**2, 1 + 5*tau - tau**2, 1 - 2*tau + 7*tau**2,
        expect={(1, 1): [-2], 'Z': 10})
first_integral("this conic", a6, b6, 2, 0, 6)
# conic tangent to the line a = 1 at (1, 1/3): a - 1 = tau^2 * unit
a7, b7, _ = analyse("conic tangent to E = al at the simple point (3:3:1)", 3 + 3*tau + 2*tau**2, 3 + 3*tau + 5*tau**2, 1 + 2*tau - tau**2,
        expect={(2,): [0], 'Z': 8})
first_integral("this conic", a7, b7, 2, 1, 5)
# conic tangent to the centre line: E = tau^2 * unit at a simple point of E = 0
analyse("conic tangent to the centre line at the simple point (0:1:3)", tau**2, 1 + tau + 2*tau**2, 3 - 2*tau + 5*tau**2,
        expect={(2,): [0], 'Z': 8})
# polynomial curves with a prescribed branch at tau = 0 (they meet the centre line only at tau = infinity; shift by a Moebius map to keep infinity general)
def poly_curve(name, a_expr, b_expr, expect):
    # a, b polynomials in tau of degree <= 3; reparametrise tau = s/(1+2s) and clear denominators
    s = tau
    sub = s/(1 + 2*s)
    aa = together(a_expr.subs(tau, sub)); bb = together(b_expr.subs(tau, sub))
    Ecl = (1 + 2*s)**3
    return analyse(name, Ecl, expand(cancel(aa*Ecl)), expand(cancel(bb*Ecl)), expect=expect)
half = Rational(1, 2)
poly_curve("cubic with a cusp (2,2) at the double point (1:1:1)", 1 + tau**2 + 2*tau**3, 1 + 3*tau**2 - tau**3, {(2, 2): [0]})
poly_curve("cubic with a cusp (2,2,2) at the triple point (1:1:0)", 1 + tau**2 + 2*tau**3, 3*tau**2 - tau**3, {(2, 2, 2): [0]})
poly_curve("cubic, smooth branch tangent to E = al at the double point (1:1:1): contacts (2,1)", 1 + tau**2 + 2*tau**3, 1 + tau + 3*tau**2 - tau**3, {(2, 1): [-1]})
poly_curve("cubic, smooth branch tangent to E = al at the triple point (1:1:0): contacts (2,1,1)", 1 + tau**2 + 2*tau**3, tau + 3*tau**2 - tau**3, {(2, 1, 1): [-2]})
poly_curve("cubic with a flex tangent E = al at the simple point (3:3:1): contact 3", 1 + tau**3, Rational(1, 3) + tau + 3*tau**2 - tau**3, {(3,): [0]})
poly_curve("cubic with a cusp at the simple point (3:3:1) of E = al, cuspidal tangent transversal: contact 2", 1 + tau**2 + tau**3, Rational(1, 3) + 3*tau**2 - tau**3, {(2,): [2]})
# cusp off the lines
aC = Rational(1, 3) + tau**2 + 2*tau**3; bC = Rational(1, 5) + 3*tau**2 - tau**3
s_sub = tau/(1 + 2*tau)
RC = cancel(together(Qform(aC, bC, diff(aC, tau), diff(bC, tau))/Dform(aC, bC)))
numC, denC = fraction(RC)
oC = ordpoly(numC, tau) - ordpoly(denC, tau)
print(f"cubic with a cusp at the point (1/3, 1/5) off the cell lines: order of omega_4 at the cusp = {oC}")
check("order 4 at a cusp off the lines", oC == 4)

print("6. numerical types: for every degree the conditions are consistent with Bezout on the nine lines, Pluecker and Riemann-Hurwitz for F")
allok = True
for g0 in (0, 1):
    for d in range(4, 41):
        # generic type: all tangencies simple, the 4 - 4 g0 branch points are smooth passages through special points,
        # n3 of them through triple points; no singular branch
        for n3 in (range(0, 5) if g0 == 0 else [0]):
            nb = 4 - 4*g0
            n2 = nb - n3
            rho = 3*n3 + 2*n2          # intersection units used by the branch points
            if (9*d - rho) % 2:
                continue
            tang = (9*d - rho)//2      # number of simple tangencies (when the parities on each line can be met)
            dstar = 2*d - 2 + 2*g0
            N = 3*dstar - tang
            ram = 2*N + 2*g0 - 2
            flex = 3*d + 6*g0 - 6
            # ramification of F: the flexes and the n3 triple passages (G1-3); nothing else
            if ram != flex + n3 or N < 1:
                allok = False
print(f"   degrees 4..40, g0 = 0, 1, all n3: deg F = (3d + rho)/2 - 6 + 6 g0 >= 1 and 2N + 2 g0 - 2 = flexes + n3 in every case: {allok}")
check("numerical consistency in all degrees 4..40", allok)
print("   expected dimension of the family (parameters 3d - 1 + g0, one condition per tangency and per passage): ", [(d, 3*d - 1 - (9*d - 8)//2 - 4) for d in (4, 6, 8, 10)], " for g0 = 0, four double-point passages: negative and decreasing, but never used as a proof")

print("# matches" if ok else "# DIFFERS")
