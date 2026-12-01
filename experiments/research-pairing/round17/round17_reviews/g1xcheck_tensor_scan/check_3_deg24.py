"""Written by an AI model, not read by a person.

check_3_deg24.py (reviewer g1xcheck).  Degree 24, modulo p = 67108763: basis vectors of the reviewed files
new24_p67108763.npy (Klein eigenspace (+,+), 9 vectors) and new24_s-1-1_p67108763.npy are DECODED with the reviewed
routine ts_core.Setup(24).arrays (decoding only: no condition code of the reviewed folder is used) and tested for
regularity with the reviewer's first-principles engine check_common.py modulo p: nine branch lines (w^2 = f),
five affine nodes (chart (z, h) of the resolution), the nodes over P1, P2, P3 in the charts centred there, and the
line beta = 0.  Also: is the vector outside span(omega_4^6, omega_4*eta_20) mod p (rank of values at 6 points)?
Run: python3 -I check_3_deg24.py <reviewed folder>      (needs numpy; several minutes)
"""
import sys, time, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_common import *
RV = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'tensor_scan_copy'
sys.dont_write_bytecode = True
sys.path.insert(0, str(RV))
import ts_core as ts      # decoding only

p = 67108763
m = 24
t00 = time.time()
ok = True
st = ts.Setup(m, (), p)


def tensor_of(vec):
    A = st.arrays(vec.reshape(-1, 1) % p)[0]          # A[k, a, b]
    N = []
    for k in range(m + 1):
        ii, jj = np.nonzero(A[k])
        sstr = '+'.join('%d*x^%d*y^%d' % (int(A[k, a, b]), a, b) for a, b in zip(ii, jj))
        N.append(pari(sstr if sstr else '0') * pari('Mod(1,%d)' % p))
    return Tensor(m, N, chart0_lines(m // 2))


def test(name, t, control=False):
    fails = []
    for l, e in t.lines:
        c = lin(l)
        o = line_orders(t, l, x if c[2] != 0 else y)
        if min(o) < 0:
            fails.append('line ' + str(l))
    nn = 0
    for px, py, idx in triple_points(t):
        o = node_orders(t, (px, py), idx, TR=m + 2)
        nn += 1
        if min(v for v, e in o) < 0:
            fails.append('node %s' % (orig_point(t, (px, py)),))
    if not control:
        for nm, (L1, L2, L3) in SPECIAL.items():
            if nm.startswith('generic'):
                continue
            tt = chg(t, L1, L2, L3)
            Wc = lin(tt.orig[2])
            for l, e in tt.lines:
                if prop(l, tt.orig[2]) is not None and e > 0:
                    fails.append('beta=0 (exponent %d)' % e)
            idx = [i for i, (l, e) in enumerate(tt.lines) if sub2(l, 0, 0) == 0 and prop(l, tt.orig[2]) is None]
            assert len(idx) == 3, (nm, idx)
            o = node_orders(tt, (pari(0), pari(0)), idx, TR=m + 2)
            nn += 1
            if min(v for v, e in o) < 0:
                fails.append('node %s' % (orig_point(tt, (0, 0)),))
    print('  %s: 9 lines, %d nodes%s tested; failures: %s   [%.0fs]' % (name, nn, '' if control else ', beta = 0', fails if fails else 'none', time.time() - t00), flush=True)
    return fails


# the two products, modulo p
eta = load_json_tensor(str(RV / 'new20_exact.json'), 'eta20')
w4 = to_chart0(omega_ab(4))
den24 = chart0_lines(12)
prodA = w4.power(6).common_den(den24)
prodB = w4.mul(eta).common_den(den24)
pts = [(3, 5, 7), (11, 2, 9), (123456, 654321, 77), (31337, 4242, 99991), (5, 17, 1000003), (2222, 3333, 4444)]
evp = lambda t, a, b, d: int(pari.lift(pari.subst(sub2(t.F() * pari('Mod(1,%d)' % p), a, b), D, d)))
rowA = [evp(prodA, *q) for q in pts]
rowB = [evp(prodB, *q) for q in pts]
import flint
R = np.load(RV / 'new24_p67108763.npy')
print('eigenspace (+,+): %d vectors' % R.shape[0])
allrows = [[evp(tensor_of(R[v]), *q) for q in pts] for v in range(R.shape[0])]
rk_all = flint.nmod_mat(len(allrows), len(pts), [c for r in allrows for c in r], p).rank()
rk_with = flint.nmod_mat(len(allrows) + 2, len(pts), [c for r in allrows + [rowA, rowB] for c in r], p).rank()
print('rank of the values of the 9 vectors at 6 tangent points: %d ; with omega_4^6 and omega_4*eta_20 added: %d (equal = the two products lie in the span of the 9 at these points; 6 points bound the rank by 6)' % (rk_all, rk_with))
for v in (0, 4, 8):
    t = tensor_of(R[v])
    rk = flint.nmod_mat(3, len(pts), rowA + rowB + allrows[v], p).rank()
    print(' vector %d: rank of (omega_4^6, omega_4*eta_20, vector) at 6 points = %d  => %s the span of the two products' % (v, rk, 'outside' if rk == 3 else 'not shown to be outside'))
    f = test('(+,+) vector %d' % v, t)
    ok &= (not f) and rk == 3
    if v == 0:
        c = t.copy()
        c.N[3] = c.N[3] + x**5 * y**6
        f = test('negative control: vector 0 with x^5y^6 added to A_3', c, control=True)
        ok &= bool(f)
        cc = w4.power(3).mul(to_chart0(omega_ab(6)).power(2)).common_den(den24)
        cc.N = [n * pari('Mod(1,%d)' % p) for n in cc.N]
        c2 = t.add(cc)
        f = test('negative control: vector 0 + omega_4^3*omega_3^4 (poles expected over (0:1:+-1) only)', c2, control=True)
        ok &= sorted(f) == ['node (0, 1, -1)', 'node (0, 1, 1)']
R2 = np.load(RV / 'new24_s-1-1_p67108763.npy')
print('eigenspace (-,-): %d vectors (automatically outside the span of the two products, which are (+,+))' % R2.shape[0])
f = test('(-,-) vector 0', tensor_of(R2[0]))
ok &= not f
for nm in ('new24_s-11_p67108763.npy', 'new24_s1-1_p67108763.npy'):
    R3 = np.load(RV / nm)
    f = test(nm + ' vector 0', tensor_of(R3[0]))
    ok &= not f
print('total %.0fs' % (time.time() - t00))
print('# matches' if ok else '# DIFFERS')
