"""Written by an AI model (p18), not read by a person.

Check of the bookkeeping of the exact node criterion in sdx.node_conditions against a direct symbolic expansion
(sympy): for a tensor sum phi_{u,v,j} A^u B^v dA^j dB^(m-j) / (A^ea B^eb (lam A + mu B)^ec) times
sqrt(A)^[a in T] sqrt(B)^[b in T] sqrt(lam A + mu B)^[c in T], substitute A = t^2, B = t^2 s^2, expand the
coefficients of dt^(m-l) ds^l, and collect the coefficients (polynomials in s) of the negative powers of t.  The
row space of these linear forms in the phi must equal that of node_conditions(m, E, nT).  Cases: m = 2..6, all
(ea, eb, ec) with entries in {m//2, (m+1)//2} and all nT patterns.
"""
import itertools
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdx  # noqa: E402

t, s, W, dt, ds = sp.symbols('t s W dt ds')
ok = True
ncase = 0
for m in range(2, 7):
    for inT in itertools.product((0, 1), repeat=3):
        nT = sum(inT)
        es = [(m + 1) // 2 if x else m // 2 for x in inT]
        E = sum(es)
        Dmax = max(0, E)
        unknowns = [(u, D - u, j) for D in range(Dmax + 1) for u in range(D + 1) for j in range(m + 1)]
        phis = sp.symbols('f0:%d' % len(unknowns))
        A, B = t**2, t**2 * s**2
        dA = 2 * t * dt
        dB = 2 * t * s**2 * dt + 2 * t**2 * s * ds
        num = 0
        for (u, v, j), f in zip(unknowns, phis):
            num += f * A**u * B**v * dA**j * dB**(m - j)
        # denominators and square roots: t^(-2E + nT) times a function of s (dropped, it is a non-zero factor)
        num = sp.expand(num)
        rows_direct = []
        for l in range(m + 1):
            c = sp.Poly(num, dt, ds).coeff_monomial(dt**(m - l) * ds**l)
            c = sp.Poly(c, t)
            for (q,), cq in zip(c.monoms(), c.coeffs()):
                if q - 2 * E + nT < 0:
                    cs = sp.Poly(cq, s)
                    for cs_coef in cs.coeffs():
                        rows_direct.append([cs_coef.coeff(f) for f in phis])
        idx = {uvj: k for k, uvj in enumerate(unknowns)}
        rows_mine = []
        for terms in sdx.node_conditions(m, E, nT):
            r = [0] * len(unknowns)
            for (u, v, j, cf) in terms:
                r[idx[(u, v, j)]] += cf
            rows_mine.append(r)
        Md = sp.Matrix(rows_direct) if rows_direct else sp.zeros(0, len(unknowns))
        Mm = sp.Matrix(rows_mine) if rows_mine else sp.zeros(0, len(unknowns))
        rd, rm = Md.rank(), Mm.rank()
        ru = Md.col_join(Mm).rank() if (rows_direct or rows_mine) else 0
        same = rd == rm == ru
        ok &= same
        ncase += 1
        print('m = %d, (e_a, e_b, e_c) = %s, n_T = %d: rank direct %d, rank node_conditions %d, rank of union %d: %s'
              % (m, es, nT, rd, rm, ru, 'same row space' if same else 'DIFFERENT'), flush=True)
print('%d cases; all equal: %s' % (ncase, ok))
