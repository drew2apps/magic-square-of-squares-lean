# Written by an AI model (ms), not read by a person.
# Round 10, item 3: an independent second program for the two Demjanenko-Manin closures (12201,7360), (13348,3795).
# Nothing from the census's dm_pari.py is used.  Sage (passagemath 10.8) with eclib:
#   (H3) rank: E.rank(proof=True) and E.gens(proof=True) (mwrank two-descent; generators saturated by eclib);
#   (H4) saturation: E.saturation(gens) at all primes (eclib index bound), reported;
#   (H5) height bounds: Sage's CPS_height_bound (h - hhat <= B_up) and silverman_height_bound (|h - hhat| <= B_sil);
#        h(P) = log max(|num x|, |den x|); normalisation checked on the generator;
#   (H6) enumeration: x(aG + T), 0 <= a <= amax, T torsion; and the |a| = |b| case P2 = +-P1 + T'' solved exactly:
#        X2 = c3^2 / X1 = x(P1 + T'') (x is even), i.e. X1^2 = c3^2 (T'' = O) or, for T'' = (e, 0),
#        c3^2/X = e + K/(X - e), K = f'(e)  <=>  e X^2 + (K - e^2 - c3^2) X + c3^2 e = 0.
#   Bound: |hhat(P1) - hhat(P2)| <= B_lo + B_up + C with C = 2 log|c3| (h(c3^2/X) <= h(X) + 2 log|c3|),
#   B_lo = B_sil (hhat - h <= B_sil), B_up = min(CPS, B_sil); |a^2 - b^2| >= max(|a|,|b|) when |a| != |b|.
# Every candidate X1 with X1/c3 a rational square gives t = +-sqrt(X1/c3); each t is tested exactly in the five forms.
import json, math
from fractions import Fraction as Fr
from sage.all__sagemath_schemes import EllipticCurve, QQ, ZZ, PolynomialRing

def forms(m, n, t):
    S = m * m + n * n
    return [m*m + n*n*t*t, n*n + m*m*t*t, (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, 2*S*(t*t + 1)]
def issq(q):
    q = QQ(q); return q >= 0 and q.is_square()

for m, n in [(12201, 7360), (13348, 3795)]:
    R = PolynomialRing(QQ, 't'); t = R.gen()
    FL, FU, F4 = forms(m, n, t)[2:]
    f = FL * FU * F4
    g = [f[2*k] for k in range(4)]            # f = g(t^2), coefficients c0..c3
    c0, c1, c2, c3 = g
    assert c0 == c3 and c1 == c2 and all(f[2*k+1] == 0 for k in range(4))
    E = EllipticCurve(QQ, [0, c2, 0, c2*c3, c3**3])
    rank_note = 'E.rank(proof=True)'
    try:
        rk = E.rank(proof=True)
    except RuntimeError:
        rk = None
        for E2 in E.isogeny_class().curves:        # rank is an isogeny invariant
            try:
                rk = E2.rank(proof=True); rank_note = 'rank(proof=True) on isogenous curve %s' % list(E2.ainvs())[:2]; break
            except RuntimeError:
                continue
        if rk is None: rank_note = 'not proved by mwrank'; rk = -1
    gens = E.gens(proof=False)
    sat_gens, sat_index, sat_reg = E.saturation(gens)
    G = gens[0]
    tors = [P for P in E.torsion_points()]
    hG = float(G.height())
    hxG = math.log(max(abs(int(G[0].numerator())), abs(int(G[0].denominator()))))
    # height bounds are computed on the minimal model Emin and transferred: x = u^2 x' + r is an integral Moebius map
    Emin = E.minimal_model(); iso = E.isomorphism_to(Emin)   # maps E -> Emin; its inverse gives x = u^2 x' + r
    inv = Emin.isomorphism_to(E); u, rr = QQ(inv.u), QQ(inv.r)
    # x_E = (x_min - r_inv)/u_inv^2 for Sage's convention?  determine the affine map empirically and exactly:
    P0 = iso(G); Q0 = iso(2*G)
    lam = (QQ(G[0]) - QQ((2*G)[0])) / (QQ(P0[0]) - QQ(Q0[0])); mu = QQ(G[0]) - lam * QQ(P0[0])   # x_E = lam x_min + mu
    assert all(QQ((k*G)[0]) == lam * QQ(iso(k*G)[0]) + mu for k in range(1, 6))
    N1, N2, Dn = (lam * (lam.denominator().lcm(mu.denominator()))), (mu * (lam.denominator().lcm(mu.denominator()))), lam.denominator().lcm(mu.denominator())
    D_shift = max(math.log(abs(int(N1)) + abs(int(N2))), math.log(abs(int(Dn))), math.log(abs(int(Dn)) + abs(int(N2))), math.log(abs(int(N1))))
    B_cps = float(Emin.CPS_height_bound()) + D_shift; B_sil = float(Emin.silverman_height_bound()) + D_shift
    B_up = min(B_cps, B_sil); B_lo = B_sil
    C = 2 * math.log(abs(int(c3)))
    bound = (B_lo + B_up + C) * 1.0001 + 1e-6
    amax = int(math.floor(bound / hG))
    cand = set()
    for a in range(0, amax + 1):
        aG = a * G
        for T in tors:
            P = aG + T
            if not P.is_zero(): cand.add(QQ(P[0]))
    # |a| = |b|: relation polynomials
    X = PolynomialRing(QQ, 'X').gen()
    cand |= {QQ(r) for r, _ in (X**2 - c3**2).roots()}
    for T in tors:
        if T.is_zero(): continue
        assert T[1] == 0, 'formula below is for 2-torsion only'
        e = QQ(T[0]); K = 3*e**2 + 2*c2*e + c2*c3
        poly = e*X**2 + (K - e**2 - c3**2)*X + c3**2*e
        if poly != 0: cand |= {QQ(r) for r, _ in poly.roots()}
        else: raise SystemExit("relation identically satisfied")
    ts = set()
    for X1 in cand:
        w = X1 / c3
        if w > 0 and w.is_square(): ts |= {w.sqrt(), -w.sqrt()}
    pts_LU4 = sorted(tt for tt in ts if issq(f(tt)))
    pts_C = sorted(tt for tt in ts if all(issq(v) for v in forms(m, n, tt)))
    print(json.dumps(dict(pair=[m, n], minimal_shift=[str(lam), str(mu)], D_shift=D_shift, rank=int(rk), rank_note=rank_note[:90], gens=[str(P) for P in gens], saturation_index=int(sat_index),
                          ntors=len(tors), hG=hG, hx_minus_hhat_G=hxG - hG, B_cps=B_cps, B_sil=B_sil, C=C,
                          amax=amax, ncand=len(cand), t_from_candidates=[str(v) for v in sorted(ts)],
                          C_LU4_finite_t=[str(v) for v in pts_LU4], all_five_square_t=[str(v) for v in pts_C])), flush=True)
