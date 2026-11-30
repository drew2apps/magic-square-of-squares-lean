"""Written by an AI model (z43), not read by a person.
Exact form of the comparison B >= B' (height_z43.py (5), height_627.py): the archimedean parts of B and B' are
identical (log+|j|/6 + log+|j|/12 = log+|j|/4, the same b2 and 2* terms, the same 1.946, log+|1/D| = 0), so
B - B' = sum_p r_p log p with the rational numbers
   r_p = v_p(D)/6 + max(0, -v_p(j))/12 - alpha_p - (v_p(D) - v_p(D_min))/6 = v_p(D_min)/6 + max(0, -v_p(j))/12 - alpha_p,
alpha_p from [CPS] Table 1 with PARI's Kodaira symbol and c_p.  B >= B' exactly iff every r_p >= 0 (sufficient).
Also r_p with alpha_p replaced by its maximum over the Tamagawa numbers allowed for the type (no trust in c_p).
Usage: python3 -I cps_exact.py"""
import sys
sys.path.insert(0, '.')
from fractions import Fraction as Fr
from height_z43 import pari, kod_name, alpha_cps

def amax(kod):
    k = int(kod)
    return max(alpha_cps(kod, c) for c in (1, 2, 3, 4, (k - 4) if k > 4 else 1) if c >= 1
               and not (k in (3, -3) and c not in (1, 2)) and not (k in (4, -4) and c not in (1, 3)))

curves = {}
for (m, n) in [(809, 409), (609, 200)]:
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e1, e2, e3 = c, 2 * S * m ** 4, 2 * S * n ** 4
    curves[f'E_a ({m},{n})'] = [0, e1 + e2 + e3, 0, e1 * e2 + e1 * e3 + e2 * e3, e1 * e2 * e3]
curves['Theorem A E1 (627,364)'] = [0, 1, 0, 15223208213202973031750280786182975,
                                     372517508636065850025943055293341065999858640587423]
for name, ai in curves.items():
    E = pari.ellinit(ai)
    D = int(E[11]); c4 = int(E[9])
    Em = pari.ellchangecurve(E, pari.ellglobalred(E)[1]); Dm = int(Em[11])
    out, ok, ok2 = [], True, True
    fa = pari.factor(abs(D))
    for i in range(len(fa[0])):
        p = int(fa[0][i])
        vDm = int(pari.valuation(Dm, p)) if Dm % p == 0 else 0
        vj = 3 * (int(pari.valuation(c4, p)) if c4 else 10**9) - int(pari.valuation(D, p))
        if vDm == 0:
            r = Fr(0) + Fr(max(0, -vj), 12); out.append(f'{p}: good on min, r={r}'); ok &= r >= 0; continue
        f, kod, _, cp = pari.elllocalred(Em, p)
        r = Fr(vDm, 6) + Fr(max(0, -vj), 12) - alpha_cps(kod, cp)
        r2 = Fr(vDm, 6) + Fr(max(0, -vj), 12) - amax(kod)
        ok &= r >= 0; ok2 &= r2 >= 0
        out.append(f'{p}: {kod_name(kod)} c={cp} r={r} (worst c: {r2})')
    print(f'{name}: ' + '; '.join(out))
    print(f'   all r_p >= 0 (so B >= B\' exactly): {ok};  also for the worst Tamagawa number of each type: {ok2}')
