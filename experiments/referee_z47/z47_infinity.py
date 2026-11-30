"""Written by an AI model (z47), not read by a person.
For survivor constants with no finite rational point: do points with tau = infinity or rho = infinity (inadmissible:
Re pi = 0 or Re sigma = 0) solve the bihomogeneous system?  Exact: tau = 1/u (resp. rho = 1/v), multiply by the
bidegree, set u = 0, and look for rational roots of the remaining one-variable system (also the point (inf, inf)).
Usage: python3 -I -B z47_infinity.py ELIM_DIR SELECTION_FILE"""
import sys, re, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z47lib as Z
ED = pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0, str(ED))
import elim7
P = Z.pari; T, R = Z.PT, Z.PR_
U_, V_ = P('uu'), P('vv')
print("Written by an AI model (z47), not read by a person.")
for arg in [x for x in pathlib.Path(sys.argv[2]).read_text().splitlines() if x.strip()]:
    key, kap = arg.rsplit('|', 1); kap = int(kap)
    m = re.match(r"(2a|2b) k=(\d+) l=(\d+) \((-?\d+), (-?\d+)\) \((-?\d+), (-?\d+), (-?\d+)\) type (I+) F1#(\S+) F2#(\S+)", key)
    shape = m.group(1); k, l = int(m.group(2)), int(m.group(3)); data = (int(m.group(4)), int(m.group(5)))
    eps = tuple(int(m.group(i)) for i in (6, 7, 8)); typ = m.group(9); i1, i2 = m.group(10), m.group(11)
    lines = Z.lines_of(shape, k, l, data)
    Nq, sq, h = Z.binomial_at(k, l, lines, eps, 'q'); Np, sp, j = Z.binomial_at(k, l, lines, eps, 'p')
    def pick(N, s, idx):
        if idx == '-': return None, None
        d, L, F = elim7.factor_polys(N, s)[int(idx)]
        tc = sorted((i, jj, int(c)) for (i, jj), c in F.terms())
        for dd, LL, FF in Z.factors(N, s):
            mc = sorted(Z.form_coeffs(FF, dd))
            if dd == d and mc == tc: return dd, FF
            if dd == d and mc == sorted((i, jj, -c) for i, jj, c in tc): return dd, -FF
    d1, F1 = pick(Nq, sq, i1); d2, F2 = pick(Np, sp, i2)
    A, B = Z.exponents(typ, k, l, j, h, d1, d2)
    Rp, U, V = Z.polys(k, l, lines, eps, typ, A, B, F1, F2, j, h)
    S = U - kap * V
    found = []
    # bidegree in tau of R is 4k; of S: degree of U in tau (= that of V)
    def at_inf(pol, var, new, deg):
        return P.subst(P.substpol(pol * 1, var, 1/new) * new**deg, new, 0) if False else P.subst(P.subst(pol, var, 1/new) * new**deg, new, 0)
    dRt, dSt = 4*k, int(P.poldegree(V, T)); dRr, dSr = 4*l, int(P.poldegree(V, R))
    Ri = at_inf(Rp, T, U_, dRt); Si = at_inf(S, T, U_, dSt)          # tau = inf: polys in rho
    g = P.gcd(Ri, Si)
    if Ri == 0 and Si == 0: found.append(('inf', 'any'))
    else:
        for x in Z.ratroots(g, R) if int(P.poldegree(g, R)) >= 1 else []: found.append(('inf', x))
    Rj = at_inf(Rp, R, V_, dRr); Sj = at_inf(S, R, V_, dSr)          # rho = inf: polys in tau
    g = P.gcd(Rj, Sj)
    if Rj == 0 and Sj == 0: found.append(('any', 'inf'))
    else:
        for x in Z.ratroots(g, T) if int(P.poldegree(g, T)) >= 1 else []: found.append((x, 'inf'))
    Rij = P.subst(at_inf(Ri, R, V_, dRr), V_, 0) if Ri != 0 else 0
    Sij = P.subst(at_inf(Si, R, V_, dSr), V_, 0) if Si != 0 else 0
    if Rij == 0 and Sij == 0: found.append(('inf', 'inf'))
    print(f"{key} kappa={kap}: rational points with tau or rho infinite: {found}", flush=True)
