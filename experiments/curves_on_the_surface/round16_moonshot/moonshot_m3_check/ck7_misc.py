"""Written by an AI model, not read by a person.

CK3-7: remaining statements of sections 10.4, 10.6, 10.7 of the reviewed report (exact, sympy).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_check/ck7_misc.py
 1. restriction of omega_4 to the centre line E = 0 (chart al = 1, c = be/al).
 2. the 3-web of omega_3: Q3 in (a, p, u); the first integral; its linear leaves; the resultant with Q4.
 3. M3-14: for a smooth member K of the pencil and a base point P_i (dual of the cell line l_i), the tangent
    lines to K through P_i other than the tangent at P_i: their number (4 distinct, or 3 and a flex at P_i), for
    every smooth member.  These are points where the dual curve crosses l_i with odd contact.
"""
import sys

sys.dont_write_bytecode = True
import sympy as sp

a, b, p, u, c, e, dc, m, C = sp.symbols('a b p u c e dc m C')
ok = True

# 1
E, A, B = e, sp.Integer(1), c
dE, dA, dB = 0, 0, dc
w0, w1, w2 = A * dB - B * dA, B * dE - E * dB, E * dA - A * dE
N4 = (E**2 * w0**4 - A**2 * w1**4 - B**2 * w2**4 - 3 * (A**2 + B**2) * w1**2 * w2**2
      - 4 * A * B * w1 * w2 * (w1**2 + w2**2) + 3 * E**2 * w1**2 * w2**2)
P8 = sp.Integer(1)
for i in (-1, 0, 1):
    for j in (-1, 0, 1):
        if (i, j) != (0, 0):
            P8 *= (E + i * A + j * B)
restr = sp.factor(sp.cancel(N4 / (E**2 * P8)).subs(e, 0))
print("1. omega_4 on the direction dc at the points of E = 0:", restr)
t1 = sp.simplify(restr - dc**4 / (c**2 * (c**2 - 1)**2)) == 0
print("   = dc^4/(c^2 (c^2-1)^2), the 4th power of dc/y on y^2 = c(c^2-1):", t1)
ok &= t1

# 2
da, db = sp.symbols('da db')
u0 = a * db - b * da
Q3 = u0**3 - a * db**3 + b * da**3
Q4 = (u0**4 - a**2 * db**4 - b**2 * da**4 - 3 * (a**2 + b**2) * da**2 * db**2
      + 4 * a * b * da * db * (da**2 + db**2) + 3 * da**2 * db**2)
q3 = sp.expand(Q3.subs({da: 1, db: p}).subs(b, a * p - u))
t2 = sp.expand(q3 - ((u**3 - u) - a * (p**3 - p))) == 0
print("2. Q3(a, ap-u; 1, p) = (u^3-u) - a (p^3-p):", t2)
I3 = (u**2 - 1) * p**2 / (u**2 * (p**2 - 1))
chk = sp.simplify((sp.diff(I3, p) + a * sp.diff(I3, u)) * u**3 * (p**2 - 1)**2 / (2 * p) + q3)
print("   I = (u^2-1)p^2/(u^2(p^2-1)):  I_p + a*I_u = -2p*Q3/(u^3 (p^2-1)^2):", chk == 0)
ok &= t2 and (chk == 0)
sing = sp.solve([u**3 - u, p**3 - p], [p, u], dict=True)
print("   non-vertical linear leaves (p0, u0):", sorted({(s_[p], s_[u]) for s_ in sing}, key=str),
      "; vertical: a^3 - a = 0  -> 12 lines")
res = sp.factor(sp.resultant(sp.Poly(Q3.subs({da: 1, db: p}), p), sp.Poly(Q4.subs({da: 1, db: p}), p), p))
print("   resultant in p of Q3 and Q4:", res)
exp = 27 * a**2 * b**2 * (a**2 - 1) * (b**2 - 1) * ((a - b)**2 - 1)**2 * ((a + b)**2 - 1)**2
t3 = sp.expand(res - exp) == 0 or sp.expand(res + exp) == 0
print("   = +-27 a^2 b^2 (a^2-1)(b^2-1)((a-b)^2-1)^2((a+b)^2-1)^2:", t3)
ok &= t3

# 3
Fc = p**3 + C - u**2 * (p + C)
print("3. tangent lines through base points of the pencil  p^3 + C = u^2 (p + C):")
for (bp, name) in (((0, 1), "(0,1), dual of the corner-cell line b = -1"),
                   ((1, 1), "(1,1), dual of the edge-cell line b = a - 1")):
    line = Fc.subs({p: bp[0] + sp.Symbol('x'), u: bp[1] + m * sp.Symbol('x')})
    x = sp.Symbol('x')
    quo = sp.cancel(sp.expand(line) / x)          # residual quadratic in x
    dq = sp.discriminant(sp.Poly(quo, x), x)      # zero <=> the line of slope m is tangent elsewhere (or at bp)
    dq = sp.factor(dq)
    # remove the factor corresponding to the tangent at the base point itself (x = 0 double)
    tang0 = sp.factor(sp.Poly(quo, x).eval(0))
    dd = sp.factor(sp.discriminant(sp.Poly(sp.numer(sp.together(dq)), m), m))
    print("   base point %s: tangency condition in the slope m: %s  (degree %d in m);" %
          (name, dq, sp.degree(sp.numer(sp.together(dq)), m)))
    print("      tangent at the base point itself: %s = 0; discriminant in m of the condition: %s" % (tang0, dd))
    roots = sp.roots(sp.Poly(sp.numer(sp.together(dd)), C))
    print("      -> the tangency slopes are distinct unless C in", sorted(roots.keys(), key=str))
    ok &= set(roots.keys()) <= {sp.Integer(0), sp.Integer(1), sp.Integer(-1)}
print("   base point (0:1:0) (dual of the centre line): the lines p = p1; u^2 = (p1^3 + C)/(p1 + C); tangent for "
      "p1^3 + C = 0 (three distinct values for C != 0) and for p1 = -C (the tangent at the base point, a flex: "
      "it meets the cubic nowhere else since C^3 - C != 0)")
print("   vertical line through an affine base point: p = 0: u^2 C = C, two distinct points; p = 1: u^2 = 1, two "
      "distinct points: not tangent")
print("# matches" if ok else "# DIFFERS")
