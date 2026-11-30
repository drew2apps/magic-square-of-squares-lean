"""Written by an AI model (z43), not read by a person.

Review z43 of nine_ratios_specs/HEIGHT_CONSTANTS.md: recompute with PARI (cypari2), independently of the
repository's code, the height constants of E_a at (809,409) and (609,200):
  (1) the model E_a: Y^2 = (X + c)(X + 2 S m^4)(X + 2 S n^4), c = 2 S m^2 n^2; Delta, j, b2; the terms of
      B = log|D|/6 + log+|j|/6 + log+|b2/12| + log 2* + h(j)/12 + 1.946 and U = ... + 2.14 (H1 as the repository states it);
  (2) the minimal model (ellglobalred / ellminimalmodel), its change of variables, Kodaira symbols and Tamagawa
      numbers c_p at every bad prime (elllocalred), and the claim of lam_exact that m = lcm(12, v_p(D_min) at the
      multiplicative primes) kills every component group E(Q_p)/E0(Q_p);
  (3) B_inf = log+|j|/4 + log+|b2/12| + log 2* + 1.946 on the minimal model;
  (4) hhat(G) by PARI's ellheight against the repository's enclosure; PARI's normalisation by the limit
      h(x(2^k G))/4^k;
  (5) an alternative upper bound B' for h - hhat on the same model that uses only the statements of
      Cremona-Prickett-Siksek (Theorem 15 upper side at the real place, Proposition 8 / Table 1 at the finite places,
      as HEIGHT_CONSTANTS.md section 3 records them): B' = (1/6)log+|1/D| + (1/4)log+|j| + log+|b2/12| + log 2* + 1.946
      + sum_p (alpha_p + (1/6) ord_p(D/D_min)) log p;  compared with B.
  (6) sanity: for P = kG (+ 2-torsion), k <= 12, h(x(P)) - hhat(P) lies in [-U, B].
Usage: python3 -I height_z43.py
"""
import cypari2, math, sys
from fractions import Fraction as Fr

pari = cypari2.Pari()
pari.set_real_precision(60)
pari.allocatemem(512 * 10**6)

HINT_G = {(809, 409): (85007970550285436, 165481886954124933534720000),
          (609, 200): (12191036492880000, 6421621670026176972960000)}
REPO = {(809, 409): dict(logD6=40.883626, logj6=1.442214, lb2=40.275266, l2=0.693147, hj12=7.111955, B=92.352208,
                         U=85.434254, Binf=4.109321, lo=3.341943, hi=3.344656, m=12, mult=[(409, 4), (641, 4), (809, 4)],
                         add=[(2, 12), (3, 6), (7, 6), (29, 6)]),
        (609, 200): dict(logD6=38.906262, logj6=1.688823, lb2=38.280734, l2=0.693147, hj12=6.440035, B=87.955001,
                         U=81.708966, Binf=5.172382, lo=6.685869, hi=6.696225, m=24,
                         mult=[(3, 4), (5, 8), (7, 4), (29, 4), (641, 4)], add=[(2, 22), (409, 6), (809, 6)])}


def ln(x):
    return float(pari.log(pari(x)))


def lnplus(x):
    x = abs(Fr(x))
    return 0.0 if x <= 1 else ln(pari(x.numerator) / pari(x.denominator))


def hnaive(x):
    x = Fr(x)
    return ln(max(abs(x.numerator), x.denominator))


def kod_name(k):
    k = int(k)
    if k == 1: return 'I0'
    if k > 4: return f'I{k - 4}'
    if k == -1: return 'I0*'
    if k < -4: return f'I{-k - 4}*'
    return {2: 'II', 3: 'III', 4: 'IV', -2: 'II*', -3: 'III*', -4: 'IV*'}[k]


def alpha_cps(kod, cp):
    """[CPS] Table 1 as recorded in HEIGHT_CONSTANTS.md section 3 (z43 did not open CPS)."""
    k = int(kod); cp = int(cp)
    if cp == 1: return Fr(0)
    if k > 4:
        mm = k - 4
        if mm % 2 == 0: return Fr(mm, 4)            # index 2 or m
        return Fr(mm * mm - 1, 4 * mm)              # m odd, index m
    if k == 3: return Fr(1, 2)
    if k == 4: return Fr(2, 3)
    if k == -1: return Fr(1)
    if k < -4:
        mm = -k - 4
        return Fr(1) if cp == 2 else Fr(mm + 4, 4)
    if k == -4: return Fr(4, 3)
    if k == -3: return Fr(3, 2)
    raise ValueError((k, cp))


def main():
    print(__doc__.splitlines()[0])
    for (m, n) in [(809, 409), (609, 200)]:
        R = REPO[(m, n)]
        S = m * m + n * n
        c = 2 * S * m * m * n * n
        e1, e2, e3 = c, 2 * S * m ** 4, 2 * S * n ** 4
        a2, a4, a6 = e1 + e2 + e3, e1 * e2 + e1 * e3 + e2 * e3, e1 * e2 * e3
        E = pari.ellinit([0, a2, 0, a4, a6])
        D = int(E[11]); j = Fr(int(pari.numerator(E[12])), int(pari.denominator(E[12]))); b2 = int(E[5])
        assert j == Fr(int(E[9]) ** 3, D)
        logD6 = ln(abs(D)) / 6
        logj6 = lnplus(j) / 6
        lb2 = lnplus(Fr(b2, 12))
        l2 = math.log(2) if b2 else 0.0
        hj12 = hnaive(j) / 12
        B = logD6 + logj6 + lb2 + l2 + hj12 + 1.946
        U = logD6 + logj6 + lb2 + l2 + 2.14
        print(f'\n({m},{n}): S = {S}, c = {c}; a2 = {a2}')
        print(f'  terms: log|D|/6 = {logD6:.6f} (repo {R["logD6"]}), log+|j|/6 = {logj6:.6f} ({R["logj6"]}), '
              f'log+|b2/12| = {lb2:.6f} ({R["lb2"]}), log 2* = {l2:.6f} ({R["l2"]}), h(j)/12 = {hj12:.6f} ({R["hj12"]})')
        print(f'  B = {B:.6f} (repo {R["B"]}), U = {U:.6f} (repo {R["U"]});  '
              f'|diff| <= {max(abs(B - R["B"]), abs(U - R["U"])):.1e}')
        # minimal model, reduction data
        gr = pari.ellglobalred(E)
        N, uv, cprod = gr[0], gr[1], gr[2]
        Em = pari.ellchangecurve(E, uv)
        u, r, s, t = [int(x) for x in uv]
        Dm = int(Em[11]); b2m = int(Em[5])
        print(f'  ellglobalred: conductor {N}; change [u, r, s, t] = {[u, r, s, t]}; minimal a-invariants '
              f'{[int(Em[i]) for i in range(5)]}; prod c_p = {cprod}')
        print(f'    (repo: u^2 = {u*u if True else ""}, r = {r}: compare with height_readoff.txt / ea_dm_hints.json)')
        fa = pari.factor(abs(Dm))
        bad = [int(fa[0][i]) for i in range(len(fa[0]))]
        mult, add, mm = [], [], 12
        rows = []
        alpha_sum = 0.0
        for p in bad:
            f, kod, uvp, cp = pari.elllocalred(Em, p)
            vD = int(pari.valuation(Dm, p)); vc4 = int(pari.valuation(Em[9], p)) if int(Em[9]) else 99
            vDE = int(pari.valuation(D, p))
            typ = kod_name(kod)
            if int(kod) > 4:
                mult.append((p, vD))
                mm = mm * vD // math.gcd(mm, vD)
                assert vc4 == 0
                kills = vD % int(cp) == 0       # cyclic of order c_p (split: c_p = n; nonsplit: c_p in {1,2})
            else:
                add.append((p, vD))
                assert vc4 > 0
                kills = int(cp) <= 4 and 12 % int(cp) == 0
            al = alpha_cps(kod, cp)
            alpha_sum += (float(al) + (vDE - vD) / 6) * math.log(p)
            rows.append(f'{p}: {typ}, c_p = {cp}, v_p(D_min) = {vD}, v_p(c4) = {vc4}, f = {f}, v_p(D/D_min) = {vDE - vD},'
                        f' alpha_CPS = {al}; exponent divides m: {kills}')
        # primes dividing D but not D_min (good on the minimal model) still enter ord_p(D/D_min)
        faE = pari.factor(abs(D))
        for i in range(len(faE[0])):
            p = int(faE[0][i])
            if p not in bad:
                vDE = int(pari.valuation(D, p))
                alpha_sum += (vDE / 6) * math.log(p)
                rows.append(f'{p}: good on the minimal model; v_p(D/D_min) = {vDE}')
        for row in rows:
            print('    ' + row)
        print(f'  multiplicative (p, v_p(D_min)) = {mult} (repo {R["mult"]}); additive = {add} (repo {R["add"]});'
              f' m = lcm(12, n_p) = {mm} (repo {R["m"]})')
        jm = Fr(int(Em[9]) ** 3, Dm)
        Binf = lnplus(jm) / 4 + lnplus(Fr(b2m, 12)) + (math.log(2) if b2m else 0.0) + 1.946
        print(f'  B_inf on the minimal model = {Binf:.6f} (repo {R["Binf"]}); b2_min = {b2m}')
        # canonical height
        G = [HINT_G[(m, n)][0], HINT_G[(m, n)][1]]
        assert int(pari.ellisoncurve(E, G)) == 1
        hh = float(pari.ellheight(E, G))
        P = G
        for k in range(1, 11):
            P = pari.elladd(E, P, P)
        hx = hnaive(Fr(int(pari.numerator(P[0])), int(pari.denominator(P[0]))))
        print(f'  PARI ellheight(G) = {hh:.9f}; repo enclosure [{R["lo"]}, {R["hi"]}]: inside = {R["lo"] <= hh <= R["hi"]};'
              f' h(x(2^10 G))/4^10 = {hx / 4**10:.9f} (PARI normalisation = the limit: diff {abs(hx / 4**10 - hh):.1e})')
        # CPS alternative upper bound on the same model E_a
        Binf_Ea = lnplus(Fr(1, abs(D))) / 6 + lnplus(j) / 4 + lb2 + l2 + 1.946
        Bp = Binf_Ea + alpha_sum
        print(f'  CPS-only upper bound B\' = arch {Binf_Ea:.6f} + finite {alpha_sum:.6f} = {Bp:.6f};  repo B = {B:.6f};'
              f'  B\' <= B: {Bp <= B}')
        # sanity on multiples
        T2 = [[-e1, 0], [-e2, 0], [-e3, 0]]
        worst_hi, worst_lo = -1e9, 1e9
        for k in range(1, 13):
            kG = pari.ellmul(E, G, k)
            for T in [None] + T2:
                Q = kG if T is None else pari.elladd(E, kG, T)
                x = Fr(int(pari.numerator(Q[0])), int(pari.denominator(Q[0])))
                d = hnaive(x) - float(pari.ellheight(E, Q))
                worst_hi, worst_lo = max(worst_hi, d), min(worst_lo, d)
        print(f'  sanity: over kG + T, k <= 12, T in E[2]: max(h - hhat) = {worst_hi:.3f} <= B, min = {worst_lo:.3f} >= -U:'
              f' {worst_hi <= B and worst_lo >= -U}')
        sys.stdout.flush()


if __name__ == '__main__':
    main()
