# Written by an AI model (ms), not read by a person.
# Round 11, item 1: rigorous (interval) height bounds for the Demjanenko-Manin closures DM1 of MS.md 16.3.
# Everything the completeness argument uses, from exact rational inputs, in mpmath interval arithmetic (outward rounding):
#  * Silverman, Math. Comp. 55 (1990), Thm 1.1, for a Weierstrass equation with integral coefficients (need not be
#    minimal), in his normalisation hS = (1/2) lim h(x(2^n P))/4^n:
#        -h(j)/24 - mu - 0.973 <= hS(P) - h(x(P))/2 <= mu + 1.07,
#        mu = h(Delta)/12 + hinf(j)/12 + hinf(b2/12)/2 + log(2*)/2   (2* = 2 if b2 != 0 else 1).
#    (The published 0.973 is used, not Bremner's 0.961 of Sage/mwrank.)  In the normalisation of PARI/Magma/Sage,
#    hhat = 2 hS:  B_up = 2(h(j)/24 + mu + 0.973) >= h(x) - hhat,   B_lo = 2(mu + 1.07) >= hhat - h(x).
#  * C = 2 log|c3| >= |h(c3^2/X) - h(X)| (exact inequality for integer c3).
#  * A lower bound for hhat(G) WITHOUT any floating canonical-height routine: hhat(G) = hhat(kG)/k^2 >=
#    (h(x(kG)) - B_up)/k^2, with x(kG) computed exactly (k = 150).
#  * a_max = floor((B_lo + B_up + C)/hhat_low(G)): every point of C_LU4(Q) has phi1(P) = aG + T with |a| <= a_max,
#    or X(phi1(P)) is a root of a relation polynomial (exact).  Compare with the enumerations already run:
#    census dm_pari (a <= 53 / 54), Sage dm_sage (a <= 31 / 34), item16/dm_margin.py (a <= 150, exact).
import json, cypari2
from mpmath import iv, mpf
iv.prec = 256
pari = cypari2.Pari(); pari.allocatemem(10**9)
def I(n): return iv.mpf(int(n))
def hlog_int(n):                      # log|n|, n a nonzero integer, as an interval
    return iv.log(I(abs(int(n))))
def h_rat(q):                         # log max(|num|, |den|)
    q = pari(q); a, b = abs(int(pari.numerator(q))), abs(int(pari.denominator(q)))
    return iv.log(I(max(a, b)))
def hinf_rat(q):                      # log max(|q|, 1)
    q = pari(q); a, b = abs(int(pari.numerator(q))), abs(int(pari.denominator(q)))
    return iv.log(I(a)) - iv.log(I(b)) if a > b else iv.mpf(0)
ROWS = {(12201, 7360): ([0, -8696976402693666349180776, 0, -582323876588038275889770300450967419543380322662208,
                          300184951834770972629568943829115598904450683294790814678008829196002972672512],
                         [66957049165693760616816008, 722764503001784541801308912720833116736], 53, 31),
        (13348, 3795): ([0, 108140219988614930387685336, 0, 6178040705843279612326884202423081626454290930724032,
                          186462091029305080938275618982961696819922425874491764055519092500138117001728],
                         [57129906953154964729437512, 1038665472331621762952298146619139007168], 54, 34)}
ROWS[(12204, 9853)] = ([0, 215976665156335779422772284, 0, 14160586635749925734109996300793290353878184428310000,
                         18564586543582536606729702917018924145059681440728466820420374095015625000000],
                        [142330026351460928803960900, 3048369989614926591076525457540007724800], 87, 64)   # E_tau1 (round 11)
C3 = {(12204, 9853): 117785266752999111999722500}
K, A_EXT = 150, 150
out = []
for (m, n), (a, G, am_census, am_sage) in ROWS.items():
    E = pari.ellinit(a)
    assert pari.ellisoncurve(E, G)
    Delta, b2, j = E[11], E[5], E[12]           # exact
    c3 = C3.get((m, n), G[0])
    mu = h_rat(Delta) / 12 + hinf_rat(j) / 12 + hinf_rat(pari(b2) / 12) / 2 + (iv.log(2) / 2 if b2 != 0 else 0)
    B_up = 2 * (h_rat(j) / 24 + mu + iv.mpf('0.973'))
    B_lo = 2 * (mu + iv.mpf('1.07'))
    C = 2 * hlog_int(c3)
    kG = pari.ellmul(E, G, K)
    hk = h_rat(kG[0])
    hhat_low = (hk - B_up) / K**2
    hhat_up = (hk + B_lo) / K**2
    num = B_lo + B_up + C
    a_max = int(mpf(num.b) / mpf(hhat_low.a))     # upper / lower, then floor
    pari_hG = float(pari.ellheight(E, G))
    out.append(dict(pair=[m, n], h_Delta=str(h_rat(Delta).b)[:12], mu_upper=float(mu.b), B_up_upper=float(B_up.b),
                    B_lo_upper=float(B_lo.b), C_upper=float(C.b), hhat_G_interval=[float(hhat_low.a), float(hhat_up.b)],
                    pari_ellheight_G_inside=bool(hhat_low.a <= pari_hG <= hhat_up.b),
                    a_max_rigorous=a_max, enumerated_census=am_census, enumerated_sage=am_sage, enumerated_margin=A_EXT,
                    covered_by_census=a_max <= am_census, covered_by_sage=a_max <= am_sage, covered_by_margin_run=a_max <= A_EXT))
    print(json.dumps(out[-1]), flush=True)
