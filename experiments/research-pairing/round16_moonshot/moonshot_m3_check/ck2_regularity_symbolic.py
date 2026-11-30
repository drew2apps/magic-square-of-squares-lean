"""Written by an AI model, not read by a person.

CK3-2: regularity of omega_4 (and the behaviour of omega_3, and of two negative controls) on the minimal
resolution of V, checked directly in local coordinates UPSTAIRS (square roots of cells), exact polynomial
arithmetic over Q (PARI through cypari2; the 3x3 linear solves and one identity by sympy).  It does not use the
local criteria of section 10.1 of the reviewed report and imports nothing from the reviewed folder; the formulas
of omega_3, omega_4 are re-typed from section 10.4.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_check/ck2_regularity_symbolic.py

Step 0 (homogeneous form).  With w0 = al*dbe - be*dal, w1 = be*dE - E*dbe, w2 = E*dal - al*dE (the 2x2 minors of
(point, differential); they scale by lambda^2 under (E,al,be) -> lambda*(E,al,be), lambda any function):
    omega_4 = N4(w; E,al,be) / (E^2 * P8),   omega_3 = N3(w; E,al,be) * sqrt(P4) / (E * P8),
P8 = product of the eight cells other than the centre, P4 = product of the four corner cells,
    N4 = E^2 w0^4 - al^2 w1^4 - be^2 w2^4 - 3(al^2+be^2) w1^2 w2^2 - 4 al be w1 w2 (w1^2+w2^2) + 3 E^2 w1^2 w2^2,
    N3 = E w0^3 + al w1^3 + be w2^3.
The script checks that in the chart E = 1 these are the formulas of the report, so that the tensors can be
evaluated with ANY polynomial lift (E, al, be)(x1, x2): numerators and denominators are then polynomials and no
gcd of rational functions is needed.

Part A (smooth locus).  For two cells c1, c2 and a third cell c3 not concurrent with them, X1 = x_c1/x_c3 and
X2 = x_c2/x_c3 are local coordinates on V at every point with x_c3 != 0 where no cell other than c1, c2
vanishes; the lift is l_c1 = X1^2, l_c2 = X2^2, l_c3 = 1.  The denominator is X1^e1 * X2^e2 * (cells that do
not vanish identically on X1 = 0 or X2 = 0).  Order of a coefficient along X1 = 0: its X1-adic valuation minus e1.
All 36 pairs: general points of each of the nine ramification curves (including the centre line E = 0, the line
at infinity of the chart E = 1), and the points over the 12 double points (where no other cell vanishes, so
"no pole along X1 = 0 and X2 = 0" is regularity at the origin).

Part B (nodes).  At a triple point with cells c1, cm, c2 (cm the middle index, l_cm = (l_c1 + l_c2)/2) and a
cell c4 not through it: Z_k = x_ck/x_c4, parametrised by Z_1 = s^2 - t^2 - 2st, Z_2 = s^2 - t^2 + 2st,
Z_m = s^2 + t^2 ((s,t) modulo +-1; the three forms span the quadratic forms, so this is the cone C^2/+-1).
Lift: l_c1 = Z_1^2, l_c2 = Z_2^2, l_c4 = 1.  Minimal resolution: blow-up of the (s,t)-plane modulo +-1, charts
(z, h): s = zt, t = zt*h, z = zt^2 (chart 1) and t = zt, s = zt*h (chart 2); ds, dt are expressed through
dzt = dz/(2 zt) and dh.  In chart 1, Z_k = zt^2 * q_k(h) with q_1 = 1 - 2h - h^2, q_2 = 1 + 2h - h^2,
q_m = 1 + h^2, and the denominator is zt^e * q_1^e1 q_2^e2 q_m^em * (a polynomial that is a non-zero constant
on zt = 0).  For the coefficient of dz^k dh^(m-k): order along the exceptional curve = (valuation in zt of the
numerator - k - e)/2, and order along the strict transform of each of the three ramification curves =
valuation in q_i - e_i.  All non-negative in both charts <=> regular at every point of the exceptional curve.
"""
import itertools
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import sympy as sp
import cypari2

pari = cypari2.Pari()
pari.allocatemem(10**9, silent=True)
pari("d1;d2;zt;h;s;t;X1;X2")            # variable priorities: differentials first
pari("N4(E,A,B,w0,w1,w2)=E^2*w0^4-A^2*w1^4-B^2*w2^4-3*(A^2+B^2)*w1^2*w2^2-4*A*B*w1*w2*(w1^2+w2^2)+3*E^2*w1^2*w2^2")
pari("N3(E,A,B,w0,w1,w2)=E*w0^3+A*w1^3+B*w2^3")
pari("NC(E,A,B,w0,w1,w2)=E^2*w1^4")       # control: db^4/D = E^2 w1^4/(E^2 P8)
# differential of a polynomial f(x1,x2):  f_x1*d1 + f_x2*d2
pari("dd(f,x1,x2)=deriv(f,x1)*d1+deriv(f,x2)*d2")
pari("num(NN,E,A,B,x1,x2)={my(dE=dd(E,x1,x2),dA=dd(A,x1,x2),dB=dd(B,x1,x2));"
     " NN(E,A,B,A*dB-B*dA,B*dE-E*dB,E*dA-A*dE)}")
pari("coefs(T,m)=vector(m+1,k,polcoef(polcoef(T,k-1,d1),m-k+1,d2))")
pari("vv(c,p)=if(c==0,10^6,valuation(c,p))")

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
GRID_LINES = ([[(i, -1), (i, 0), (i, 1)] for i in (-1, 0, 1)] +
              [[(-1, j), (0, j), (1, j)] for j in (-1, 0, 1)] +
              [[(-1, -1), (0, 0), (1, 1)], [(-1, 1), (0, 0), (1, -1)]])
CORNERS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
CENTRE = (0, 0)
ok = True

# ---------------------------------------------------------------- Step 0
a, b, da, db = sp.symbols('a b da db')
u0 = a * db - b * da
Q4 = (u0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2
      + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2)
Q3 = u0**3 - a * db**3 + b * da**3
w0, w1, w2 = u0, -db, da                 # chart E = 1, dE = 0
N4c = (w0**4 - a**2 * w1**4 - b**2 * w2**4 - 3 * (a**2 + b**2) * w1**2 * w2**2
       - 4 * a * b * w1 * w2 * (w1**2 + w2**2) + 3 * w1**2 * w2**2)
N3c = w0**3 + a * w1**3 + b * w2**3
s0 = sp.expand(N4c - Q4) == 0 and sp.expand(N3c - Q3) == 0
print("Step 0: in the chart E = 1 the homogeneous numerators N4, N3 are the numerators of the report: %s; "
      "degrees: N4 has degree 10 = deg(E^2 P8), N3*sqrt(P4) has degree 9 = deg(E P8)" % s0)
ok &= s0


def independent(c1, c2, c3):
    return sp.Matrix([[1, c[0], c[1]] for c in (c1, c2, c3)]).det() != 0


def lift(c1, c2, c3, v1, v2, v3):
    """define in GP the polynomials EE, AA, BB with cells c1, c2, c3 equal to v1, v2, v3 (GP strings)"""
    Minv = sp.Matrix([[1, c[0], c[1]] for c in (c1, c2, c3)]).inv()
    for r, nm in enumerate(("EE", "AA", "BB")):
        pari("%s=(%s)*(%s)+(%s)*(%s)+(%s)*(%s)" % (nm, Minv[r, 0], v1, Minv[r, 1], v2, Minv[r, 2], v3))
    for c, v in ((c1, v1), (c2, v2), (c3, v3)):
        assert pari("EE+(%d)*AA+(%d)*BB-(%s)" % (c[0], c[1], v)) == 0


# tensor: (name, numerator, m, exponent of E in the denominator, half-twist cells)
TENSORS = [('omega_4', 'N4', 4, 2, None),
           ('omega_3', 'N3', 3, 1, CORNERS),
           ('control db^4/D', 'NC', 4, 2, None),
           ('control omega_4/(1-a)', 'N4', 4, 1, 'over_cell_-1_0')]   # N4/(E^2 P8 * l_(-1,0)/E)


def den_exponent(cell, eE, tw):
    """twice the order of the denominator along the curve x_cell = 0 (in powers of x_cell), minus the twist"""
    e = 0
    if cell == CENTRE:
        e += 2 * eE
    else:
        e += 2                                   # P8
    if tw == 'over_cell_-1_0' and cell == (-1, 0):
        e += 2
    if isinstance(tw, list) and cell in tw:
        e -= 1                                   # sqrt(l_cell) in the numerator
    return e


# ---------------------------------------------------------------- Part A
print("Part A: orders along X1 = 0 and X2 = 0 in the coordinates (X1, X2) = (x_c1/x_c3, x_c2/x_c3); 36 pairs")
resA = {t[0]: [] for t in TENSORS}
for c1, c2 in itertools.combinations(CELLS, 2):
    c3 = [c for c in CELLS if c not in (c1, c2) and independent(c1, c2, c)][0]
    lift(c1, c2, c3, "X1^2", "X2^2", "1")
    for name, NN, m, eE, tw in TENSORS:
        pari("co=coefs(num(%s,EE,AA,BB,X1,X2),%d)" % (NN, m))
        o1 = int(pari("vecmin(vector(#co,k,vv(co[k],X1)))")) - den_exponent(c1, eE, tw)
        o2 = int(pari("vecmin(vector(#co,k,vv(co[k],X2)))")) - den_exponent(c2, eE, tw)
        is_double = not any(c1 in g and c2 in g for g in GRID_LINES)
        resA[name].append((c1, c2, o1, o2, is_double))
for name, *_ in TENSORS:
    bad = [r for r in resA[name] if r[2] < 0 or r[3] < 0]
    per_line = {}
    for (c1, c2, o1, o2, _) in resA[name]:
        per_line.setdefault(c1, set()).add(o1)
        per_line.setdefault(c2, set()).add(o2)
    ndbl = sum(1 for r in resA[name] if r[4] and r[2] >= 0 and r[3] >= 0)
    print("  %-22s pairs with a pole along X1 = 0 or X2 = 0: %d of 36; regular at the points over %d of 12 double "
          "points" % (name, len(bad), ndbl))
    print("  %-22s order along each of the nine ramification curves (all pairs containing it): %s"
          % ('', {str(c): sorted(per_line[c]) for c in CELLS}))
A4 = all(r[2] >= 0 and r[3] >= 0 for r in resA['omega_4'])
A3 = all(r[2] >= 0 and r[3] >= 0 for r in resA['omega_3'])
ok &= A4 and A3
ok &= any(r[2] < 0 or r[3] < 0 for r in resA['control db^4/D'])
ok &= any(r[2] < 0 or r[3] < 0 for r in resA['control omega_4/(1-a)'])

# ---------------------------------------------------------------- Part B
print("Part B: the eight triple points (the 32 nodes over each are permuted by the sign changes)")
summary = {}
for name, NN, m, eE, tw in TENSORS:
    print("  %s:" % name)
    rows = []
    for g in GRID_LINES:
        c1, cm, c2 = g
        c4 = [c for c in CELLS if c not in g and independent(c1, c2, c)][0]
        pari("Z1=s^2-t^2-2*s*t; Z2=s^2-t^2+2*s*t; Zm=s^2+t^2")
        assert pari("Z1^2+Z2^2-2*Zm^2") == 0
        lift(c1, c2, c4, "Z1^2", "Z2^2", "1")
        assert pari("EE+(%d)*AA+(%d)*BB-Zm^2" % cm) == 0
        # the cells not through the point are non-zero at s = t = 0
        for c in CELLS:
            if c not in g:
                assert pari("subst(subst(EE+(%d)*AA+(%d)*BB,s,0),t,0)" % c) != 0
        pari("T=num(%s,EE,AA,BB,s,t)" % NN)
        e = {c: den_exponent(c, eE, tw) for c in g}        # exponents of Z1, Zm, Z2 in the denominator
        # (i) on the (s,t)-plane: order along Z_k = 0
        pari("co=coefs(T,%d)" % m)
        plane_orders = []
        for c, Zs in ((c1, "Z1"), (cm, "Zm"), (c2, "Z2")):
            plane_orders.append(int(pari("vecmin(vector(#co,k,vv(co[k],%s)))" % Zs)) - e[c])
        # (ii) blow-up, two charts
        etot = 2 * (e[c1] + e[cm] + e[c2])                  # power of zt in the denominator
        worst_exc, worst_str, even = 10**6, 10**6, True
        for chart in (1, 2):
            if chart == 1:
                pari("U=subst(subst(subst(subst(T,d2,h*d1+zt*d2),s,zt),t,zt*h),h,h)")
                q = {c1: "1-2*h-h^2", cm: "1+h^2", c2: "1+2*h-h^2"}
            else:
                pari("U=subst(subst(subst(T,d1,h*d2+zt*d1),t,zt),s,zt*h)")
                pari("U=subst(subst(U,d1,DH),d2,d1); U=subst(U,DH,d2)")      # now d1 = dzt, d2 = dh in both charts
                q = {c1: "h^2-1-2*h", cm: "h^2+1", c2: "h^2-1+2*h"}
            pari("cu=coefs(U,%d)" % m)
            for k in range(m + 1):                          # coefficient of dzt^k dh^(m-k); dzt = dz/(2 zt)
                c = pari("cu[%d]" % (k + 1))
                if c == 0:
                    continue
                v = int(pari("valuation(cu[%d],zt)" % (k + 1)))
                tot = v - k - etot
                even &= (tot % 2 == 0)
                worst_exc = min(worst_exc, tot // 2 if tot % 2 == 0 else (tot - 1) // 2)
                for cc in g:
                    worst_str = min(worst_str, int(pari("valuation(cu[%d],%s)" % (k + 1, q[cc]))) - e[cc])
        rows.append((c1, cm, c2, min(plane_orders), even, worst_exc, worst_str))
        print("    cells %s, %s, %s: order along the three curves on the (s,t)-plane >= %d; integer orders in z: %s; "
              "order along the exceptional curve: %d; order along the strict transforms of the three ramification "
              "curves, on the blow-up: >= %d" % (c1, cm, c2, min(plane_orders), even, worst_exc, worst_str))
    summary[name] = rows
r4 = summary['omega_4']
n4 = sum(1 for r in r4 if r[3] >= 0 and r[4] and r[5] >= 0 and r[6] >= 0)
ok &= (n4 == 8)
r3 = summary['omega_3']
poles3 = [(r[0], r[1], r[2]) for r in r3 if r[5] < 0]
print("omega_3: poles along the exceptional curves over the triple points of the cells", poles3, "of orders",
      [-r[5] for r in r3 if r[5] < 0], "; orders at all eight:", [r[5] for r in r3])
ok &= (sorted(-r[5] for r in r3 if r[5] < 0) == [1, 1])
ok &= all(any(r[5] < 0 or r[6] < 0 for r in summary[n]) for n in ('control db^4/D', 'control omega_4/(1-a)'))
print("omega_4: orders along the exceptional curves at the eight triple points:", [r[5] for r in r4])
print("omega_4: no pole along %d of 9 ramification curves; regular at the points over %d of 12 double points; "
      "regular along the whole exceptional curve (two charts) over %d of 8 triple points"
      % (sum(1 for c in CELLS if all((o1 >= 0 or c != c1) and (o2 >= 0 or c != c2)
                                     for (c1, c2, o1, o2, _) in resA['omega_4'])),
         sum(1 for r in resA['omega_4'] if r[4] and r[2] >= 0 and r[3] >= 0), n4))
print("# matches" if ok else "# DIFFERS")
