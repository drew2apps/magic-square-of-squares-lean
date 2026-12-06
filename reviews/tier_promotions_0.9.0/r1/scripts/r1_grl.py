"""r1_grl.py -- reviewer's independent recomputation of the generic-rank lower bounds (separate AI review, Claude).
Own atom models (same recipe as Lemma F, own code, PARI), own transformation to Weierstrass form (a Cassels-type
map, verified as an identity over Q(r)(z)[Y]/(Y^2 - Q(z))), PARI group law.  Non-torsion of P1 - P0 at r0 is decided by
n*P != O for n = 1..12 (Mazur), cross-checked by PARI ellorder and ellheight."""
import sys, itertools
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
G = pari
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg, flush=True); ok = ok and bool(c)
G("t; s; r; z; Yv; U;")
G("F0 = r^2 + t^2; F8 = 1 + r^2*t^2; FL = (r+1)^2*(t-1)^2 + (r-1)^2*(t+1)^2; FU = (r-1)^2*(t-1)^2 + (r+1)^2*(t+1)^2; F4 = 2*(r^2+1)*(t^2+1);")
FORMS = {'0': G("F0"), '8': G("F8"), 'L': G("FL"), 'U': G("FU"), '4': G("F4")}
X, T, Sv, Rv = G("x"), G("t"), G("s"), G("r")
def evensub(f, v):
    g = pari.substpol(f, v**2, X); assert pari.subst(g, X, v**2) == f; return g
def tauform(f, D):
    q = pari.simplify(pari.subst(f, T, (1 + Sv) / (1 - Sv)) * (1 - Sv)**D); assert pari.subst(q, Sv, -Sv) == q; return q
def piece(c):
    f = G(1)
    for j in c: f *= FORMS[j]
    return f
MODEL = {
 "0L": pari.subst(piece("0L"), T, X), "04": pari.subst(piece("04"), T, X), "L4": pari.subst(piece("L4"), T, X),
 "08": pari.subst(piece("08"), T, X),
 "0LU/s": evensub(piece("0LU"), T), "8LU/s": evensub(piece("8LU"), T),
 "08L/t": evensub(tauform(piece("08L"), 6), Sv), "08U/t": evensub(tauform(piece("08U"), 6), Sv),
 "08LU/s": evensub(piece("08LU"), T),
 "0LU4/s": evensub(piece("0LU4"), T), "08L4/t": evensub(tauform(piece("08L4"), 8), Sv),
}
h = evensub(tauform(pari.subst(X * evensub(piece("08LU"), T), X, T), 6), Sv)
MODEL["08LU/si/t"] = h; MODEL["08LU/si/ti"] = X * h

# (class, atom, P0, P1): a point is a GP expression for x, or "inf" (point at infinity: cubic model, or the
# square-leading-coefficient quartic's point at infinity with Y/x^2 -> +sqrt(lc))
ROWS = [("E_0L", "0L", "r", "(r+1)/(r-1)"), ("E_04", "04", "1", "r"), ("E_L4", "L4", "0", "1/r"),
        ("E_1", "0LU/s", "inf", "0"), ("E_2", "8LU/s", "inf", "0"), ("E_t1", "08L/t", "inf", "0"), ("E_t2", "08U/t", "inf", "0"),
        ("E(08LU)", "08LU/s", "-r^2", "0"), ("E_a", "08LU/si/t", "inf", "0"), ("E_b", "08LU/si/ti", "0", "inf"),
        ("E(LU04)", "0LU4/s", "-r^2", "1"), ("E(08L4)", "08L4/t", "-1", "1")]
CONTROL = ("E_08 (control)", "08", "0", "1")

def sqrt_rf(q):
    """square root of a square in Q(r), as a rational function; None if not a square"""
    q = pari.simplify(q)
    n, d = pari.numerator(q), pari.denominator(q)
    sn, sd = G(0), G(0)
    okn = pari.issquare(n * d)
    if not okn: return None
    return pari.simplify(G.sqrtint(1) * 0 + pari.issquare(n * d, 1)[1] / d) if False else None

def rf_sqrt(q):
    q = pari.simplify(q)
    n, d = pari.numerator(q), pari.denominator(q)
    res = pari("(v) -> my(s); if(issquare(v, &s), s, 0)")(n * d)
    if res == 0 and n != 0: return None
    return pari.simplify(res / d)

def weierstrass(q, P0, P1, s0=1, s1=1):
    """returns (a2, a4, a6, X1, Y1) over Q(r): E: Y^2 = X^3 + a2 X^2 + a4 X + a6, P0 -> O, P1 -> (X1, Y1); plus a flag
    that the defining identity was verified"""
    dq = int(pari.poldegree(q, X))
    lc = pari.pollead(q, X)
    if P0 == "inf":
        assert dq == 3
        A, B, C, D = [pari.polcoef(q, k, X) for k in (3, 2, 1, 0)]
        x1 = G(P1); y1 = s1 * rf_sqrt(pari.subst(q, X, x1)); assert y1 is not None
        return (B, A * C, A * A * D, A * x1, A * y1, "cubic, P0 = oo: (X, Y) = (A x, A y)")
    x0 = G(P0); q0 = pari.simplify(pari.subst(q, X, x0))
    Qz = pari.simplify(G("z")**4 * pari.subst(q, X, x0 + 1 / G("z")))
    assert pari.type(pari.denominator(Qz)) != "t_POL" or pari.poldegree(pari.denominator(Qz), G("z")) == 0
    if P1 == "inf":
        z1 = G(0); y1z = rf_sqrt(lc); assert y1z is not None; Y1 = s1 * y1z
    else:
        x1 = G(P1); y1 = s1 * rf_sqrt(pari.subst(q, X, x1)); assert y1 is not None
        z1 = 1 / (x1 - x0); Y1 = y1 * z1**2
    if q0 == 0:   # P0 a root: Y^2 = Qz cubic in z, P0 at z = oo
        assert pari.poldegree(Qz, G("z")) == 3
        A, B, C, D = [pari.polcoef(Qz, k, G("z")) for k in (3, 2, 1, 0)]
        return (B, A * C, A * A * D, A * z1, A * Y1, "P0 a root: z = 1/(x - x0), Y = y z^2, then (A z, A Y)")
    c = s0 * rf_sqrt(q0); assert c is not None
    b, d, e, f = [pari.polcoef(Qz, k, G("z")) for k in (3, 2, 1, 0)]
    assert pari.simplify(pari.polcoef(Qz, 4, G("z")) - c**2) == 0
    beta = b / (2 * c)
    Uv, Wv = G("Yv") + c * G("z")**2 + beta * G("z"), None
    Kexpr = lambda u: (2 * beta * u + e)**2 - 4 * (2 * c * u + d - beta**2) * (f - u**2)
    Wv = 2 * (2 * c * Uv + d - beta**2) * G("z") + (2 * beta * Uv + e)
    # identity check: W^2 - K(U) == 0 modulo Yv^2 - Qz
    diff = pari.simplify(Wv**2 - Kexpr(Uv))
    diff = pari.substpol(pari.lift(pari.Mod(diff, G("Yv")**2 - Qz)), G("Yv"), G("Yv"))
    ident = pari.simplify(pari.lift(pari.Mod(pari.simplify(Wv**2 - Kexpr(Uv)), G("Yv")**2 - Qz))) == 0
    assert ident, "Cassels map identity failed"
    # inverse composes to identity
    zz = (Wv - (2 * beta * Uv + e)) / (2 * (2 * c * Uv + d - beta**2))
    assert pari.simplify(zz - G("z")) == 0
    Kp = pari.simplify(Kexpr(G("U")))
    k3, k2, k1, k0 = [pari.polcoef(Kp, k, G("U")) for k in (3, 2, 1, 0)]
    assert pari.simplify(k3 - 8 * c) == 0
    U1 = Y1 + c * z1**2 + beta * z1
    W1 = 2 * (2 * c * U1 + d - beta**2) * z1 + (2 * beta * U1 + e)
    return (k2, 8 * c * k1, 64 * c * c * k0, 8 * c * U1, 8 * c * W1,
            "P0 = (x0, y0), y0 != 0: z = 1/(x - x0), Y = y z^2, U = Y + c z^2 + beta z, W = 2(2cU + d - beta^2) z + 2 beta U + e (identity and inverse verified)")

def binary_good(q, r0):
    f = pari.subst(q, Rv, r0); D = 4
    d = pari.poldegree(f, X)
    if d < 3: return False
    disc = pari.poldisc(f) * (1 if d == 4 else pari.pollead(f) ** 2)
    return disc != 0

R0S = ["7/3", "11/5", "5/3"]
WRITER_Y = {"E_0L": ("2*r^3 - 2*r", "(2*r^4 - 4*r^3 + 4*r^2 + 4*r + 2)/(r^2 - 2*r + 1)"),
            "E_04": ("2*r^2 + 2", "2*r^3 + 2*r"), "E_L4": ("2*r^2 + 2", "(2*r^4 - 2)/r^2")}
def signs_for(cn, q, P0, P1):
    if cn not in WRITER_Y: return (1, 1)
    y0w, y1w = G(WRITER_Y[cn][0]), G(WRITER_Y[cn][1])
    s0 = 1 if pari.simplify(rf_sqrt(pari.subst(q, X, G(P0))) - y0w) == 0 else -1
    s1 = 1 if pari.simplify(rf_sqrt(pari.subst(q, X, G(P1))) - y1w) == 0 else -1
    return (s0, s1)
def run(row, expect_inf=True, signs=None):
    cn, an, P0, P1 = row
    q = MODEL[an]
    if signs is None: signs = signs_for(cn, q, P0, P1)
    a2, a4, a6, X1, Y1, how = weierstrass(q, P0, P1, *signs)
    how += f"; signs (y0, y1) relative to PARI's square roots: {signs}"
    E = pari.ellinit([0, a2, 0, a4, a6])
    on = pari.ellisoncurve(E, [X1, Y1])
    res = []
    for r0s in R0S:
        r0 = G(r0s)
        sp = lambda v: pari.subst(v, Rv, r0)
        try:
            vals = [sp(a2), sp(a4), sp(a6), sp(X1), sp(Y1)]
        except Exception as ex:
            res.append((r0s, "pole")); continue
        Er = pari.ellinit([0, vals[0], 0, vals[1], vals[2]])
        if not binary_good(q, r0) or Er[11] == 0:
            res.append((r0s, "bad")); continue
        Pt = [vals[3], vals[4]]
        assert pari.ellisoncurve(Er, Pt)
        mult_nonzero = all(pari.ellmul(Er, Pt, n) != [0] for n in range(1, 13))
        order = int(pari.ellorder(Er, Pt))
        hgt = float(pari.ellheight(Er, Pt))
        res.append((r0s, mult_nonzero, order, round(hgt, 4)))
    inf_all = all(isinstance(x[1], bool) and x[1] and x[2] == 0 and x[3] > 0 for x in res if len(x) == 4)
    certified = sum(1 for x in res if len(x) == 4 and x[1] and x[2] == 0 and x[3] > 0)
    print(f"   {cn:9s} atom {an:11s} P0 {P0:6s} P1 {P1:12s} on E over Q(r): {bool(on)}; [{how}]")
    print(f"             at r0 (n*P != O for n<=12, ellorder, height): {res}")
    if expect_inf is None:
        return
    if expect_inf:
        check(bool(on) and inf_all and certified >= 2, f"{cn}: P1 - P0 has infinite order over Q(r) (certified at {certified} values of r0 by Mazur multiples; ellorder 0, height > 0)")
    else:
        check(bool(on) and all(len(x) == 4 and x[2] > 0 for x in res), f"{cn}: control point is torsion at every r0 (orders {[x[2] for x in res if len(x) == 4]})")

for row in ROWS: run(row)
print("\n-- the other sign choices for the three classes with a non-Weierstrass base point (informative):")
for row in ROWS[:3]:
    for sg in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
        if sg == signs_for(row[0], MODEL[row[1]], row[2], row[3]): continue
        okb = ok
        run(row, expect_inf=None, signs=sg)
        ok = okb
run(CONTROL, expect_inf=False)
print("\n" + ("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED"))
sys.exit(0 if ok else 1)
