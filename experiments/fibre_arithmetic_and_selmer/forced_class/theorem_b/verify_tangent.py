# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/proof/verify_tangent.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r30 (AI-written, unreviewed): numerical/symbolic checks for Lemma T of PROOF.md section 5 on sample ratios of F.
(a) the plane through the vertex over the tangent of Q_r at P_r (l_r = 0) and the plane l_s = 0 (tangent of Q_s at a
    rational point found by PARI) meet D_c in two points, each with multiplicity 2: the quartic obtained by eliminating
    is a constant times a square;
(b) over P_r, u^2 = N m^2 n^2 (so u = +-f m n sqrt(d)); and z * l_r = -L on Q_r (remainder modulo the conic).
Usage: python3 -I verify_tangent.py COUNT SEED out.txt"""
import sys, random, math
import sympy as sp
import cypari2
pari = cypari2.Pari()
u, v, w, z, T = sp.symbols('u v w z T')
def fam(rng):
    while True:
        r = rng.randrange(1, 400, 2); s = 4 * rng.randrange(1, 100)
        if math.gcd(r, s) != 1: continue
        N = r*r + s*s; fa = sp.factorint(N)
        if all(p % 8 == 1 for p in fa) and math.isqrt(N)**2 != N: return r, s, N, fa
COUNT, SEED = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(SEED); out = open(sys.argv[3], 'w'); ok = 0
for _ in range(COUNT):
    r, s, N, fa = fam(rng); t = r*s; m = r + s; n = abs(r - s); d = 1
    for p, k in fa.items():
        if k % 2: d *= p
    f = math.isqrt(N // d); al = -N*t*m*m; ga = N*t*n*n
    Q1 = u**2 - al*z**2 - d*v**2; Q2 = u**2 - ga*z**2 - d*w**2
    # tangent of Q_r: v^2 - w^2 - (ga-al)/d z^2 at (f m^2, f n^2, 2): half-gradient
    v0, w0, z0 = f*m*m, f*n*n, 2
    lr = v0*v - w0*w - sp.Rational(ga - al, d)*z0*z
    L = (v + w - f*N*z)*(v - w - 2*f*t*z)
    idb = sp.rem(sp.expand(z*lr + L), sp.expand(v**2 - w**2 - sp.Rational(ga - al, d)*z**2), v) == 0  # on Q_r
    # (a) for l_r: substitute z = 1, solve lr = 0 for v, eliminate u: Q1 - Q2 gives polynomial in w
    vsol = sp.solve(lr.subs(z, 1), v)[0]
    P = sp.expand((Q1 - Q2).subs(z, 1).subs(v, vsol))       # quadratic in w (the u's cancel)
    # points: roots of P in w, then u^2 from Q2; multiplicity 2 means P is a constant times a square
    disc = sp.discriminant(sp.Poly(P, w))
    ua = sp.expand((u**2 - al*z**2 - d*v**2).subs({z: 2, v: v0}))
    ub = sp.solve(ua, u)
    over_Pr = all(sp.simplify(x**2 - N*m*m*n*n) == 0 for x in ub)  # at z = 2: u^2 = N m^2 n^2
    # l_s: rational point on u^2 - d v^2 - al z^2 = 0 via PARI qfsolve
    sol = pari.qfsolve(pari.matdiagonal([1, -d, -al])); U, V, Z = [int(x) for x in sol]
    ls = U*u - d*V*v - al*Z*z
    usol = sp.solve(ls.subs(z, 1), u)[0] if U != 0 else None
    if usol is None: discs = None
    else:
        R = sp.resultant(sp.expand(Q1.subs(z, 1).subs(u, usol)), sp.expand(Q2.subs(z, 1).subs(u, usol)), w)
        Pv = sp.Poly(sp.expand(R), v); discs = sp.discriminant(sp.Poly(sp.sqf_part(Pv.as_expr()), v)) if Pv.degree() > 0 else 0
        sq = sp.factor_list(Pv.as_expr())
        double = all(k % 2 == 0 for _, k in sq[1])
    good = idb and disc == 0 and over_Pr and (usol is None or double)
    ok += good
    print(r, s, 'N', N, 'z*l_r = -L', idb, 'l_r: double roots', disc == 0, 'u^2 over P_r = N m^2 n^2', over_Pr,
          'l_s: resultant a square', None if usol is None else double, file=out, flush=True)
print('OK', ok, 'of', COUNT, file=out)
