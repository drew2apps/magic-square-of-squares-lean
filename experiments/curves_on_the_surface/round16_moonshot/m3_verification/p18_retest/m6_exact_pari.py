"""Written by an AI model (p18), not read by a person.

Second, exact check (over Q, PARI) for m = 6, trivial character (usage: python3 -I m6_exact_pari.py [6|4]; m = 4
is the positive control, expected answer 1, spanned by omega_4): the subspace of H_6 regular along the 256
exceptional curves is 0.  Input: the research session's exact basis of H_6 (10 tensors,
../../moonshot_m3_bombieri_lang/sd_basis_m6.txt, verified there by sd_exact.py; parsed after a character
whitelist).  Its convention (sd_nine.py): chart coordinates X = alpha/Z0, Y = beta/Z0 with Z0 = E + 3 alpha + 5 beta,
eta = sum_j P_j(X, Y) dX^j dY^(6-j) / prod_cells (1 + (i-3) X + (j-5) Y)^3.

Method (the chart of m3v's v1c_m4_space.py, re-implemented): at each triple point, with two of its lines as
A = l_1/L, B = l_2/L, substitute A = t^2, B = t^2 s^2 (t = 0 the exceptional curve) for three rational values of s,
expand the coefficients of dt^(6-k) ds^k in t exactly, and require every coefficient of a negative power of t to
vanish.  These are necessary conditions for regularity along the exceptional curves, so the dimension of their
common kernel on the 10-dimensional H_6 is an upper bound; 0 proves that no non-zero tensor of H_6 is regular on V~.
"""
import itertools
import re
import sys
from pathlib import Path

import cypari2

pari = cypari2.Pari()
pari.allocatemem(6 * 10**9, silent=True)
P = pari
HERE = Path(__file__).resolve().parent
m = int(sys.argv[1]) if len(sys.argv) > 1 else 6          # 6; or 4 as a positive control (expected: 1, omega_4)
src = (HERE / ('../../moonshot_m3_bombieri_lang/sd_basis_m%d.txt' % m)).read_text().split('\n')[1:]
src = [l for l in src if l.strip()]
assert all(re.fullmatch(r'[0-9XY+\-*/^() \[\],]*', l) for l in src)
P('[t, s, X, Y]')
basis = [P(l) for l in src]
print('basis tensors:', len(basis), flush=True)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
VEC = [(1, i, j) for (i, j) in CELLS]
triples = [tr for tr in itertools.combinations(range(9), 3)
           if P('matdet(%s)' % ('[' + ';'.join('%d,%d,%d' % VEC[k] for k in tr) + ']')) == 0]
assert len(triples) == 8
PREC = 30
rows = []
for s0 in ('3/11', '-7/5', '13/17'):
    for tr in triples:
        l1, l2 = VEC[tr[0]], VEC[tr[1]]
        for L in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 3)):
            Mt = P('[%d,%d,%d;%d,%d,%d;%d,%d,%d]' % (L + l1 + l2))
            if pari.matdet(Mt) != 0:
                break
        P('Mi = %s' % pari.matsolve(Mt, pari.matid(3)))
        # (E, alpha, beta) with L = 1, l1 = A = t^2, l2 = B = t^2 s^2
        P('x = Mi * [1, t^2, t^2*(%s)^2]~ + O(t^%d)' % (s0, PREC))
        P('Z0 = x[1] + 3*x[2] + 5*x[3]; XX = x[2]/Z0; YY = x[3]/Z0')
        # dX = XX' dt (s fixed, ds handled through the s-derivative): need XX as function of t and s
        P('xs = Mi * [1, t^2, t^2*S^2]~')
        P('Z0s = xs[1] + 3*xs[2] + 5*xs[3]; XXs = xs[2]/Z0s; YYs = xs[3]/Z0s')
        P('Xt = subst(deriv(XXs, t), S, %s) + O(t^%d); XS = subst(deriv(XXs, S), S, %s) + O(t^%d)' % (s0, PREC, s0, PREC))
        P('Yt = subst(deriv(YYs, t), S, %s) + O(t^%d); YS = subst(deriv(YYs, S), S, %s) + O(t^%d)' % (s0, PREC, s0, PREC))
        P('LL = prod(k=1, 9, my(ij = [[-1,-1],[-1,0],[-1,1],[0,-1],[0,0],[0,1],[1,-1],[1,0],[1,1]][k]); '
          '1 + (ij[1]-3)*XX + (ij[2]-5)*YY)^%d' % (m // 2))
        per = []
        for Pv in basis:
            P('PV = %s' % Pv)
            P('Pj = vector(%d, j, subst(subst(PV[j], X, XX), Y, YY))' % (m + 1))
            P('tens = sum(j=0, %d, Pj[j+1] * (Xt*dT + XS*dS)^j * (Yt*dT + YS*dS)^(%d-j)) / LL' % (m, m))
            per.append([P('polcoef(polcoef(tens, %d, dT), %d, dS)' % (m - k, k)) for k in range(m + 1)])
        vmin = min(int(pari.valuation(c, P('t'))) for cs in per for c in cs)
        for k in range(m + 1):
            for nexp in range(vmin, 0):
                rows.append([P('polcoef(%s, %d, t)' % (per[b][k], nexp)) for b in range(len(basis))])
        print('s =', s0, 'triple', [CELLS[k] for k in tr], 'min t-order over the basis:', vmin, flush=True)
Mx = pari.matrix(len(rows), len(basis), [x for r in rows for x in r])
print('m = %d: conditions:' % m, len(rows), '; rank over Q:', pari.matrank(Mx),
      '; dimension of the subspace of H_%d satisfying them:' % m, len(basis) - int(pari.matrank(Mx)))
