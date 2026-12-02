"""Written by an AI model (g1c), not read by a person.

An explicit equation for the double cover Z -> V branched exactly at the 256 nodes (Lemma G1-Z, second proof,
independent of the fundamental-group argument of h_group.py).

For each triple point P = three cells (i, m, k) in arithmetic progression (m the middle), l_i + l_k = 2 l_m, so on V
    (z_i + I z_k)(z_i - I z_k) = z_i^2 + z_k^2 = 2 z_m^2         (I = sqrt(-1)).
The hyperplane section {z_i + I z_k = 0} lies in R_m = {z_m = 0}; with the factor 2 the divisor is 2 R_m^-, where R_m^-
is the part of R_m on which z_i = -I z_k.  Put
    F = prod_{P triple} (z_{i_P} + I z_{k_P}) / z_00^8 ,        Z : w^2 = F.
div F = 2 sum_P R_{m_P}^- - 8 R_00 is even, so Z -> V is etale off the nodes.  At a node x over P, in the chart
z_i + I z_k = 2 xi1^2, z_i - I z_k = 2 xi2^2, z_m = sqrt2 xi1 xi2 of the A1 cone, the factor of P is 2 xi1^2 and
every other factor is a unit or 2 z_{m_Q}^2 / (unit) (when z_{i_Q}(x) + I z_{k_Q}(x) = 0 and both outer cells of Q are
units at x) or a unit; so F = xi1^2 * (square) * (unit) and Z is locally the xi-plane: smooth, branched at x.
This script checks the two facts the argument needs, exactly:
 (1) the identity (z_i + I z_k)(z_i - I z_k) = 2 z_m^2 holds on V for each of the 8 progressions (from the linear
     relations among the nine cell forms);
 (2) for every pair P != Q of progressions: either the middle cell of Q is not a cell of P (then R_{m_Q} misses the
     nodes over P), or neither outer cell of Q is a cell of P (then the factor of Q is a unit or a square times a unit
     at the nodes over P);
and (3) numerically, at one node over each P, that F / xi1^2 is a nonzero square-free-of-xi1 unit times a square on a
     small loop (consistency check with floats; not used).
"""
import itertools
import sympy as sp
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
E, al, be = sp.symbols('E al be')
ell = {c: E + c[0] * al + c[1] * be for c in CELLS}
# arithmetic progressions of the 3x3 grid (the 8 triple points)
APS = []
for a, b in itertools.combinations(CELLS, 2):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if m[0] == int(m[0]) and m[1] == int(m[1]):
        m = (int(m[0]), int(m[1]))
        if m in CELLS and m != a and m != b:
            APS.append((a, m, b))
assert len(APS) == 8
ok = True
# (1)
for (i, m, k) in APS:
    ok &= sp.expand(ell[i] + ell[k] - 2 * ell[m]) == 0
print('(1) l_i + l_k = 2 l_m for all 8 progressions:', ok)
# (2)
bad = []
for P in APS:
    cellsP = set(P)
    for Q in APS:
        if Q == P:
            continue
        iQ, mQ, kQ = Q
        if mQ in cellsP and (iQ in cellsP or kQ in cellsP):
            bad.append((P, Q))
print('(2) pairs violating the local condition:', bad)
ok &= not bad
# also: two distinct progressions share at most one cell
share = max(len(set(P) & set(Q)) for P, Q in itertools.combinations(APS, 2))
print('    max number of cells shared by two progressions:', share)
ok &= share <= 1
# (3) numeric check at one node over each P: parametrise V near x by xi1, xi2 small; other z's from z_c^2 = l_c.
import cmath, random
random.seed(7)
for (i, m, k) in APS:
    # point P in the plane: l_i = l_m = l_k = 0
    sol = sp.solve([ell[i], ell[k]], [al, be], dict=True)
    # choose E = 1 if possible, else al or be = 1
    A = sp.Matrix([[1, i[0], i[1]], [1, k[0], k[1]]])
    ns = A.nullspace()[0]
    P0 = [complex(x) for x in ns]
    # local parametrisation: z_i = xi1^2 + xi2^2, z_k = -I (xi1^2 - xi2^2), z_m = sqrt2 xi1 xi2; then the plane point
    # (E, al, be) is determined by l_i = z_i^2, l_k = z_k^2 and one more coordinate fixed: E-line through P0 ...
    def plane_point(x1, x2):
        zi = x1**2 + x2**2; zk = -1j * (x1**2 - x2**2)
        # solve l_i = zi^2, l_k = zk^2, and (normalisation) <n, (E,al,be)> = 1 with n generic
        n = [0.3, 0.7, 1.1]
        M = [[1, i[0], i[1]], [1, k[0], k[1]], n]
        rhs = [zi**2, zk**2, 1.0]
        import numpy as np
        return np.linalg.solve(np.array(M, dtype=complex), np.array(rhs, dtype=complex)), zi, zk
    import numpy as np
    base, _, _ = plane_point(0, 0)
    # fix branches of the other square roots at the node
    zc0 = {c: cmath.sqrt(complex(base[0] + c[0] * base[1] + c[1] * base[2])) for c in CELLS if c not in (i, m, k)}
    def F_over_xi1sq(x1, x2):
        Pt, zi, zk = plane_point(x1, x2)
        z = {}
        for c in CELLS:
            if c == i: z[c] = zi
            elif c == k: z[c] = zk
            elif c == m: z[c] = cmath.sqrt(2) * x1 * x2
            else:
                v = complex(Pt[0] + c[0] * Pt[1] + c[1] * Pt[2])
                r = cmath.sqrt(v)
                z[c] = r if abs(r - zc0[c]) < abs(r + zc0[c]) else -r
        num = 1
        for (a, mm, b) in APS:
            num *= z[a] + 1j * z[b]
        return num / z[(0, 0)]**8 / x1**2 if (0, 0) not in (i, m, k) else num / x1**2
    vals = [F_over_xi1sq(0.01 * cmath.exp(2j * cmath.pi * t / 7), 0.013) for t in range(7)]
    print('(3) node over %s: |F/xi1^2| on a small loop in [%.3g, %.3g]' % ((i, m, k), min(abs(v) for v in vals), max(abs(v) for v in vals)))
print('OK' if ok else 'FAILED')
