"""Written by an AI model, not read by a person.

check_3b_span.py (reviewer g1xcheck).  Modulo p = 67108763: do omega_4^6 and omega_4*eta_20 (built here exactly, then
reduced) lie in the span of the 9 basis vectors of new24_p67108763.npy (eigenspace (+,+); decoded with the reviewed
routine ts_core.Setup(24).arrays, decoding only)?  Values at 16 points of the tangent bundle: rank of the 9, rank
with the two products added, rank of the two products.  (Lying in the span at 16 points is a necessary test only.)
Run: python3 -I check_3b_span.py <reviewed folder>
"""
import sys, pathlib
import numpy as np
import flint
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_common import *
RV = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'tensor_scan_copy'
sys.dont_write_bytecode = True
sys.path.insert(0, str(RV))
import ts_core as ts      # decoding only
p, m = 67108763, 24
st = ts.Setup(m, (), p)
R = np.load(RV / 'new24_p67108763.npy')
A = st.arrays(R.T % p)                     # (9, 25, M+1, M+1)
Mx = st.M
rs = np.random.RandomState(7)
pts = [tuple(int(v) for v in rs.randint(2, p - 2, size=3)) for _ in range(16)]


def ev_arr(Av, q):
    x0, y0, d0 = q
    tot = 0
    for k in range(m + 1):
        ii, jj = np.nonzero(Av[k])
        sk = sum(int(Av[k, a, b]) * pow(x0, int(a), p) * pow(y0, int(b), p) for a, b in zip(ii, jj)) % p
        tot = (tot + sk * pow(d0, k, p)) % p
    return tot


eta = load_json_tensor(str(RV / 'new20_exact.json'), 'eta20')
w4 = to_chart0(omega_ab(4))
den24 = chart0_lines(12)
prodA = w4.power(6).common_den(den24)
prodB = w4.mul(eta).common_den(den24)
evp = lambda t, q: int(pari.lift(pari.subst(sub2(t.F() * pari('Mod(1,%d)' % p), q[0], q[1]), D, q[2])))
rows9 = [[ev_arr(A[v], q) for q in pts] for v in range(9)]
rA, rB = [evp(prodA, q) for q in pts], [evp(prodB, q) for q in pts]
rk = lambda rows: flint.nmod_mat(len(rows), len(pts), [c for r in rows for c in r], p).rank()
r9, r11, r2 = rk(rows9), rk(rows9 + [rA, rB]), rk([rA, rB])
print('rank at 16 tangent points: the 9 vectors: %d; with omega_4^6 and omega_4*eta_20: %d; the two products alone: %d' % (r9, r11, r2))
print('the two products lie in the span of the 9 (at these points): %s' % (r9 == 9 and r11 == 9))
out = [v for v in range(9) if rk([rA, rB, rows9[v]]) == 3]
print('basis vectors outside span(omega_4^6, omega_4*eta_20): %s of 9' % len(out))
print('# matches' if (r9 == 9 and r11 == 9 and r2 == 2) else '# DIFFERS')
