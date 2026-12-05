# Written by an AI model (ms), not read by a person.
# Round 11, item 2: second program (Sage/eclib, no census code) for E_tau1 at (12204,9853), as item16/dm_sage.py but:
# maps phi1 = (c3 s^2, .), phi2 = (c3/s^2, .), s = (t-1)/(t+1); rank 1 taken as certified (Magma 2-power isogeny
# descent, ms_14); generator G supplied (Magma's point, moved to this model in dm_tau1_census.out) and saturated at all
# primes by eclib (controls 2G, 3G); bounds: Sage CPS/Silverman on the minimal model, transferred exactly.
# Positive control first: the (12201,7360) closure of item16 must come out as before.
import json, math, sys
import cypari2
pari = cypari2.Pari()
from sage.all__sagemath_schemes import EllipticCurve, QQ, PolynomialRing
from sage.libs.eclib.interface import mwrank_EllipticCurve, mwrank_MordellWeil

def issq(q): q = QQ(q); return q >= 0 and q.is_square()
def forms(m, n, t):
    S = m*m + n*n
    return [m*m + n*n*t*t, n*n + m*m*t*t, (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2, (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, 2*S*(t*t+1)]

def run(m, n, ainv, c3, Gxy, s_to_t, label):
    E = EllipticCurve(QQ, ainv); G = E(Gxy)
    # full saturation (eclib) with controls
    sat = {}
    for k in (1, 2, 3):
        P = k * G; z = P[1].denominator()
        EQ = mwrank_MordellWeil(mwrank_EllipticCurve(ainv), verbose=False)
        EQ.process([[int(P[0] * z), int(P[1] * z), int(z)]])
        ok, idx, uns = EQ.saturate(max_prime=-1); sat['%dG' % k] = (bool(ok), int(idx))
    tors = list(E.torsion_points())
    hG = float(G.height())
    Emin = E.minimal_model(); iso = E.isomorphism_to(Emin)
    lam = (QQ(G[0]) - QQ((2*G)[0])) / (QQ(iso(G)[0]) - QQ(iso(2*G)[0])); mu = QQ(G[0]) - lam * QQ(iso(G)[0])
    assert all(QQ((k*G)[0]) == lam * QQ(iso(k*G)[0]) + mu for k in range(1, 6))
    L = lam.denominator().lcm(mu.denominator()); N1, N2, Dn = int(lam * L), int(mu * L), int(L)
    D = max(math.log(abs(N1) + abs(N2)), math.log(abs(Dn)), math.log(abs(Dn) + abs(N2)), math.log(abs(N1)))
    B_cps = float(Emin.CPS_height_bound()) + D; B_sil = float(Emin.silverman_height_bound()) + D
    B_up, B_lo = min(B_cps, B_sil), B_sil
    C = 2 * math.log(abs(int(c3)))
    amax = int(math.floor((B_lo + B_up + C) * 1.0001 / hG))
    cand = set()
    for a in range(0, amax + 1):
        for T in tors:
            P = a * G + T
            if not P.is_zero(): cand.add(QQ(P[0]))
    X = PolynomialRing(QQ, 'X').gen()
    a2, a4 = QQ(ainv[1]), QQ(ainv[3])
    cand |= {QQ(r) for r, _ in (X**2 - c3**2).roots()}
    for T in tors:
        if T.is_zero(): continue
        assert T[1] == 0
        e = QQ(T[0]); K = 3*e**2 + 2*a2*e + a4
        poly = e*X**2 + (K - e**2 - c3**2)*X + c3**2*e
        assert poly != 0
        cand |= {QQ(r) for r, _ in poly.roots()}
    ts = set()
    for X1 in cand:
        w = X1 / c3
        if w >= 0 and w.is_square():
            for sv in {w.sqrt(), -w.sqrt()}:
                tt = s_to_t(sv)
                if tt is not None: ts.add(tt)
    five = sorted(tt for tt in ts if all(issq(v) for v in forms(m, n, tt)))
    return dict(curve=label, pair=[m, n], saturation=sat, ntors=len(tors), hG=hG, B_cps=B_cps, B_sil=B_sil, C=C,
                amax=amax, ncand=len(cand), t_from_candidates=sorted(str(v) for v in ts), all_five_square=[str(v) for v in five])

# positive control: (12201,7360), E'' pair, t = +-sqrt(X/c3)
c3c = 66957049165693760616816008
ctrl = run(12201, 7360, [0, -8696976402693666349180776, 0, -582323876588038275889770300450967419543380322662208,
                         300184951834770972629568943829115598904450683294790814678008829196002972672512], c3c,
           [66957049165693760616816008, 722764503001784541801308912720833116736], lambda sv: sv, "CONTROL E'' (12201,7360)")
print(json.dumps(ctrl), flush=True)
d = json.loads([l for l in open('etau1.out') if l.startswith('{')][0])
G = [142330026351460928803960900, 3048369989614926591076525457540007724800]
res = run(d['pair'][0], d['pair'][1], d['ainv'], d['c'][0], G, lambda sv: None if sv == 1 else (1 + sv) / (1 - sv), "E_tau1 (12204,9853)")
print(json.dumps(res), flush=True)
