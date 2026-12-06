"""Written by an AI model, not read by a person.

check_4_dims.py (reviewer g1xcheck).  Trivial character, m = 4, 6, 8, modulo p = 67108763.  The basis of H_m is taken
from the REVIEWED routine ts_core.Setup(m).solve_H (so dim H_m is NOT recomputed independently here); the subspace
regular on the resolution is then computed with the reviewer's first-principles node expansion (chart (z, h) of
the resolved node; all terms of negative order in z, as polynomials in h, must vanish), at the five affine nodes
and, after an exact change of chart, at the nodes over P1, P2, P3.  Expected regular dimensions 1, 0, 1.
Run: python3 -I check_4_dims.py <reviewed folder> [degrees]     (needs numpy, python-flint, gcc)
"""
import sys, time, pathlib
import numpy as np
import flint
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_common import *
RV = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'tensor_scan_copy'
degs = [int(a) for a in sys.argv[2].split()] if len(sys.argv) > 2 else [4, 6, 8]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RV))
import ts_core as ts      # only Setup, solve_H, arrays

p = 67108763
expect = {4: (6, 1), 6: (10, 0), 8: (33, 1), 12: (133, 1)}
ok = True
t00 = time.time()
for m in degs:
    st = ts.Setup(m, (), p)
    d, K = st.solve_H()
    A = st.arrays(K)
    rows = []
    hdeg = 0
    for v in range(d):
        N = []
        for k in range(m + 1):
            ii, jj = np.nonzero(A[v, k])
            sstr = '+'.join('%d*x^%d*y^%d' % (int(A[v, k, a, b]), a, b) for a, b in zip(ii, jj))
            N.append(pari(sstr if sstr else '0') * pari('Mod(1,%d)' % p))
        t = Tensor(m, N, chart0_lines(m // 2))
        pol = []
        nn = 0
        for px, py, idx in sorted(triple_points(t), key=lambda q: (str(q[0]), str(q[1]))):
            pol += node_orders(t, (px, py), idx, TR=m + 2, want_polar=True)
            nn += 1
        for nm, (L1, L2, L3) in SPECIAL.items():
            if nm.startswith('generic'):
                continue
            tt = chg(t, L1, L2, L3)
            # do NOT let the normalisation change the denominators differently from vector to vector: bring back to a fixed one
            fixed = [[l, m // 2] for l, e in chg(Tensor(m, [pari(1)] * (m + 1), chart0_lines(m // 2)), L1, L2, L3).lines if prop(l, x) is None]
            tt = tt.common_den(fixed + [[l, e] for l, e in tt.lines if prop(l, x) is not None])
            assert all(prop(l, x) is None or e <= 0 for l, e in tt.lines), 'pole along beta = 0'
            idx = [i for i, (l, e) in enumerate(tt.lines) if sub2(l, 0, 0) == 0 and prop(l, x) is None]
            assert len(idx) == 3
            pol += node_orders(tt, (pari(0), pari(0)), idx, TR=m + 2, want_polar=True)
            nn += 1
        row = []
        for P in pol:
            P = pari.lift(P)
            dg = max(int(pari.poldegree(P, h)), 0) if P != 0 else 0
            hdeg = max(hdeg, dg)
            row.append([int(pari.polcoef(P, i, h)) for i in range(dg + 1)])
        rows.append(row)
    flat = []
    for row in rows:
        f = []
        for c in row:
            f += c + [0] * (hdeg + 1 - len(c))
        flat.append(f)
    L = max(len(f) for f in flat)
    assert all(len(f) == L for f in flat)
    rk = flint.nmod_mat(d, L, [c for f in flat for c in f], p).rank()
    print('m = %d: dim H_m (reviewed solver) = %d; first-principles polar conditions at 8 nodes: %d polynomials in h, rank %d; regular dimension = %d; expected (dim H, regular) = %s   [%.0fs]'
          % (m, d, len(rows[0]), rk, d - rk, expect.get(m), time.time() - t00), flush=True)
    if m in expect:
        ok &= (d, d - rk) == expect[m]
print('# matches' if ok else '# DIFFERS')
