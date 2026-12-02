#!/usr/bin/env python3
# Written by an AI model (k14, run 20), not read by a person.
"""SymPy (1.14.0) checks of the certificates written by hand into LeanRank/M3K14Web.lean, M3K14Misc.lean and
M3K14Kummer.lean (K14-A, D, E, F, G, H, I of the M3-12 second Lean pass).  Development aid: the Lean kernel re-checks
every identity; this script shows where each certificate comes from and that the negative controls fail.

usage: python3 -I -B m3k14_certs.py      (exit 1 if a positive control fails or a negative control passes)
"""
import itertools
import sys

import sympy as sp

ok_all = True


def chk(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


a, b, p, u, s, t, lam, E, al, be = sp.symbols("a b p u s t lam E al be")
Dp = sp.symbols("Dp")


def gam(sig, E_, al_, be_):
    return 4 * (al_ ** 2 - sig * al_ * be_ + be_ ** 2) - 3 * E_ ** 2


F = 2 * a * p * u * (p ** 2 - 1) + (u ** 2 - 1) * (u ** 2 - 3 * p ** 2)
P_ = p * (p ** 2 - u ** 2)
S_ = u ** 2 - 1

# ---------------------------------------------------------------- K14-D
chk("D: kappa = 1  <=>  (p + 1)(u^2 - p^2 + p - 1) = (u^2 - 1) - p(p^2 - u^2)",
    sp.expand((p + 1) * (u ** 2 - p ** 2 + p - 1) - (S_ - P_)) == 0)
chk("D: kappa = -1 <=>  (p - 1)(u^2 - p^2 - p - 1) = -(u^2 - 1) - p(p^2 - u^2)",
    sp.expand((p - 1) * (u ** 2 - p ** 2 - p - 1) - (-S_ - P_)) == 0)
chk("D: kappa = 0  <=>  p (p - u)(p + u) = p(p^2 - u^2)", sp.expand(p * (p - u) * (p + u) - P_) == 0)
for sig in (1, -1):
    h1 = u ** 2 - p ** 2 + sig * p - 1
    h2 = 2 * u * a - 2 * p + sig
    # derivative of h1 with Du = a Dp
    chk(f"D: sigma={sig}: D(h1) = h2 * Dp", sp.expand(2 * u * (a * Dp) - 2 * p * Dp + sig * Dp - h2 * Dp) == 0)
    c1 = -4 * p ** 2 + 4 * sig * p + 4 * u ** 2 - 1
    # c2 from division (BP's certificate for sigma = 1, and its analogue)
    b0 = a * p - u
    G0 = sp.expand(u ** 2 * gam(sig, 1, a, b0))
    q, r = sp.div(sp.expand(G0 - c1 * h1), h2, a)
    chk(f"D: sigma={sig}: u^2 gam(a, ap - u) - c1 h1 is divisible by h2 (in a)", r == 0)
    c2 = sp.expand(q)
    print("       c1 =", c1, "\n       c2 =", c2)
    c3 = 4 * u ** 2 * (b + a * p - u - sig * a)
    lhs = u ** 2 * gam(sig, 1, a, b)
    hu_ = u - (a * p - b)
    chk(f"D: sigma={sig}: u^2 gam(1,a,b) = c1 h1 + c2 h2 + c3 (u - (ap - b))",
        sp.expand(lhs - c1 * h1 - c2 * h2 - c3 * hu_) == 0)
    # the 3 = 0 certificate for u = 0
    chk(f"D: sigma={sig}: 3 = -4 h1 + (2 p - sig) h2 at u = 0",
        sp.expand((3 - (-4 * h1 + (2 * p - sig) * h2)).subs(u, 0)) == 0)
    # negative control: the other conic is not obtained
    G_wrong = sp.expand(u ** 2 * gam(-sig, 1, a, b0))
    Gb = sp.groebner([h1, h2], a, p, u, order="lex")
    chk(f"D: sigma={sig}: negative control, u^2 gam_(-sigma) not in (h1, h2)", Gb.reduce(G_wrong)[1] != 0)
chk("D: Kc l u (-p) 1 = -(P - l S)", sp.expand(((-p) * ((-p) ** 2 - u ** 2) - lam * (1 * (1 - u ** 2))) + (P_ - lam * S_)) == 0)

# ---------------------------------------------------------------- K14-G
x0, x1, x2, d0, d1, d2, c0, c1_, c2_ = sp.symbols("x0 x1 x2 d0 d1 d2 c0 c1 c2")


def cross(x, y):
    return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])


def dot(x, y):
    return sum(i * j for i, j in zip(x, y))


X, DX, C = (x0, x1, x2), (d0, d1, d2), (c0, c1_, c2_)
W = cross(X, DX)
CW = cross(C, W)
chk("G: c x (x x dx) = (c.dx) x - (c.x) dx", all(sp.expand(CW[i] - (dot(C, DX) * X[i] - dot(C, X) * DX[i])) == 0 for i in range(3)))

# ---------------------------------------------------------------- K14-H
r = sp.symbols("r")


def Kc(l, c0, c1, c2):
    return c1 * (c1 ** 2 - c0 ** 2) - l * (c2 * (c2 ** 2 - c0 ** 2))


def conK(sg, c0, c1, c2):
    return c1 ** 2 + sg * c1 * c2 + c2 ** 2 - c0 ** 2


m_ = sp.symbols("m")
chk("H: Kc l 0 c1 c2 - Kc m 0 c1 c2 = (m - l) c2^3", sp.expand(Kc(lam, 0, c1_, c2_) - Kc(m_, 0, c1_, c2_) - (m_ - lam) * c2_ ** 3) == 0)
for sg in (1, -1):
    chk(f"H: K_{sg}: (r : 1 : {sg}) on line and conic when r^2 = 3",
        sp.expand(Kc(sg, r, 1, sg)).subs(r ** 2, 3) == 0 and sp.expand(conK(sg, r, 1, sg) - (3 - r ** 2)) == 0)
    # on the line c2 = sg c1 the conic is 3 c1^2 - c0^2
    chk(f"H: K_{sg}: conic on the line c2 = {sg} c1 is 3c1^2 - c0^2", sp.expand(conK(sg, c0, c1_, sg * c1_) - (3 * c1_ ** 2 - c0 ** 2)) == 0)
    chk(f"H: K_{sg}: Kc = (c1 - {sg} c2) conK", sp.expand(Kc(sg, c0, c1_, c2_) - (c1_ - sg * c2_) * conK(sg, c0, c1_, c2_)) == 0)
print("     cross((r,1,1), (-r,1,1)) =", cross((r, 1, 1), (-r, 1, 1)), " cross((r,1,-1),(-r,1,-1)) =", cross((r, 1, -1), (-r, 1, -1)))

# ---------------------------------------------------------------- K14-E
for sg, P0 in ((1, (2, 2, 1)), (-1, (2, 2, -1))):
    def B(x, y):
        return sp.expand(4 * (x[1] * y[1] - sg * sp.Rational(1, 2) * (x[1] * y[2] + x[2] * y[1]) + x[2] * y[2]) - 3 * x[0] * y[0])
    v = (0, s, t)
    phi = [sp.expand(B(v, v) * P0[i] - 2 * B(P0, v) * v[i]) for i in range(3)]
    print(f"     Gamma_{sg}: phi(s, t) =", phi)
    chk(f"E: Gamma_{sg}: gam(phi) = 0", sp.expand(gam(sg, *phi)) == 0)
    for c in [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]:
        f = sp.expand(phi[0] + c[0] * phi[1] + c[1] * phi[2])
        print(f"       cell {c}: {sp.factor(f)}   disc {sp.discriminant(f.subs(t, 1), s)}")
    # inverse: (2 al - 2 E : 2 be - sg... ) -- projection from P0 to the line E = 0
    inv = (sp.expand(2 * phi[1] - P0[1] * phi[0]), sp.expand(2 * phi[2] - P0[2] * phi[0]))
    print(f"       inverse (2 al - {P0[1]} E, 2 be - {P0[2]} E) at phi =", [sp.factor(q) for q in inv])
    # phi(inverse(x)) proportional to x modulo gam
    xs = (E, al, be)
    sx, tx = 2 * al - P0[1] * E, 2 * be - P0[2] * E
    back = [sp.expand(q.subs({s: sx, t: tx}, simultaneous=True)) for q in phi]
    # find lam(x) linear with back - lam x in (gam)
    G = sp.expand(gam(sg, *xs))
    lamc = sp.symbols("l0:3")
    Lx = lamc[0] * E + lamc[1] * al + lamc[2] * be
    # back_i = Lx * x_i + q_i * G: solve via remainders
    # direct: take quotient by G of (back_i * x_j - back_j * x_i): must vanish mod G
    for i, j in ((0, 1), (0, 2), (1, 2)):
        rr = sp.rem(sp.expand(back[i] * xs[j] - back[j] * xs[i]), G, al)
        chk(f"E: Gamma_{sg}: phi(inverse(x)) x x = 0 modulo gam (components {i},{j})", sp.expand(rr) == 0)

# ---------------------------------------------------------------- K14-A (Lucas)
m = sp.symbols("m0:9")
M = [[m[0], m[1], m[2]], [m[3], m[4], m[5]], [m[6], m[7], m[8]]]
Ssym = sp.symbols("S")
names = ["r0", "r1", "r2", "c0", "c1", "c2", "d1", "d2"]
eqs = [M[i][0] + M[i][1] + M[i][2] - Ssym for i in range(3)] + [M[0][j] + M[1][j] + M[2][j] - Ssym for j in range(3)] + \
      [M[0][0] + M[1][1] + M[2][2] - Ssym, M[0][2] + M[1][1] + M[2][0] - Ssym]
chk("A: S - 3 m11 = r0 + r2 - c1 - d1 - d2", sp.expand((Ssym - 3 * m[4]) - (eqs[0] + eqs[2] - eqs[4] - eqs[6] - eqs[7])) == 0)
Ec, alc, bec = m[4], m[0] - m[4], m[2] - m[4]
luc = [[Ec + alc, Ec - alc - bec, Ec + bec], [Ec - alc + bec, Ec, Ec + alc - bec], [Ec - bec, Ec + alc + bec, Ec - alc]]
cs = sp.symbols("k0:8")
for i in range(3):
    for j in range(3):
        target = sp.expand(M[i][j] - luc[i][j])
        expr = sum(cs[k] * eqs[k] for k in range(8))
        sol = sp.solve(sp.Poly(sp.expand(expr - target), *m, Ssym).coeffs(), cs, dict=True)
        if not sol:
            chk(f"A: entry ({i},{j}) certificate exists", False)
            continue
        sol = sol[0]
        coef = [sp.sympify(sol.get(cs[k], 0)).subs({c: 0 for c in cs}) for k in range(8)]
        chk(f"A: entry ({i},{j}): m - lucas = " + " + ".join(f"({coef[k]})*{names[k]}" for k in range(8) if coef[k] != 0),
            sp.expand(sum(coef[k] * eqs[k] for k in range(8)) - target) == 0)

# ---------------------------------------------------------------- K14-F (Kummer kernel counts, plain Python)
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def idx(c):
    return 3 * (c[0] + 1) + (c[1] + 1)


def mask(S):
    r_ = 0
    for c in S:
        r_ |= 1 << idx(c)
    return r_


def kerN(U, vs):
    return sum(1 for T in range(512) if T & U == T and bin(T).count("1") % 2 == 0 and all(bin(T & v).count("1") % 2 == 0 for v in vs))


rowsL = {
    "alpha0": [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]],
    "beta0": [[(-1, -1), (-1, 0), (-1, 1)], [(1, -1), (1, 0), (1, 1)], [(0, -1), (0, 0), (0, 1)]],
    "sqrt3_pp": [[(-1, -1), (0, 0), (1, 1)], [(-1, 0)], [(-1, 1)], [(0, -1)], [(0, 1)], [(1, -1)], [(1, 0)]],
    "sqrt3_pm": [[(-1, -1)], [(-1, 0)], [(-1, 1), (0, 0), (1, -1)], [(0, -1)], [(0, 1)], [(1, 0)], [(1, 1)]],
    "gamma+": [[c] for c in [(-1, -1), (0, 0), (1, 1)] for _ in range(2)],
    "gamma-": [[c] for c in [(-1, 1), (0, 0), (1, -1)] for _ in range(2)],
}
want = {"alpha0": 2, "beta0": 2, "sqrt3_pp": 6, "sqrt3_pm": 6, "gamma+": 3, "gamma-": 3}
for k_, S in rowsL.items():
    n = kerN(511, [mask(x) for x in S])
    chk(f"F: row {k_}: kernel {n} = 2^(8 - {want[k_]})", n == 2 ** (8 - want[k_]))
bad = [[c] for c in [(-1, -1), (0, 0)] for _ in range(2)]
chk("F: negative control, Gamma+ without the cell (1,1): kernel 64, not 32", kerN(511, [mask(x) for x in bad]) == 64)
print("all controls as expected" if ok_all else "SOME CONTROL FAILED")
sys.exit(0 if ok_all else 1)
