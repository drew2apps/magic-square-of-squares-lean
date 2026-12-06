#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""Case-by-case cross-check of nine2.py (PARI) against the conductor's probe9b.py (sympy), all k, l <= KMAX (default 2).
Per case: the two gcds agree up to sign; the gcd classification (trivial / torsion / curve) agrees; the resultants
Res_w(P1/G, P2/G) agree up to sign; probe9b's candidate test (palindromic quadratic factor with |c| < 2 and
non-trivial denominator, or a linear factor with root not in {0, +-1}) and nine2's test (p^2 | gcd of the extreme
coefficients and an exact root) give the same verdict (both: none).  Ends with '# matches' against
crosscheck_probe9b.txt (written with --write).  probe9b_copy.py is a byte copy of the conductor's probe probe9/probe9b.py
(run 14; not in the repository; sha256 2ff4081d...)."""
import sys, os, itertools
import sympy as sp
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import probe9b_copy as P9
import nine2 as N

def to_sympy(x):
    return sp.sympify(str(x).replace('^', '**'), locals={'z': P9.z, 'w': P9.w})

def probe_case(k, l, perm, signs):
    va, vb, vc, vd = perm; sb, sc, sd = signs
    T = P9.T
    P1 = sp.expand(sc * T(vc, k, l) - T(va, k, l) - sb * T(vb, k, l))
    P2 = sp.expand(sd * T(vd, k, l) - T(va, k, l) + sb * T(vb, k, l))
    G = sp.gcd(P1, P2)
    gtype = 'gcd1'
    if sp.Poly(G, P9.z, P9.w).total_degree() > 0:
        bad = [F for F, _ in sp.factor_list(G)[1] if not P9.torsion_factor(F)]
        gtype = 'curve' if bad else 'torsion'
        P1 = sp.quo(P1, G); P2 = sp.quo(P2, G)
    R = sp.resultant(P1, P2, P9.w)
    cand = 0
    for F, _ in sp.factor_list(R)[1]:
        Pz = sp.Poly(F, P9.z); dg = Pz.degree()
        if dg == 1:
            r = -Pz.coeff_monomial(1) / Pz.coeff_monomial(P9.z)
            if r not in (0, 1, -1): cand += 1
        elif dg == 2 and Pz.coeff_monomial(1) == Pz.coeff_monomial(P9.z**2):
            c = -sp.Rational(Pz.coeff_monomial(P9.z), Pz.coeff_monomial(P9.z**2))
            if abs(c) < 2 and sp.denom(c) > 1: cand += 1
    return G, gtype, R, cand

def main(kmax):
    lines = []
    for k in range(1, kmax + 1):
        for l in range(1, kmax + 1):
            n = agree = 0
            for S1, S2, perm, signs in N.cases(k, l):
                n += 1
                G, gtype, R, cand = probe_case(k, l, perm, signs)
                P1, P2 = N.polys(k, l, perm, signs)
                Gp = N.pari.gcd(P1, P2)
                r = N.run_case(k, l, S1, S2, perm, signs)
                Rp = N.pari.polresultant(P1 / Gp, P2 / Gp, N.w)
                Gs, Rs = to_sympy(Gp), to_sympy(Rp)
                okG = sp.expand(G - Gs) == 0 or sp.expand(G + Gs) == 0
                okR = sp.expand(R - Rs) == 0 or sp.expand(R + Rs) == 0
                okT = (gtype == r['gtype'])
                okC = (cand == 0) and not r['zroots']
                assert okG and okR and okT and okC, (k, l, perm, signs, okG, okR, okT, okC)
                agree += 1
            line = 'k=%d l=%d cases=%d agree=%d' % (k, l, n, agree)
            print(line, flush=True); lines.append(line)
    return lines

if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 2
    lines = main(kmax)
    ref = os.path.join(here, 'crosscheck_probe9b.txt')
    if '--write' in sys.argv:
        open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
    else:
        assert open(ref).read().split('\n')[:-1] == lines; print('# matches')
